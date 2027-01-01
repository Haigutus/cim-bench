"""cimoxide parser adapter for benchmarking.

cimoxide is a Rust CGMES parser with SHACL and SPARQL validation. Every object
has its class and its values as they are written, and tables made from ENTSO-E's
RDFS say what they mean. Benchmarked in-process via its published
PyO3 bindings (the `cimoxide` package on PyPI).

The queries use cimoxide's own model, as for the other tools that have one, but
only count the objects: cimoxide keeps an index of the classes, so no object
is made in Python. cimoxide also has a SPARQL engine, but there PowSyBl's lines
query takes more than ten minutes on RealGrid (version 0.8.1).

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
        return ["parser", "serializer", "validator", "query", "python", "rust"]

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

    def export(self, loaded_obj, output_path):
        """Write everything to one RDF/XML file.

        Not write_xml_files(), which writes one file per profile: it writes
        RealGrid (CGMES 2.4.15) with the profiles of CGMES 3.0, and values that
        have no place there are lost, for example GeneratingUnit.initialP.
        to_xml() keeps every value, but writes the enumeration values of RealGrid
        with the namespace of CGMES 3.0.
        """
        output_path.write_text(loaded_obj.dataset.to_xml(), encoding="utf-8")
        return output_path
