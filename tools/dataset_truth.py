"""Check the "expected" values of parsers/datasets.py against the XML itself.

Usage: python tools/dataset_truth.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from cim_xml import count_names, sum_values
from datasets import DATASETS, dataset_files


def main():
    wrong = 0
    for key, dataset in DATASETS.items():
        seen = count_names(dataset_files(key))
        print(key)
        metadata = dataset["_metadata"]
        checks = {**metadata["expected"], metadata["cim_namespace"]: metadata["enumeration_values"]}
        for name, expected in checks.items():
            count = len(set().union(*seen[name].values()))
            wrong += count != expected
            status = "ok" if count == expected else f"EXPECTED {expected}"
            print(f"  {name:41} {count:6}  {status:14} {', '.join(sorted(seen[name]))}")
        for name, total in sum_values(dataset_files(key), metadata["totals"]).items():
            expected = metadata["totals"][name]
            wrong += total != expected
            print(f"  sum of {name:34} {total:10}  {'ok' if total == expected else f'EXPECTED {expected}'}")
        # Without a name of its own, a file that was not loaded would not be noticed
        for path in dataset_files(key):
            if not any(set(seen[name]) == {path.name} for name in metadata["expected"]):
                wrong += 1
                print(f"  NOT CHECKED: no name is only in {path.name}")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
