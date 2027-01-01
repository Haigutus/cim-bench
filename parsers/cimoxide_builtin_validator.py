"""cimoxide with its built-in rules for CGMES 3.0.

Repository: https://github.com/m-mirz/cimoxide
As cimoxide_validator.py, but with the rules that are compiled into cimoxide: made from ENTSO-E's
shapes, the SPARQL rules written again in Rust. In its strict mode they give the results of
the shapes as they are published, also where a rule has a known error. A change in the shape files
does not change them.
"""

from cimoxide_validator import Model
from cimoxide_validator import Validator as WithShapeFiles


class Validator(WithShapeFiles):
    NOTE = "has its own version of the rules for CGMES 3.0 built in, and does not read the shapes"
    CGMES_VERSIONS = ("3.0",)

    def __init__(self):
        self.model = Model()

    @classmethod
    def get_display_name(cls):
        return "cimoxide (built-in rules)"

    @classmethod
    def get_color(cls):
        return "#e59866"  # a lighter rust than that of cimoxide with the shape files

    def load(self, entry):
        self.entry = entry
        self.model.load([str(path) for path in entry["files"]])
