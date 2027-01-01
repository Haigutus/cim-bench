"""RDFlib parser adapter for benchmarking.

RDFlib is a Python library for working with RDF (Resource Description Framework).
Uses Oxigraph store for high-performance in-memory SPARQL queries.
Repository: https://github.com/RDFLib/rdflib
Documentation: https://rdflib.readthedocs.io/
"""

from rdflib import Graph

from datasets import BASE_IRI, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class RDFlibAdapter(SparqlAdapter):
    """Adapter for RDFlib library with Oxigraph store."""

    def __init__(self):
        self.graph = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("rdflib")

    @classmethod
    def get_dependencies(cls) -> dict:
        from importlib.metadata import version
        return {name: version(name) for name in ("oxrdflib", "pyoxigraph")}

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "RDFlib"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#f1c40f"  # Yellow

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "sparql", "triplestore", "python"]

    def load(self, dataset_key: str):
        """Load all files into one graph on the Oxigraph store."""
        self.cim_namespace = cim_namespace(dataset_key)
        self.graph = Graph(store="Oxigraph")
        for path in dataset_files(dataset_key):
            # One base IRI for all files: rdf:ID="_x" in one file and
            # rdf:about="#_x" in the next are then the same object
            self.graph.parse(path, publicID=BASE_IRI)
        return self

    def select(self, query):
        return list(self.graph.query(query))

    def read_value(self, row, variable):
        return str(row[variable])

    def get_load_metrics(self, loaded_obj):
        return {"triples": len(loaded_obj.graph)}

    def export(self, loaded_obj, output_path):
        """Export the graph as one RDF/XML file."""
        loaded_obj.graph.serialize(destination=str(output_path), format="xml")
        return output_path
