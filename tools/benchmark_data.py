"""Shared loader for benchmark result JSONs.

Organizes pytest-benchmark output for the graph and site generators.
Library and CLI tools are separate families (extra_info["tool_type"] ==
"cli" marks CLI records; absence means library) - their measurements are
not comparable. SHACL validation ("validation") has its own loader.
"""

import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median


def load_benchmarks(results_dir):
    """
    Load all benchmark JSONs and organize by dataset.

    Returns:
        (data, cli_data, dataset_sizes, meta):
            data[dataset][tool] = {
                "color", "tags", "version", "dependencies",
                "load": {"time", "memory", "lines", "generators", "loads", "substations"},
                "queries": {query_type: ms},
                "export": {"time", "differences": {name: "found of expected"}},
                "not_comparable": {name: reason},
            }
            cli_data[dataset][tool] = {
                "color", "tags", "version", "binary",
                "operations": {operation: {"time", "memory"}},
            }
            dataset_sizes[dataset] = size in MB (from extra_info dataset_size_mb)
            meta = {"machine_info": ..., "datetime": ...} from the newest JSON
    """
    data = defaultdict(lambda: defaultdict(dict))
    cli_data = defaultdict(lambda: defaultdict(dict))
    dataset_sizes = {}
    meta = {}

    for json_file in sorted(Path(results_dir).glob("*_benchmark.json")):
        try:
            parsed = json.loads(json_file.read_text())
            if not parsed or "benchmarks" not in parsed:
                print(f"⚠️  Skipping {json_file.name}: missing benchmarks")
                continue
        except (json.JSONDecodeError, KeyError) as e:
            print(f"⚠️  Skipping {json_file.name}: {e}")
            continue

        if parsed.get("datetime", "") > meta.get("datetime", ""):
            meta = {"machine_info": parsed.get("machine_info", {}), "datetime": parsed.get("datetime", "")}

        for bench in parsed["benchmarks"]:
            extra = bench.get("extra_info", {})
            if "dataset" not in extra or "display_name" not in extra or extra.get("tool_type") == "validation":
                continue

            dataset = extra["dataset"]
            tool = extra["display_name"]
            mean = bench["stats"]["mean"]

            if "dataset_size_mb" in extra:
                dataset_sizes[dataset] = float(extra["dataset_size_mb"])

            if extra.get("tool_type") == "cli":
                entry = cli_data[dataset][tool]
                entry["color"] = extra.get("color", "#999999")
                entry["tags"] = extra.get("tags", ["cli"])
                entry.setdefault("version", extra.get("library_version"))
                entry.setdefault("binary", extra.get("binary"))
                entry.setdefault("operations", {})[extra.get("operation", bench["name"])] = {
                    "time": mean,
                    "memory": float(extra.get("memory_mb", 0)),
                }
                continue

            entry = data[dataset][tool]
            entry.setdefault("color", extra.get("color", "#999999"))
            entry.setdefault("tags", extra.get("tags") or ["parser"])

            if extra.get("operation") == "export":
                entry["export"] = {"time": mean, "differences": extra.get("export_differences", {})}
            elif "load" in bench["name"].lower() and "get_" not in bench["name"].lower():
                entry["color"] = extra.get("color", "#999999")
                entry["tags"] = extra.get("tags") or ["parser"]
                entry["version"] = extra.get("library_version")
                entry["dependencies"] = extra.get("library_dependencies") or {}
                entry["load"] = {
                    "time": mean,
                    "memory": float(extra.get("memory_mb", 0)),
                    "lines": int(extra.get("lines", 0)),
                    "generators": int(extra.get("generators", 0)),
                    "loads": int(extra.get("loads", 0)),
                    "substations": int(extra.get("substations", 0)),
                }
                entry["not_comparable"] = extra.get("not_comparable", {})
            elif "get_" in bench["name"].lower():
                entry.setdefault("queries", {})[extra.get("query_type", bench["name"])] = mean * 1000

    return data, cli_data, dataset_sizes, meta


def average_query(tools, tool):
    """Mean query time in ms, or 0 if the tool did not run every query: without
    the slow query that it skips, it would look faster than the others."""
    times = tools.get(tool, {}).get("queries", {})
    every = {query for data in tools.values() for query in data.get("queries", {})}
    return sum(times.values()) / len(times) if times and set(times) == every else 0


def export_label(tool, data):
    """Name for an export chart, with a star if it does not have the data of the source."""
    return tool + " *" * bool(data["export"]["differences"])


def load_validation(results_dir):
    """
    Load the results of benchmarks/shacl_validation.py.

    Returns:
        dict: tool -> {"color", "tags", "version", "input", "note", "manifests"}, where
        manifests[manifest] = {
            "entries": {entry: extra_info of the benchmark, and "time" in seconds,
                        or None if the entry has no time and a "reason"},
            "same": number of entries with exactly the expected results,
        }
    """
    tools = {}
    for json_file in sorted(Path(results_dir).glob("*_validation_benchmark.json")):
        parsed = json.loads(json_file.read_text() or '{"benchmarks": []}')
        records = [{**bench["extra_info"], "time": bench["stats"]["mean"]} for bench in parsed["benchmarks"]]
        for extra in records + [{**entry, "time": None} for entry in parsed.get("not_timed", [])]:
            tool = tools.setdefault(extra["display_name"], {
                "color": extra["color"], "tags": extra["tags"], "version": extra["library_version"],
                "input": extra["input"], "note": extra["note"], "manifests": {}})
            manifest = tool["manifests"].setdefault(extra["dataset"], {"entries": {}, "same": 0})
            manifest["entries"][extra["entry"]] = extra
            manifest["same"] += extra["time"] is not None and not difference(extra)
    return tools


def large_entries(tools):
    """
    The entries that are large enough to compare times.

    Returns:
        list of (manifest, entry, label, triples, expected results), largest first
    """
    found = {(manifest, name, entry["label"], entry["triples"], entry["expected_results"])
             for tool in tools.values() for manifest, data in tool["manifests"].items()
             for name, entry in data["entries"].items() if entry["large"]}
    return sorted(found, key=lambda entry: -entry[3])


def by_time(tools, manifest, name):
    """The engines that ran an entry, fastest first and those without a time last: [(tool, entry)]"""
    found = [(tool, entry) for tool, data in tools.items()
             if (entry := data["manifests"].get(manifest, {"entries": {}})["entries"].get(name))]
    return sorted(found, key=lambda item: item[1]["time"] or float("inf"))


def score(result):
    """Text: in how many entries of a manifest an engine found exactly the expected results."""
    reasons = Counter(entry["reason"] for entry in result["entries"].values() if entry["time"] is None)
    if reasons.total() == len(result["entries"]):
        return ", ".join(reasons) or "–"
    text = f"{result['same']} of {len(result['entries'])}"
    return text + "".join(f", {count} × {reason}" for reason, count in reasons.items())


OVERVIEWS = [
    ("Load the data, load the shapes, validate", False,
     "From the files to the results. The start of Java or Python is not included."),
    ("Without loading the data", True,
     "For data that is already in the engine. The shapes are in both tables, because some engines process them only "
     "while they validate. An engine that loads and validates in one call has no time here."),
]


def validation_overview(tools, skip_load):
    """
    One row per engine with its times for the whole models and for files of more than 500,000 triples.

    Returns:
        (labels of the entries, rows), rows is a list of (tool, [(seconds or None, "" or " *")], "62 of 64"),
        fastest for the largest entry first. " *" marks a result that is not the expected one
    """
    entries = [entry for entry in large_entries(tools) if "whole model" in entry[2] or entry[3] > 500_000]
    rows = []
    for tool, data in tools.items():
        times = []
        for manifest, name, *_ in entries:
            entry = data["manifests"].get(manifest, {"entries": {}})["entries"].get(name)
            if not entry or entry["time"] is None or skip_load and not entry["steps"]["load"]:
                times.append((None, ""))
            else:
                times.append((entry["time"] - skip_load * entry["steps"]["load"], " *" * bool(difference(entry))))
        ran = [result for result in data["manifests"].values()
               if any(entry["time"] is not None for entry in result["entries"].values())]
        rows.append((tool, times, f"{sum(r['same'] for r in ran)} of {sum(len(r['entries']) for r in ran)}"))
    return [entry[2] for entry in entries], sorted(rows, key=lambda row: [seconds or float("inf") for seconds, _ in row[1]])


def validation_note(tools):
    """How to read the times of the validation."""
    xml = ", ".join(sorted(name for name, tool in tools.items() if tool["input"] == "CIM XML"))
    inputs = f"Input: CIM XML for {xml}. For the others N-Quads that triplets wrote before. " if xml else ""
    return (f"Total: load the data, load the shapes, validate. {inputs}"
            "A step without a time (–) is part of Validate. An entry where no results are expected shows how fast "
            "an engine is, but not that it is correct."
            + "".join(f" {name}: {tool['note']}." for name, tool in sorted(tools.items()) if tool["note"]))


def step_time(entry, step):
    return format_time(entry["steps"][step]) if entry["steps"][step] else "–"


def difference(entry):
    """Text for a result that is not the expected one, "" if it is."""
    parts = [f"{entry[key]:,} {word}" for key, word in
             (("missing_results", "missing"), ("extra_results", "extra")) if entry[key]]
    return ", ".join(parts)


def results_text(entry):
    """All that a table says about the results of an entry."""
    if entry["time"] is None:
        return entry["reason"]
    correct = f"all {entry['expected_results']:,}" if entry["expected_results"] else "none expected"
    skipped = f", skips {entry['skipped_rules']} rules" if entry["skipped_rules"] else ""
    return (difference(entry) or correct) + skipped


def load_scenarios(results_dir):
    """The results of benchmarks/validation_scenarios.py. Returns: dict tool -> content of its file"""
    files = sorted(Path(results_dir).glob("*_validation_scenarios.json"))
    return {tool["display_name"]: tool for tool in (json.loads(file.read_text()) for file in files)}


def scenario_records(tools, scenario):
    """
    Returns:
        dict: (label of the entry, cores) -> [(tool, record)], fastest first and those without a time last
    """
    found = defaultdict(list)
    for tool, data in tools.items():
        for record in data["records"]:
            # The service with 2 cores is also the start of the scaling
            if record["scenario"] == scenario or scenario == "scaling" and record["scenario"] == "service":
                found[record["label"], record["cores"]].append((tool, record))
    return {key: sorted(records, key=lambda item: item[1]["time"] or float("inf")) for key, records in found.items()}


def cut_at(records):
    """Where to end the axis of a chart. A much slower engine would make all other bars tiny, so its bar is cut."""
    times = [record["time"] for _, record in records]
    return max(seconds for seconds in times if seconds < 4 * median(times))


def scenario_cell(record):
    """(sort value, text) of the time of a record."""
    if not record or record["time"] is None:
        return float("inf"), "–"
    different = difference(record)
    return record["time"], f"{record['time']:.2f} s" + (f" ({different})" if different else "")


def scenario_tables(tools):
    """
    The tables of the scenarios, for Markdown and HTML.

    Returns:
        list of (title, text, headers, rows, model with a chart of scaling_charts()).
        rows: list of (tool, [(sort value, text)]), fastest first
    """
    def rows(scenario, columns, more=lambda records: []):
        """columns: keys of scenario_records()"""
        records = scenario_records(tools, scenario)
        by_tool = {tool: [dict(records[column]).get(tool) for column in columns] for tool in tools}
        table = [(tool, [scenario_cell(record) for record in found] + more(found)) for tool, found in by_tool.items()]
        return sorted(table, key=lambda row: [value for value, _ in row[1]])

    def gain(records):
        """How many times faster with the most cores than with the fewest."""
        first, last = records[0] and records[0]["time"], records[-1] and records[-1]["time"]
        return [(-first / last, f"{first / last:.1f} ×") if first and last else (0, "–")]

    one_off, service = [*scenario_records(tools, "one-off")], [*scenario_records(tools, "service")]
    cores = one_off[0][1]
    tables = [
        ("One-off: a new process validates one model",
         f"From the start of the process to the results, with {cores} cores: start of Python or Java, load the data, load "
         "the rules, validate. For a user who checks a model now and then. The files are already in memory, and the "
         "engine has run once before in its container.",
         [label for label, _ in one_off], rows("one-off", one_off), None),
        ("Service: a running process gets a new model",
         f"The process has validated other grids with the same rules, and never this one. {cores} cores. Load the data, "
         "validate, and load the rules if the engine cannot keep them. For a central system that gets models all day.",
         [label for label, _ in service], rows("service", service), None),
    ]
    scaling = scenario_records(tools, "scaling")
    for label in dict.fromkeys(label for label, count in scaling if count != cores):
        columns = sorted(key for key in scaling if key[0] == label)
        new = (label, cores) in service
        tables.append((
            f"More cores: {label}",
            "The service of the table above. An engine that uses one core (see the notes) has a gain only by chance." if new else
            "A large file with simple rules. No other grid here has its rules, so the process gets the same file again and again.",
            [f"{count} cores" for _, count in columns] + ["Gain"], rows("scaling", columns, gain), label))
    return tables


def scaling_charts(tools):
    """
    The times with more cores, for a chart.

    Returns:
        list of dict: one for each model that was timed with several numbers of cores.
        rows: (tool, [texts below its name], [seconds for each number of cores]), fastest with the most cores first.
        without: tool -> why it has no time
        triples: size of the model
    """
    records = scenario_records(tools, "scaling")
    charts = []
    for label in dict.fromkeys(label for label, _ in records):
        cores = sorted(count for name, count in records if name == label)
        if len(cores) < 2:
            continue
        rows, without = [], {}
        for tool, data in tools.items():
            found = [dict(records[label, count]).get(tool) for count in cores]
            if all(record and record["time"] for record in found):
                about_cores = [part for part in data["note"].split(", ") if "CPU core" in part]
                rows.append((tool, [*filter(None, [difference(found[-1])]), *about_cores],
                             [record["time"] for record in found]))
            elif reasons := [record["reason"] for record in found if record and not record["time"]]:
                without[tool] = reasons[0]
        if rows:
            charts.append({"label": label, "cores": cores, "rows": sorted(rows, key=lambda row: row[2][-1]), "without": without,
                           "triples": records[label, cores[0]][0][1]["triples"],
                           "file": f"validation_scaling_{re.sub(r'[^a-z0-9]+', '_', label.lower())}.svg"})
    return charts


def log_axis(times):
    """The ends of a log axis with room for a text at every time, and its ticks."""
    low, high = min(times) / 1.4, max(times) * 1.9
    return low, high, [tick for tick in (0.01, 0.03, 0.1, 0.3, 1, 3, 10, 30, 100, 300) if low <= tick <= high]


# From few to many cores: (color on white, color on black)
CORE_COLORS = [("#84b9f3", "#1757ac"), ("#257de0", "#338ced"), ("#0e3d7e", "#b6d5f8")]


def scenario_details(tools):
    """Every step of all runs, as rows (scenario, label, tool, record, cells): text of the
    start, load, rules, validate, total, the fastest and slowest total, and the results."""
    found = []
    for kind in ("one-off", "service", "scaling"):
        for (label, cores), records in scenario_records(tools, kind).items():
            for tool, record in records:
                if record["scenario"] != kind:
                    continue  # the service is also the start of the scaling
                scenario = f"{kind}, {cores} cores"
                if record["time"] is None:
                    found.append((scenario, label, tool, record, ["–"] * 7 + [record["reason"]]))
                    continue
                steps = [f"{record['steps'][step]:.2f} s" if record["steps"].get(step) else "–"
                         for step in STEPS]
                totals = record["totals"]
                found.append((scenario, label, tool, record, [
                    *steps, f"{record['time']:.2f} s", f"{totals[0]:.2f} to {totals[-1]:.2f} s",
                    f"{record['peak_memory_mb']:,}" if kind == "one-off" else "–", results_text(record)]))
    return found


# step -> (name, color on white, color on black)
STEPS = {"start": ("Start", "#257de0", "#338ced"), "load": ("Load the data", "#f47230", "#e76624"),
         "compile": ("Load the rules", "#00b894", "#00a888"), "validate": ("Validate", "#f2a600", "#d28e05")}
DETAIL_HEADERS = ["Start", "Load", "Rules", "Validate", "Total", "Range", "Memory (MB)", "Results"]


def scenario_note(tools):
    """How to read the times of the scenarios."""
    newest = max(tools.values(), key=lambda tool: tool["datetime"])
    speed = f" of {newest['cpu_ghz']} GHz" if newest["cpu_ghz"] else ""
    xml = ", ".join(sorted(name for name, tool in tools.items() if tool["input"] == "CIM XML"))
    conversions = [f"{record['time']:.1f} s for {record['label']}" for tool in tools.values() for record in tool["records"]
                   if record["scenario"] == "conversion" and record["time"]]
    text = (f"All engines run on the same cores{speed}, each with the fastest documented setting that needs no preparation. "
            f"{xml} read CIM XML, the others N-Quads. ")
    if conversions:
        text += f"Writing N-Quads from CIM XML is not in any time, with triplets it takes at least {' and '.join(conversions)}. "
    return text + "Missing or extra: compared with the expected results." + "".join(
        f" {name}: {tool['note']}." for name, tool in sorted(tools.items()) if tool["note"])


def dataset_label(dataset, dataset_sizes):
    """Human label for a dataset, with size when known."""
    if dataset in dataset_sizes:
        return f"{dataset.capitalize()} ({dataset_sizes[dataset]:g} MB)"
    return dataset.capitalize()


def format_time(seconds):
    """Format seconds in an appropriate unit."""
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.1f} μs"
    elif seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    return f"{seconds:.2f} s"
