"""CimPal of gridDigIt, a tool for CGMES. It validates with the SHACL engine of Apache Jena, on all cores.

Repository: https://github.com/Ch-Ivanov/CimPal
Called in-process through JPype.
"""

from pathlib import Path

from jena_shacl import JenaShacl


class Validator(JenaShacl):
    NOTE = "Jena's engine on all CPU cores"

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
        # Its SHACLValidator does the same, but loads the files in the same call. The default is one
        # worker less, so none in parallel on two cores
        workers = Runtime.getRuntime().availableProcessors()
        self.report = ValidationTools.validateJenaTargetShapes(self.shapes, self.data.getGraph(), workers).getModel()
