"""fastrdf parser adapter for benchmarking.

fastrdf is an RDF knowledge graph library with a Rust backend. SPARQL results
come back as polars DataFrames. It was called maplib until version 0.29.0.
Repository: https://github.com/DataTreehouse/fastrdf
Documentation: https://datatreehouse.github.io/fastrdf/

License: BUSL-1.1, which is not open source. Use outside production is free, and
that includes evaluation and testing, so also this benchmark.
"""

from fastrdf import Model

from datasets import BASE_IRI, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter


class FastrdfAdapter(SparqlAdapter):
    """Adapter for fastrdf library with Rust backend."""

    def __init__(self):
        self.model = None

    @classmethod
    def get_version(cls) -> str:
        from importlib.metadata import version
        return version("fastrdf")

    @classmethod
    def get_dependencies(cls) -> dict:
        return cls._get_package_dependencies("fastrdf")

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "fastrdf (maplib)"  # the old name, until people know the new one

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#8b4513"  # Saddle brown (Rust color)

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "validator", "query", "sparql", "triplestore", "python", "rust"]

    def load(self, dataset_key: str):
        """Load all files into one model."""
        self.cim_namespace = cim_namespace(dataset_key)
        self.model = Model()
        for path in dataset_files(dataset_key):
            self.model.read(str(path), base_iri=BASE_IRI)
        return self

    def count_rows(self, query):
        return len(self.model.query(query))  # a polars DataFrame

    def export(self, loaded_obj, output_path):
        """Export the model as one RDF/XML file."""
        loaded_obj.model.write(str(output_path), format="rdf/xml")
        return output_path
