"""GraphDB of Graphwise (Ontotext), embedded. Its SHACL engine is the ShaclSail of Eclipse RDF4J.

Documentation: https://graphdb.ontotext.com/documentation/10.8/shacl-validation.html
GraphDB 10.8 is the last series with a free license inside (see graphdb_adapter.py).
"""

import jpype

from graphdb_adapter import GraphDBAdapter
from shacl_validator import ShaclValidator
from validation import FIELDS

SH = "http://www.w3.org/ns/shacl#"
SHAPE_GRAPH = "http://rdf4j.org/schema/rdf4j#SHACLShapeGraph"
# RDF4J takes a node shape with one of these for a shape of two types and rejects it.
# They are only for people, a validation does not use them.
ANNOTATIONS = ("name", "description", "group", "order")

REPO_CONFIG_TTL = """
@prefix rep: <http://www.openrdf.org/config/repository#> .
@prefix sr: <http://www.openrdf.org/config/repository/sail#> .
@prefix sail: <http://www.openrdf.org/config/sail#> .
@prefix shacl: <http://rdf4j.org/config/sail/shacl#> .
@prefix graphdb: <http://www.ontotext.com/config/graphdb#> .

[] a rep:Repository ;
    rep:repositoryID "cim-bench" ;
    rep:repositoryImpl [
        rep:repositoryType "graphdb:SailRepository" ;
        sr:sailImpl [
            sail:sailType "rdf4j:ShaclSail" ;
            shacl:validationResultsLimitTotal -1 ;
            shacl:validationResultsLimitPerConstraint -1 ;
            sail:delegate [ sail:sailType "graphdb:Sail" ; graphdb:ruleset "empty" ]
        ]
    ] .
"""


class Validator(ShaclValidator):
    NOTE = "the free license uses one CPU core"

    def __init__(self):
        self.store = GraphDBAdapter()

    def __del__(self):
        self.store.cleanup()

    @classmethod
    def get_version(cls):
        return GraphDBAdapter.get_version()

    @classmethod
    def get_display_name(cls):
        return "GraphDB"

    @classmethod
    def get_color(cls):
        return GraphDBAdapter.get_color()

    @classmethod
    def get_tags(cls):
        return ["validator", "query", "triplestore", "java"]

    def add(self, *what):
        """Add without a validation, which would otherwise be part of the commit."""
        from org.eclipse.rdf4j.sail.shacl import ShaclSail
        self.connection.begin(ShaclSail.TransactionSettings.ValidationApproach.Disabled)
        self.connection.add(*what)
        self.connection.commit()

    def load(self, entry):
        from java.io import File
        from org.eclipse.rdf4j.rio import RDFFormat
        self.store._create_repository(REPO_CONFIG_TTL)
        self.connection = self.store.connection
        self.add(File(str(entry["data"])), RDFFormat.NQUADS)

    def compile(self, entry):
        from java.io import FileInputStream
        from org.eclipse.rdf4j.model.impl import SimpleValueFactory
        from org.eclipse.rdf4j.model.vocabulary import RDF
        from org.eclipse.rdf4j.rio import RDFFormat, Rio
        iri = SimpleValueFactory.getInstance().createIRI
        shapes = Rio.parse(FileInputStream(str(entry["shapes"])), RDFFormat.NTRIPLES)
        node_shapes = shapes.filter(None, RDF.TYPE, iri(SH + "NodeShape")).subjects()
        for name in ANNOTATIONS:
            for statement in list(shapes.filter(None, iri(SH + name), None)):
                if node_shapes.contains(statement.getSubject()):
                    shapes.remove(statement)
        self.add(shapes, iri(SHAPE_GRAPH))

    def validate(self):
        from org.eclipse.rdf4j.sail.shacl import ShaclSail
        self.report = None
        self.connection.begin(ShaclSail.TransactionSettings.ValidationApproach.Bulk)
        try:
            self.connection.commit()
        except jpype.JException as error:
            self.connection.rollback()  # an open transaction blocks the shutdown
            cause = error.getCause()  # GraphDB's exception, around the one of RDF4J
            if not hasattr(cause, "getShaclSailValidationException"):
                raise
            self.report = cause.getShaclSailValidationException().validationReportAsModel()

    def count_triples(self):
        return self.store.count_rows("SELECT ?s ?p ?o WHERE { ?s ?p ?o }")

    def results(self):
        from org.eclipse.rdf4j.model.impl import SimpleValueFactory
        from org.eclipse.rdf4j.rio.helpers import NTriplesUtil
        if self.report is None:
            return []
        fields = [SimpleValueFactory.getInstance().createIRI(SH + name) for name in FIELDS]

        def term(result, field):
            values = list(self.report.filter(result, field, None).objects())
            return str(NTriplesUtil.toNTriplesString(values[0])) if values else ""

        return [tuple(term(result, field) for field in fields)
                for result in self.report.filter(None, fields[0], None).subjects()]
