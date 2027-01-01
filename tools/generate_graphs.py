#!/usr/bin/env python
"""Generate performance comparison graphs from benchmark results."""

import sys
from statistics import mean

import matplotlib.pyplot as plt
import matplotlib
from pathlib import Path

from benchmark_data import (CORE_COLORS, STEPS, average_query, by_time, cut_at, dataset_label, difference, export_label,
                            format_time, large_entries, load_benchmarks, load_scenarios, load_validation, log_axis,
                            scaling_charts, scenario_records)

matplotlib.use('Agg')

# The dots of a smaller and of a larger model, from few to many cores
MODEL_COLORS = [[color for color, _ in CORE_COLORS], ["#f9b27c", "#e06a0c", "#8a3b00"]]


def plot_dataset(dataset_name, tools_data, output_dir):
    """Generate comparison and detailed charts for a dataset."""
    for tool in sorted(tools_data):
        if "load" not in tools_data[tool]:
            print(f"   ⚠️  {tool}: no load benchmark - skipped in {dataset_name} charts")

    tools = sorted(t for t in tools_data if "load" in tools_data[t])
    if len(tools) < 2:
        return
    colors = [tools_data[t].get("color", "#999999") for t in tools]

    # Comparison chart
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))

    load_times = [tools_data[t]["load"]["time"] for t in tools]
    ax1.bar(tools, load_times, color=colors)
    ax1.set_ylabel('Load Time (seconds)', fontsize=11)
    ax1.set_title(f'{dataset_name} - Loading Performance', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    for i, v in enumerate(load_times):
        ax1.text(i, v, f'{v:.3f}s', ha='center', va='bottom', fontsize=9)

    memory = [tools_data[t]["load"]["memory"] for t in tools]
    ax2.bar(tools, memory, color=colors)
    ax2.set_ylabel('Memory (MB)', fontsize=11)
    ax2.set_title(f'{dataset_name} - Memory Consumption', fontsize=12, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    for i, v in enumerate(memory):
        ax2.text(i, v, f'{v:.1f} MB', ha='center', va='bottom', fontsize=9)

    query_times = [average_query(tools_data, t) for t in tools]
    ax3.bar(tools, query_times, color=colors)
    ax3.set_ylabel('Average Query Time (ms, log scale)', fontsize=11)
    ax3.set_title(f'{dataset_name} - Query Performance', fontsize=12, fontweight='bold')
    ax3.set_yscale('log')
    ax3.grid(axis='y', alpha=0.3, which='both')
    for i, v in enumerate(query_times):
        if v > 0:
            ax3.text(i, v, format_time(v / 1000), ha='center', va='bottom', fontsize=9)

    # Tilt tool names so they don't overlap
    for ax in fig.get_axes():
        plt.setp(ax.get_xticklabels(), rotation=30, ha='right')

    plt.tight_layout()
    plt.savefig(output_dir / f"{dataset_name.lower()}_comparison.svg", format='svg', bbox_inches='tight')
    print(f"   → {dataset_name.lower()}_comparison.svg")

    # Detailed chart
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))

    ax1.bar(tools, load_times, color=colors)
    ax1.set_ylabel('Load Time (seconds)', fontsize=11)
    ax1.set_title('Loading Performance', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    for i, v in enumerate(load_times):
        ax1.text(i, v, f'{v:.3f}', ha='center', va='bottom', fontsize=9)

    ax2.bar(tools, memory, color=colors)
    ax2.set_ylabel('Memory (MB)', fontsize=11)
    ax2.set_title('Memory Consumption', fontsize=12, fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    for i, v in enumerate(memory):
        ax2.text(i, v, f'{v:.1f}', ha='center', va='bottom', fontsize=9)

    lines = [tools_data[t]["load"]["lines"] for t in tools]
    ax3.bar(tools, lines, color=colors)
    ax3.set_ylabel('Line Count', fontsize=11)
    ax3.set_title('Lines Parsed', fontsize=12, fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)
    for i, v in enumerate(lines):
        ax3.text(i, v, f'{v:,}', ha='center', va='bottom', fontsize=9)

    generators = [tools_data[t]["load"]["generators"] for t in tools]
    ax4.bar(tools, generators, color=colors)
    ax4.set_ylabel('Generator Count', fontsize=11)
    ax4.set_title('Generators Parsed', fontsize=12, fontweight='bold')
    ax4.grid(axis='y', alpha=0.3)
    for i, v in enumerate(generators):
        ax4.text(i, v, f'{v:,}', ha='center', va='bottom', fontsize=9)

    # Tilt tool names so they don't overlap
    for ax in fig.get_axes():
        plt.setp(ax.get_xticklabels(), rotation=30, ha='right')

    plt.suptitle(f'{dataset_name} Dataset - Detailed Comparison', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / f"{dataset_name.lower()}_detailed.svg", format='svg', bbox_inches='tight')
    print(f"   → {dataset_name.lower()}_detailed.svg")


def plot_cross_dataset(data, dataset_sizes, output_dir):
    """Generate cross-dataset comparison charts with separate subplots per dataset."""
    # Sort datasets by size (smaller first)
    datasets = sorted(data.keys(), key=lambda ds: dataset_sizes.get(ds, 0))

    if len(datasets) < 2:
        return

    tools = sorted(set(t for ds in data.values() for t in ds.keys()))

    # Get colors from first available dataset
    colors = {}
    for t in tools:
        for ds in datasets:
            if t in data[ds]:
                colors[t] = data[ds][t].get("color", "#999999")
                break

    # Import comparison - separate subplots per dataset (independent y-axis scales)
    fig, axes = plt.subplots(len(datasets), 1, figsize=(12, 5 * len(datasets)), sharex=False)
    if len(datasets) == 1:
        axes = [axes]

    for idx, ds in enumerate(datasets):
        ax = axes[idx]
        ds_label = dataset_label(ds, dataset_sizes)

        entries = []
        for tool in tools:
            time = data[ds].get(tool, {}).get("load", {}).get("time", 0)
            if time > 0:
                entries.append((tool, time, colors.get(tool, "#999999")))

        entries.sort(key=lambda x: x[1])
        labels = [e[0] for e in entries]
        values = [e[1] for e in entries]
        bar_colors = [e[2] for e in entries]

        bars = ax.barh(labels, values, color=bar_colors)
        ax.set_xlabel('Import Time (seconds)', fontsize=12)
        ax.set_title(ds_label, fontsize=12, fontweight='bold')

        # Auto-scale x-axis independently per dataset
        if values:
            max_time_ds = max(values)
            ax.set_xlim(0, max_time_ds * 1.15)

        ax.grid(axis='x', alpha=0.3)

        for i, (bar, val) in enumerate(zip(bars, values)):
            ax.text(val, i, f' {val:.3f}s', va='center', fontsize=10)

    fig.suptitle('Import Performance Comparison', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / "import_comparison.svg", format='svg', bbox_inches='tight')
    print("   → import_comparison.svg")
    plt.close()

    # Memory comparison - separate subplots per dataset (independent y-axis scales)
    fig, axes = plt.subplots(len(datasets), 1, figsize=(12, 5 * len(datasets)), sharex=False)
    if len(datasets) == 1:
        axes = [axes]

    for idx, ds in enumerate(datasets):
        ax = axes[idx]
        ds_label = dataset_label(ds, dataset_sizes)

        entries = []
        for tool in tools:
            memory = data[ds].get(tool, {}).get("load", {}).get("memory", 0)
            if memory > 0:
                entries.append((tool, memory, colors.get(tool, "#999999")))

        entries.sort(key=lambda x: x[1])
        labels = [e[0] for e in entries]
        values = [e[1] for e in entries]
        bar_colors = [e[2] for e in entries]

        bars = ax.barh(labels, values, color=bar_colors)
        ax.set_xlabel('Memory Usage (MB)', fontsize=12)
        ax.set_title(ds_label, fontsize=12, fontweight='bold')

        # Auto-scale x-axis independently per dataset
        if values:
            max_memory_ds = max(values)
            ax.set_xlim(0, max_memory_ds * 1.15)

        ax.grid(axis='x', alpha=0.3)

        for i, (bar, val) in enumerate(zip(bars, values)):
            ax.text(val, i, f' {val:.1f} MB', va='center', fontsize=10)

    fig.suptitle('Memory Consumption Comparison', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / "memory_comparison.svg", format='svg', bbox_inches='tight')
    print("   → memory_comparison.svg")
    plt.close()

    # Query comparison - separate subplots per dataset (independent y-axis scales)
    fig, axes = plt.subplots(len(datasets), 1, figsize=(12, 5 * len(datasets)), sharex=False)
    if len(datasets) == 1:
        axes = [axes]

    for idx, ds in enumerate(datasets):
        ax = axes[idx]
        ds_label = dataset_label(ds, dataset_sizes)

        entries = []
        for tool in tools:
            if query_time := average_query(data[ds], tool):
                sparql = " (SPARQL)" * ("sparql" in data[ds][tool]["tags"])
                entries.append((tool + sparql, query_time, colors.get(tool, "#999999")))

        entries.sort(key=lambda x: x[1])
        labels = [e[0] for e in entries]
        values = [e[1] for e in entries]
        bar_colors = [e[2] for e in entries]

        bars = ax.barh(labels, values, color=bar_colors)
        ax.set_xlabel('Average Query Time (ms, log scale)', fontsize=12)
        ax.set_title(ds_label, fontsize=12, fontweight='bold')
        ax.set_xscale('log')
        ax.grid(axis='x', alpha=0.3, which='both')

        for i, (bar, val) in enumerate(zip(bars, values)):
            ax.text(val, i, ' ' + format_time(val / 1000), va='center', fontsize=10)

    fig.suptitle('Query Performance Comparison', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / "query_comparison.svg", format='svg', bbox_inches='tight')
    print("   → query_comparison.svg")
    plt.close()


def plot_cross_dataset_export(data, dataset_sizes, output_dir):
    """Generate export performance comparison chart with separate subplots per dataset."""
    datasets = sorted(data.keys(), key=lambda ds: dataset_sizes.get(ds, 0))

    # Only include tools that have export data
    tools_with_export = set()
    for ds in datasets:
        for tool, tool_data in data[ds].items():
            if "export" in tool_data:
                tools_with_export.add(tool)

    if not tools_with_export:
        return

    # Get colors
    colors = {}
    for t in tools_with_export:
        for ds in datasets:
            if t in data[ds] and "export" in data[ds][t]:
                colors[t] = data[ds][t].get("color", "#999999")
                break

    fig, axes = plt.subplots(len(datasets), 1, figsize=(12, 5 * len(datasets)), sharex=False)
    if len(datasets) == 1:
        axes = [axes]

    for idx, ds in enumerate(datasets):
        ax = axes[idx]
        ds_label = dataset_label(ds, dataset_sizes)

        entries = []
        for tool in tools_with_export:
            time = data[ds].get(tool, {}).get("export", {}).get("time", 0)
            if time > 0:
                entries.append((export_label(tool, data[ds][tool]), time, colors.get(tool, "#999999")))

        entries.sort(key=lambda x: x[1])
        labels = [e[0] for e in entries]
        values = [e[1] for e in entries]
        bar_colors = [e[2] for e in entries]

        bars = ax.barh(labels, values, color=bar_colors)
        ax.set_xlabel('Export Time (seconds)   * differs from the source', fontsize=12)
        ax.set_title(ds_label, fontsize=12, fontweight='bold')

        if values:
            ax.set_xlim(0, max(values) * 1.15)

        ax.grid(axis='x', alpha=0.3)

        for i, (bar, val) in enumerate(zip(bars, values)):
            label = f' {val*1000:.1f} ms' if val < 1 else f' {val:.3f}s'
            ax.text(val, i, label, va='center', fontsize=10)

    fig.suptitle('Export Performance Comparison', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    plt.savefig(output_dir / "export_comparison.svg", format='svg', bbox_inches='tight')
    print("   → export_comparison.svg")
    plt.close()


def plot_cli(cli_data, dataset_sizes, output_dir):
    """
    Generate charts for CLI tools (separate family - subprocess measurements
    are not comparable with in-process libraries). One bar per tool+operation,
    one subplot per dataset; plots even with a single tool.
    """
    datasets = sorted(cli_data.keys(), key=lambda ds: dataset_sizes.get(ds, 0))

    charts = [
        ("time", "Time (seconds)", "cli_time_comparison.svg", "CLI Tools - Execution Time"),
        ("memory", "Peak RSS (MB)", "cli_memory_comparison.svg", "CLI Tools - Peak Memory"),
    ]

    for metric, xlabel, filename, title in charts:
        fig, axes = plt.subplots(len(datasets), 1, figsize=(12, 4 * len(datasets)), sharex=False)
        if len(datasets) == 1:
            axes = [axes]

        for idx, ds in enumerate(datasets):
            ax = axes[idx]

            entries = []
            for tool in sorted(cli_data[ds]):
                color = cli_data[ds][tool].get("color", "#999999")
                for operation, values in sorted(cli_data[ds][tool].get("operations", {}).items()):
                    if values[metric] > 0:
                        entries.append((f"{tool} ({operation})", values[metric], color))

            entries.sort(key=lambda x: x[1])
            labels = [e[0] for e in entries]
            values = [e[1] for e in entries]
            bar_colors = [e[2] for e in entries]

            ax.barh(labels, values, color=bar_colors)
            ax.set_xlabel(xlabel, fontsize=12)
            ax.set_title(dataset_label(ds, dataset_sizes), fontsize=12, fontweight='bold')
            if values:
                ax.set_xlim(0, max(values) * 1.15)
            ax.grid(axis='x', alpha=0.3)

            for i, val in enumerate(values):
                text = f' {val:.3f}s' if metric == "time" else f' {val:.1f} MB'
                ax.text(val, i, text, va='center', fontsize=10)

        fig.suptitle(title, fontsize=14, fontweight='bold', y=0.995)
        plt.tight_layout()
        plt.savefig(output_dir / filename, format='svg', bbox_inches='tight')
        print(f"   → {filename}")
        plt.close()


def plot_validation(tools, output_dir):
    """Time per engine for every large entry. Hatched: not exactly the expected results."""
    entries = large_entries(tools)
    all_times = [entry["time"] for data in tools.values() for manifest in data["manifests"].values()
                 for entry in manifest["entries"].values() if entry["large"] and entry["time"] is not None]
    if not all_times:
        return

    fig, axes = plt.subplots(len(entries), 1, figsize=(12, 0.9 + 0.42 * len(tools) * len(entries)), squeeze=False, sharex=True)
    for ax, (manifest, name, label, triples, _) in zip(axes[:, 0], entries):
        engines = by_time(tools, manifest, name)
        found = [(tool, entry) for tool, entry in engines if entry["time"] is not None]
        without = "".join(f"\n{tool}: {entry['reason']}" for tool, entry in engines if entry["time"] is None)
        times = [entry["time"] for _, entry in found]
        bars = ax.barh([tool for tool, _ in found], times, color=[entry["color"] for _, entry in found])
        for bar, (_, entry) in zip(bars, found):
            if different := difference(entry):
                bar.set_hatch("//")
                bar.set_edgecolor("white")
            ax.text(bar.get_width() * 1.05, bar.get_y() + bar.get_height() / 2,
                    format_time(entry["time"]) + (f" ({different})" if different else ""), va="center", fontsize=9)
        ax.set_xscale("log")
        ax.set_xlim(min(all_times) / 2, max(all_times) * 6)
        ax.xaxis.set_major_formatter(lambda seconds, _: f"{seconds:g} s")
        ax.set_title(f"{label} ({triples:,} triples){without}", fontsize=11, fontweight="bold")
        ax.grid(axis="x", alpha=0.3)

    axes[-1, 0].set_xlabel("Load data, load shapes, validate (log scale)")
    fig.suptitle("SHACL Validation", fontsize=14, fontweight="bold", y=0.998)
    plt.tight_layout(rect=(0, 0, 1, 0.988))
    plt.savefig(output_dir / "validation_comparison.svg", format="svg", bbox_inches="tight")
    print("   → validation_comparison.svg")
    plt.close()


def plot_scenarios(tools, output_dir):
    """Time per step for one model: a new process, and a process that has the rules and is warm."""
    one_off = scenario_records(tools, "one-off")
    label, cores = next(key for key in one_off if key in scenario_records(tools, "service"))
    panels = [("One-off: start, load, validate", one_off[label, cores]),
              ("Service: the next model", scenario_records(tools, "service")[label, cores])]
    panels = [(title, [(tool, record) for tool, record in records if record["time"]]) for title, records in panels]
    if not all(records for _, records in panels):
        return

    fig, axes = plt.subplots(1, 2, figsize=(14, 1.8 + 0.42 * max(len(records) for _, records in panels)))
    for ax, (title, records) in zip(axes, panels):
        names = [tool for tool, _ in records]
        end = 1.05 * cut_at(records)
        left = [0] * len(records)
        for step, (step_name, color, _) in STEPS.items():
            seconds = [record["steps"].get(step, 0) for _, record in records]
            ax.barh(names, seconds, left=left, height=0.62, color=color, edgecolor="white", linewidth=1.5, label=step_name)
            left = [done + more for done, more in zip(left, seconds)]
        for i, (total, (_, record)) in enumerate(zip(left, records)):
            notes = ", ".join(["bar cut"] * (total > end) + [difference(record)] * bool(difference(record)))
            ax.annotate(f"{total:.1f} s" + f" ({notes})" * bool(notes), (min(total, end), i), xytext=(5, 0),
                        textcoords="offset points", va="center", fontsize=9, annotation_clip=False)
        ax.set_xlim(0, end)
        ax.invert_yaxis()
        ax.set_title(title, fontsize=12, fontweight="bold", loc="left")
        ax.xaxis.set_major_formatter(lambda seconds, _: f"{seconds:g} s")
        ax.grid(axis="x", alpha=0.25)
        ax.set_axisbelow(True)
        ax.spines[["top", "right", "left"]].set_visible(False)
        ax.tick_params(length=0)
    handles, names = axes[0].get_legend_handles_labels()
    fig.legend(handles, names, loc="lower center", ncols=len(STEPS), frameon=False)
    fig.suptitle(f"SHACL validation of {label}, {cores} cores", fontsize=14, fontweight="bold")
    plt.tight_layout(rect=(0, 0.05, 1, 1))
    plt.savefig(output_dir / "validation_scenarios.svg", format="svg", bbox_inches="tight")
    print("   → validation_scenarios.svg")
    plt.close()


def plot_scaling(chart, output_dir):
    """Three dots for each engine, one below the other: the time with few, more and many cores."""
    cores, rows = chart["cores"], chart["rows"]
    low, high, ticks = log_axis([seconds for _, _, times in rows for seconds in times])
    height = 1.9 + 0.8 * len(rows)
    fig, ax = plt.subplots(figsize=(10.8, height))
    fig.subplots_adjust(left=0.27, right=0.86, top=1 - 1.05 / height, bottom=0.8 / height)
    ax.set(xscale="log", xlim=(low, high), ylim=(len(rows) - 0.5, -0.5), yticks=[])
    ax.set_xticks(ticks, [f"{tick:g} s" for tick in ticks])
    ax.minorticks_off()
    ax.tick_params(length=0, labelsize=11, colors="#59636e")
    ax.grid(axis="x", color="#e1e4e8")
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    beside = {"transform": ax.get_yaxis_transform(), "va": "center"}
    for y, (tool, text, times) in enumerate(rows):
        shade = "#f6f8fa" if y % 2 == 0 else "white"
        ax.axhspan(y - 0.5, y + 0.5, xmin=-0.42, xmax=1.2, color=shade, zorder=0, clip_on=False)
        heights = [y + 0.27 * (i - (len(times) - 1) / 2) for i in range(len(times))]
        ax.plot(times, heights, color="#b9b9b9", linewidth=1.5, zorder=2)
        for i, (seconds, at, (color, _)) in enumerate(zip(times, heights, CORE_COLORS)):
            last = i == len(times) - 1
            ax.plot(seconds, at, "o", markersize=10, color=color, markeredgecolor="white", zorder=3)
            ax.annotate(f"{seconds:.2f} s", (seconds, at), xytext=(10, 0), textcoords="offset points", va="center", fontsize=10,
                        color="#1f2328" if last else "#59636e", fontweight="bold" if last else "normal",
                        bbox={"facecolor": shade, "edgecolor": "none", "pad": 0.5}, zorder=1)
        ax.text(-0.4, y - 0.13 * len(text), tool, fontsize=13, fontweight="bold", **beside)
        ax.text(-0.4, y + 0.2, "\n".join(text), fontsize=9, color="#59636e", **beside)
        ax.text(1.18, y, f"{times[0] / times[-1]:.1f} ×", ha="right", fontsize=17, fontweight="bold", **beside)
    ax.text(1.18, -0.7, f"{cores[0]} → {cores[-1]} cores", ha="right", fontsize=10, color="#59636e", **beside)
    dots = [plt.Line2D([], [], marker="o", linewidth=0, markersize=10, color=color) for color, _ in CORE_COLORS[:len(cores)]]
    fig.legend(dots, [f"{count} cores" for count in cores], loc="upper left", bbox_to_anchor=(0.012, 1 - 0.42 / height),
               ncols=len(cores), frameon=False, fontsize=11, handletextpad=0.2, columnspacing=1.5)
    fig.text(0.024, 1 - 0.28 / height, f"SHACL validation in a running service: {chart['label']} (log scale)",
             fontsize=14, fontweight="bold", va="center")
    fig.text(0.024, 0.12 / height, "Load the data and validate, and load the rules if the engine cannot keep them.\n"
             + " ".join(f"{tool}: {reason}." for tool, reason in chart["without"].items()), fontsize=9, color="#59636e")
    fig.savefig(output_dir / chart["file"], format="svg")
    print(f"   → {chart['file']}")
    plt.close()


def plot_cores_and_size(charts, output_dir):
    """One line for each engine, with the dots of plot_scaling() for a small and for a large model."""
    rows, notes = {}, {}
    for chart, colors in zip(charts, MODEL_COLORS):
        for tool, text, times in chart["rows"]:
            rows.setdefault(tool, []).append((times, colors))
            for part in text:
                notes.setdefault(tool, {}).setdefault(part, []).append(chart["label"])
    cores = charts[0]["cores"]
    low, high, ticks = log_axis([seconds for models in rows.values() for times, _ in models for seconds in times])
    height = 2.6 + 0.8 * len(rows)
    fig, ax = plt.subplots(figsize=(10.8, height))
    fig.subplots_adjust(left=0.32, right=0.87, top=1 - 1.45 / height, bottom=1.1 / height)
    ax.set(xscale="log", xlim=(low, high), ylim=(len(rows) - 0.5, -0.5), yticks=[])
    ax.set_xticks(ticks, [f"{tick:g} s" for tick in ticks])
    ax.minorticks_off()
    ax.tick_params(length=0, labelsize=11, colors="#59636e")
    ax.grid(axis="x", color="#e1e4e8")
    ax.set_axisbelow(True)
    ax.spines[:].set_visible(False)
    beside = {"transform": ax.get_yaxis_transform(), "va": "center"}
    for y, (tool, models) in enumerate(rows.items()):
        shade = "#f6f8fa" if y % 2 == 0 else "white"
        ax.axhspan(y - 0.5, y + 0.5, xmin=-0.53, xmax=1.2, color=shade, zorder=0, clip_on=False)
        every = [seconds for times, _ in models for seconds in times]
        ax.plot([min(every), max(every)], [y + 0.14] * 2, color="#b9b9b9", linewidth=2, zorder=2)
        # Two groups of dots close to each other: their texts go away from each other
        close = len(models) > 1 and min(models[1][0]) < 2.2 * max(models[0][0])
        for i, (times, colors) in enumerate(models):
            for seconds, color in zip(times, colors):
                ax.plot(seconds, y + 0.14, "o", markersize=11, color=color, markeredgecolor="white", zorder=3)
            at, side = (min(times) * max(times)) ** 0.5, "center"
            if close:
                at, side = (min(times), "left") if i else (max(times), "right")
            ax.text(at, y - 0.24, f"{times[0]:.2f} → {times[-1]:.2f} s", ha=side, va="center", fontsize=10.5,
                    bbox={"facecolor": shade, "edgecolor": "none", "pad": 0.5}, zorder=2.5)
        text = [part + f" in {labels[0]}" * (len(labels) < len(models)) for part, labels in notes.get(tool, {}).items()]
        ax.text(-0.52, y - 0.13 * len(text), tool, fontsize=13, fontweight="bold", **beside)
        ax.text(-0.52, y + 0.2, "\n".join(text), fontsize=9, color="#59636e", **beside)
        gain = mean(times[0] / times[-1] for times, _ in models)
        ax.text(1.18, y, f"{gain:.1f} ×", ha="right", fontsize=17, fontweight="bold", **beside)
    ax.text(1.18, -0.7, f"average gain,\n{cores[0]} → {cores[-1]} cores", ha="right", fontsize=10, color="#59636e", **beside)
    for i, (chart, colors) in enumerate(zip(charts, MODEL_COLORS)):
        fig.text(0.024 + 0.46 * i, 1 - 0.68 / height, f"{chart['label']}: {chart['triples']:,} triples", fontsize=11, va="center")
        dots = [plt.Line2D([], [], marker="o", linewidth=0, markersize=10, color=color) for color in colors[:len(cores)]]
        fig.legend(dots, [f"{count} cores" for count in cores], loc="upper left", frameon=False, fontsize=11,
                   bbox_to_anchor=(0.012 + 0.46 * i, 1 - 0.78 / height), ncols=len(cores), handletextpad=0.2, columnspacing=1.5)
    fig.text(0.024, 1 - 0.28 / height, "SHACL validation in a running service: more cores and a larger model (log scale)",
             fontsize=14, fontweight="bold", va="center")
    without = [f"Not in {chart['label']}: " + "; ".join(f"{tool} ({reason})" for tool, reason in chart["without"].items())
               for chart in charts if chart["without"]]
    fig.text(0.024, 0.12 / height, f"The texts are the times with {cores[0]} → {cores[-1]} cores. Every model has its own rules, "
             "so the distance between them is not only from the size.\n" + "\n".join(without), fontsize=9, color="#59636e")
    fig.savefig(output_dir / "validation_cores_and_size.svg", format="svg")
    print("   → validation_cores_and_size.svg")
    plt.close()


def main(results_dir=None):
    if results_dir is None:
        results_dir = Path("results")
    else:
        results_dir = Path(results_dir)

    graphs_dir = results_dir / "graphs"
    graphs_dir.mkdir(exist_ok=True)

    print("📊 Generating performance graphs...")

    data, cli_data, dataset_sizes, _meta = load_benchmarks(results_dir)

    for dataset, tools_data in sorted(data.items()):
        print(f"   {dataset.capitalize()} dataset:")
        plot_dataset(dataset.capitalize(), tools_data, graphs_dir)

    if len(data) >= 2:
        print("   Cross-dataset comparisons:")
        plot_cross_dataset(data, dataset_sizes, graphs_dir)

    # Generate export comparison if any export data exists
    has_export = any("export" in td for ds in data.values() for td in ds.values())
    if has_export:
        print("   Export comparisons:")
        plot_cross_dataset_export(data, dataset_sizes, graphs_dir)

    if cli_data:
        print("   CLI tools (separate family):")
        plot_cli(cli_data, dataset_sizes, graphs_dir)

    if validation := load_validation(results_dir):
        print("   SHACL validation:")
        plot_validation(validation, graphs_dir)
    if scenarios := load_scenarios(results_dir):
        plot_scenarios(scenarios, graphs_dir)
        charts = sorted(scaling_charts(scenarios), key=lambda chart: chart["triples"])
        for chart in charts:
            plot_scaling(chart, graphs_dir)
        if len(charts) > 1:
            plot_cores_and_size(charts, graphs_dir)

    print(f"\n✅ Graph generation complete!\n   Location: {graphs_dir}/")


if __name__ == "__main__":
    try:
        import matplotlib
    except ImportError:
        print("❌ Error: matplotlib not installed")
        print("   Install with: uv sync --extra visualization")
        sys.exit(1)

    # Accept optional results directory as command line argument
    results_dir = sys.argv[1] if len(sys.argv) > 1 else None
    main(results_dir)
