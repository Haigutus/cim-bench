"""rudof, a library in Rust for RDF shapes (SHACL and ShEx), with its own SHACL engine.

Repository: https://github.com/rudof-project/rudof
"""

import re
from importlib.metadata import version

from pyrudof import RDFFormat, ReaderMode, Rudof, RudofConfig, ShaclFormat

from shacl_validator import ShaclValidator

SH = "http://www.w3.org/ns/shacl#"


XSD = "http://www.w3.org/2001/XMLSchema#"


def iri(text):
    return f"<{text}>"


def term(text):
    """rudof writes an IRI without brackets, a path of several properties as (a / b), and "1"^^xsd:float."""
    if text is None:
        return ""
    if text.startswith(("(", "^")):
        return "_:"
    if text.startswith('"'):
        return re.sub(r'"\^\^xsd:(\w+)$', rf'"^^<{XSD}\1>', text)
    return text if text.startswith("_:") else iri(text)


class Validator(ShaclValidator):
    KEEPS_RULES = True

    def __init__(self):
        self.rudof = Rudof(RudofConfig())

    @classmethod
    def get_version(cls):
        return version("pyrudof")

    @classmethod
    def get_display_name(cls):
        return "rudof"

    @classmethod
    def get_color(cls):
        return "#7f7f7f"

    @classmethod
    def get_tags(cls):
        return ["validator", "query", "python", "rust"]

    def load(self, entry):
        self.rudof.reset_data()  # of the model before
        self.rudof.read_data(str(entry["data"]), format=RDFFormat.NQuads, reader_mode=ReaderMode.Strict)

    def compile(self, entry):
        self.rudof.read_shacl(str(entry["shapes"]), format=ShaclFormat.NTriples, reader_mode=ReaderMode.Strict)

    def validate(self):
        self.report = self.rudof.validate_shacl()

    def count_triples(self):
        return sum(1 for _ in self.rudof.triples())

    def results(self):
        def value(found):
            # For a SPARQL rule of a property without a value, rudof writes the object
            no_value = found.constraint_component == SH + "SPARQLConstraintComponent" and found.path
            return "" if no_value and found.value == found.focus_node else term(found.value)

        return [(term(found.focus_node), term(found.path), value(found), term(found.source_shape),
                 iri(found.constraint_component), iri(SH + found.severity))
                for found in self.report.violations]
