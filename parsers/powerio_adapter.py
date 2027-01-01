"""PowerIO parser adapter for benchmarking.

PowerIO is a library in Rust that reads and writes the formats of power flow
tools. It converts CGMES to a network model of its own, as PowSyBl and VeraGrid do.
Benchmarked in-process via its published Python bindings (the `powerio` package).

The queries return the records of the network with all their values. PowerIO makes
them when they are asked for, not in the load.

Not used: `CimProfiles`, which keeps the statements of the files as text and does
not make a network.

Repository: https://github.com/eigenergy/powerio
"""
import shutil

import powerio

from datasets import dataset_dir
from parser_adapter import ParserAdapter


class PowerIOAdapter(ParserAdapter):
    """Adapter for the network model of PowerIO."""

    NOT_COMPARABLE = {
        "EnergyConsumer.p": "equivalent injections are loads too, 7 in Svedala",
        "SvVoltage.v": "counted are the buses with another voltage than the default",
        "BaseVoltage.nominalVoltage": "becomes a value of the bus",
    }

    def __init__(self):
        self.module = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("powerio")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("powerio")

    @classmethod
    def get_display_name(cls) -> str:
        return "PowerIO"

    @classmethod
    def get_color(cls) -> str:
        return "#176b87"

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "powerflow-tool", "python", "rust"]

    def load(self, dataset_key: str):
        """Load all files and convert them to a PowerIO network."""
        self.module = powerio.parse(dataset_dir(dataset_key))
        return self

    @property
    def network(self):
        return self.module.value

    def count_loaded(self, loaded_obj, name):
        """Evidence of each file, as far as it has a place in the network."""
        network = loaded_obj.network
        if name == "ACLineSegment.r":
            return loaded_obj.get_lines_count(loaded_obj)
        if name == "SynchronousMachine":
            return len(network.generators)
        if name == "Substation":
            return network.n_substations
        if name == "EnergyConsumer.p":  # p is 0 for every load without the SSH file
            return len(network.loads) if any(load["p"] for load in network.loads) else 0
        if name == "SvVoltage.v":
            return sum((bus["vm"], bus["va"]) != (1, 0) for bus in network.buses)
        if name == "Terminal.TopologicalNode":
            return sum("bus" in terminal for terminal in network.detailed_connectivity["terminals"])
        return None

    def get_load_metrics(self, loaded_obj):
        return {"buses": loaded_obj.network.n_buses}

    def get_lines_count(self, loaded_obj):
        # Transformers are branches too. Only they have a tap ratio
        return len([branch for branch in loaded_obj.network.branches if branch["tap"] == 0])

    def get_generators_count(self, loaded_obj):
        return len(loaded_obj.network.generators)

    def get_loads_count(self, loaded_obj):
        return len(loaded_obj.network.loads)

    def get_substations_count(self, loaded_obj):
        # Names are only in this table, which has every component of the network
        components = loaded_obj.network.detailed_connectivity["component_metadata"]
        return len([item for item in components if item["component"]["component_type"] == "substation"])

    def export(self, loaded_obj, output_path):
        """Write the network as CGMES, one file per profile.

        Always CGMES 3.0, also for RealGrid (CGMES 2.4.15). Without sever_source()
        PowerIO writes a copy of the files that it read.
        It needs a new directory, so the one of the round before is deleted first.
        """
        directory = output_path.parent / "powerio"
        shutil.rmtree(directory, ignore_errors=True)
        powerio.emit(loaded_obj.module.sever_source(), "cgmes", directory)
        return directory
