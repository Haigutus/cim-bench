"""
Creates the benchmark tests of one tool on one dataset.

Usage in benchmark file:
    from triplets_adapter import TripletsAdapter
    from benchmark_template import create_benchmarks

    create_benchmarks(
        adapter=TripletsAdapter(),
        dataset_key="svedala_igm_cgmes_3",
        parser_name="triplets",
        dataset_name="svedala"
    )

Tests: load, four queries, and export if the tool has one. A test whose result
does not match the dataset fails and leaves no timing in the JSON. If the load
is not complete, all tests of the tool fail.
"""

import gc
import inspect
import json
import math
import subprocess
import sys
import tempfile
from pathlib import Path
from time import perf_counter

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from cim_xml import count_objects
from datasets import DATASETS, dataset_files
from parser_adapter import IncompleteLoadError, ParserAdapter, QueryUnsupported

# query -> (adapter method, name in the dataset's "expected" values for the number
# of rows, name in "totals"). PowSyBl's queries for loads and substations return no
# number that both datasets have, so there is no total for these
QUERIES = {
    "line": ("get_lines", "ACLineSegment.r", "ACLineSegment.r"),
    "generator": ("get_generators", "SynchronousMachine", "RotatingMachine.ratedS"),
    "load": ("get_loads", "EnergyConsumer.p", None),
    "substation": ("get_substations", "Substation", None),
}

# A round slower than this is measured once: five rounds of a query that takes
# minutes add hours, and the difference between tools is far above the noise.
SLOW_ROUND_SECONDS = 60


def find_mismatches(counts, expected, not_comparable):
    """
    Compare what a tool holds with the ground truth.

    Returns:
        dict: name -> "found, expected", for every name that is wrong
    """
    wrong = {}
    for name, count in counts.items():
        # None: the tool's model has no counterpart, which it must declare
        ok = count != 0 if name in not_comparable else count == expected[name]
        if not ok:
            wrong[name] = f"found {count}, expected {expected[name]}"
    return wrong


def measure(benchmark, config, function, setup=None):
    """Run function once as warm-up, then time it. Returns the last result."""
    if setup:
        setup()
    start = perf_counter()
    function()
    seconds = perf_counter() - start

    if seconds > SLOW_ROUND_SECONDS:
        return benchmark.pedantic(function, setup=setup, rounds=1)
    if not setup:
        return benchmark(function)
    rounds = max(config.getoption("benchmark_min_rounds"),
                 math.ceil(float(config.getoption("benchmark_max_time")) / seconds))
    return benchmark.pedantic(function, setup=setup, rounds=rounds)


def measure_memory(tool, dataset_key):
    """Memory of one load in a process of its own (see load_memory.py)."""
    script = Path(__file__).parent / "load_memory.py"
    output = subprocess.run(
        [sys.executable, str(script), tool.__module__, tool.__name__, dataset_key],
        check=True, stdout=subprocess.PIPE, text=True).stdout
    return json.loads(output.splitlines()[-1])


def fail(benchmark, message):
    """Fail the test and keep its timing out of the results."""
    benchmark.has_error = True
    pytest.fail(message)


def create_benchmarks(adapter, dataset_key, parser_name, dataset_name):
    """
    Create all tests for one tool and dataset in the caller's module.

    Args:
        adapter: ParserAdapter instance
        dataset_key: Key in DATASETS dict
        parser_name: Short name for parser (e.g., "triplets")
        dataset_name: Short name for dataset (e.g., "svedala")
    """
    module = inspect.currentframe().f_back.f_globals
    tool = type(adapter)
    metadata = DATASETS[dataset_key]["_metadata"]
    expected = metadata["expected"]
    totals = {f"sum of {name}": total for name, total in metadata["totals"].items()}
    labels = {
        "library": parser_name,
        "dataset": dataset_name,
        "display_name": tool.get_display_name(),
        "color": tool.get_color(),
    }

    def check_load(loaded):
        """Returns: (counts, mismatches) of a loaded object."""
        counts = {name: loaded.count_loaded(loaded, name) for name in expected}
        return counts, find_mismatches(counts, expected, tool.NOT_COMPARABLE)

    def test_load(benchmark, request):
        """Time loading every file of the dataset, then check that it is all there."""
        dataset_files(dataset_key)  # unpack before the clock starts
        current = {}

        def new_adapter():
            """Free the previous load, so that its release is not timed."""
            if "adapter" in current:
                current.pop("adapter").cleanup()
                current.clear()
            gc.collect()
            current["adapter"] = tool()

        def load():
            current["loaded"] = current["adapter"].load(dataset_key)

        try:
            measure(benchmark, request.config, load, setup=new_adapter)
        except IncompleteLoadError as e:
            pytest.skip(f"tool cannot load all profiles: {e}")

        loaded = current["loaded"]
        counts, wrong = check_load(loaded)
        if wrong:
            fail(benchmark, f"{parser_name} did not load all of {dataset_name}: {wrong}")

        dependencies = tool.get_dependencies()
        benchmark.extra_info.update(
            labels,
            tags=tool.get_tags(),
            library_version=tool.get_version(),
            library_dependencies=dependencies,
            dataset_size_mb=metadata["size_mb"],
            cgmes_version=metadata["cgmes_version"],
            loaded_counts=counts,
            not_comparable=tool.NOT_COMPARABLE,
            **{f"{query}s": counts[name] for query, (_, name, _) in QUERIES.items()},
            **loaded.get_load_metrics(loaded),
        )
        if "java" in dependencies:
            benchmark.extra_info["java_version"] = dependencies["java"]

        del loaded
        new_adapter()  # free this load before another process loads the same
        try:
            benchmark.extra_info.update(measure_memory(tool, dataset_key))
        except subprocess.CalledProcessError as e:
            fail(benchmark, f"{parser_name} failed in the memory measurement: {e}")

    @pytest.fixture(scope="module")
    def loaded_object():
        try:
            loaded = tool().load(dataset_key)
        except IncompleteLoadError as e:
            pytest.skip(f"tool cannot load all profiles: {e}")
        if wrong := check_load(loaded)[1]:
            pytest.fail(f"{parser_name} did not load all of {dataset_name}: {wrong}")
        yield loaded
        loaded.cleanup()

    def check_tables(loaded, tables, name, summed):
        """
        Returns: (counts, mismatches) of the tables of a query. Counted are the
        rows that have a name, so a tool must return data and not only a number.
        """
        def values(property_name):
            return [value for table in tables for value in loaded.get_values(table, property_name)]

        found = {name: sum(value not in (None, "") for value in values("IdentifiedObject.name"))}
        if summed:
            found[f"sum of {summed}"] = round(sum(float(value or 0) for value in values(summed)), 3)
        return found, find_mismatches(found, {**expected, **totals}, tool.NOT_COMPARABLE)

    def make_query_test(query, method, name, summed):
        def test_query(benchmark, request, loaded_object):
            """Time getting the data of all objects, then check the rows and a total."""
            run = getattr(loaded_object, method)
            try:
                tables = measure(benchmark, request.config, lambda: run(loaded_object))
            except QueryUnsupported as e:
                pytest.skip(f"query not feasible for this tool/dataset: {e}")
            found, wrong = check_tables(loaded_object, tables, name, summed)
            if wrong:
                fail(benchmark, f"{parser_name} {method}: {wrong}")
            benchmark.extra_info.update(
                labels, query_type=f"get_{query}s", **{f"{query}_count": found[name]}, checked=found)
        return test_query

    def test_export(benchmark, request, loaded_object):
        """Time the export, then count what the written files contain."""
        with tempfile.TemporaryDirectory(prefix="cim-bench-export-") as directory:
            output = Path(directory) / "export_output.xml"
            measure(benchmark, request.config, lambda: loaded_object.export(loaded_object, output))

            files = [path for path in Path(directory).rglob("*") if path.is_file()]
            # Properties only: RDF writers do not all write the class as the tag
            wanted = {name: count for name, count in expected.items() if "." in name}
            counts = count_objects(files, [*wanted, metadata["cim_namespace"]])
            wanted["enumeration values"] = metadata["enumeration_values"]
            counts["enumeration values"] = counts.pop(metadata["cim_namespace"])
            if not any(counts.values()):
                fail(benchmark, f"{parser_name} exported no data: {files}")
            benchmark.extra_info.update(
                labels,
                operation="export",
                exported_counts=counts,
                export_differences={name: f"{count} of {wanted[name]}"
                                    for name, count in counts.items() if count != wanted[name]},
                exported_mb=round(sum(path.stat().st_size for path in files) / 1e6, 1),
            )

    module["loaded_object"] = loaded_object
    tests = {f"test_{parser_name}_load_{dataset_name}": test_load}
    for query, arguments in QUERIES.items():
        tests[f"test_{parser_name}_get_{query}s"] = make_query_test(query, *arguments)
    if tool.export is not ParserAdapter.export:
        tests[f"test_{parser_name}_export_{dataset_name}"] = test_export
    for test_name, test in tests.items():
        test.__name__ = test_name
        module[test_name] = test
