"""Shared base of the tools that answer SPARQL.

Every such tool runs exactly the same queries, so their times compare the
engines and not the wording of a query. A tool only says how to load the
files and how to run a query.
"""

from abc import abstractmethod

from parser_adapter import ParserAdapter
from powsybl_queries import ACLINE_SEGMENTS

LOAD_CLASSES = ("ConformLoad", "NonConformLoad", "EnergyConsumer")


class SparqlAdapter(ParserAdapter):
    """Adapter for a triplestore or an RDF library with a SPARQL engine."""

    cim_namespace = None  # set by load()

    @property
    def prefixes(self):
        return f"PREFIX cim: <{self.cim_namespace}>\n"

    @abstractmethod
    def count_rows(self, query: str) -> int:
        """Run a SELECT query, read every row, and return how many there were."""

    def _count_class(self, class_name):
        return self.count_rows(f"{self.prefixes}SELECT DISTINCT ?s WHERE {{ ?s a cim:{class_name} }}")

    def count_loaded(self, loaded_obj, name):
        if "." not in name:
            return loaded_obj._count_class(name)
        return loaded_obj.count_rows(
            f"{loaded_obj.prefixes}SELECT DISTINCT ?s WHERE {{ ?s cim:{name} ?value }}")

    def get_lines_count(self, loaded_obj):
        """All lines with both terminals: PowSyBl's acLineSegments query."""
        return loaded_obj.count_rows(loaded_obj.prefixes + ACLINE_SEGMENTS)

    def get_generators_count(self, loaded_obj):
        return loaded_obj._count_class("SynchronousMachine")

    def get_loads_count(self, loaded_obj):
        return sum(loaded_obj._count_class(name) for name in LOAD_CLASSES)

    def get_substations_count(self, loaded_obj):
        return loaded_obj._count_class("Substation")
