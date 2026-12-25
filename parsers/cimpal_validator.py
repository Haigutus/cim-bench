"""CimPal of gridDigIt, a tool for CGMES. It validates with the SHACL engine of Apache Jena, on all cores.

Repository: https://github.com/Ch-Ivanov/CimPal
Called in-process through JPype.
"""

from pathlib import Path

from jena_shacl import JenaShacl


class Validator(JenaShacl):
    @classmethod
    def get_version(cls):
        return next(Path("/app/lib").glob("CimPal-CLI-*.jar")).stem.removeprefix("CimPal-CLI-")

    @classmethod
    def get_display_name(cls):
        return "CimPal"

    @classmethod
    def get_color(cls):
        return "#e377c2"

    def compile(self, entry):
        from org.apache.jena.riot import RDFDataMgr
        from org.apache.jena.shacl import Shapes
        self.shapes = Shapes.parse(RDFDataMgr.loadModel(str(entry["shapes"])).getGraph())

    def validate(self):
        from eu.griddigit.cimpal.core.utils import ValidationTools
        from java.lang import Runtime
        # CimPal's own default. Its SHACLValidator does the same, but loads the files in the same call
        workers = max(1, Runtime.getRuntime().availableProcessors() - 1)
        self.report = ValidationTools.validateJenaTargetShapes(self.shapes, self.data.getGraph(), workers).getModel()
