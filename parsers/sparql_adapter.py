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
    def select(self, query: str):
        """Run a SELECT query and return all rows, in a table that is complete and has a len()."""

    def read_value(self, row, variable: str):
        """Value of a variable in a row of select(), as text. Not timed."""
        return row[variable]

    def get_values(self, table, name):
        variable = name.split(".")[-1]  # PowSyBl's queries name a variable after its property
        return [self.read_value(row, variable) for row in table]

    def _select(self, *queries):
        return [self.select(self.prefixes + query) for query in queries]

    def count_loaded(self, loaded_obj, name):
        pattern = f"cim:{name} ?value" if "." in name else f"a cim:{name}"
        return len(loaded_obj._select(f"SELECT DISTINCT ?s WHERE {{ ?s {pattern} }}")[0])

    def get_lines(self, loaded_obj):
        return loaded_obj._select(LINES)

    def get_generators(self, loaded_obj):
        return loaded_obj._select(*generator_queries(loaded_obj.cim_namespace))

    def get_loads(self, loaded_obj):
        return loaded_obj._select(LOADS)

    def get_substations(self, loaded_obj):
        return loaded_obj._select(SUBSTATIONS)
