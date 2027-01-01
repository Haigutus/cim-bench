"""PowSyBL CGMES Model adapter for benchmarking CGMES files.

PowSyBL is a Java framework for power system analysis with a dedicated
CGMES model component that loads CIM/XML into an RDF4J in-memory triplestore.
Repository: https://github.com/powsybl/powsybl-core

This adapter uses JPype to bridge Python and Java (JNI), allowing direct
Java method calls from Python while maintaining single-process execution
for accurate memory measurement via psutil.
"""

import jpype
import jpype.imports

from datasets import cim_namespace, dataset_dir
from sparql_adapter import SparqlAdapter


class PowsyblCgmesAdapter(SparqlAdapter):
    """Adapter for PowSyBL CGMES Model library using JPype bridge."""

    _jvm_started = False

    def __init__(self):
        self.model = None

        # Start JVM if not already started
        if not PowsyblCgmesAdapter._jvm_started:
            classpath = "/app/lib/*"
            jpype.startJVM(classpath=[classpath], convertStrings=False)
            PowsyblCgmesAdapter._jvm_started = True

    @classmethod
    def get_version(cls) -> str:
        if not jpype.isJVMStarted():
            return "unknown"
        from com.powsybl.cgmes.model import CgmesModel
        v = CgmesModel.class_.getPackage().getImplementationVersion()
        if v:
            return str(v)
        # Fallback: parse version from JAR filename
        import re
        from java.lang import Thread
        url = str(Thread.currentThread().getContextClassLoader()
                  .getResource("com/powsybl/cgmes/model/CgmesModel.class"))
        if (m := re.search(r"powsybl-cgmes-model-([\d.]+[^/]*?)\.jar", url)):
            return m.group(1)
        return "unknown"

    @classmethod
    def get_dependencies(cls) -> dict:
        from importlib.metadata import version
        deps = {"jpype1": version("jpype1")}
        if jpype.isJVMStarted():
            deps["java"] = str(jpype.java.lang.System.getProperty("java.version"))
        return deps

    @classmethod
    def get_display_name(cls) -> str:
        """Get the display name for this parser."""
        return "PowSyBL CGMES"

    @classmethod
    def get_color(cls) -> str:
        """Get the color hex code for graph visualization."""
        return "#17a2b8"  # Teal (distinct from PyPowSyBl orange)

    @classmethod
    def get_tags(cls):
        return ["parser", "serializer", "query", "sparql", "triplestore", "java"]

    def load(self, dataset_key: str):
        """Load all files into the CGMES model's triplestore."""
        from com.powsybl.cgmes.model import CgmesModelFactory
        from com.powsybl.commons.datasource import DirectoryDataSource
        from java.nio.file import Paths

        self.cim_namespace = cim_namespace(dataset_key)
        datasource = DirectoryDataSource(Paths.get(str(dataset_dir(dataset_key))), "")
        self.model = CgmesModelFactory.create(datasource)
        return self

    @property
    def prefixes(self):
        """None: PowSyBl adds its own prefixes, and defining cim: twice is an error."""
        return ""

    def select(self, query):
        return self.model.tripleStore().query(query)

    def read_value(self, row, variable):
        return str(row.get(variable))

    def export(self, loaded_obj, output_path):
        """Export the model to one CIM XML file per profile."""
        from com.powsybl.commons.datasource import DirectoryDataSource
        from java.nio.file import Paths
        loaded_obj.model.write(DirectoryDataSource(Paths.get(str(output_path.parent)), "export"))
        return output_path
