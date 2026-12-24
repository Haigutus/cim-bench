"""fastrdf (called maplib until 0.29.0), an RDF library in Rust with a SHACL engine.

Repository: https://github.com/DataTreehouse/fastrdf
"""

from importlib.metadata import version

from fastrdf import Model

from shacl_validator import ShaclValidator

SHAPES = "urn:cim-bench:shapes"
COLUMNS = ["focus_node", "result_path", "value", "source_shape", "source_constraint_component", "result_severity"]


class Validator(ShaclValidator):
    @classmethod
    def get_version(cls):
        return version("fastrdf")

    @classmethod
    def get_display_name(cls):
        return "fastrdf (maplib)"  # the old name, until people know the new one

    @classmethod
    def get_color(cls):
        return "#8b4513"

    @classmethod
    def get_tags(cls):
        return ["parser", "validator", "query", "triplestore", "python", "rust"]

    def load(self, entry):
        self.model = Model()
        self.model.read(str(entry["data"]), format="nquads")

    def compile(self, entry):
        self.model.read(str(entry["shapes"]), graph=SHAPES, format="ntriples")

    def validate(self):
        self.report = self.model.validate(shape_graph=SHAPES)

    def count_triples(self):
        return self.model.query("SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }")["n"][0]

    def results(self):
        found = self.report.results()
        if found is None:  # no violations
            return []
        return [tuple("" if value is None else str(value) for value in row) for row in found.select(COLUMNS).iter_rows()]
