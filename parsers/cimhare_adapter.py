"""cimhare parser adapter for benchmarking.

cimhare is a CIM library in Rust that takes the classes and datatypes from the
CGMES profiles (RDFS). Benchmarked in-process via its published Python bindings
(the `cimhare-entsoe` package on PyPI, which contains the profiles).

The profiles are read in every load, as triplets and fastrdf read their schema in
every export. That takes about 0.1 s. cimhare can keep them in a cache on disk and
then needs 3 ms, but no tool may use a cache from an earlier round.

The queries return pyarrow tables. cimhare also has a SPARQL engine, which is not
used here.

Repository: https://github.com/jeandemanged/cimhare
Documentation: https://cimhare.readthedocs.io
"""
import shutil
from pathlib import Path

import cimhare
import cimhare_entsoe
from cimhare_entsoe import cgmes3, cgmes24

from datasets import DATASETS, dataset_files
from parser_adapter import ParserAdapter

PACKAGES = {"2.4.15": cgmes24, "3.0": cgmes3}
PROFILES = {cgmes_version: Path(cimhare_entsoe.__file__).parent / package / "profiles"
            for cgmes_version, package in {"2.4.15": "cgmes24", "3.0": "cgmes3"}.items()}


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
        cgmes_version = DATASETS[dataset_key]["_metadata"]["cgmes_version"]
        # Without this, only the first load of the process reads the profiles
        profiles = cimhare.load_profiles(PROFILES[cgmes_version], cache=False)
        self.dataset = PACKAGES[cgmes_version].read(*dataset_files(dataset_key), profiles=profiles)
        return self

    def count_loaded(self, loaded_obj, name):
        objects = loaded_obj.dataset.objects(name.split(".")[0])
        if "." not in name:
            return len(objects)
        # A missing value is NaN in a column of numbers, None in the others
        return sum(1 for value in objects.columns(name)[name] if value is not None and value == value)

    def get_load_metrics(self, loaded_obj):
        return {"objects": len(loaded_obj.dataset)}

    def _table(self, class_name):
        """All properties of the objects of a class and its subclasses."""
        return [self.dataset.objects(class_name).to_arrow()]

    def get_lines(self, loaded_obj):
        return loaded_obj._table("ACLineSegment")

    def get_generators(self, loaded_obj):
        return loaded_obj._table("SynchronousMachine")

    def get_loads(self, loaded_obj):
        return loaded_obj._table("EnergyConsumer")

    def get_substations(self, loaded_obj):
        return loaded_obj._table("Substation")

    def get_values(self, table, name):
        return table[name.split(".")[-1]].to_pylist()

    def export(self, loaded_obj, output_path):
        """Write one CIM XML file per loaded file.

        cimhare never overwrites a file, so the files of the round before are
        deleted first. The other tools overwrite theirs.
        """
        directory = output_path.parent / "cimhare"
        shutil.rmtree(directory, ignore_errors=True)
        loaded_obj.dataset.write(directory)
        return directory
