"""Measure the memory of one load, in a process that does nothing else.

The benchmark process has loaded the dataset many times, so its memory says
little about one load. Called by benchmark_template.py.

Usage: python load_memory.py <adapter module> <adapter class> <dataset key>
"""

import gc
import json
import sys
from importlib import import_module
from pathlib import Path

import psutil

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from datasets import dataset_files


def peak_mb():
    """Highest memory use of this process so far. Linux only, else None."""
    status = Path("/proc/self/status")
    if not status.exists():
        return None
    line = next(line for line in status.read_text().splitlines() if line.startswith("VmHWM"))
    return int(line.split()[1]) / 1024


def main(module, class_name, dataset_key):
    adapter = getattr(import_module(module), class_name)()
    dataset_files(dataset_key)  # unpack now, that is not part of the load
    gc.collect()
    before = psutil.Process().memory_info().rss / 1024**2
    loaded = adapter.load(dataset_key)
    after = psutil.Process().memory_info().rss / 1024**2
    peak = peak_mb()
    loaded.cleanup()
    print(json.dumps({
        "memory_mb": round(after - before, 1),
        "peak_memory_mb": peak and round(peak - before, 1),
    }))


if __name__ == "__main__":
    main(*sys.argv[1:])
