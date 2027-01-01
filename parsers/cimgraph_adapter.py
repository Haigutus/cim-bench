"""CIM-Graph parser adapter for benchmarking.

CIM-Graph (CIMantic Graphs) is a Python library for creating in-memory
knowledge graphs for CIM power system models with typed CIM objects.
Repository: https://github.com/PNNL-CIM-Tools/CIM-Graph
Documentation: https://github.com/PNNL-CIM-Tools/CIM-Documentation
"""
import os

from cimgraph.databases import XMLFile
from cimgraph.models import NodeBreakerModel
from cimgraph.utils import write_xml

from datasets import DATASETS, cim_namespace, dataset_files
from parser_adapter import ParserAdapter

# The CGMES profile parts to merge, per CGMES version
PROFILES = {
    "3.0": ("cimprofiles.cim17.cgmes_3_0_0",
            ["core_equipment", "equipment_boundary", "operation", "short_circuit",
             "steady_state_hypothesis", "state_variables", "topology"]),
    "2.4.15": ("cimprofiles.cim16.cgmes_2_4_0",
               ["core_equipment", "operation", "short_circuit",
                "steady_state_hypothesis", "state_variables", "topology"]),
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
        package, parts = PROFILES[DATASETS[dataset_key]["_metadata"]["cgmes_version"]]
        os.environ["CIMG_CIM_PROFILE"] = ",".join(f"{package}.{part}" for part in parts)
        os.environ["CIMG_NAMESPACE"] = cim_namespace(dataset_key)
        os.environ["CIMG_IEC61970_552"] = "CGMES"

        connection = XMLFile(filename=[str(path) for path in dataset_files(dataset_key)])
        self.network = NodeBreakerModel(connection=connection, container=None)
        self.cim = connection.cim
        return self

    def count_loaded(self, loaded_obj, name):
        class_name, _, attribute = name.partition(".")
        base = getattr(loaded_obj.cim, class_name)
        objects = [item for cim_class, items in loaded_obj.network.graph.items()
                   if issubclass(cim_class, base) for item in items.values()]
        if not attribute:
            return len(objects)
        return sum(getattr(item, attribute) is not None for item in objects)

    def get_load_metrics(self, loaded_obj):
        return {"objects": sum(len(items) for items in loaded_obj.network.graph.values())}

    def _table(self, *class_names):
        """One dict per object with all its properties. Numbers keep their unit.

        Not to_dict() of CIM-Graph: it writes every value as text, which takes 15
        times as long and is of no use for an analysis.
        """
        return [[dict(vars(item)) for name in class_names
                 for item in self.network.graph.get(getattr(self.cim, name), {}).values()]]

    def get_lines(self, loaded_obj):
        return loaded_obj._table("ACLineSegment")

    def get_generators(self, loaded_obj):
        return loaded_obj._table("SynchronousMachine")

    def get_loads(self, loaded_obj):
        return loaded_obj._table("ConformLoad", "NonConformLoad", "EnergyConsumer")

    def get_substations(self, loaded_obj):
        return loaded_obj._table("Substation")

    def get_values(self, table, name):
        values = [row[name.split(".")[-1]] for row in table]
        return [getattr(value, "value", value) for value in values]  # without the unit

    def export(self, loaded_obj, output_path):
        """Export the graph as one CIM XML file."""
        write_xml(loaded_obj.network, str(output_path))
        return output_path
