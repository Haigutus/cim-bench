"""PyPowSyBl parser adapter for benchmarking.

pypowsybl is a Python binding for PowSyBl (Power System Blocks),
an open-source framework for power system modeling and analysis.
Repository: https://github.com/powsybl/pypowsybl
Documentation: https://pypowsybl.readthedocs.io/
"""

import pypowsybl.network as pn

from datasets import dataset_dir
from parser_adapter import ParserAdapter


class PypowsyblAdapter(ParserAdapter):
    """Adapter for pypowsybl library."""

    # PowSyBl converts CIM to its own network model
    NOT_COMPARABLE = {
        "Substation": "PowSyBl joins substations that a transformer connects",
        "SvVoltage.v": "one voltage per bus that PowSyBl calculates",
        "Terminal.TopologicalNode": "PowSyBl calculates the topology itself",
        "BaseVoltage.nominalVoltage": "becomes a value of the voltage level",
    }

    def __init__(self):
        self.network = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("pypowsybl")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("pypowsybl")

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "PyPowSyBl"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#ff7f0e"  # Tab10 orange

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "powerflow-tool", "python", "java"]

    def load(self, dataset_key: str):
        """Load all files and convert them to a PowSyBl network."""
        self.network = pn.load(dataset_dir(dataset_key))
        return self

    def count_loaded(self, loaded_obj, name):
        """Evidence of each file, as far as it has a place in the network."""
        network = loaded_obj.network
        if name == "ACLineSegment.r":
            return sum(len(table) for table in loaded_obj.get_lines(loaded_obj))
        if name == "SynchronousMachine":
            return len(network.get_generators())
        if name == "EnergyConsumer.p":
            loads = network.get_loads()  # p0 is 0 for every load without the SSH file
            return len(loads) if (loads["p0"] != 0).any() else 0
        if name == "SvVoltage.v":
            return int(network.get_buses()["v_mag"].notna().sum())
        if name == "Substation":
            return len(network.get_substations())
        return None

    def get_load_metrics(self, loaded_obj):
        return {"buses": len(loaded_obj.network.get_buses())}

    def get_lines(self, loaded_obj):
        """Lines, and the dangling lines that a line to the boundary becomes."""
        return [loaded_obj.network.get_lines(), loaded_obj.network.get_dangling_lines()]

    def get_generators(self, loaded_obj):
        return [loaded_obj.network.get_generators()]

    def get_loads(self, loaded_obj):
        return [loaded_obj.network.get_loads()]

    def get_substations(self, loaded_obj):
        return [loaded_obj.network.get_substations()]

    def get_values(self, table, name):
        column = name.split(".")[-1]
        return table[{"ratedS": "rated_s"}.get(column, column)].to_list()

    def export(self, loaded_obj, output_path):
        """Export the network as CGMES."""
        loaded_obj.network.dump(output_path, format="CGMES")
        return output_path
