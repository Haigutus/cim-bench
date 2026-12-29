"""pySHACL, the SHACL engine of the RDFLib project.

Repository: https://github.com/RDFLib/pySHACL
"""

import re
from importlib.metadata import version

import pyshacl
import rdflib
from pyshacl.helper.sparql_query_helper import SPARQLQueryHelper
from rdflib import SH

from shacl_validator import ShaclValidator
from validation import FIELDS

# pySHACL 0.40.2 refuses a query that has the word SERVICE, and its test also
# finds it in cim:Equipment.inService. This allows the word inside a name.
SPARQLQueryHelper.has_service_regex = re.compile(r"(?<![\w.:?$])SERVICE[\s<]", re.I)


def parse(path, format):
    """By default rdflib rewrites literals ("30" becomes "30.0", "Z" becomes "+00:00"), and
    several CGMES rules check the exact text. pySHACL sets the default again after a validation."""
    rdflib.NORMALIZE_LITERALS = False
    return rdflib.Graph().parse(path, format=format)


class Validator(ShaclValidator):
    KEEPS_RULES = True

    @classmethod
    def get_version(cls):
        return version("pyshacl")

    @classmethod
    def get_display_name(cls):
        return "pySHACL"

    @classmethod
    def get_color(cls):
        return "#bcbd22"

    @classmethod
    def get_tags(cls):
        return ["validator", "python"]

    def load(self, entry):
        self.data = parse(entry["data"], "nquads")

    def compile(self, entry):
        self.shapes = parse(entry["shapes"], "nt")

    def validate(self):
        # advanced: several CGMES rules find their objects with a query (sh:SPARQLTarget)
        # inplace: do not copy the data graph first, the rules here do not change it
        _, self.report, _ = pyshacl.validate(self.data, shacl_graph=self.shapes, advanced=True, inplace=True)
        if isinstance(self.report, Exception):  # returned, not raised
            raise self.report

    def count_triples(self):
        return len(self.data)

    def results(self):
        return [tuple(term.n3() if (term := self.report.value(result, SH[name])) is not None else "" for name in FIELDS)
                for result in self.report.objects(None, SH.result)]
