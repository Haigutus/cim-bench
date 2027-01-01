"""OpenCGMES parser adapter for benchmarking CGMES files.

OpenCGMES is a Java-based CGMES parser optimized for large files.
Repository: https://github.com/SOPTIM/OpenCGMES

This adapter uses JPype to bridge Python and Java (JNI), allowing direct
Java method calls from Python while maintaining single-process execution
for accurate memory measurement via psutil.
"""

import jpype
import jpype.imports

from datasets import cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class OpenCGMESAdapter(SparqlAdapter):
    """Adapter for OpenCGMES library using JPype bridge."""

    _jvm_started = False

    def __init__(self):
        self.model = None

        # Start JVM if not already started
        if not OpenCGMESAdapter._jvm_started:
            classpath = "/app/lib/*"
            jpype.startJVM(classpath=[classpath], convertStrings=False)
            OpenCGMESAdapter._jvm_started = True

    @classmethod
    def get_version(cls) -> str:
        if not jpype.isJVMStarted():
            return "unknown"
        from de.soptim.opencgmes.cimxml.parser import CimXmlParser
        v = CimXmlParser.class_.getPackage().getImplementationVersion()
        if v:
            return str(v)
        # Fallback: parse version from JAR filename (SNAPSHOT builds lack manifest version)
        import re
        from java.lang import Thread
        url = str(Thread.currentThread().getContextClassLoader()
                  .getResource("de/soptim/opencgmes/cimxml/parser/CimXmlParser.class"))
        if (m := re.search(r"cimxml-([\d.]+[^/]*?)\.jar", url)):
            return m.group(1)
        return "unknown"

    @classmethod
    def get_dependencies(cls) -> dict:
        from importlib.metadata import version
        deps = {"jpype1": version("jpype1")}
        if jpype.isJVMStarted():
            deps["java"] = str(jpype.java.lang.System.getProperty("java.version"))
            from org.apache.jena.rdf.model import ModelFactory
            v = ModelFactory.class_.getPackage().getImplementationVersion()
            if v:
                deps["jena"] = str(v)
        return deps

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "OpenCGMES"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#e91e63"  # Pink

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "sparql", "triplestore", "java"]

    def load(self, dataset_key: str):
        """Parse every file and join the parts to one graph."""
        from de.soptim.opencgmes.cimxml.parser import CimXmlParser
        from java.nio.file import Paths
        from org.apache.jena.graph.compose import MultiUnion
        from org.apache.jena.rdf.model import ModelFactory

        self.cim_namespace = cim_namespace(dataset_key)
        parser = CimXmlParser()
        # The parser returns one dataset per file. MultiUnion is a view on all of
        # them that shows a triple once, also if it is in several files.
        # (OpenCGMES' own DisjointMultiUnion repeats it: the class of an object
        # is in EQ, SSH and TP, so a query with joins would return extra rows.)
        union = MultiUnion()
        for path in dataset_files(dataset_key):
            union.addGraph(parser.parseCimModel(Paths.get(str(path))).getDefaultGraph())
        self.model = ModelFactory.createModelForGraph(union)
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
        """Export the joined graph as one RDF/XML file."""
        from java.io import FileOutputStream
        stream = FileOutputStream(str(output_path))
        loaded_obj.model.write(stream, "RDF/XML")
        stream.close()
        return output_path
