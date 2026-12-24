"""Interface of the engines in the SHACL benchmark.

One instance validates one manifest entry once: load, compile, validate. The
harness times these three steps and then compares count_triples() and results()
with the manifest, so an engine that saw less data or fewer rules is noticed.
"""

from abc import ABC, abstractmethod


class ShaclValidator(ABC):
    # Fields of a result (validation.FIELDS) that the engine does not report
    NOT_REPORTED = ()

    @classmethod
    @abstractmethod
    def get_version(cls) -> str:
        """Version of the engine."""

    @classmethod
    @abstractmethod
    def get_display_name(cls) -> str:
        """Name for tables and graphs."""

    @classmethod
    @abstractmethod
    def get_color(cls) -> str:
        """Hex color for graphs."""

    @classmethod
    @abstractmethod
    def get_tags(cls) -> list:
        """Capability and language tags."""

    @abstractmethod
    def load(self, entry):
        """Load entry["data"] (N-Quads), or entry["files"] if the tool reads CIM XML."""

    @abstractmethod
    def compile(self, entry):
        """Load entry["shapes"] and make them ready to use, as far as the engine can."""

    @abstractmethod
    def validate(self):
        """Validate. All results must exist when this returns."""

    @abstractmethod
    def count_triples(self):
        """Number of triples in the loaded data graph."""

    @abstractmethod
    def results(self):
        """Every result as a tuple in the order of validation.FIELDS: N-Triples terms, or ""."""
