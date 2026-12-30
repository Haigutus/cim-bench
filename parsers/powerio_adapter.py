"""PowerIO's profile view joins RDF identities before electrical conversion.

The queries count distinct subjects of the source classes. Fresh export
serializes the statements in their original profiles and CIM version.
https://github.com/eigenergy/powerio
"""

import shutil
from importlib.metadata import version

from powerio import CimProfiles

from datasets import dataset_dir
from parser_adapter import ParserAdapter


class PowerIOAdapter(ParserAdapter):
    @classmethod
    def get_version(cls):
        return version("powerio")

    @classmethod
    def get_dependencies(cls):
        return cls._get_package_dependencies("powerio")

    @classmethod
    def get_display_name(cls):
        return "PowerIO"

    @classmethod
    def get_color(cls):
        return "#176b87"

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "python", "rust"]

    def load(self, dataset_key):
        self.profiles = CimProfiles.read(dataset_dir(dataset_key))
        return self

    def count_loaded(self, loaded_obj, name):
        if "." in name:
            return loaded_obj.profiles.count_property(name)
        return loaded_obj.profiles.count_type(name)

    def get_load_metrics(self, loaded_obj):
        return {"objects": len(loaded_obj.profiles)}

    def get_lines_count(self, loaded_obj):
        return loaded_obj.profiles.count_type("ACLineSegment")

    def get_generators_count(self, loaded_obj):
        return loaded_obj.profiles.count_type("SynchronousMachine")

    def get_loads_count(self, loaded_obj):
        count = loaded_obj.profiles.count_type
        return count("EnergyConsumer") + count("ConformLoad") + count("NonConformLoad")

    def get_substations_count(self, loaded_obj):
        return loaded_obj.profiles.count_type("Substation")

    def export(self, loaded_obj, output_path):
        # PowerIO requires a new destination. Include cleanup in each round.
        directory = output_path.parent / "powerio"
        if directory.exists():
            shutil.rmtree(directory)
        loaded_obj.profiles.write(directory)
        return directory
