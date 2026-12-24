"""Time a SHACL engine on every entry of the manifests in validation/.

One round is what a user does: load the data, load the shapes, validate. The
three steps are also recorded on their own. Afterwards the results are compared
with the manifest. Missing or extra results are part of the record, the reports
show them next to the time. An engine that did not load all data, failed or was
too slow gets no time, but the reason (NOT_TIMED, written to the JSON by
conftest.py), so that no engine disappears from the reports.

Usage: SHACL_TOOL=topbraid pytest shacl_validation.py --benchmark-only
Not named *_benchmark.py, because it needs the files of validation/build.
"""

import gc
import json
import os
import signal
import subprocess
import sys
from importlib import import_module
from pathlib import Path
from statistics import mean

import psutil
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from benchmark_template import fail, measure
from load_memory import peak_mb
from run_validation import check, run
from validation import load_entries

TOOL = os.environ["SHACL_TOOL"]
ENGINE = import_module(f"{TOOL}_validator").Validator
TIME_LIMIT = 900  # seconds for one round
LARGE = 50_000  # triples. Smaller entries show if an engine is correct, but not how fast it is

ENTRIES = {(manifest, name): entry for manifest in ("realgrid", "relicapgrid")
           for name, entry in load_entries(manifest).items()}

NOT_TIMED = []  # the labels and the "reason" of every entry without a time


def stop(*_):
    raise TimeoutError


def peak_memory(manifest, name):
    """Memory of one round, in a process of its own (see main)."""
    output = subprocess.run([sys.executable, __file__, manifest, name],
                            check=True, stdout=subprocess.PIPE, text=True, timeout=2 * TIME_LIMIT).stdout
    return json.loads(output.splitlines()[-1])


@pytest.mark.parametrize("manifest, name", ENTRIES)
def test_validation(benchmark, request, manifest, name):
    entry = ENTRIES[manifest, name]
    current, steps = {}, []
    labels = {
        "tool_type": "validation",
        "library": TOOL,
        "dataset": manifest,
        "entry": name,
        "label": entry["label"],
        "display_name": ENGINE.get_display_name(),
        "color": ENGINE.get_color(),
        "tags": ENGINE.get_tags(),
        "library_version": ENGINE.get_version(),
        "cgmes_version": entry["cgmes_version"],
        "input": ENGINE.INPUT,
        "note": ENGINE.NOTE,
        "triples": entry["triples"],
        "large": entry["triples"] > LARGE,
        "expected_results": len(entry["expected"]),
    }

    def no_time(reason):
        NOT_TIMED.append({**labels, "reason": reason})
        return reason

    if entry["cgmes_version"] not in ENGINE.CGMES_VERSIONS:
        pytest.skip(no_time(f"no shapes for CGMES {entry['cgmes_version']}"))

    def setup():
        """Free the previous round, so that its release is not timed."""
        current.clear()
        gc.collect()
        current["validator"] = ENGINE()

    def one_round():
        signal.alarm(TIME_LIMIT)
        try:
            steps.append(run(current["validator"], entry))
        finally:
            signal.alarm(0)

    signal.signal(signal.SIGALRM, stop)
    try:
        measure(benchmark, request.config, one_round, setup=setup)
        rows, missing, extra = check(current["validator"], entry)
        skipped = current["validator"].skipped_rules()
        current.clear()  # free this round before another process does the same
        peak = peak_memory(manifest, name) if labels["large"] else None
    except TimeoutError:
        pytest.skip(no_time(f"more than {TIME_LIMIT // 60} minutes"))
    except KeyboardInterrupt:
        raise
    except BaseException as error:  # also a panic of an engine in Rust. The test fails, and the reports say so
        # A ValueError is from check_loaded(): not the data of the entry
        no_time(f"failed: {error if isinstance(error, ValueError) else type(error).__name__}")
        fail(benchmark, f"{type(error).__name__}: {error}")

    benchmark.extra_info.update(
        labels,
        # The first round is the warm-up of measure()
        steps={step: mean(seconds[step] for seconds in steps[1:]) for step in steps[0]},
        peak_memory_mb=peak,
        results=len(rows),
        missing_results=missing.total(),
        extra_results=extra.total(),
        skipped_rules=skipped,
        differences=[list(row) for row in [*missing][:3] + [*extra][:3]],
    )


def main(manifest, name):
    """Print the highest memory use of one round, without what the empty engine needs."""
    validator = ENGINE()
    before = psutil.Process().memory_info().rss / 1024**2
    run(validator, ENTRIES[manifest, name])
    print(json.dumps(round(peak_mb() - before, 1)))


if __name__ == "__main__":
    main(*sys.argv[1:])
