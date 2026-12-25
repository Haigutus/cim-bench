"""What the SHACL engines on Apache Jena have in common (Jena SHACL, TopBraid and CimPal)."""

import jpype
import jpype.imports

from shacl_validator import ShaclValidator
from validation import FIELDS


class JenaShacl(ShaclValidator):
    def __init__(self):
        if not jpype.isJVMStarted():
            jpype.startJVM(classpath=["/app/lib/*"], convertStrings=False)

    @classmethod
    def get_tags(cls):
        return ["validator", "java"]

    def load(self, entry):
        from org.apache.jena.riot import RDFDataMgr
        self.data = RDFDataMgr.loadModel(str(entry["data"]))

    def count_triples(self):
        return self.data.size()

    def results(self):
        """Read the results from self.report, a sh:ValidationReport as a Jena model."""
        from org.apache.jena.riot.out import NodeFmtLib
        fields = [self.report.createProperty(f"http://www.w3.org/ns/shacl#{name}") for name in FIELDS]

        def term(statement):
            return "" if statement is None else str(NodeFmtLib.strNT(statement.getObject().asNode()))

        found = self.report.listSubjectsWithProperty(fields[0]).toList()
        return [tuple(term(result.getProperty(field)) for field in fields) for result in found]
