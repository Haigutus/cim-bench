"""Interface of the engines in the SHACL benchmark.

One instance validates one manifest entry once: load, compile, validate. The
harness times these three steps, and then calls check_loaded() and compares
results() with the manifest, so an engine that saw less data or fewer rules is noticed.
"""

from abc import ABC, abstractmethod


class ShaclValidator(ABC):
    # What load() reads: "N-Quads" (written by triplets) or "CIM XML"
    INPUT = "N-Quads"
    # What a reader must know to compare the times, shown in the reports
    NOTE = ""
    # Fields of a result (validation.FIELDS) that the engine does not report
    NOT_REPORTED = ()
    # True if load() can replace the model and validate() follow, without compile() again
    KEEPS_RULES = False
    # True if it keeps the rules in the store of the data. That store already knows the values of a repeated model
    KEEPS_STORE = False
    # convert(entry, target): write the CIM XML files as N-Quads. Only for the tool that prepares the data
    convert = None
    # CGMES versions whose official shapes the engine can use
    CGMES_VERSIONS = ("2.4.15", "3.0")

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

    def count_triples(self):
        """Number of triples in the loaded data graph."""
        raise NotImplementedError("needed, unless the engine has its own check_loaded()")

    def skipped_rules(self):
        """Number of rules that the engine says it did not run in the last validation."""
        return 0

    def check_loaded(self, entry):
        """Raise ValueError if the engine did not load exactly the data of the entry."""
        if (triples := self.count_triples()) != entry["triples"]:
            raise ValueError(f"{triples} triples loaded, expected {entry['triples']}")

    @abstractmethod
    def results(self):
        """Every result as a tuple in the order of validation.FIELDS: N-Triples terms, or ""."""
