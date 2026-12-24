"""cimoxide parser adapter for benchmarking.

cimoxide is a Rust CGMES parser with typed structs generated from ENTSO-E
RDF/SHACL schemas, plus SHACL/SPARQL validation. Benchmarked in-process via
its published PyO3 bindings (the `cimoxide` package on PyPI).
Repository: https://github.com/m-mirz/cimoxide
"""
from cimoxide import CimDataset

from datasets import dataset_files
from parser_adapter import ParserAdapter

LOAD_CLASSES = ("ConformLoad", "NonConformLoad", "EnergyConsumer")


class CimoxideAdapter(ParserAdapter):
    """Adapter for cimoxide via its PyO3 Python bindings."""

    def __init__(self):
        self.dataset = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("cimoxide")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("cimoxide")

    @classmethod
    def get_display_name(cls) -> str:
        return "cimoxide"

    @classmethod
    def get_color(cls) -> str:
        return "#ce422b"  # Rust orange

    @classmethod
    def get_tags(cls):
        return ["parser", "validator", "typed-model", "python", "rust"]

    def load(self, dataset_key: str):
        """Load all dataset files into a single merged CimDataset."""
        self.dataset = CimDataset.decode_files([str(path) for path in dataset_files(dataset_key)])
        return self

    def count_loaded(self, loaded_obj, name):
        if "." not in name:
            return loaded_obj.dataset.count_type(name)
        class_name = name.split(".")[0]
        classes = LOAD_CLASSES if class_name == "EnergyConsumer" else (class_name,)
        return sum(name in item for cim_class in classes
                   for item in loaded_obj.dataset.get_type(cim_class))

    def get_load_metrics(self, loaded_obj):
        return {"objects": len(loaded_obj.dataset)}

    def get_lines_count(self, loaded_obj):
        return loaded_obj.dataset.count_type("ACLineSegment")

    def get_generators_count(self, loaded_obj):
        return loaded_obj.dataset.count_type("SynchronousMachine")

    def get_loads_count(self, loaded_obj):
        return sum(loaded_obj.dataset.count_type(name) for name in LOAD_CLASSES)

    def get_substations_count(self, loaded_obj):
        return loaded_obj.dataset.count_type("Substation")
