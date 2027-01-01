"""GridLab GMSS CIM (.NET) parser adapter for benchmarking.

Hosts CoreCLR in-process via pythonnet and drives the real GMSS ingestion
pipeline: each file is loaded through the ABP-registered CimGraphContext
(GMSS's validated document ingestion). The FullModelReader header step is
deliberately not run: it adds nothing the benchmark consumes and its
model-URI validator rejects RealGrid's legacy IDs regardless of
CimUriValidatorOptions.SupportLegacyIds (see PR #16 discussion).

The published GMSS packages ship the document/graph layer (typed equipment
classes are what applications generate with the GMSS code generator), so
queries run SPARQL on the underlying dotNetRDF (VDS.RDF) graphs via the
Leviathan engine - the same query family as the other triplestore tools.

Repository: https://gitlab.com/gms-squared/modules/gridlab.gmss.cim
Requires: GMSS_DLL_DIR pointing at the published DLLs, .NET runtime,
PYTHONNET_RUNTIME=coreclr (set by docker/tools/gmss.dockerfile).
"""

import json
import os
from pathlib import Path

from datasets import cim_namespace, dataset_files
from parser_adapter import QueryUnsupported
from sparql_adapter import SparqlAdapter

# GMSS has no SPARQL engine of its own, so queries run through dotNetRDF's
# in-memory Leviathan engine. It cannot finish the acLineSegments join on a
# million-triple graph in reasonable time, so that query is skipped above this
# size. The load and the other queries are still measured.
JOIN_TRIPLE_LIMIT = 500_000

_clr_initialized = False


def init_clr():
    """Load CoreCLR and the GMSS assemblies (once per process)."""
    global _clr_initialized
    if _clr_initialized:
        return
    from pythonnet import load
    load("coreclr")
    import clr  # noqa: F401
    import System

    # Publish folders mix managed and native DLLs - LoadFrom the managed ones
    dll_dir = Path(os.environ["GMSS_DLL_DIR"])
    for dll in sorted(dll_dir.glob("*.dll")):
        try:
            System.Reflection.Assembly.LoadFrom(str(dll))
        except System.BadImageFormatException:
            pass  # native library, not a CLR assembly

    _clr_initialized = True


def package_version(name):
    """Version of a NuGet package. Its DLL says 10.1.1.0 for every release 10.1.1.x."""
    packages = json.loads((Path(os.environ["GMSS_DLL_DIR"]) / "gmss.deps.json").read_text())["libraries"]
    return next(package.split("/")[1] for package in packages if package.startswith(f"{name}/"))


class GmssAdapter(SparqlAdapter):
    """Adapter for GridLab GMSS CIM via pythonnet."""

    def __init__(self):
        self.graph = None  # VDS.RDF graph with the triples of all files
        self._app = None
        self._init_services()  # not part of the load, like the start of a JVM

    @classmethod
    def get_version(cls) -> str:
        return package_version("GridLab.Gmss.Cim.Domain")

    @classmethod
    def get_dependencies(cls) -> dict:
        init_clr()
        import System
        return {"dotnet": str(System.Environment.Version),
                **{name: package_version(name) for name in ("GridLab.Abp.Rdf", "Volo.Abp.Core", "dotNetRdf.Core")}}

    @classmethod
    def get_display_name(cls) -> str:
        return "GMSS CIM"

    @classmethod
    def get_color(cls) -> str:
        return "#512bd4"  # .NET purple

    @classmethod
    def get_tags(cls):
        return ["parser", "query", "sparql", "c#"]

    def _init_services(self):
        """Bootstrap the ABP module and resolve the GMSS services."""
        init_clr()
        from System import Action
        from Volo.Abp import AbpApplicationFactory, AbpApplicationCreationOptions
        from GridLab.Gmss.Cim import CimDomainModule
        from GridLab.Abp.Rdf.GraphContext import IRdfGraphContext
        from GridLab.Abp.Cim.Configuration import CimUriValidatorOptions
        from Microsoft.Extensions.DependencyInjection import (
            LoggingServiceCollectionExtensions,
            OptionsServiceCollectionExtensions,
            ServiceProviderServiceExtensions,
        )

        # ABP property injection (Logger etc.) requires the Autofac provider;
        # AddLogging supplies the ILoggerFactory it injects
        from Volo.Abp import AbpAutofacAbpApplicationCreationOptionsExtensions

        def set_legacy_ids(o):
            # RealGrid uses legacy "urn:uuid:_..." rdf:IDs that the default
            # strict IEC 61970-552 validator rejects (per the GMSS author)
            o.SupportLegacyIds = True

        def configure(options):
            LoggingServiceCollectionExtensions.AddLogging(options.Services)
            AbpAutofacAbpApplicationCreationOptionsExtensions.UseAutofac(options)
            OptionsServiceCollectionExtensions.Configure[CimUriValidatorOptions](
                options.Services, Action[CimUriValidatorOptions](set_legacy_ids))

        self._app = AbpApplicationFactory.Create[CimDomainModule](
            Action[AbpApplicationCreationOptions](configure)
        )
        self._app.Initialize()
        provider = self._app.ServiceProvider
        self._graph_context = ServiceProviderServiceExtensions.GetRequiredService[IRdfGraphContext](provider)

    def load(self, dataset_key: str):
        """Load all dataset files through the GMSS graph context."""
        self.cim_namespace = cim_namespace(dataset_key)
        from GridLab.Abp.Rdf import RdfFormat
        from System.Threading import CancellationToken
        from VDS.RDF import Graph
        from VDS.RDF.Query import LeviathanQueryProcessor
        from VDS.RDF.Query.Datasets import InMemoryDataset

        token = getattr(CancellationToken, "None")  # "None" is a Python keyword
        # GMSS keeps one graph per file. Merge them: dotNetRDF's view on several
        # graphs repeats a triple that is in more than one of them (the class of
        # a terminal is in EQ, SSH and TP), and joins would return extra rows.
        self.graph = Graph()
        for path in dataset_files(dataset_key):
            self._graph_context.LoadFromFileAsync(
                str(path), RdfFormat.RdfXml, path.stem, token
            ).GetAwaiter().GetResult()
            self.graph.Merge(
                self._graph_context.GetGraphAsync(path.stem, token).GetAwaiter().GetResult())
        self._processor = LeviathanQueryProcessor(InMemoryDataset(self.graph))
        return self

    def select(self, query):
        from VDS.RDF.Parsing import SparqlQueryParser
        return self._processor.ProcessQuery(SparqlQueryParser().ParseFromString(query)).Results

    def read_value(self, row, variable):
        from VDS.RDF import ILiteralNode
        return ILiteralNode(row[variable]).Value

    def get_load_metrics(self, loaded_obj):
        return {"triples": loaded_obj.graph.Triples.Count}

    def get_lines(self, loaded_obj):
        triples = loaded_obj.graph.Triples.Count
        if triples > JOIN_TRIPLE_LIMIT:
            raise QueryUnsupported(
                f"{triples} triples are too many for the lines query in Leviathan (limit: {JOIN_TRIPLE_LIMIT})")
        return super().get_lines(loaded_obj)

    def cleanup(self):
        """Dispose the ABP application between benchmark rounds."""
        if self._app is not None:
            self._app.Dispose()
            self._app = None
