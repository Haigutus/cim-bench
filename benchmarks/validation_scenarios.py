"""Time a SHACL engine the way it is used, on a few cores of the same speed.

- one-off: a new process validates one model, from its start to the results
- service: a process that has validated other grids with the same rules gets a new model
- scaling: the service with more cores, and a large file with simple rules
- conversion: from CIM XML to the N-Quads that most engines need, only for the tool that does it

Every engine and scenario gets the same models and number of cores. A time is from the run
with the median total, so its steps add up. An entry without a time has the reason.

Usage: python validation_scenarios.py <tool> [--quick]
  Writes /output/<tool>_validation_scenarios.json
"""

import argparse
import json
import os
import re
import resource
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from importlib import import_module
from pathlib import Path
from statistics import median
from time import monotonic, perf_counter

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from validation import load_entries

ONE_OFF = [("relicapgrid", "svedala"), ("relicapgrid", "cgm"), ("realgrid", "model")]
SERVICE = [("relicapgrid", "svedala"), ("relicapgrid", "espheim")]
LARGE_FILE = ("realgrid", "eq")  # no other grid has its rules, so the service gets it again and again
CONVERSION = [("relicapgrid", "svedala"), ("realgrid", "eq")]
SMALLEST = ("relicapgrid", "nordheim")

CORES = 2
SCALING = (2, 4, 8)
TIME_LIMIT = 300  # seconds for one process
ONE_OFF_BUDGET = 180  # seconds. No new process for the same model after this
SLOW = 120  # seconds for a one-off validation. Then there are no other scenarios with this grid


def equal_cores():
    """
    One CPU of every physical core, for the largest group of cores with the same highest speed:
    with fast and slow cores together, more cores would seem to help less than they do.
    """
    groups = {}
    for cpu in sorted(os.sched_getaffinity(0)):
        folder = Path(f"/sys/devices/system/cpu/cpu{cpu}")
        speed = folder / "cpufreq/cpuinfo_max_freq"
        if int(re.match(r"\d+", (folder / "topology/thread_siblings_list").read_text())[0]) == cpu:
            groups.setdefault(speed.read_text().strip() if speed.exists() else "", []).append(cpu)
    return max(groups.values(), key=len)


class Failed(Exception):
    """The reason why there is no time."""


def other_work():
    """CPU seconds since the start of the computer that are not from the processes started here."""
    user, nice, system, _, _, *interrupts = map(int, Path("/proc/stat").read_text().split("\n")[0].split()[1:9])
    own = resource.getrusage(resource.RUSAGE_CHILDREN)
    return (user + nice + system + sum(interrupts)) / os.sysconf("SC_CLK_TCK") - own.ru_utime - own.ru_stime


def run_process(tool, entry, cpus, *options):
    """Run validate_once.py. Returns what it prints, with "start" in seconds, and "other_cpus": how many
    CPUs all other programs of the computer used meanwhile. With more than about 1, do not use the time."""
    os.sched_setaffinity(0, cpus)  # the process inherits it
    command = [sys.executable, str(Path(__file__).parent / "validate_once.py"), tool, *entry, *map(str, options)]
    others, start = other_work(), monotonic()  # the same clock in all processes
    try:
        output = subprocess.run(command, check=True, stdout=subprocess.PIPE, text=True, timeout=TIME_LIMIT).stdout
    except subprocess.TimeoutExpired:
        raise Failed(f"more than {TIME_LIMIT // 60} minutes")
    except subprocess.CalledProcessError as error:
        raise Failed(f"failed, exit code {error.returncode}")
    other_cpus = round((other_work() - others) / (monotonic() - start), 2)
    record = json.loads(output.splitlines()[-1])
    return {**record, "start": round(record["ready"] - start, 3), "other_cpus": other_cpus}


def middle(runs):
    """The steps of the run with the median total, and all totals. runs: list of dict step -> seconds"""
    ordered = sorted(runs, key=lambda run: sum(run.values()))
    totals = [round(sum(run.values()), 3) for run in ordered]
    return {"steps": ordered[len(ordered) // 2], "time": totals[len(totals) // 2], "totals": totals}


def busiest(records):
    return {"other_cpus": max(record["other_cpus"] for record in records)}


def one_off(tool, entry, cpus, processes):
    records, runs = [], []
    while len(runs) < processes and sum(sum(run.values()) for run in runs) < ONE_OFF_BUDGET:
        records.append(run_process(tool, entry, cpus))
        runs.append({"start": records[-1]["start"], **records[-1]["rounds"][0]})
    return {**records[-1], **middle(runs), **busiest(records)}


def service(tool, entry, cpus, processes, seconds):
    records = [run_process(tool, entry, cpus, "--after", "others", "--seconds", seconds) for _ in range(processes)]
    return {**records[-1], **middle([record["rounds"][0] for record in records]), **busiest(records)}


def large_file(tool, entry, cpus, rounds, seconds):
    record = run_process(tool, entry, cpus, "--after", "same", "--seconds", seconds, "--rounds", rounds)
    return {**record, **middle(record["rounds"])}


def conversion(engine, entry, rounds):
    """Median time from CIM XML to N-Quads, without the start of Python."""
    seconds = []
    with tempfile.TemporaryDirectory() as folder:
        for _ in range(rounds + 1):
            start = perf_counter()
            engine.convert(entry, Path(folder) / "data.nq")
            seconds.append(perf_counter() - start)
    return {"time": round(median(seconds[1:]), 3)}  # the first round is the warm-up


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tool")
    parser.add_argument("--quick", action="store_true", help="does it work? The times are not usable")
    parser.add_argument("--output", type=Path, default=Path("/output"))
    arguments = parser.parse_args()
    tool, processes, rounds, seconds = arguments.tool, 5, 5, 40
    if arguments.quick:
        processes, rounds, seconds = 1, 1, 1

    cpus = equal_cores()
    os.sched_setaffinity(0, cpus[:CORES])  # before the import, which may start threads
    engine = import_module(f"{tool}_validator").Validator
    entries = {manifest: load_entries(manifest) for manifest in ("realgrid", "relicapgrid")}
    records = []

    def add(scenario, cores, name, measure, *options):
        manifest, entry_name = name
        entry = entries[manifest][entry_name]
        record = {"scenario": scenario, "cores": cores, "dataset": manifest, "entry": entry_name, "label": entry["label"],
                  "triples": entry["triples"], "expected_results": len(entry["expected"]), "time": None}
        # The one-off validation of the same grid. The first model stands for all of ReliCapGrid
        before = next((other for other in records if other["dataset"] == manifest and scenario != "one-off"), None)
        try:
            if entry["cgmes_version"] not in engine.CGMES_VERSIONS:
                raise Failed(f"no shapes for CGMES {entry['cgmes_version']}")
            if before and (before["time"] is None or before["time"] > SLOW):
                raise Failed(f"not run, one-off: {before.get('reason') or f'more than {SLOW // 60} minutes'}")
            record |= measure(*options)
        except Failed as failed:
            record["reason"] = str(failed)
        records.append(record)
        print(json.dumps({key: record.get(key) for key in ("scenario", "cores", "label", "time", "steps", "other_cpus", "reason")}), flush=True)

    # Not timed: compiles the Python files of the libraries, which are not compiled in a new container
    run_process(tool, SMALLEST, cpus[:CORES])
    for name in ONE_OFF:
        entry = entries[name[0]][name[1]]
        for path in (*entry["files"], entry["data"], entry["shapes"]):
            path.read_bytes()  # the disk is not part of the comparison
        add("one-off", CORES, name, one_off, tool, name, cpus[:CORES], processes)
    for name in SERVICE:
        add("service", CORES, name, service, tool, name, cpus[:CORES], min(processes, 3), seconds)
    for cores in [cores for cores in SCALING if cores <= len(cpus)]:
        if cores != CORES:
            add("scaling", cores, SERVICE[0], service, tool, SERVICE[0], cpus[:cores], min(processes, 3), seconds)
        add("scaling", cores, LARGE_FILE, large_file, tool, LARGE_FILE, cpus[:cores], rounds, seconds)
    if engine.convert:
        os.sched_setaffinity(0, cpus[:CORES])
        for name in CONVERSION:
            add("conversion", CORES, name, conversion, engine, entries[name[0]][name[1]], rounds)

    speed = Path(f"/sys/devices/system/cpu/cpu{cpus[0]}/cpufreq/cpuinfo_max_freq")
    (arguments.output / f"{tool}_validation_scenarios.json").write_text(json.dumps({
        "library": tool,
        "display_name": engine.get_display_name(),
        "color": engine.get_color(),
        "tags": engine.get_tags(),
        "library_version": engine.get_version(),
        "input": engine.INPUT,
        "note": engine.NOTE,
        "datetime": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "cpus": cpus,
        "cpu_ghz": round(int(speed.read_text()) / 1e6, 1) if speed.exists() else None,
        "records": records,
    }, indent=1) + "\n")


if __name__ == "__main__":
    main()
