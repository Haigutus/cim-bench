"""Shared base of the tools that answer SPARQL.

Every such tool runs exactly the same queries, so their times compare the
engines and not the wording of a query. A tool only says how to load the
files and how to run a query.
"""

from abc import abstractmethod

from parser_adapter import ParserAdapter
from powsybl_queries import LINES, LOADS, SUBSTATIONS, generator_queries


class SparqlAdapter(ParserAdapter):
    """Adapter for a triplestore or an RDF library with a SPARQL engine."""

    cim_namespace = None  # set by load()

    @property
    def prefixes(self):
        return f"PREFIX cim: <{self.cim_namespace}>\n"

    @abstractmethod
    def count_rows(self, query: str) -> int:
        """Run a SELECT query, read every row, and return how many there were."""

    def _run(self, *queries):
        """Number of rows of all queries together."""
        return sum(self.count_rows(self.prefixes + query) for query in queries)

    def count_loaded(self, loaded_obj, name):
        pattern = f"cim:{name} ?value" if "." in name else f"a cim:{name}"
        return loaded_obj._run(f"SELECT DISTINCT ?s WHERE {{ ?s {pattern} }}")

    def get_lines_count(self, loaded_obj):
        return loaded_obj._run(LINES)

    def get_generators_count(self, loaded_obj):
        return loaded_obj._run(*generator_queries(loaded_obj.cim_namespace))

    def get_loads_count(self, loaded_obj):
        return loaded_obj._run(LOADS)

    def get_substations_count(self, loaded_obj):
        return loaded_obj._run(SUBSTATIONS)
