"""What the two SHACL engines with the ShaclSail of Eclipse RDF4J have in common (RDF4J and GraphDB)."""

from abc import abstractmethod

import jpype

from shacl_validator import ShaclValidator
from validation import FIELDS

SH = "http://www.w3.org/ns/shacl#"
SHAPE_GRAPH = "http://rdf4j.org/schema/rdf4j#SHACLShapeGraph"
# RDF4J takes a node shape with one of these for a shape of two types and rejects it.
# They are only for people, a validation does not use them.
ANNOTATIONS = ("name", "description", "group", "order")


def iri(text):
    from org.eclipse.rdf4j.model.impl import SimpleValueFactory
    return SimpleValueFactory.getInstance().createIRI(text)


class Rdf4jShacl(ShaclValidator):
    NOTE = "reports equal results once"
    HINTS = ()  # names of the PerformanceHint to validate with
    KEEPS_RULES = True
    connection = None

    @abstractmethod
    def connect(self):
        """Make an empty store with a ShaclSail. Returns: a connection to it."""

    @classmethod
    def get_tags(cls):
        return ["validator", "query", "triplestore", "java"]

    def begin(self):
        """Begin a transaction without a validation, which would otherwise be part of the commit."""
        from org.eclipse.rdf4j.sail.shacl import ShaclSail
        self.connection.begin(ShaclSail.TransactionSettings.ValidationApproach.Disabled)

    def load(self, entry):
        """Load the data. In a store with the model before, it replaces that one and the shapes stay."""
        from java.io import File
        from org.eclipse.rdf4j.model import Resource
        from org.eclipse.rdf4j.rio import RDFFormat
        new = self.connection is None
        if new:
            self.connection = self.connect()
        self.begin()
        if not new:
            self.connection.clear(jpype.JArray(Resource)([None]))  # the graph without a name
        self.connection.add(File(str(entry["data"])), RDFFormat.NQUADS)
        self.connection.commit()

    def compile(self, entry):
        from java.io import FileInputStream
        from org.eclipse.rdf4j.model.vocabulary import RDF
        from org.eclipse.rdf4j.rio import RDFFormat, Rio
        shapes = Rio.parse(FileInputStream(str(entry["shapes"])), RDFFormat.NTRIPLES)
        node_shapes = shapes.filter(None, RDF.TYPE, iri(SH + "NodeShape")).subjects()
        for name in ANNOTATIONS:
            for statement in list(shapes.filter(None, iri(SH + name), None)):
                if node_shapes.contains(statement.getSubject()):
                    shapes.remove(statement)
        self.begin()
        self.connection.add(shapes, iri(SHAPE_GRAPH))
        self.connection.commit()

    def validate(self):
        from org.eclipse.rdf4j.sail.shacl import ShaclSail
        settings = ShaclSail.TransactionSettings
        self.report = None
        self.connection.begin(settings.ValidationApproach.Bulk,
                              *(getattr(settings.PerformanceHint, name) for name in self.HINTS))
        try:
            self.connection.commit()
        except jpype.JException as error:
            self.connection.rollback()  # an open transaction blocks the shutdown
            self.report = self.read_report(error)

    def read_report(self, error):
        """The sh:ValidationReport in the exception for data with violations. Raises any other error."""
        cause = error.getCause()
        if not hasattr(cause, "validationReportAsModel"):
            raise error
        return cause.validationReportAsModel()

    def count_triples(self):
        result = self.connection.prepareTupleQuery("SELECT (COUNT(*) AS ?n) WHERE { ?s ?p ?o }").evaluate()
        try:
            return int(result.next().getValue("n").intValue())
        finally:
            result.close()

    def results(self):
        from org.eclipse.rdf4j.rio.helpers import NTriplesUtil
        if self.report is None:
            return []
        fields = [iri(SH + name) for name in FIELDS]

        def term(result, field):
            values = list(self.report.filter(result, field, None).objects())
            return str(NTriplesUtil.toNTriplesString(values[0])) if values else ""

        return [tuple(term(result, field) for field in fields)
                for result in self.report.filter(None, fields[0], None).subjects()]
