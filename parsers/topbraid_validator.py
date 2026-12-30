"""TopBraid SHACL, the open source SHACL engine of TopQuadrant, on Apache Jena.

Repository: https://github.com/TopQuadrant/shacl
Called in-process through JPype.
"""

from pathlib import Path

from jena_shacl import JenaShacl


class Validator(JenaShacl):
    NOTE = "uses one CPU core"

    @classmethod
    def get_version(cls):
        return next(Path("/app/lib").glob("shacl-*.jar")).stem.removeprefix("shacl-")

    @classmethod
    def get_display_name(cls):
        return "TopBraid SHACL"

    @classmethod
    def get_color(cls):
        return "#17becf"

    def read(self, path):  # its older Jena does not have the faster store
        from org.apache.jena.riot import RDFDataMgr
        return RDFDataMgr.loadModel(str(path))

    def compile(self, entry):
        self.shapes = self.read(entry["shapes"])

    def validate(self):
        from org.topbraid.shacl.validation import ValidationUtil
        self.report = ValidationUtil.validateModel(self.data, self.shapes, False).getModel()
