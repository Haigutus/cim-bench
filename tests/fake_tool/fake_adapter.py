"""A tool that reads the files again in every call, to test the harness.

FAKE_SKIP names a file it does not load, FAKE_EXPORT_SKIP one it does not
export. FAKE_EXPORT_NAMESPACE is written instead of the namespace of the source.
FAKE_EXTRA_TABLES makes its line query return too many rows, FAKE_TOTAL another
resistance than in the file.
FAKE_MEMORY_ERROR makes the process that measures the memory fail.
"""

import os
import sys
from pathlib import Path
from xml.etree.ElementTree import parse

from cim_xml import count_objects
from datasets import DATASETS, dataset_files
from parser_adapter import ParserAdapter

HERE = Path(__file__).parent

DATASETS["tiny"] = {
    "EQ": HERE / "EQ.xml",
    "SSH": HERE / "SSH.xml",
    "_metadata": {
        "size_mb": 0.001,
        "cgmes_version": "3.0",
        "cim_namespace": "http://iec.ch/TC57/CIM100#",
        "enumeration_values": 1,
        "expected": {"ACLineSegment.r": 1, "EnergyConsumer.p": 1, "SynchronousMachine": 1, "Substation": 1},
        "totals": {"ACLineSegment.r": 1, "RotatingMachine.ratedS": 10},
    },
}


class FakeAdapter(ParserAdapter):
    @classmethod
    def get_display_name(cls):
        return "Fake"

    @classmethod
    def get_color(cls):
        return "#000000"

    def load(self, dataset_key):
        if "FAKE_MEMORY_ERROR" in os.environ and "load_memory" in sys.argv[0]:
            raise MemoryError
        self.files = [path for path in dataset_files(dataset_key) if path.stem != os.environ.get("FAKE_SKIP")]
        return self

    def count_loaded(self, loaded_obj, name):
        return count_objects(loaded_obj.files, [name])[name]

    def _table(self, class_name):
        """One dict per object in the EQ file."""
        return [{value.tag.split("}")[1]: value.text for value in item}
                for item in parse(HERE / "EQ.xml").getroot() if item.tag.endswith("}" + class_name)]

    def get_lines(self, loaded_obj):
        if "FAKE_TOTAL" in os.environ:
            return [[{"IdentifiedObject.name": "Line", "ACLineSegment.r": os.environ["FAKE_TOTAL"]}]]
        return [self._table("ACLineSegment")] * (1 + int(os.environ.get("FAKE_EXTRA_TABLES", 0)))

    def get_generators(self, loaded_obj):
        return [self._table("SynchronousMachine")]

    def get_loads(self, loaded_obj):
        return [self._table("EnergyConsumer")]

    def get_substations(self, loaded_obj):
        return [self._table("Substation")]

    def export(self, loaded_obj, output_path):
        for path in loaded_obj.files:
            if path.stem == os.environ.get("FAKE_EXPORT_SKIP"):
                continue
            namespace = DATASETS["tiny"]["_metadata"]["cim_namespace"]
            xml = path.read_text().replace(namespace, os.environ.get("FAKE_EXPORT_NAMESPACE", namespace))
            (output_path.parent / path.name).write_text(xml)
