"""What the SHACL engines on Apache Jena have in common (Jena SHACL, TopBraid and CimPal)."""

import jpype
import jpype.imports

from shacl_validator import ShaclValidator
from validation import FIELDS


class JenaShacl(ShaclValidator):
    KEEPS_RULES = True

    def __init__(self):
        if not jpype.isJVMStarted():
            jpype.startJVM(classpath=["/app/lib/*"], convertStrings=False)

    @classmethod
    def get_tags(cls):
        return ["validator", "java"]

    def read(self, path):
        """A file as a Jena model. This store compares values as text and is faster than the default one."""
        from org.apache.jena.graph import GraphMemFactory
        from org.apache.jena.rdf.model import ModelFactory
        from org.apache.jena.riot import RDFDataMgr
        model = ModelFactory.createModelForGraph(GraphMemFactory.createGraphMemIndexedSet())
        RDFDataMgr.read(model, str(path))
        return model

    def load(self, entry):
        self.data = self.read(entry["data"])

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
