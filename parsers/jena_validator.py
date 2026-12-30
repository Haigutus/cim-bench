"""Jena SHACL, the SHACL engine of Apache Jena.

Documentation: https://jena.apache.org/documentation/shacl/
Called in-process through JPype.
"""

from pathlib import Path

from jena_shacl import JenaShacl


class Validator(JenaShacl):
    NOTE = "uses one CPU core"

    @classmethod
    def get_version(cls):
        return next(Path("/app/lib").glob("jena-shacl-*.jar")).stem.removeprefix("jena-shacl-")

    @classmethod
    def get_display_name(cls):
        return "Apache Jena SHACL"

    @classmethod
    def get_color(cls):
        return "#d62728"

    def compile(self, entry):
        from org.apache.jena.riot import RDFDataMgr
        from org.apache.jena.shacl import Shapes
        self.shapes = Shapes.parse(RDFDataMgr.loadModel(str(entry["shapes"])).getGraph())

    def validate(self):
        from org.apache.jena.shacl import ShaclValidator
        self.report = ShaclValidator.get().validate(self.shapes, self.data.getGraph()).getModel()
