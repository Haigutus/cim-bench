"""One process of a validation scenario (see validation_scenarios.py), which starts it and measures its start.

Usage: python validate_once.py <tool> <manifest> <entry> [--after others|same] [--seconds N] [--rounds N]
  --after   first validate other grids with the same rules, or the same model, for N seconds.
            Without it the process validates only the entry
  --rounds  then time the entry N times
"""

import argparse
import gc
import json
import time
from importlib import import_module

from load_memory import peak_mb
from run_validation import check, run
from validation import load_entries


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tool")
    parser.add_argument("manifest")
    parser.add_argument("entry")
    parser.add_argument("--after", choices=["others", "same"])
    parser.add_argument("--seconds", type=float, default=0)
    parser.add_argument("--rounds", type=int, default=1)
    arguments = parser.parse_args()

    engine = import_module(f"{arguments.tool}_validator").Validator
    validator, has_rules = engine(), False
    ready = time.monotonic()  # Python, the libraries and the JVM have started

    keeps_rules = engine.KEEPS_RULES and not (engine.KEEPS_STORE and arguments.after == "same")

    def validate(entry):
        """The next model, with the rules of the one before if the engine can keep them."""
        nonlocal validator, has_rules
        if has_rules and not keeps_rules:
            validator, has_rules = None, False
        gc.collect()
        validator = validator or engine()
        seconds = run(validator, entry, compile=not has_rules)
        has_rules = True
        return seconds

    entries = load_entries(arguments.manifest)
    target = entries[arguments.entry]
    others = [entry for entry in entries.values() if entry["shapes"] == target["shapes"] and entry is not target]
    before = {"others": others, "same": [target], None: []}[arguments.after]
    count, end = 0, time.monotonic() + arguments.seconds
    while before and time.monotonic() < end:
        for entry in before:
            validate(entry)
            count += 1

    rounds = [validate(target) for _ in range(arguments.rounds)]
    peak = peak_mb()
    rows, missing, extra = check(validator, target)
    print(json.dumps({
        "ready": ready,
        "models_before": count,
        "rounds": rounds,
        "peak_memory_mb": round(peak),
        "results": len(rows),
        "missing_results": missing.total(),
        "extra_results": extra.total(),
        "skipped_rules": validator.skipped_rules(),
    }), flush=True)


if __name__ == "__main__":
    main()
