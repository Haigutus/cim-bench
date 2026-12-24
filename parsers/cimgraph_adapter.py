"""CIM-Graph parser adapter for benchmarking.

CIM-Graph (CIMantic Graphs) is a Python library for creating in-memory
knowledge graphs for CIM power system models with typed CIM objects.
Repository: https://github.com/PNNL-CIM-Tools/CIM-Graph
Documentation: https://github.com/PNNL-CIM-Tools/CIM-Documentation
"""
import os
import tempfile
import zipfile
from pathlib import Path

from cimgraph.databases import XMLFile
from cimgraph.models import NodeBreakerModel
from cimgraph.utils import write_xml
from parser_adapter import ParserAdapter
from datasets import DATASETS

# The CGMES profile parts to merge, and the CIM namespace, per CGMES version
PROFILES = {
    "3.0": ("cimprofiles.cim17.cgmes_3_0_0",
            ["core_equipment", "equipment_boundary", "operation", "short_circuit",
             "steady_state_hypothesis", "state_variables", "topology"],
            "http://iec.ch/TC57/CIM100#"),
    "2.4.15": ("cimprofiles.cim16.cgmes_2_4_0",
               ["core_equipment", "operation", "short_circuit",
                "steady_state_hypothesis", "state_variables", "topology"],
               "http://iec.ch/TC57/2013/CIM-schema-cim16#"),
}


class CIMGraphAdapter(ParserAdapter):
    """Adapter for CIM-Graph: all files in one typed graph."""

    def __init__(self):
        self.network = None
        self.cim = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("cim-graph")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("cim-graph")

    @classmethod
    def get_display_name(cls) -> str:
        return "CIM-Graph"

    @classmethod
    def get_color(cls) -> str:
        return "#9467bd"  # Purple

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "typed-model", "python"]

    def load(self, dataset_key: str):
        """Load all dataset files into one graph."""
        dataset = DATASETS[dataset_key]
        package, parts, namespace = PROFILES[dataset["_metadata"]["cgmes_version"]]
        os.environ["CIMG_CIM_PROFILE"] = ",".join(f"{package}.{part}" for part in parts)
        os.environ["CIMG_NAMESPACE"] = namespace
        os.environ["CIMG_IEC61970_552"] = "CGMES"

        files = [v for k, v in dataset.items() if k != "_metadata"]
        temp_dir = None
        if "ZIP" in dataset:
            temp_dir = tempfile.TemporaryDirectory()
            zipfile.ZipFile(dataset["ZIP"]).extractall(temp_dir.name)
            files = Path(temp_dir.name).rglob("*.xml")

        connection = XMLFile(filename=[str(f) for f in files])
        self.network = NodeBreakerModel(connection=connection, container=None)
        self.cim = connection.cim

        if temp_dir:
            temp_dir.cleanup()

        return self

    def _count_type(self, *class_names) -> int:
        return sum(len(self.network.graph.get(getattr(self.cim, name), {})) for name in class_names)

    def get_load_metrics(self, loaded_obj, memory_mb):
        return {
            "memory_mb": f"{memory_mb:.1f}",
            "objects": sum(len(objects) for objects in loaded_obj.network.graph.values()),
            "lines": loaded_obj.get_lines_count(loaded_obj),
            "generators": loaded_obj.get_generators_count(loaded_obj),
            "loads": loaded_obj.get_loads_count(loaded_obj),
            "substations": loaded_obj.get_substations_count(loaded_obj),
        }

    def get_lines_count(self, loaded_obj):
        return loaded_obj._count_type("ACLineSegment")

    def get_generators_count(self, loaded_obj):
        return loaded_obj._count_type("SynchronousMachine")

    def get_loads_count(self, loaded_obj):
        return loaded_obj._count_type("ConformLoad", "NonConformLoad", "EnergyConsumer")

    def get_substations_count(self, loaded_obj):
        return loaded_obj._count_type("Substation")

    def export(self, loaded_obj, output_path):
        """Export the graph as one CIM XML file."""
        write_xml(loaded_obj.network, str(output_path))
        return output_path
