"""cimhare parser adapter for benchmarking.

cimhare is a CIM library in Rust that takes the classes and datatypes from the
CGMES profiles (RDFS). Benchmarked in-process via its published Python bindings
(the `cimhare-entsoe` package on PyPI, which contains the profiles).

The profiles are read once per process, in the warm-up round, so they are not in
the load time: about 2 ms from cimhare's cache on disk, 60 to 90 ms without it.

The queries use the typed objects, as for the other tools with a model of their
own, but only count them: no object is made in Python. cimhare also has a SPARQL
engine, which is not used here.

Repository: https://github.com/jeandemanged/cimhare
Documentation: https://cimhare.readthedocs.io
"""
import shutil

from cimhare_entsoe import cgmes3, cgmes24

from datasets import DATASETS, dataset_files
from parser_adapter import ParserAdapter

PACKAGES = {"2.4.15": cgmes24, "3.0": cgmes3}


class CimhareAdapter(ParserAdapter):
    """Adapter for cimhare via its Python bindings."""

    def __init__(self):
        self.dataset = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("cimhare")

    @classmethod
    def get_dependencies(cls) -> dict:
        return {**cls._get_package_dependencies("cimhare-entsoe"),
                **cls._get_package_dependencies("cimhare")}

    @classmethod
    def get_display_name(cls) -> str:
        return "cimhare"

    @classmethod
    def get_color(cls) -> str:
        return "#9acd32"  # Yellow green

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "typed-model", "python", "rust"]

    def load(self, dataset_key: str):
        """Load all files into one dataset."""
        package = PACKAGES[DATASETS[dataset_key]["_metadata"]["cgmes_version"]]
        self.dataset = package.read(*dataset_files(dataset_key))
        return self

    def count_loaded(self, loaded_obj, name):
        objects = loaded_obj.dataset.objects(name.split(".")[0])
        if "." not in name:
            return len(objects)
        # A missing value is NaN in a column of numbers, None in the others
        return sum(1 for value in objects.columns(name)[name] if value is not None and value == value)

    def get_load_metrics(self, loaded_obj):
        return {"objects": len(loaded_obj.dataset)}

    def get_lines_count(self, loaded_obj):
        return len(loaded_obj.dataset.objects("ACLineSegment"))

    def get_generators_count(self, loaded_obj):
        return len(loaded_obj.dataset.objects("SynchronousMachine"))

    def get_loads_count(self, loaded_obj):
        return len(loaded_obj.dataset.objects("EnergyConsumer"))  # with its subclasses

    def get_substations_count(self, loaded_obj):
        return len(loaded_obj.dataset.objects("Substation"))

    def export(self, loaded_obj, output_path):
        """Write one CIM XML file per loaded file.

        cimhare never overwrites a file, so the files of the round before are
        deleted first. The other tools overwrite theirs.
        """
        directory = output_path.parent / "cimhare"
        shutil.rmtree(directory, ignore_errors=True)
        loaded_obj.dataset.write(directory)
        return directory
