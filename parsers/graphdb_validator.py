"""GraphDB of Graphwise (Ontotext), embedded. Its SHACL engine is the ShaclSail of Eclipse RDF4J.

Documentation: https://graphdb.ontotext.com/documentation/10.8/shacl-validation.html
GraphDB 10.8 is the last series with a free license inside (see graphdb_adapter.py).
"""

from graphdb_adapter import GraphDBAdapter
from rdf4j_shacl import Rdf4jShacl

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


class Validator(Rdf4jShacl):
    NOTE = f"{Rdf4jShacl.NOTE}, the free license uses one CPU core"
    KEEPS_RULES = KEEPS_STORE = True  # RDF4J is not faster with it: it needs as long to remove the model before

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

    def connect(self):
        self.store._create_repository(REPO_CONFIG_TTL)
        return self.store.connection

    def read_report(self, error):
        cause = error.getCause()  # GraphDB's exception, around the one of RDF4J
        if not hasattr(cause, "getShaclSailValidationException"):
            raise error
        return cause.getShaclSailValidationException().validationReportAsModel()
