"""Apache Jena parser adapter for benchmarking CGMES files.

This adapter uses Apache Jena (Java RDF library) via JPype to parse CGMES/CIMXML files.
Jena provides robust RDF parsing and SPARQL query capabilities.

Apache Jena: https://jena.apache.org/

This adapter uses JPype to bridge Python and Java (JNI), allowing direct
Java method calls from Python while maintaining single-process execution
for accurate memory measurement via psutil.
"""

import jpype
import jpype.imports

from datasets import BASE_IRI, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class JenaAdapter(SparqlAdapter):
    """Adapter for Apache Jena library using JPype bridge."""

    _jvm_started = False

    def __init__(self):
        self.model = None

        # Start JVM if not already started
        if not JenaAdapter._jvm_started:
            classpath = "/app/lib/*"
            jpype.startJVM(classpath=[classpath], convertStrings=False)
            JenaAdapter._jvm_started = True

    @classmethod
    def get_version(cls) -> str:
        if not jpype.isJVMStarted():
            return "unknown"
        from org.apache.jena.rdf.model import ModelFactory
        v = ModelFactory.class_.getPackage().getImplementationVersion()
        return str(v) if v else "unknown"

    @classmethod
    def get_dependencies(cls) -> dict:
        from importlib.metadata import version
        deps = {"jpype1": version("jpype1")}
        if jpype.isJVMStarted():
            deps["java"] = str(jpype.java.lang.System.getProperty("java.version"))
        return deps

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "Apache Jena"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#d62728"  # Red

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "sparql", "triplestore", "java"]

    def load(self, dataset_key: str):
        """Load all files into one in-memory model."""
        from java.io import FileInputStream
        from org.apache.jena.rdf.model import ModelFactory

        self.cim_namespace = cim_namespace(dataset_key)
        self.model = ModelFactory.createDefaultModel()
        for path in dataset_files(dataset_key):
            reader = self.model.getReader("RDF/XML")
            reader.setProperty("error-mode", "lax")  # the datasets have invalid UUIDs
            stream = FileInputStream(str(path))
            reader.read(self.model, stream, BASE_IRI)
            stream.close()
        return self

    def select(self, query):
        from org.apache.jena.query import QueryExecutionFactory, ResultSetFormatter
        with QueryExecutionFactory.create(query, self.model) as execution:
            return ResultSetFormatter.toList(execution.execSelect())

    def read_value(self, row, variable):
        return str(row.getLiteral(variable).getLexicalForm())

    def get_load_metrics(self, loaded_obj):
        return {"triples": loaded_obj.model.size()}

    def export(self, loaded_obj, output_path):
        """Export the model as one RDF/XML file."""
        from java.io import FileOutputStream
        stream = FileOutputStream(str(output_path))
        loaded_obj.model.write(stream, "RDF/XML")
        stream.close()
        return output_path
