#!/usr/bin/env python
"""
Generate comparison report from multiple benchmark JSON results.

Usage:
    python tools/generate_comparison.py file1.json file2.json [file3.json ...] output.md
"""

import json
import sys
from pathlib import Path

from benchmark_data import (DETAIL_HEADERS, OVERVIEWS, by_time, large_entries, load_scenarios, load_validation, results_text,
                            scaling_charts, scenario_details, scenario_note, scenario_tables, score, step_time, validation_note,
                            validation_overview)


def format_time(seconds):
    """Format time in appropriate unit."""
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.1f} μs"
    elif seconds < 1:
        return f"{seconds * 1000:.1f} ms"
    else:
        return f"{seconds:.2f} s"


def get_library_name(benchmark_data, json_file):
    """Extract library name and dataset from benchmark data."""
    # Read from extra_info in JSON (preferred method)
    if benchmark_data["benchmarks"]:
        first_bench = benchmark_data["benchmarks"][0]
        extra_info = first_bench.get("extra_info", {})

        if "library" in extra_info and "dataset" in extra_info:
            library = extra_info.get("display_name", extra_info["library"])
            dataset = extra_info["dataset"].capitalize()
            return f"{library} ({dataset})"

    # Fallback: Extract from filename
    filename = Path(json_file).stem.replace("_benchmark", "")
    parts = filename.split("_")

    if len(parts) >= 2:
        library = parts[0]
        dataset = parts[1].capitalize()
        return f"{library} ({dataset})"

    return "Unknown"


def extract_load_benchmark(benchmarks):
    """The load of a tool, or None if it failed."""
    return next((bench for bench in benchmarks if "_load_" in bench["name"]), None)


def scenarios_section(tools):
    """Markdown lines of the scenarios of the SHACL validation."""
    lines = ["## SHACL Validation: One-off, Service and More Cores\n", f"{scenario_note(tools)}\n"]
    charts = {chart["label"]: chart["file"] for chart in scaling_charts(tools)}
    for title, text, headers, rows, label in scenario_tables(tools):
        lines += [f"### {title}\n", f"{text}\n"]
        if label in charts:
            lines.append(f"![{title}](graphs/{charts[label]})\n")
        lines += [f"| Engine | {' | '.join(headers)} |", "|--------|" + "---|" * len(headers)]
        lines += [f"| {tool} | {' | '.join(text for _, text in cells)} |" for tool, cells in rows]
        lines.append("")
    lines += ["### Where the time goes\n", f"| Scenario | Model | Engine | {' | '.join(DETAIL_HEADERS)} |",
              "|---|---|---|" + "---|" * len(DETAIL_HEADERS)]
    lines += [f"| {scenario} | {label} | {tool} | {' | '.join(cells)} |"
              for scenario, label, tool, _, cells in scenario_details(tools)]
    return lines + [""]


def validation_section(tools):
    """Markdown lines of the SHACL validation results (see validation/README.md)."""
    lines = ["## SHACL Validation\n",
             f"{validation_note(tools)} Compare times only between engines with the expected results.\n"]
    for title, skip_load, text in OVERVIEWS:
        labels, rows = validation_overview(tools, skip_load)
        lines += [f"### {title}\n", f"{text}\n",
                  f"| Engine | {' | '.join(labels)} | Entries with the expected results |",
                  "|--------|" + "---|" * (len(labels) + 1)]
        lines += [f"| {tool} | " + " | ".join("–" if seconds is None else f"{seconds:.2f} s{mark}" for seconds, mark in times)
                  + f" | {same} |" for tool, times, same in rows]
        lines.append("\n\\* Not exactly the expected results.\n")
    lines += ["### All steps\n",
             "| Entry | Engine | Total | Load | Shapes | Validate | Peak Memory (MB) | Results |",
             "|-------|--------|-------|------|--------|----------|------------------|---------|"]
    for manifest, name, label, triples, _ in large_entries(tools):
        for tool, entry in by_time(tools, manifest, name):
            cells = ["–"] * 5 if entry["time"] is None else [
                format_time(entry["time"]), *(step_time(entry, step) for step in ("load", "compile", "validate")),
                str(entry["peak_memory_mb"])]
            lines.append(f"| {label} ({triples:,} triples) | {tool} | {' | '.join(cells)} | {results_text(entry)} |")

    manifests = sorted({manifest for data in tools.values() for manifest in data["manifests"]})
    lines += ["\n### Entries with exactly the expected results\n",
              "| Engine | Version | " + " | ".join(manifests) + " |",
              "|--------|---------|" + "---|" * len(manifests)]
    for tool, data in sorted(tools.items()):
        cells = [score(data["manifests"].get(manifest, {"entries": {}})) for manifest in manifests]
        lines.append(f"| {tool} | {data['version']} | " + " | ".join(cells) + " |")
    return lines + [""]


def generate_comparison_report(json_files):
    """Generate markdown comparison report."""
    report = []
    report.append("# Benchmark Comparison Report\n")

    # Load all benchmark data
    benchmark_data = []
    for json_file in json_files:
        try:
            with open(json_file) as f:
                data = json.load(f)
                if not data or "benchmarks" not in data or not data["benchmarks"]:
                    print(f"⚠️  Skipping {json_file}: empty or missing benchmarks")
                    continue
                lib_name = get_library_name(data, json_file)
                benchmark_data.append((lib_name, data))
        except (json.JSONDecodeError, KeyError, FileNotFoundError) as e:
            print(f"⚠️  Skipping {json_file}: {e}")
            continue

    machine = next((data["machine_info"] for _, data in benchmark_data), None)

    # SHACL validation has its own section
    benchmark_data = [(name, data) for name, data in benchmark_data
                      if data["benchmarks"][0].get("extra_info", {}).get("tool_type") != "validation"]

    # CLI tools are a separate family - subprocess measurements are not
    # comparable with in-process libraries (extra_info tool_type == "cli")
    def is_cli(data):
        return any(b.get("extra_info", {}).get("tool_type") == "cli" for b in data["benchmarks"])

    cli_data = [(name, data) for name, data in benchmark_data if is_cli(data)]
    benchmark_data = [(name, data) for name, data in benchmark_data if not is_cli(data)]

    # Environment (of the first one)
    if machine:
        report.append("## Environment\n")
        report.append(f"- **CPU**: {machine['cpu'].get('brand_raw', 'Unknown')}")
        report.append(f"- **Cores**: {machine['cpu']['count']}")
        report.append(f"- **Python**: {machine['python_version']}")
        report.append(f"- **System**: {machine['system']} {machine['release']}\n")

    # Comparison table
    report.append("## Performance Comparison\n")
    report.append("### Load Performance\n")
    report.append("| Library | Load Time (mean) | Memory (MB) | Peak Memory (MB) | Elements | Notes |")
    report.append("|---------|------------------|-------------|------------------|----------|-------|")

    for lib_name, data in benchmark_data:
        load_bench = extract_load_benchmark(data["benchmarks"])
        if load_bench:
            mean_time = format_time(load_bench["stats"]["mean"])
            extra = load_bench.get("extra_info", {})

            memory = extra.get("memory_mb", "N/A")
            peak = extra.get("peak_memory_mb") or "N/A"

            # Extract element counts
            elements = []
            if "lines" in extra:
                elements.append(f"{extra['lines']} lines")
            if "generators" in extra:
                elements.append(f"{extra['generators']} gen")
            if "loads" in extra:
                elements.append(f"{extra['loads']} loads")
            if "substations" in extra:
                elements.append(f"{extra['substations']} subs")
            elements_str = ", ".join(elements) if elements else "N/A"

            notes = ""
            # Prefer dataset_size_mb (for zipped datasets) over total_size_mb
            if "dataset_size_mb" in extra:
                notes = f"Dataset: {extra['dataset_size_mb']} MB"
            elif "total_size_mb" in extra:
                notes = f"Dataset: {extra['total_size_mb']} MB"

            report.append(f"| {lib_name} | {mean_time} | {memory} | {peak} | {elements_str} | {notes} |")

    report.append("")

    # Query performance comparison
    report.append("### Query Performance\n")

    # Find query benchmarks
    query_benchmarks = {}
    for lib_name, data in benchmark_data:
        queries = {}
        for bench in data["benchmarks"]:
            name = bench["name"].lower()
            if "query" in name or "get_" in name:
                query_type = bench.get("extra_info", {}).get("query_type", bench["name"])
                queries[query_type] = format_time(bench["stats"]["mean"])
        if queries:
            query_benchmarks[lib_name] = queries

    if query_benchmarks:
        # Get all unique query types
        all_query_types = set()
        for queries in query_benchmarks.values():
            all_query_types.update(queries.keys())

        report.append("| Query Type | " + " | ".join(query_benchmarks.keys()) + " |")
        report.append("|------------|" + "|".join(["---" for _ in query_benchmarks]) + "|")

        for query_type in sorted(all_query_types):
            row = [query_type]
            for lib_name in query_benchmarks.keys():
                row.append(query_benchmarks[lib_name].get(query_type, "N/A"))
            report.append("| " + " | ".join(row) + " |")

        report.append("")

    # CLI tools - separate family, not comparable with in-process libraries
    if cli_data:
        report.append("## CLI Tools\n")
        report.append("Benchmarked as subprocesses (full process lifecycle per run) - ")
        report.append("**not comparable** with the in-process library numbers above.\n")
        report.append("| Tool | Operation | Time (mean) | Peak RSS (MB) | Version |")
        report.append("|------|-----------|-------------|---------------|---------|")

        for tool_name, data in cli_data:
            for bench in data["benchmarks"]:
                extra = bench.get("extra_info", {})
                mean_time = format_time(bench["stats"]["mean"])
                memory = extra.get("memory_mb", "N/A")
                version = extra.get("library_version", "N/A")
                report.append(f"| {tool_name} | {extra.get('operation', bench['name'])} | {mean_time} | {memory} | {version} |")

        report.append("")

    if scenarios := load_scenarios(Path(json_files[0]).parent):
        report += scenarios_section(scenarios)
    if validation := load_validation(Path(json_files[0]).parent):
        report += validation_section(validation)

    # Per-benchmark detail lives in the per-tool *_benchmark_report.md files
    report.append("Per-tool details: see the `*_benchmark_report.md` files in this directory.\n")

    return "\n".join(report)


def main():
    if len(sys.argv) < 3:
        print("Usage: python tools/generate_comparison.py <benchmark1.json> <benchmark2.json> [...] <output.md>")
        sys.exit(1)

    json_files = sys.argv[1:-1]
    output_file = sys.argv[-1]

    # Validate input files
    for json_file in json_files:
        if not Path(json_file).exists():
            print(f"Error: File not found: {json_file}")
            sys.exit(1)

    report = generate_comparison_report(json_files)

    # Save to file
    with open(output_file, "w") as f:
        f.write(report)

    print(f"Comparison report saved to: {output_file}")


if __name__ == "__main__":
    main()
