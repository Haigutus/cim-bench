"""Eclipse RDF4J parser adapter for benchmarking.

RDF4J is a Java library for RDF with its own triplestores, called in-process
through JPype. Used here with the store in memory. GraphDB has the same
interface, so its adapter extends this one. PowSyBl CGMES uses an older RDF4J
inside. The SHACL engine of RDF4J is in rdf4j_validator.py.
Repository: https://github.com/eclipse-rdf4j/rdf4j
Documentation: https://rdf4j.org/documentation/
"""

from pathlib import Path

import jpype
import jpype.imports

from datasets import BASE_IRI, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class Rdf4jAdapter(SparqlAdapter):
    """Adapter for the in-memory store of RDF4J."""

    def __init__(self):
        self.connection = None
        if not jpype.isJVMStarted():
            jpype.startJVM(classpath=["/app/lib/*"], convertStrings=False)

    @classmethod
    def get_version(cls):
        return next(Path("/app/lib").glob("rdf4j-sail-memory-*.jar")).stem.removeprefix("rdf4j-sail-memory-")

    @classmethod
    def get_dependencies(cls):
        from importlib.metadata import version
        return {"jpype1": version("jpype1"),
                "java": str(jpype.java.lang.System.getProperty("java.version"))}

    @classmethod
    def get_display_name(cls):
        return "Eclipse RDF4J"

    @classmethod
    def get_color(cls):
        return "#2f6f4f"  # Dark green, as in rdf4j_validator.py

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "sparql", "triplestore", "java"]

    def _create_repository(self):
        """Open self.connection to a new, empty store."""
        from org.eclipse.rdf4j.common.transaction import IsolationLevels
        from org.eclipse.rdf4j.repository.sail import SailRepository
        from org.eclipse.rdf4j.sail.memory import MemoryStore
        self.connection = SailRepository(MemoryStore()).getConnection()
        # For loading in bulk, as PowSyBl does it: nobody else uses the store
        self.connection.setIsolationLevel(IsolationLevels.NONE)

    def cleanup(self):
        if self.connection:
            self.connection.close()
            self.connection.getRepository().shutDown()
            self.connection = None

    def load(self, dataset_key):
        """Load all files into one new store."""
        from java.io import File
        from org.eclipse.rdf4j.rio import RDFFormat

        self.cim_namespace = cim_namespace(dataset_key)
        self._create_repository()
        for path in dataset_files(dataset_key):
            self.connection.add(File(str(path)), BASE_IRI, RDFFormat.RDFXML)
        return self

    def select(self, query):
        from org.eclipse.rdf4j.query import QueryResults
        return QueryResults.asList(self.connection.prepareTupleQuery(query).evaluate())

    def read_value(self, row, variable):
        return str(row.getValue(variable).stringValue())

    def get_load_metrics(self, loaded_obj):
        return {"triples": int(loaded_obj.connection.size())}

    def export(self, loaded_obj, output_path):
        """Export the store as one RDF/XML file."""
        from java.io import FileOutputStream
        from org.eclipse.rdf4j.rio import RDFFormat, Rio

        stream = FileOutputStream(str(output_path))
        loaded_obj.connection.export(Rio.createWriter(RDFFormat.RDFXML, stream))
        stream.close()
        return output_path
