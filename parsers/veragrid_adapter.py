"""VeraGrid parser adapter for benchmarking.

VeraGrid is a Python library for power systems analysis and grid modeling.
Repository: https://github.com/SanPen/GridCal
"""

import VeraGridEngine as vg
from VeraGridEngine.IO.cim.cgmes.cgmes_export import CimExporter

from datasets import dataset_files
from parser_adapter import ParserAdapter

LOAD_CLASSES = ("ConformLoad", "NonConformLoad", "EnergyConsumer")


class VeragridAdapter(ParserAdapter):
    """Adapter for VeraGrid library using low-level CGMES API."""

    def __init__(self):
        self.circuit = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("VeraGrid")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("VeraGrid")

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "VeraGrid"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#2ca02c"  # Tab10 green

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "powerflow-tool", "python"]

    def load(self, dataset_key: str):
        """Load all files with VeraGrid's low-level CGMES API."""
        data_parser = vg.CgmesDataParser()
        data_parser.load_files(files=[str(path) for path in dataset_files(dataset_key)])
        self.circuit = vg.CgmesCircuit(
            cgmes_version=data_parser.cgmes_version,
            cgmes_map_areas_like_raw=False,
            logger=vg.Logger(),
        )
        self.circuit.parse_files(data_parser=data_parser)
        return self

    def _objects(self, *class_names):
        """
        Objects of the classes; those of the boundary file are in a set of their own.

        Not cgmes_assets.<class>_list: for CGMES 2.4.15 the EnergyConsumer list
        stays empty, because another VeraGrid profile has a class of that name.
        """
        return [item for name in class_names
                for part in (self.circuit.elements_by_type, self.circuit.elements_by_type_boundary)
                for item in part.get(name, [])]

    def count_loaded(self, loaded_obj, name):
        class_name, _, attribute = name.partition(".")
        objects = loaded_obj._objects(*(LOAD_CLASSES if class_name == "EnergyConsumer" else (class_name,)))
        if attribute:
            objects = [item for item in objects if getattr(item, attribute) is not None]
        return len({item.rdfid for item in objects})

    def _table(self, *class_names):
        """One dict per object with all its properties, as VeraGrid makes them for its DataFrames."""
        return [[item.get_dict() for item in self._objects(*class_names)]]

    def get_lines(self, loaded_obj):
        return loaded_obj._table("ACLineSegment")

    def get_generators(self, loaded_obj):
        return loaded_obj._table("SynchronousMachine")

    def get_loads(self, loaded_obj):
        return loaded_obj._table(*LOAD_CLASSES)

    def get_substations(self, loaded_obj):
        return loaded_obj._table("Substation")

    def get_values(self, table, name):
        return [row[name.split(".")[-1]] for row in table]

    def export(self, loaded_obj, output_path):
        """Export one CIM XML file per profile.

        Not CimExporter.export(), which always writes a ZIP: the other tools
        write plain files, and zipping takes time.
        """
        profiles = [vg.CgmesProfileType.EQ, vg.CgmesProfileType.SSH,
                    vg.CgmesProfileType.TP, vg.CgmesProfileType.SV]
        exporter = CimExporter(
            cgmes_circuit=loaded_obj.circuit,
            profiles_to_export=profiles,
            one_file_per_profile=True,
        )
        for profile in profiles:
            with open(output_path.parent / f"{profile.value}.xml", "wb") as stream:
                exporter.serialize(stream, profile.value)
        return output_path
