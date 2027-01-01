"""rudof parser adapter for benchmarking.

rudof is a library in Rust for RDF data and shapes (SHACL and ShEx), with a
reader and a writer for RDF/XML and a SPARQL engine. Used through its Python
package pyrudof. Its SHACL engine is in rudof_validator.py.
Repository: https://github.com/rudof-project/rudof
"""

from pyrudof import RDFFormat, ReaderMode, ResultDataFormat, Rudof, RudofConfig

from datasets import BASE_IRI, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class RudofAdapter(SparqlAdapter):
    """Adapter for rudof."""

    def __init__(self):
        self.rudof = None

    @classmethod
    def get_version(cls):
        from importlib.metadata import version
        return version("pyrudof")

    @classmethod
    def get_display_name(cls):
        return "rudof"

    @classmethod
    def get_color(cls):
        return "#7f7f7f"  # Tab10 gray, as in rudof_validator.py

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "sparql", "python", "rust"]

    def load(self, dataset_key):
        """Load all files into one graph."""
        self.cim_namespace = cim_namespace(dataset_key)
        self.rudof = Rudof(RudofConfig())
        for path in dataset_files(dataset_key):
            # rudof 0.3.57 does not use the argument "base" for RDF/XML, only xml:base in the text
            text = path.read_text(encoding="utf-8").replace("<rdf:RDF", f'<rdf:RDF xml:base="{BASE_IRI}"', 1)
            # Strict: stop at an error, do not skip what follows it
            self.rudof.read_data(text, format=RDFFormat.RdfXml, reader_mode=ReaderMode.Strict, merge=True)
        return self

    def select(self, query):
        self.rudof.read_query(query)
        return self.rudof.run_query().to_python()  # a dict per row

    def read_value(self, row, variable):
        return row["?" + variable].strip('"')  # a literal is written as in Turtle

    def get_load_metrics(self, loaded_obj):
        return {"triples": sum(1 for _ in loaded_obj.rudof.triples())}

    def export(self, loaded_obj, output_path):
        """Export the graph as one RDF/XML file."""
        output_path.write_text(loaded_obj.rudof.serialize_data(format=ResultDataFormat.RdfXml), encoding="utf-8")
        return output_path
