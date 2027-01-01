#!/usr/bin/env python
"""
Generate the static results site (GitHub Pages) from benchmark JSONs.

Usage:
    python tools/generate_site.py [results-dir] [output-dir]   # defaults: results-docker docs

Self-contained: inline CSS/JS, charts rendered as HTML bars (no images),
so they respond to the tag filters together with the tables.
Tables are sortable (click headers); tag chips filter rows and chart bars.
"""

import html
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

from benchmark_data import (CORE_COLORS, DETAIL_HEADERS, OVERVIEWS, STEPS, average_query, by_time, cut_at, dataset_label,
                            difference, export_label, format_time, large_entries, load_benchmarks, load_scenarios,
                            load_validation, log_axis, results_text, scaling_charts, scenario_cell, scenario_details,
                            scenario_note, scenario_records, scenario_tables, score, step_time, validation_note,
                            validation_overview)

REPO_URL = "https://github.com/Haigutus/cim-bench"

CSS = """
:root { --bg:#ffffff; --card:#f6f8fa; --ink:#1f2328; --ink2:#59636e; --line:#d1d9e0;
        --chip:#eaeef2; --chip-on:#0969da; --chip-on-ink:#ffffff; --track:#f0f2f5; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#0d1117; --card:#161b22; --ink:#e6edf3; --ink2:#9198a1; --line:#3d444d;
          --chip:#21262d; --chip-on:#4493f8; --chip-on-ink:#0d1117; --track:#1c2129; }
}
* { box-sizing:border-box; }
body { margin:0; background:var(--bg); color:var(--ink);
       font:15px/1.5 -apple-system,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }
main { max-width:1100px; margin:0 auto; padding:24px 20px 60px; }
header { display:flex; flex-wrap:wrap; align-items:baseline; gap:12px; }
h1 { font-size:26px; margin:0; }
h2 { font-size:20px; margin:36px 0 4px; border-bottom:1px solid var(--line); padding-bottom:6px; }
h3 { font-size:15px; margin:22px 0 6px; color:var(--ink2); font-weight:600; }
a { color:var(--chip-on); text-decoration:none; }
a:hover { text-decoration:underline; }
.meta { color:var(--ink2); font-size:13px; }
.note { color:var(--ink2); font-size:13px; margin:4px 0 10px; }
.filters { display:flex; flex-wrap:wrap; gap:6px; margin:16px 0; align-items:center;
           position:sticky; top:0; background:var(--bg); padding:10px 0; z-index:2; }
.tag { display:inline-block; padding:1px 9px; border-radius:12px; background:var(--chip);
       color:var(--ink2); font-size:12px; white-space:nowrap; }
.filters .tag { cursor:pointer; user-select:none; font-size:13px; padding:3px 12px; }
.filters .tag.on { background:var(--chip-on); color:var(--chip-on-ink); }
.tablewrap { overflow-x:auto; }
table { border-collapse:collapse; width:100%; font-size:14px; font-variant-numeric:tabular-nums; }
th, td { text-align:left; padding:6px 12px 6px 0; border-bottom:1px solid var(--line); }
th { color:var(--ink2); font-weight:600; cursor:pointer; white-space:nowrap; user-select:none; }
th:hover { color:var(--ink); }
th .dir { font-size:10px; }
td.num, th.num { text-align:right; white-space:nowrap; }
.hidden { display:none !important; }
.dot { display:inline-block; width:10px; height:10px; border-radius:50%; margin-right:7px; }
.tool { white-space:nowrap; font-weight:600; }
.chart { margin:6px 0 14px; }
.brow { display:flex; align-items:center; gap:10px; padding:3px 0; }
.blabel { flex:0 0 160px; text-align:right; font-size:13px; color:var(--ink);
          white-space:nowrap; overflow:hidden; text-overflow:ellipsis; }
.btrack { flex:1; background:var(--track); border-radius:4px; height:16px; }
.bbar { height:16px; border-radius:0 4px 4px 0; min-width:2px; }
.bbar.stack { display:flex; gap:2px; border-radius:0; }
.bbar.stack span { min-width:1px; }
.bbar.stack span:last-child { border-radius:0 4px 4px 0; }
.key { display:inline-block; width:10px; height:10px; border-radius:2px; margin:0 6px 0 14px; }
""" + "\n".join(
    [f".s-{step} {{ background:{light}; }}" for step, (_, light, _) in STEPS.items()]
    + [f".c-{i} {{ background:{light}; }}" for i, (light, _) in enumerate(CORE_COLORS)] + ["@media (prefers-color-scheme: dark) {"]
    + [f"  .s-{step} {{ background:{dark}; }}" for step, (_, _, dark) in STEPS.items()]
    + [f"  .c-{i} {{ background:{dark}; }}" for i, (_, dark) in enumerate(CORE_COLORS)] + ["}"]) + """
.bval { flex:0 0 90px; font-size:13px; color:var(--ink2); font-variant-numeric:tabular-nums; }
.steps .bval { flex-basis:230px; }
.scaling { min-width:640px; }
.srow { display:flex; align-items:center; border-radius:6px; padding:0 12px; }
.scaling .srow:nth-child(even) { background:var(--card); }
.srow > .name { flex:0 0 190px; font-weight:600; font-size:14px; line-height:1.3; }
.srow > .name span { display:block; font-weight:400; font-size:12px; color:var(--ink2); }
.srow > .gain { flex:0 0 90px; text-align:right; font-weight:600; font-size:18px; font-variant-numeric:tabular-nums; }
.plot { position:relative; flex:1; height:62px; }
.plot svg { position:absolute; width:100%; height:100%; }
.plot polyline { fill:none; stroke:var(--ink2); opacity:.45; stroke-width:1.5; vector-effect:non-scaling-stroke; }
.plot i { position:absolute; top:0; bottom:0; border-left:1px solid var(--line); opacity:.6; }
.plot b { position:absolute; width:12px; height:12px; margin:-6px; border-radius:50%; }
.plot em { position:absolute; transform:translate(11px,-50%); font-style:normal; font-size:12px; color:var(--ink2);
           white-space:nowrap; font-variant-numeric:tabular-nums; }
.plot em.last { color:var(--ink); font-weight:600; }
.srow.axis, .srow.head { background:none !important; color:var(--ink2); font-size:12px; }
.srow.axis { margin-bottom:14px; }
.srow.axis .name { font-size:12px; font-weight:400; }
.srow.axis .plot { height:22px; }
.srow.axis span { position:absolute; transform:translateX(-50%); }
.srow.head .gain { font-size:12px; font-weight:400; white-space:nowrap; }
.key.round { border-radius:50%; }
@media (max-width:640px) {
  .scaling { min-width:340px; }
  .srow { padding:0 6px; }
  .srow > .name { flex-basis:112px; font-size:13px; }
  .srow > .gain { flex-basis:78px; font-size:15px; }
  .key.round { margin:0 4px 0 6px; }
}
"""

JS = """
// Tag filtering: an element stays visible if it has ALL active tags
const chips = document.querySelectorAll('.filters .tag');
function applyFilter() {
  const active = [...chips].filter(c => c.classList.contains('on')).map(c => c.dataset.tag);
  document.querySelectorAll('[data-tags]').forEach(el => {
    const tags = el.dataset.tags.split(',');
    el.classList.toggle('hidden', !active.every(t => tags.includes(t)));
  });
}
chips.forEach(c => c.addEventListener('click', () => { c.classList.toggle('on'); applyFilter(); }));

// Column sorting: click a header to sort by that column (data-v holds sort value)
document.querySelectorAll('th').forEach(th => th.addEventListener('click', () => {
  const table = th.closest('table');
  const idx = [...th.parentNode.children].indexOf(th);
  const asc = th.dataset.dir !== 'asc';
  table.querySelectorAll('th').forEach(h => { delete h.dataset.dir; h.querySelector('.dir')?.remove(); });
  th.dataset.dir = asc ? 'asc' : 'desc';
  th.insertAdjacentHTML('beforeend', `<span class="dir"> ${asc ? '▲' : '▼'}</span>`);
  const rows = [...table.tBodies[0].rows];
  rows.sort((a, b) => {
    const av = a.cells[idx].dataset.v ?? a.cells[idx].textContent.trim();
    const bv = b.cells[idx].dataset.v ?? b.cells[idx].textContent.trim();
    const an = parseFloat(av), bn = parseFloat(bv);
    const cmp = (!isNaN(an) && !isNaN(bn)) ? an - bn : String(av).localeCompare(String(bv));
    return asc ? cmp : -cmp;
  });
  rows.forEach(r => table.tBodies[0].appendChild(r));
}));
"""


def esc(value):
    return html.escape(str(value))


def tool_cell(name, color):
    return f'<td class="tool"><span class="dot" style="background:{esc(color)}"></span>{esc(name)}</td>'


def tag_chips(tags):
    return " ".join(f'<span class="tag">{esc(t)}</span>' for t in tags)


def time_cell(seconds):
    return f'<td class="num" data-v="{seconds}">{format_time(seconds)}</td>'


def table_html(headers, rows):
    """headers: list of (label, is_numeric); rows: list of (tags, cells_html)."""
    ths = "".join(f'<th{" class=num" if num else ""}>{esc(label)}</th>' for label, num in headers)
    trs = "".join(f'<tr data-tags="{esc(",".join(tags))}">{cells}</tr>' for tags, cells in rows)
    return f'<div class="tablewrap"><table><thead><tr>{ths}</tr></thead><tbody>{trs}</tbody></table></div>'


def bar_chart(title, entries, fmt, log=False):
    """
    HTML bar chart in the style of the SVG barh charts: sorted ascending,
    tool-colored bars, neutral labels, value at the end. Bars carry data-tags
    so the tag filter hides them together with the table rows.

    entries: list of (label, value, color, tags)
    """
    entries = sorted((e for e in entries if e[1] > 0), key=lambda e: e[1])
    if not entries:
        return ""

    values = [v for _, v, _, _ in entries]
    lo, hi = min(values), max(values)

    def width(v):
        if log and hi > lo:
            return 6 + 94 * (math.log(v) - math.log(lo)) / (math.log(hi) - math.log(lo))
        return max(100 * v / hi, 1)

    rows = "".join(
        f'<div class="brow" data-tags="{esc(",".join(tags))}">'
        f'<span class="blabel">{esc(label)}</span>'
        f'<div class="btrack"><div class="bbar" style="width:{width(v):.1f}%;background:{esc(color)}"></div></div>'
        f'<span class="bval">{fmt(v)}</span></div>'
        for label, v, color, tags in entries
    )
    suffix = " (log scale)" if log else ""
    return f'<h3>{esc(title)}{suffix}</h3><div class="chart">{rows}</div>'


def step_chart(title, records, tools):
    """Bars like bar_chart(), divided into the steps. records: list of (tool, record), fastest first"""
    records = [(tool, record) for tool, record in records if record["time"]]
    if not records:
        return ""
    longest = cut_at(records)

    def text(record):
        return scenario_cell(record)[1] + " (bar cut)" * (record["time"] > longest)

    rows = "".join(
        f'<div class="brow" data-tags="{esc(",".join(tools[tool]["tags"]))}">'
        f'<span class="blabel">{esc(tool)}</span>'
        f'<div class="btrack"><div class="bbar stack" style="width:{min(100, 100 * record["time"] / longest):.1f}%">'
        + "".join(f'<span class="s-{step}" style="flex:{seconds}" title="{name}: {seconds:.2f} s"></span>'
                  for step, (name, *_) in STEPS.items() if (seconds := record["steps"].get(step)))
        + f'</div></div><span class="bval">{esc(text(record))}</span></div>'
        for tool, record in records)
    legend = "".join(f'<span class="key s-{step}"></span>{esc(name)}' for step, (name, *_) in STEPS.items()
                     if any(record["steps"].get(step) for _, record in records))
    return f'<h3>{esc(title)}</h3><p class="note">{legend}</p><div class="chart steps">{rows}</div>'


def scaling_chart(chart, tools):
    """Dots like the SVG of plot_scaling(): one below the other for few, more and many cores, on a log axis."""
    low, high, ticks = log_axis([seconds for _, _, times in chart["rows"] for seconds in times])
    cores = chart["cores"]

    def x(seconds):
        return round(100 * math.log(seconds / low) / math.log(high / low), 2)

    grid = "".join(f'<i style="left:{x(tick)}%"></i>' for tick in ticks)
    rows = []
    for tool, text, times in chart["rows"]:
        points = [(x(seconds), round(50 + 29 * (i - (len(times) - 1) / 2), 1), seconds) for i, seconds in enumerate(times)]
        dots = "".join(
            f'<b class="c-{i}" style="left:{left}%;top:{top}%" title="{cores[i]} cores: {seconds:.2f} s"></b>'
            f'<em{" class=last" * (i == len(times) - 1)} style="left:{left}%;top:{top}%">{seconds:.2f} s</em>'
            for i, (left, top, seconds) in enumerate(points))
        line = " ".join(f"{left},{top}" for left, top, _ in points)
        rows.append(
            f'<div class="srow" data-tags="{esc(",".join(tools[tool]["tags"]))}"><div class="name">{esc(tool)}<span>{esc(", ".join(text))}</span></div>'
            f'<div class="plot">{grid}<svg viewBox="0 0 100 100" preserveAspectRatio="none"><polyline points="{line}"/></svg>{dots}</div>'
            f'<div class="gain">{times[0] / times[-1]:.1f} ×</div></div>')
    legend = "".join(f'<span class="key round c-{i}"></span>{count} cores' for i, count in enumerate(cores))
    axis = "".join(f'<span style="left:{x(tick)}%">{tick:g} s</span>' for tick in ticks)
    return (f'<div class="tablewrap"><div class="scaling"><div class="srow head"><div class="name"></div><div class="plot" style="height:auto">{legend}</div>'
            f'<div class="gain">{cores[0]} → {cores[-1]} cores</div></div>{"".join(rows)}'
            f'<div class="srow axis"><div class="name">Log scale</div><div class="plot">{axis}</div><div class="gain"></div></div></div></div>')


def mem_fmt(v):
    return f"{v:,.0f} MB"


def dataset_section(dataset, tools, dataset_sizes):
    label = dataset_label(dataset, dataset_sizes)
    loaded = {t: d for t, d in tools.items() if "load" in d}
    parts = [f"<h2>{esc(label)}</h2>", load_table(tools), query_table(tools)]
    parts.append(bar_chart(
        f"Load time - {label}",
        [(t, d["load"]["time"], d["color"], d["tags"]) for t, d in loaded.items()],
        format_time))
    parts.append(bar_chart(
        f"Export time - {label}",
        [(export_label(t, d), d["export"]["time"], d["color"], d["tags"]) for t, d in tools.items() if "export" in d],
        format_time))
    parts.append(bar_chart(
        f"Memory - {label}",
        [(t, d["load"]["memory"], d["color"], d["tags"]) for t, d in loaded.items()],
        mem_fmt))
    parts.append(bar_chart(
        f"Average query time - {label}",
        [(t, average, d["color"], d["tags"]) for t, d in tools.items() if (average := average_query(tools, t))],
        lambda v: format_time(v / 1000), log=True))
    return "".join(parts)


def load_table(tools):
    headers = [("Tool", False), ("Tags", False), ("Version", False), ("Load time", True),
               ("Export time", True), ("Memory (MB)", True), ("Lines", True),
               ("Generators", True), ("Loads", True), ("Substations", True)]
    rows = []
    for name in sorted(tools, key=lambda t: tools[t].get("load", {}).get("time", 1e9)):
        t = tools[name]
        if "load" not in t:
            continue
        load = t["load"]
        deps = ", ".join(f"{k} {v}" for k, v in t.get("dependencies", {}).items())
        version = esc(t.get("version") or "?") + (f' <span class="meta">({esc(deps)})</span>' if deps else "")
        export = time_cell(t["export"]["time"]) if "export" in t else '<td class="num">–</td>'
        cells = (
            tool_cell(name, t["color"])
            + f"<td>{tag_chips(t['tags'])}</td><td>{version}</td>"
            + time_cell(load["time"])
            + export
            + f'<td class="num" data-v="{load["memory"]}">{load["memory"]:.1f}</td>'
            + "".join(f'<td class="num">{load[k]:,}</td>' for k in ("lines", "generators", "loads", "substations"))
        )
        rows.append((t["tags"], cells))
    notes = [f"* The export of {name} differs from the source: "
             + ", ".join(f"{count} {what}" for what, count in t["export"]["differences"].items()) + "."
             for name, t in sorted(tools.items()) if t.get("export", {}).get("differences")]
    notes += [f"{name} counts {what} by another rule: {reason}."
              for name, t in sorted(tools.items()) for what, reason in t.get("not_comparable", {}).items()]
    return table_html(headers, rows) + "".join(f'<p class="note">{esc(note)}</p>' for note in notes)


def query_table(tools):
    query_types = sorted({q for t in tools.values() for q in t.get("queries", {})})
    if not query_types:
        return ""
    headers = [("Tool", False)] + [(q.replace("get_", ""), True) for q in query_types]
    rows = []
    for name in sorted(tools):
        t = tools[name]
        if not t.get("queries"):
            continue
        cells = tool_cell(name, t["color"]) + "".join(
            f'<td class="num" data-v="{t["queries"][q]}">{format_time(t["queries"][q] / 1000)}</td>'
            if q in t["queries"] else '<td class="num">–</td>'
            for q in query_types
        )
        rows.append((t["tags"], cells))
    note = ("Time to get the data of all objects as a table. Tools with the tag sparql run PowSyBl's queries, the "
            "others read their own objects. Compare within a group. The chart leaves out a tool that did not run every query.")
    return f'<h3>Query performance</h3><p class="note">{esc(note)}</p>' + table_html(headers, rows)


def cli_section(cli_data, dataset_sizes):
    if not cli_data:
        return ""
    parts = ["<h2>CLI tools</h2>",
             '<p class="note">Benchmarked as subprocesses (full process lifecycle per run) - '
             '<strong>not comparable</strong> with the in-process library numbers above.</p>']
    headers = [("Tool", False), ("Tags", False), ("Version", False), ("Dataset", False),
               ("Operation", False), ("Time", True), ("Peak RSS (MB)", True)]
    rows = []
    for dataset in sorted(cli_data, key=lambda ds: dataset_sizes.get(ds, 0), reverse=True):
        time_entries, mem_entries = [], []
        for name, t in sorted(cli_data[dataset].items()):
            for operation, values in sorted(t["operations"].items()):
                cells = (tool_cell(name, t["color"])
                         + f"<td>{tag_chips(t['tags'])}</td><td>{esc(t.get('version') or '?')}</td>"
                         + f"<td>{esc(dataset)}</td><td>{esc(operation)}</td>"
                         + time_cell(values["time"])
                         + f'<td class="num" data-v="{values["memory"]}">{values["memory"]:.1f}</td>')
                rows.append((t["tags"], cells))
                time_entries.append((f"{name} ({operation})", values["time"], t["color"], t["tags"]))
                mem_entries.append((f"{name} ({operation})", values["memory"], t["color"], t["tags"]))
        parts.append(bar_chart(f"CLI time - {dataset_label(dataset, dataset_sizes)}", time_entries, format_time))
        parts.append(bar_chart(f"CLI peak RSS - {dataset_label(dataset, dataset_sizes)}", mem_entries, mem_fmt))
    parts.insert(2, table_html(headers, rows))
    return "".join(parts)


def scenarios_section(tools):
    """The scenarios of the SHACL validation: tables, and the steps as charts."""
    if not tools:
        return ""
    parts = ["<h2>SHACL validation: one-off, service and more cores</h2>",
             f'<p class="note">Validation with the official ENTSO-E shapes. {esc(scenario_note(tools))} '
             f'<a href="{REPO_URL}/blob/master/validation/README.md">How it works</a></p>']
    charts = {chart["label"]: chart for chart in scaling_charts(tools)}
    for title, text, headers, rows, label in scenario_tables(tools):
        cells = [(tools[tool]["tags"], tool_cell(tool, tools[tool]["color"]) + "".join(
                     f'<td class="num" data-v="{min(value, 1e99)}">{esc(text)}</td>' for value, text in found))
                 for tool, found in rows]
        parts += [f'<h3>{esc(title)}</h3><p class="note">{esc(text)}</p>', scaling_chart(charts[label], tools) if label in charts else "",
                  table_html([("Engine", False)] + [(header, True) for header in headers], cells)]
    for scenario in ("one-off", "service"):
        for (label, _), records in scenario_records(tools, scenario).items():
            parts.append(step_chart(f"{scenario.capitalize()}: {label}", records, tools))
    rows = [(tools[tool]["tags"], f"<td>{esc(scenario)}</td><td>{esc(label)}</td>" + tool_cell(tool, tools[tool]["color"])
             + "".join(f'<td class="num">{esc(cell)}</td>' for cell in cells))
            for scenario, label, tool, _, cells in scenario_details(tools)]
    parts += ["<h3>Where the time goes</h3>",
              table_html([("Scenario", False), ("Model", False), ("Engine", False)]
                         + [(header, True) for header in DETAIL_HEADERS], rows)]
    return "".join(parts)


def validation_section(tools):
    """SHACL validation: one table and chart for each large entry, and how many results are right."""
    if not tools:
        return ""
    parts = ["<h2>SHACL validation</h2>",
             f'<p class="note">Validation with the official ENTSO-E shapes. {esc(validation_note(tools))} '
             f'<strong>Compare times only between engines with the expected results.</strong> '
             f'<a href="{REPO_URL}/blob/master/validation/README.md">How it works</a></p>']

    for title, skip_load, text in OVERVIEWS:
        labels, overview = validation_overview(tools, skip_load)
        rows = [(tools[name]["tags"], tool_cell(name, tools[name]["color"]) + "".join(
                    '<td class="num" data-v="1e99">–</td>' if seconds is None else
                    f'<td class="num" data-v="{seconds}">{seconds:.2f} s{mark}</td>' for seconds, mark in times)
                 + f'<td class="num">{same}</td>') for name, times, same in overview]
        parts.append(f'<h3>{esc(title)}</h3><p class="note">{esc(text)} * Not exactly the expected results.</p>')
        parts.append(table_html([("Engine", False)] + [(label, True) for label in labels] + [("As expected", True)], rows))

    manifests = sorted({manifest for tool in tools.values() for manifest in tool["manifests"]})
    rows = []
    for name, tool in sorted(tools.items()):
        cells = tool_cell(name, tool["color"]) + f"<td>{tag_chips(tool['tags'])}</td><td>{esc(tool['version'])}</td>"
        for manifest in manifests:
            result = tool["manifests"].get(manifest, {"entries": {}, "same": 0})
            cells += f'<td class="num" data-v="{result["same"]}">{esc(score(result))}</td>'
        rows.append((tool["tags"], cells))
    parts.append("<h3>Validated entries with exactly the expected results</h3>")
    parts.append(table_html([("Engine", False), ("Tags", False), ("Version", False)]
                            + [(manifest.capitalize(), True) for manifest in manifests], rows))

    headers = [("Engine", False), ("Total", True), ("Load", True), ("Shapes", True), ("Validate", True),
               ("Peak memory (MB)", True), ("Results", True)]
    for manifest, entry_name, label, triples, _ in large_entries(tools):
        found = by_time(tools, manifest, entry_name)
        rows = []
        for name, entry in found:
            if entry["time"] is None:
                times = '<td class="num" data-v="1e99">–</td>' * 5
            else:
                times = (time_cell(entry["time"])
                         + "".join(f'<td class="num" data-v="{entry["steps"][step]}">{step_time(entry, step)}</td>'
                                   for step in ("load", "compile", "validate"))
                         + f'<td class="num">{entry["peak_memory_mb"]}</td>')
            rows.append((tools[name]["tags"], tool_cell(name, entry["color"]) + times
                         + f'<td class="num">{esc(results_text(entry))}</td>'))
        parts.append(bar_chart(f"{label} - {triples:,} triples",
                               [(name + (" *" if difference(entry) else ""), entry["time"], entry["color"], tools[name]["tags"])
                                for name, entry in found if entry["time"] is not None], format_time, log=True))
        parts.append(table_html(headers, rows))
    parts.append('<p class="note">* Not exactly the expected results.</p>')
    return "".join(parts)


def main(results_dir="results-docker", output_dir="docs"):
    results_dir, output_dir = Path(results_dir), Path(output_dir)
    data, cli_data, dataset_sizes, meta = load_benchmarks(results_dir)

    validation, scenarios = load_validation(results_dir), load_scenarios(results_dir)

    all_tags = sorted({t for ds in [*data.values(), *cli_data.values(), validation, scenarios]
                       for tool in ds.values() for t in tool["tags"]})
    machine = meta.get("machine_info", {})
    env = (f"{machine.get('cpu', {}).get('brand_raw', 'unknown CPU')} · "
           f"{machine.get('cpu', {}).get('count', '?')} cores · "
           f"{machine.get('system', '')} {machine.get('release', '')}")
    generated = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    sections = [dataset_section(ds, data[ds], dataset_sizes)
                for ds in sorted(data, key=lambda d: dataset_sizes.get(d, 0), reverse=True)]
    sections.append(scenarios_section(scenarios))
    sections.append(validation_section(validation))
    sections.append(cli_section(cli_data, dataset_sizes))

    chips = "".join(f'<span class="tag" data-tag="{esc(t)}">{esc(t)}</span>' for t in all_tags)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>cim-bench results</title>
<style>{CSS}</style>
</head>
<body>
<main>
<header>
  <h1>cim-bench</h1>
  <span class="meta">CIM/CGMES parser &amp; serializer benchmarks ·
    <a href="{REPO_URL}">GitHub repository</a></span>
</header>
<p class="meta">Environment: {esc(env)} · Latest benchmark: {esc(meta.get('datetime', '?')[:10])} ·
Page generated: {generated}</p>
<div class="filters"><span class="meta">Filter by tag:</span>{chips}</div>
{"".join(sections)}
<p class="meta">Generated by <a href="{REPO_URL}/blob/master/tools/generate_site.py">tools/generate_site.py</a>
from pytest-benchmark JSON results. Sort any table by clicking a column header;
tag filters apply to tables and charts alike.</p>
</main>
<script>{JS}</script>
</body>
</html>
"""
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "index.html").write_text(page)
    print(f"✅ Site generated: {output_dir / 'index.html'}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
