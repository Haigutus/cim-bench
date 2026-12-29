"""Eclipse RDF4J, a Java library for RDF. Its SHACL engine is the ShaclSail.

Documentation: https://rdf4j.org/documentation/programming/shacl/
Called in-process through JPype, with the store in memory. GraphDB has an older
version of the same engine (see graphdb_validator.py).
"""

from pathlib import Path

import jpype
import jpype.imports

from rdf4j_shacl import Rdf4jShacl


class Validator(Rdf4jShacl):
    HINTS = ("ParallelValidation", "CacheEnabled")  # Bulk alone switches both off

    def __init__(self):
        if not jpype.isJVMStarted():
            jpype.startJVM(classpath=["/app/lib/*"], convertStrings=False)
        self.connection = None

    def __del__(self):
        if self.connection is not None:
            repository = self.connection.getRepository()
            self.connection.close()
            repository.shutDown()

    @classmethod
    def get_version(cls):
        return next(Path("/app/lib").glob("rdf4j-shacl-*.jar")).stem.removeprefix("rdf4j-shacl-")

    @classmethod
    def get_display_name(cls):
        return "Eclipse RDF4J"

    @classmethod
    def get_color(cls):
        return "#2f6f4f"

    def load(self, entry):
        from org.eclipse.rdf4j.repository.sail import SailRepository
        from org.eclipse.rdf4j.sail.memory import MemoryStore
        from org.eclipse.rdf4j.sail.shacl import ShaclSail
        sail = ShaclSail(MemoryStore())
        sail.setValidationResultsLimitTotal(-1)
        sail.setValidationResultsLimitPerConstraint(-1)
        self.connection = SailRepository(sail).getConnection()
        self.add_data(entry)
