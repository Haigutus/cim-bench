"""Triplets parser adapter for benchmarking.

Triplets is a Python library for parsing CIM RDF/XML data to DataFrames.
Uses the polars engine (triplets[arrow,polars]) for loading and queries.
Repository: https://github.com/Haigutus/triplets
Documentation: https://haigutus.github.io/triplets/
"""

from pathlib import Path

import polars
import triplets  # noqa: F401 - Extends polars/pandas with read_RDF and tableviews
from triplets.export import ExportType, export_to_cimxml
from triplets.export_schema import schemas

from datasets import DATASETS, dataset_files
from parser_adapter import ParserAdapter

# The export writes the class and property names of one CGMES version
EXPORT_SCHEMAS = {
    "3.0": schemas.ENTSOE_CGMES_3_0_0_552_ED1,
    "2.4.15": schemas.ENTSOE_CGMES_2_4_15_552_ED1,
}


class TripletsAdapter(ParserAdapter):
    """Adapter for triplets library (polars engine)."""

    def __init__(self):
        self.df = None
        self.export_schema = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("triplets")

    @classmethod
    def get_dependencies(cls) -> dict:
        from importlib.metadata import version
        deps = cls._get_package_dependencies("triplets")
        # the actually-used engine comes from the arrow/polars extras
        deps["polars"] = version("polars")
        deps["pyarrow"] = version("pyarrow")
        return deps

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "triplets"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#1f77b4"  # Tab10 blue

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "python"]

    def load(self, dataset_key: str):
        """Load all files into one polars DataFrame."""
        self.export_schema = EXPORT_SCHEMAS[DATASETS[dataset_key]["_metadata"]["cgmes_version"]]
        # str: the pyarrow reader does not take pathlib.Path
        self.df = polars.read_RDF([str(path) for path in dataset_files(dataset_key)])
        return self

    def count_loaded(self, loaded_obj, name):
        condition = (polars.col("KEY") == name if "." in name
                     else (polars.col("KEY") == "Type") & (polars.col("VALUE") == name))
        return loaded_obj.df.filter(condition)["ID"].n_unique()

    def get_load_metrics(self, loaded_obj):
        return {"triplets_count": len(loaded_obj.df)}

    def _tables(self, *class_names):
        """One DataFrame per class, with a column for every property."""
        tables = [self.df.type_tableview(name, string_to_number=False) for name in class_names]
        return [table for table in tables if table is not None]  # None: no object of the class

    def get_lines(self, loaded_obj):
        return loaded_obj._tables("ACLineSegment")

    def get_generators(self, loaded_obj):
        return loaded_obj._tables("SynchronousMachine")

    def get_loads(self, loaded_obj):
        return loaded_obj._tables("ConformLoad", "NonConformLoad", "EnergyConsumer")

    def get_substations(self, loaded_obj):
        return loaded_obj._tables("Substation")

    def get_values(self, table, name):
        return table[name].to_list()

    def export(self, loaded_obj, output_path):
        """Export one CIM XML file per loaded file."""
        # Export to memory and write ourselves: the exported files are named
        # after the source files, which can be absolute paths
        exported = export_to_cimxml(
            loaded_obj.df,
            rdf_map=loaded_obj.export_schema,
            export_type=ExportType.XML_PER_INSTANCE,
            export_to_memory=True,
        )
        for file_object in exported:
            file_object.seek(0)
            (output_path.parent / Path(file_object.name).name).write_bytes(file_object.read())
        return output_path
