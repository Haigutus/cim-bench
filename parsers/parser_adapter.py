"""Parser adapter interface for benchmarking."""

from abc import ABC, abstractmethod
from typing import Any, Dict
from pathlib import Path


class IncompleteLoadError(Exception):
    """Raised when a tool cannot load every profile file of a dataset.

    Benchmarks require all available CGMES profiles to be loaded (merged or
    as separate models). The benchmark template turns this into a pytest
    skip so partial loads never produce misleading numbers.
    """


class QueryUnsupported(Exception):
    """Raised by a query method the tool cannot run on this dataset.

    Load (and export) may still be benchmarked; only the affected query test
    is skipped. Use when a query is infeasible rather than unimplemented -
    e.g. a slow in-memory SPARQL engine that cannot finish a join query on a
    million-triple graph in reasonable time.
    """


class ParserAdapter(ABC):
    """
    Adapter interface that each parser must implement for benchmarking.

    This standardizes how benchmarks interact with different parsers,
    eliminating the need for parser-specific benchmark code.
    """

    @classmethod
    def get_version(cls) -> str:
        """Get the library version string."""
        return "unknown"

    @classmethod
    def get_dependencies(cls) -> dict:
        """Get versions of library dependencies (excluding benchmark framework).

        Returns:
            Dict of dependency name → version string.
        """
        return {}

    @staticmethod
    def _get_package_dependencies(package_name: str) -> dict:
        """Get installed versions of a package's dependencies."""
        from importlib.metadata import requires, version
        EXCLUDE = {"pytest", "pytest-benchmark", "psutil"}
        reqs = requires(package_name) or []
        deps = {}
        for req in reqs:
            # Skip extras/conditional deps
            if "; extra ==" in req:
                continue
            name = req.split(";")[0].split("[")[0].split(">")[0].split("<")[0].split("=")[0].split("!")[0].split("~")[0].strip()
            if name in EXCLUDE:
                continue
            try:
                deps[name] = version(name)
            except Exception:
                pass
        return deps

    @classmethod
    def get_tags(cls) -> list:
        """Get capability/language tags for this tool (drives site filtering).

        Vocabulary: parser, serializer, validator, query, powerflow-tool,
        triplestore, typed-model, cli + language (python, java, c++, rust, go, c#).
        """
        return ["parser"]

    @classmethod
    @abstractmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser (e.g., 'PyPowSyBl', 'Triplets')."""
        pass

    @classmethod
    @abstractmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization (e.g., '#3498db')."""
        pass

    # Names in the dataset's "expected" values that this tool counts by another
    # rule, with the reason. The check then only asks that something is there.
    NOT_COMPARABLE: Dict[str, str] = {}

    @abstractmethod
    def load(self, dataset_key: str) -> Any:
        """
        Load every file of the dataset as one model and return the loaded object.

        This call is timed. Get the files from datasets.dataset_files(), which
        are already unpacked, and do nothing here that a user of the tool would
        not do. If the tool needs a schema, read it here in every call, without
        a cache from an earlier one.

        Args:
            dataset_key: Key in DATASETS dict (e.g., "svedala_igm_cgmes_3")

        Returns:
            Loaded parser object (loader, network, etc.)
        """
        pass

    @abstractmethod
    def count_loaded(self, loaded_obj: Any, name: str) -> Any:
        """
        Count what was loaded, so the harness can compare it with the XML.

        Args:
            loaded_obj: Object returned by load()
            name: A class ("Substation") or a property ("SvVoltage.v"). Count
                the distinct objects of the class, subclasses not needed, or
                the objects that have the property, subclasses included.

        Returns:
            The number, or None if the tool's model has no counterpart (the
            name must then be in NOT_COMPARABLE).
        """
        pass

    def get_load_metrics(self, loaded_obj: Any) -> Dict[str, Any]:
        """Extra tool-specific numbers for the report, e.g. {"triples": 95499}."""
        return {}

    def cleanup(self) -> None:
        """Release what load() opened (connections, storage). Not timed."""

    # The four queries. Each call is timed and returns the data of all objects,
    # with every property that the tool has of them, as a list of finished tables:
    # one per class or query that the tool needs. A table is what the tool gives
    # its users: a DataFrame, records, or a complete result in Java, .NET or C++.
    # Not an iterator, and not only a number: work that is left for later is not
    # in the time. A tool that cannot give the data raises QueryUnsupported.

    @abstractmethod
    def get_lines(self, loaded_obj: Any) -> list:
        """Data of all lines."""

    @abstractmethod
    def get_generators(self, loaded_obj: Any) -> list:
        """Data of all synchronous machines."""

    @abstractmethod
    def get_loads(self, loaded_obj: Any) -> list:
        """Data of all loads: EnergyConsumer and its subclasses."""

    @abstractmethod
    def get_substations(self, loaded_obj: Any) -> list:
        """Data of all substations."""

    def get_values(self, table: Any, name: str) -> list:
        """
        One column of a table that a query returned. Not timed: the harness
        uses it to check the result.

        Args:
            table: One of the tables. The default reads a list of dicts
            name: CIM name of the property, e.g. "ACLineSegment.r"

        Returns:
            One value per row, as text or number. None or "" if there is none
        """
        return [row.get(name) for row in table]

    def export(self, loaded_obj: Any, output_path: Path) -> None:
        """
        Export loaded data to file(s).

        Args:
            loaded_obj: Object returned by load()
            output_path: Path to export file (or directory for multiple files)

        Returns:
            None

        Note:
            This method is optional. Parsers that don't support export
            should raise NotImplementedError with a descriptive message.
        """
        raise NotImplementedError(
            f"{self.__class__.__name__} does not support export functionality"
        )
