"""Shared loader for benchmark result JSONs.

Organizes pytest-benchmark output for the graph and site generators.
Library and CLI tools are separate families (extra_info["tool_type"] ==
"cli" marks CLI records; absence means library) - their measurements are
not comparable. SHACL validation ("validation") has its own loader.
"""

import json
from collections import Counter, defaultdict
from pathlib import Path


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
    return ("First results: some engines have a faster setting that is not used yet, see validation/README.md. "
            f"Total: load the data, load the shapes, validate. {inputs}"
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
