"""fastrdf parser adapter for benchmarking.

fastrdf is an RDF knowledge graph library with a Rust backend. SPARQL results
come back as polars DataFrames. It was called maplib until version 0.29.0.
Repository: https://github.com/DataTreehouse/fastrdf
Documentation: https://datatreehouse.github.io/fastrdf/

License: BUSL-1.1, which is not open source. Use outside production is free, and
that includes evaluation and testing, so also this benchmark.
"""

from pathlib import Path

from fastrdf import Model

from datasets import BASE_IRI, DATASETS, cim_namespace, dataset_files
from sparql_adapter import SparqlAdapter

_SHAPES = Path(__file__).parent.parent / "data" / "shapes"
RDFS_FILES = {
    "3.0": str(_SHAPES / "cgmes-3.0/CGMES/RDFS/61970-600-2_{}-AP-Voc-RDFS2020.rdf"),
    "2.4.15": str(_SHAPES / "cgmes-2.4.15/CGMES/Original/RDFS/{}RDFSAugmented-v2_4_15-4Sep2020.rdf"),
}

# exported file -> ENTSO-E's definitions (RDFS) of what belongs in it
EXPORT_PROFILES = {
    "3.0": {
        "EQ": ["Equipment", "Operation", "ShortCircuit", "EquipmentBoundary"],
        "SSH": ["SteadyStateHypothesis"],
        "TP": ["Topology"],
        "SV": ["StateVariables"],
    },
    "2.4.15": {
        "EQ": ["EquipmentProfileCoreOperationShortCircuit"],
        "SSH": ["SteadyStateHypothesisProfile"],
        "TP": ["TopologyProfile"],
        "SV": ["StateVariableProfile"],
    },
}


class FastrdfAdapter(SparqlAdapter):
    """Adapter for fastrdf library with Rust backend."""

    def __init__(self):
        self.model = None
        self.cgmes_version = None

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
        self.cgmes_version = DATASETS[dataset_key]["_metadata"]["cgmes_version"]
        self.model = Model()
        for path in dataset_files(dataset_key):
            self.model.read(str(path), base_iri=BASE_IRI)
        return self

    def select(self, query):
        return self.model.query(query)  # a polars DataFrame

    def get_values(self, table, name):
        return table[name.split(".")[-1]].to_list()

    def export(self, loaded_obj, output_path):
        """Export one CIM XML file per profile.

        The definitions of the profiles are read in every export, as triplets
        does with its schema. fastrdf warns about the data that it leaves out
        of a file: that data belongs in the file of another profile.
        """
        model, version = loaded_obj.model, loaded_obj.cgmes_version
        for profile, names in EXPORT_PROFILES[version].items():
            graph = f"urn:profile:{profile}"
            model.drop_graphs([graph])
            model.read([RDFS_FILES[version].format(name) for name in names],
                       format="rdf/xml", graph=graph)
            model.write_cim_xml(str(output_path.parent / f"{profile}.xml"), profile_graph=graph)
        return output_path
