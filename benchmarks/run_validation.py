"""Validate entries of the manifests in validation/ and compare with the expected results.

Usage: python run_validation.py <tool> [manifest [entry ...]] [--save folder]
  tool    parsers/<tool>_validator.py
  --save  also write the results, as input for tools/write_expected.py
Exit code 2 if an engine has other results than the manifest, 1 for every other error.
"""

import argparse
import json
import sys
from importlib import import_module
from pathlib import Path
from time import perf_counter

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from validation import BUILD, compare, load_entries


def run(validator, entry):
    """Returns: dict step -> seconds."""
    seconds = {}
    for step, function in (("load", lambda: validator.load(entry)),
                           ("compile", lambda: validator.compile(entry)),
                           ("validate", validator.validate)):
        start = perf_counter()
        function()
        seconds[step] = round(perf_counter() - start, 3)
    return seconds


def check(validator, entry):
    """Returns: (results of the finished validation, list of differences with the manifest)."""
    problems = []
    if (triples := validator.count_triples()) != entry["triples"]:
        problems.append(f"{triples} triples loaded, expected {entry['triples']}")
    rows = validator.results()
    if entry["expected"] is None:
        problems.append("no expected results in the manifest")
    else:
        missing, extra = compare(rows, entry["expected"], validator.NOT_REPORTED)
        problems += [f"{counter.total()} results {name}, for example {next(iter(counter))}"
                     for name, counter in (("missing", missing), ("extra", extra)) if counter]
    return rows, problems


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("tool")
    parser.add_argument("manifest", nargs="?")
    parser.add_argument("entries", nargs="*")
    parser.add_argument("--save", type=Path)
    arguments = parser.parse_args()
    engine = import_module(f"{arguments.tool}_validator").Validator
    different = False
    manifests = [arguments.manifest] if arguments.manifest else sorted(path.stem for path in BUILD.glob("*.json"))
    if not manifests:
        sys.exit("validation/build is empty, run ./docker/validation.sh prepare")

    for manifest in manifests:
        entries = load_entries(manifest)
        for name in arguments.entries or entries:
            validator = engine()
            seconds = run(validator, entries[name])
            rows, problems = check(validator, entries[name])
            different |= bool(problems)
            print(json.dumps({"manifest": manifest, "entry": name, **seconds, "results": len(rows),
                              "problems": problems}), flush=True)
            if arguments.save:
                arguments.save.mkdir(parents=True, exist_ok=True)
                (arguments.save / f"{manifest}-{name}.json").write_text(json.dumps(
                    {"engine": f"{engine.get_display_name()} {engine.get_version()}", "rows": rows}))
    return 2 if different else 0


if __name__ == "__main__":
    sys.exit(main())
