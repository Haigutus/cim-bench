"""Ontotext GraphDB parser adapter for benchmarking CGMES files.

GraphDB is an enterprise RDF database. This adapter embeds it in-process via
the graphdb-runtime library and the RDF4J API (no server). GraphDB 10.8.x is
the last series whose runtime jar bundles a free GRAPHDB_LITE license
(licensed for 1 CPU core); 11.x needs a license file, also for the free edition. Ruleset "empty" disables
inference so load times measure parsing+indexing only.
Documentation: https://graphdb.ontotext.com/documentation/

This adapter uses JPype to bridge Python and Java (JNI), allowing direct
Java method calls from Python while maintaining single-process execution
for accurate memory measurement via psutil.

Note: unlike the in-memory competitors, GraphDB is a persistent store -
load times include writing its storage folder to disk.
"""

import glob
import re
import tempfile
from pathlib import Path

import jpype
import jpype.imports

from rdf4j_adapter import Rdf4jAdapter

REPO_ID = "cim-bench"

REPO_CONFIG_TTL = """
@prefix rep: <http://www.openrdf.org/config/repository#> .
@prefix sr: <http://www.openrdf.org/config/repository/sail#> .
@prefix sail: <http://www.openrdf.org/config/sail#> .
@prefix graphdb: <http://www.ontotext.com/config/graphdb#> .

[] a rep:Repository ;
    rep:repositoryID "cim-bench" ;
    rep:repositoryImpl [
        rep:repositoryType "graphdb:SailRepository" ;
        sr:sailImpl [
            sail:sailType "graphdb:Sail" ;
            graphdb:ruleset "empty"
        ]
    ] .
"""


class GraphDBAdapter(Rdf4jAdapter):
    """Adapter for embedded Ontotext GraphDB: loads, queries and exports as RDF4J does."""

    _jvm_started = False

    def __init__(self):
        self.manager = None
        self.connection = None
        self.work_dir = None

        # Start JVM if not already started
        if not GraphDBAdapter._jvm_started:
            classpath = "/app/lib/*"
            # Quiet logback's DEBUG default (it dumps the license on every load)
            jvm_args = (["-Dlogback.configurationFile=/app/logback.xml"]
                        if Path("/app/logback.xml").exists() else [])
            # It stops when less than about 5 % of the disk is free. A benchmark needs some 100 MB, so 1 % is enough
            jvm_args.append("-Dgraphdb.health.minimal.free.storage.fatal=1")
            jpype.startJVM(*jvm_args, classpath=[classpath], convertStrings=False)
            GraphDBAdapter._jvm_started = True

    @classmethod
    def get_version(cls) -> str:
        jars = glob.glob("/app/lib/graphdb-runtime-*.jar")
        if jars and (m := re.search(r"graphdb-runtime-(.+)\.jar", jars[0])):
            return m.group(1)
        return "unknown"

    @classmethod
    def get_display_name(cls) -> str:
        return "GraphDB"

    @classmethod
    def get_color(cls) -> str:
        return "#2c3e50"  # Navy

    def _create_repository(self, config=REPO_CONFIG_TTL):
        """Create a fresh embedded GraphDB repository in a temp directory."""
        from org.eclipse.rdf4j.repository.manager import LocalRepositoryManager
        from org.eclipse.rdf4j.repository.config import RepositoryConfig, RepositoryConfigSchema
        from org.eclipse.rdf4j.rio import Rio, RDFFormat
        from org.eclipse.rdf4j.model.util import Models
        from java.io import File, StringReader

        self.work_dir = tempfile.TemporaryDirectory()

        self.manager = LocalRepositoryManager(File(self.work_dir.name))
        self.manager.init()

        model = Rio.parse(StringReader(config), "", RDFFormat.TURTLE)
        repo_node = Models.subject(
            model.filter(None, RepositoryConfigSchema.REPOSITORYID, None)).get()
        self.manager.addRepositoryConfig(RepositoryConfig.create(model, repo_node))

        self.connection = self.manager.getRepository(REPO_ID).getConnection()

    def cleanup(self):
        """Close the repository and remove its storage directory."""
        if self.manager:
            self.connection.close()
            self.manager.shutDown()
            self.work_dir.cleanup()
            self.manager = None
