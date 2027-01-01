"""libcimpp parser adapter for benchmarking.

libcimpp is a C++ library with typed CIM classes. The benchmark calls it
through a small pybind11 module (parsers/libcimpp_wrapper).
Repository: https://github.com/sogno-platform/libcimpp
"""

import _libcimpp_benchmark  # the C++ wrapper

from datasets import dataset_files
from parser_adapter import ParserAdapter


class LibCIMppAdapter(ParserAdapter):
    def __init__(self):
        self.benchmark = None

    @classmethod
    def get_version(cls):
        return _libcimpp_benchmark.LibCIMppBenchmark.get_release_version()

    @classmethod
    def get_display_name(cls):
        return "libcimpp"

    @classmethod
    def get_color(cls):
        return "#000000"  # Black

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "typed-model", "c++"]

    def load(self, dataset_key: str):
        """Load all files into one CIMModel."""
        self.benchmark = _libcimpp_benchmark.LibCIMppBenchmark()
        self.benchmark.load([str(path) for path in dataset_files(dataset_key)])
        return self

    def count_loaded(self, loaded_obj, name):
        return loaded_obj.benchmark.count(name)

    def get_lines(self, loaded_obj):
        return [loaded_obj.benchmark.read("ACLineSegment")]

    def get_generators(self, loaded_obj):
        return [loaded_obj.benchmark.read("SynchronousMachine")]

    def get_loads(self, loaded_obj):
        return [loaded_obj.benchmark.read("EnergyConsumer")]

    def get_substations(self, loaded_obj):
        return [loaded_obj.benchmark.read("Substation")]

    def get_values(self, table, name):
        return [record.get(name) for record in table.records]

    def export(self, loaded_obj, output_path):
        """Export one RDF/XML file per profile."""
        loaded_obj.benchmark.write(str(output_path.with_suffix("")))
        return output_path
