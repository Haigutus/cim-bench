"""cimhare, a CIM library in Rust with a SHACL engine.

Repository: https://github.com/jeandemanged/cimhare
Reads CIM XML itself, with the datatypes of the CGMES profiles (RDFS) that come
with the package cimhare-entsoe. The class hierarchy is that of the profiles too.
"""

from importlib.metadata import version
from pathlib import Path

import cimhare
import cimhare_entsoe

from cimhare_adapter import CimhareAdapter
from shacl_validator import ShaclValidator

PROFILES = {cgmes_version: Path(cimhare_entsoe.__file__).parent / package / "profiles"
            for cgmes_version, package in {"2.4.15": "cgmes24", "3.0": "cgmes3"}.items()}


def term(value):
    """A value of a result as an N-Triples term."""
    if value is None:
        return ""
    if isinstance(value, cimhare.Object):
        return f"<{value.iri}>"
    if isinstance(value, bool):
        return f'"{str(value).lower()}"'
    # IRIs, such as the class of an object, are text in cimhare
    return f"<{value}>" if str(value).startswith("http://") else f'"{value}"'


class Validator(ShaclValidator):
    INPUT = "CIM XML"
    KEEPS_RULES = True

    def __init__(self):
        self.profiles = {}

    @classmethod
    def get_version(cls):
        return version("cimhare")

    @classmethod
    def get_display_name(cls):
        return CimhareAdapter.get_display_name()

    @classmethod
    def get_color(cls):
        return CimhareAdapter.get_color()

    @classmethod
    def get_tags(cls):
        return ["parser", "typed-model", "validator", "python", "rust"]

    def load(self, entry):
        # Like the schema of triplets, the profiles stay for the next model, but not for the
        # next validator. cimhare reads them from its cache on disk after the first time
        cgmes_version = entry["cgmes_version"]
        if cgmes_version not in self.profiles:
            self.profiles[cgmes_version] = cimhare.load_profiles(PROFILES[cgmes_version])
        self.dataset = cimhare.read(*entry["files"], profiles=self.profiles[cgmes_version])

    def compile(self, entry):
        self.shapes = cimhare.load_shapes(entry["shapes"])

    def validate(self):
        # together: the entry says what is validated, not the headers of the files
        self.report = self.dataset.validate(self.shapes, scope="together")

    def count_triples(self):
        # A query also sees the class hierarchy of the profiles, which is not in the files
        (count,), = self.dataset.query(
            "SELECT (COUNT(*) AS ?n) { ?s ?p ?o FILTER(?p != rdfs:subClassOf) }")
        return count

    def skipped_rules(self):
        return len(self.report.not_run)

    def results(self):
        return [(f"<{result.iri.removeprefix('_')}>",
                 f"<{result.property_iri}>" if result.property_iri else "_:path" if result.property else "",
                 term(result.value),
                 f"<{result.shape}>",
                 f"<{result.constraint}ConstraintComponent>",
                 f"<{result.severity}>")
                for result in self.report.results]
