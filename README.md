# cim-bench

Performance benchmarking suite for CIM (Common Information Model) parsers and serializers.
Measures load time, memory usage, query, and export performance of tools parsing
CGMES (Common Grid Model Exchange Standard) XML/RDF files, each in its own container.

## Results

**All numbers are generated from benchmark runs — nothing below is maintained by hand.**

- 📊 **[Interactive results site](https://haigutus.github.io/cim-bench/)** — sortable/filterable tables with versions and tags, all graphs
- 📄 [Comparison summary](results-docker/comparison_summary.md) — generated markdown tables
- 📁 [Detailed per-tool reports](results-docker/) — `*_benchmark_report.md` per tool and dataset
- 📈 [All graphs](results-docker/graphs/) — SVG charts, regenerated on every run

![Import Performance](results-docker/graphs/import_comparison.svg)
![Memory Usage](results-docker/graphs/memory_comparison.svg)
![Export Performance](results-docker/graphs/export_comparison.svg)
![SHACL Validation](results-docker/graphs/validation_scenarios.svg)
![SHACL Validation With More Cores](results-docker/graphs/validation_scaling_svedala_whole_model.svg)
![SHACL Validation With More Cores and a Larger Model](results-docker/graphs/validation_cores_and_size.svg)

### What each test measures

| Test | Goal: the question of a user | What is timed | What is checked afterwards, not timed |
|---|---|---|---|
| **Load** | How long until the whole model is ready? | Reading all files of the dataset into one model, from plain XML files on disk. If the tool needs a schema, reading that too | One value per source file is counted and compared with the XML. A tool that misses something gets no times at all |
| **Memory** | How much memory does the model need? | Not a time. A new process does one load: its memory after the load, and the highest during it | |
| **Queries**: lines, generators, loads, substations | How fast do I get the data out of the model, for an analysis or to build a network? | Getting the data of all objects, with every property that the tool has of them, as a finished table in the form that the tool gives its users: a DataFrame, records or the rows of a SPARQL query. Counting the objects is not enough | The number of rows with a name, the sum of `r` of all lines, and the sum of `ratedS` of all generators. With a wrong result there is no time |
| **Export** | How long does it take to write the model as CIM? | Writing the whole model to plain XML files | The values of the load check and the enumeration values, counted in the written files. A difference is shown with a star |
| **SHACL: all entries** | How fast does an engine validate each model, and does it find the right violations? | Loading the data, loading the shapes, validating. Each step is shown | All results are compared with the expected ones. A difference is shown next to the time |
| **SHACL: one-off** | I have a model, when do I have the results? | A new process, from its start to the results | The results, as above |
| **SHACL: service** | A system validates models all day. How long does the next one take? | Loading and validating a new model in a warm process that keeps the rules | The results, as above |
| **SHACL: more cores** | Do more cores help? | The service with 2, 4 and 8 cores | The results, as above |
| **CLI tools**, disabled by default | How long does a command take? | The whole process, with its start and its output | The exit code or the report, before the timing |

- **The queries** of triplestores and graph databases (tag `sparql`) are [PowSyBl's own](parsers/powsybl_queries.py), with which it
  builds a network from CIM. They join more data, for example the terminals of a line. The other tools read their own
  objects or tables. So compare the times within a group, not across. These queries do not return the power of the loads,
  and substations have no numbers, so only the names of these two are checked.
- **A result stays in the language of the tool**, for example in Java. Copying it to Python would mostly measure the
  bridge between the two.
- SHACL has more [details of its own](validation/README.md).
- **Tools without a table of their own:** CIM-Graph has typed Python objects, and its query makes a dict of each one.
  libcimpp is read with the functions that its own writer uses, and they give every value as text. A program in C++ that
  reads the numbers directly is faster.
- **Planned:** a round trip (load, export, load again, compare), to see what gets lost.

### Measurement notes

- **All published query times are still from the old test.** There cimoxide, libcimpp, CIM-Graph and VeraGrid only counted their objects, so their times are much too short. Those of RDF4J and GraphDB are too long, because Python read their rows one by one. New times will follow ([#55](https://github.com/Haigutus/cim-bench/issues/55)).
- **pypowsybl** converts CIM to its own network model. It joins substations that a transformer connects, so it reports 4,791 of the 4,875 substations of RealGrid. All 5,577 voltage levels are there. Its network has no counterpart for base voltages and node references, and has voltages per calculated bus, so these are not compared. For the power of the loads the check is only that it is there.
- **fastrdf** (until December 2026: maplib) exports CIMXML with its `write_cim_xml()`, one file per profile. What belongs in a file comes from ENTSO-E's profile definitions (RDFS), which are read in every export. No value is lost, but the TP and SV files repeat the names of the terminals from EQ, and every file gets a new header.
- **rudof** builds an index for queries only when the first query runs. On RealGrid that takes 1.6 s, which is neither in its load time nor in its query times. For RDF/XML it does not use the base IRI that it is given, so the adapter writes it into the first tag of each file, as part of the load. Its lines query takes 228 s on RealGrid and is timed once.
- **cimhare** reads the CGMES profiles (RDFS) in every load, which takes about 0.1 s. Its cache on disk, which makes that 3 ms from the second time on, is switched off.
- **CLI-only tools** (🖥️) are **disabled by default**: a timed subprocess includes process start-up and output writing, so it cannot be compared with an in-process library. The integrations stay in the repository; run one with `./docker/run_single.sh cimgo svedala`.
- **Every tool loads the same files and must end with one model of all of them.** The timed load starts from unpacked XML files on disk. Afterwards the counts of one value per source file (line resistances from EQ, load power from SSH, voltages from SV, node references from TP, base voltages from the boundary) are compared with counts taken from the XML itself. A tool with a wrong count after the load gets no timing at all, a query with a wrong count none for that query. This proves that every file was read and merged, not that every single value was kept. Known gaps: VeraGrid leaves out 1,680 values of RealGrid (tables of phase tap changers, 0.2 % of the data), and CIMantic Graphs keeps 279 objects of Svedala twice, because the SSH file has them under the general class `Equipment`.
- **The tools do not all export the same.** triplets and cimhare write one CIMXML file per source file; fastrdf, PowSyBl CGMES and libcimpp one per profile; pypowsybl and VeraGrid write CGMES from their own network model. Jena, OpenCGMES, RDF4J, GraphDB, rdflib, rudof, cimoxide and CIM-Graph write everything to one RDF/XML file. All files are plain XML, nothing is zipped. Keep this in mind when you compare export times.
- **An export that differs from the source** has a star (*) in the export graph and on the site, with the counts that differ. Counted are the same values as after a load, and the enumeration values such as `UnitMultiplier.k`. This does not find every difference.
- **Memory** is measured in a process that does one load and nothing else. For JVM and .NET tools it includes garbage that is not collected yet.
- **Every timed round starts without the tool's caches.** A schema file that a tool needs is read again in every round, so it is in the time. The process is warm: libraries are imported, and the compiler of the JVM has seen the code once. Only the SHACL service keeps rules and schema, because that is what it measures. Not in the time yet: the schema classes that CIM-Graph imports in its first load ([#53](https://github.com/Haigutus/cim-bench/issues/53)).
- **All SPARQL tools run the same query text**: PowSyBl 7.5.1's queries for lines, machines (generators and condensers), loads and substations. Every engine returns the same number of rows as the XML has objects. The queries are RTE's, under the Mozilla Public License 2.0.

## Parsers/Serializers

Tool versions and performance live in the [generated results](https://haigutus.github.io/cim-bench/); this table is the curated overview.

| Status | Tool / Library | Language | Main Purpose / Strength | Triplet / Graph Access? | CGMES / CIM Support | GitHub / Source | Notes |
|--------|----------------|----------|-------------------------|------------------------|---------------------|-----------------|-------|
| ✅ | **triplets** | Python | Pandas-based RDF parser | pandas DataFrames + lxml | Version-agnostic CIM/CGMES | [triplets](https://github.com/Haigutus/triplets) | Fast loading, low memory, simple API — data extraction, batch processing |
| ✅ | **pypowsybl** | Python | PowSyBl wrapper (network import/export) | Native network model (Java) | CGMES 2.4.15/3.0 import/export | [powsybl/pypowsybl](https://github.com/powsybl/pypowsybl) | Rich analysis-ready network model — power flow, TSO applications |
| ✅ | **GridCal/VeraGrid** | Python | Power systems analysis with UI | Custom CGMES parser | CGMES 2.4.15/3.0 import | [SanPen/GridCal](https://github.com/SanPen/GridCal) | Full circuit model with typed objects, which exist after the load — query-intensive workflows |
| ✅ | **RDFlib** | Python | Generic RDF parser/triple store | Oxigraph (via oxrdflib) | None (generic) | [RDFLib/rdflib](https://github.com/RDFLib/rdflib) | Standard RDF library, flexible SPARQL — baseline for speed/memory comparison |
| ✅ | **CIMantic Graphs** | Python | In-memory labeled property graph | Typed objects | CIM15–18, custom profiles | [PNNL-CIM-Tools/CIM-Graph](https://github.com/PNNL-CIM-Tools/CIM-Graph) | Modern typed API, values with units — loads all CGMES profiles into one graph since v0.6 |
| ✅ | **Apache Jena** | Java (JPype) | RDF framework + CIMXML parser | In-memory RDF triples | Generic RDF | [apache/jena](https://github.com/apache/jena) | Generic RDF, lenient UUID handling — semantic web applications |
| ✅ | **OpenCGMES** | Java (JPype) | Suite for CGMES / CIM RDF parser | Apache Jena (optimized) | CGMES / IEC61970-552 | [SOPTIM/OpenCGMES](https://github.com/SOPTIM/OpenCGMES) | Fast loading, CGMES optimizations, UUID normalization — production systems |
| ✅ | **PowSyBL CGMES** | Java (JPype) | CGMES model with triplestore | RDF4J triplestore | CGMES 2.4.15/3.0 | [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | Fast SPARQL queries, robust triplestore — CGMES analysis, PowSyBl integration |
| ✅ | **fastrdf** (maplib) | Python/Rust | High-performance RDF with SPARQL | Polars DataFrames + Oxigraph | Generic RDF (CGMES compatible) | [DataTreehouse/fastrdf](https://github.com/DataTreehouse/fastrdf) | Rust-backed, DataFrame output — data pipelines. Renamed from maplib. **Not open source** (BUSL-1.1): free to evaluate and test, companies need a licence for production |
| ✅ | **libcimpp** | C++ (Python wrapper) | Fast C++ object model | Native C++ objects | CGMES 2.4.15/3.0 | [sogno-platform/libcimpp](https://github.com/sogno-platform/libcimpp) | Lowest memory usage — memory-constrained environments. Its export leaves out `mRID` (the object ID has the same value) and most of the file header |
| ⏸️ | 🖥️ **cimgo** | Go (CLI) | CGMES validator + converter | CLI only (validate/convert) | CGMES 2.4.15/3.0 | [m-mirz/cimgo](https://github.com/m-mirz/cimgo) | **CLI-only** — benchmarked as subprocess; SHACL & SPARQL validation, JSON/CGMES/Protobuf conversion |
| ⚠️ | **GridLab GMSS CIM** | C# / .NET | CIM document platform + code generator | dotNetRDF graphs + SPARQL (Leviathan) | CGMES 2.4.15/3.0.0 | [gms-squared/gridlab.gmss.cim](https://gitlab.com/gms-squared/modules/gridlab.gmss.cim) | Benchmarked in-process via pythonnet at the document/graph layer (typed equipment models are app-generated, not in the published packages); Svedala and RealGrid both load, the lines query is skipped on RealGrid (too slow in dotNetRDF) |
| 📋 | 🖥️ **cimd** | Zig (CLI) | Fast CGMES parser — validate, convert, query, browse, diff | CLI only | CGMES (SHACL + QoCDC validation) | [cimd.eu](https://cimd.eu) · [source](https://codeberg.org/caspereijkens/cimd) | **CLI-only** (Apache 2.0) — integration parked on the `cimd` branch: v0.4.0 cannot load all profiles (one file per invocation, ZIP reads only EQ, `convert` lacks SV and panics on RealGrid EQ); merges once upstream supports full profile sets |
| ✅ | **cimoxide** | Rust | CGMES struct generation, SHACL validation, export | Typed Rust structs | ENTSO-E RDF/SHACL | [m-mirz/cimoxide](https://github.com/m-mirz/cimoxide) | Benchmarked in-process via its published PyO3 wheels (`cimoxide` on PyPI); Svedala and RealGrid both work |
| ✅ | **cimhare** | Rust (Python bindings) | Read, edit and write CIM models, SHACL validation | Typed objects + SPARQL | CGMES 2.4.15/3.0 | [jeandemanged/cimhare](https://github.com/jeandemanged/cimhare) | Benchmarked in-process via its published wheels (`cimhare-entsoe` on PyPI). Also in the [SHACL validation](validation/README.md) benchmark |
| ⏸️ | 🖥️ **pocket-rdf** | Python (CLI) | RDF load/serialize/query/validate toolkit | CLI only (SPARQL/SHACL) | Generic RDF | [EHegyi-Sphericity/pocket-rdf](https://github.com/EHegyi-Sphericity/pocket-rdf) | **CLI-only** (Typer, rdflib-based) — benchmarked as subprocess (serialize + SPARQL count query); SHACL validate not benchmarked (no shapes) |
| ⚠️ | **cimpy** | Python | Import/export/modify CGMES XML/RDF | Object topology dict | CGMES 2.4.15 (partial) | [sogno-platform/cimpy](https://github.com/sogno-platform/cimpy) | v1.1.0 lacks CGMES 3.0 classes, parsing bugs with test datasets |
| ❌ | **pycgmes** | Python | Dataclasses + RDF schema + SHACL | Dataclass mapping | CGMES 3.0+ | [alliander-opensource/pycgmes](https://github.com/alliander-opensource/pycgmes) | No file import capability - dataclass definitions only |
| ✅ | **TopBraid SHACL** | Java (JPype) | SHACL engine | Apache Jena | None (generic) | [TopQuadrant/shacl](https://github.com/TopQuadrant/shacl) | Only in the [SHACL validation](validation/README.md) benchmark. Its results are the expected ones there, confirmed by fastrdf or pySHACL |
| ✅ | **Eclipse RDF4J** | Java (JPype) | RDF library with SPARQL and SHACL engines | RDF4J memory store | None (generic) | [eclipse-rdf4j/rdf4j](https://github.com/eclipse-rdf4j/rdf4j) | Also in the [SHACL validation](validation/README.md) benchmark. GraphDB and PowSyBl CGMES use older versions of RDF4J |
| ✅ | **pySHACL** | Python | SHACL engine | RDFlib | None (generic) | [RDFLib/pySHACL](https://github.com/RDFLib/pySHACL) | Only in the [SHACL validation](validation/README.md) benchmark. Slow on large models |
| ✅ | **rudof** | Rust (Python bindings) | RDF library with SHACL and ShEx engines | Own graph + SPARQL | None (generic) | [rudof-project/rudof](https://github.com/rudof-project/rudof) | Also in the [SHACL validation](validation/README.md) benchmark |
| ✅ | **CimPal** | Java (JPype) | CGMES tool with SHACL validation | Apache Jena | CGMES 2.4.15/3.0 | [Ch-Ivanov/CimPal](https://github.com/Ch-Ivanov/CimPal) | Only in the [SHACL validation](validation/README.md) benchmark. Uses Jena's SHACL engine, but checks shapes in parallel |
| 📋 | **CIMverter** | Java/C++ | Convert CIM RDF to Modelica | Partial | CGMES compatible | [cim-iec/cimverter](https://github.com/cim-iec/cimverter) | Round-trip fidelity testing |
| 📋 | **CIMDraw** | Web/JS | View/edit CGMES node-breaker models | Indirect | ENTSO-E CGMES profile | [danielePala/CIMDraw](https://github.com/danielePala/CIMDraw) | Visual completeness check |
| ⚠️ | **GraphDB** | Java (JPype) | Enterprise RDF database with SPARQL | Embedded via RDF4J API | Generic RDF | [Ontotext GraphDB](https://www.ontotext.com/products/graphdb/) | Benchmarked embedded (graphdb-runtime 10.8, bundled free Lite license, **1 CPU core**); persistent store — load includes disk writes; 11.x and later need a licence file on request even for the free edition, so the benchmark stays on 10.8, the last series that runs without one |
| 📋 | **CIMbion** | TBD | CIM/CGMES data management | TBD | CGMES | [Veracity Store](https://store.veracity.com/cimbion) | Closed source, commercial |
| 📋 | **CIMdesk** | Various | CIM data management | TBD | CGMES | TBD | To be investigated |

**Legend:**
- ✅ Benchmarked
- ⚠️ Compatibility issues found
- ❌ Not suitable for import benchmarking
- 📋 Planned
- ⏸️ Integrated, disabled by default
- 🖥️ CLI-only tool — no library/programmatic API

### 📁 Datasets

| Dataset | Size | CGMES Version | Network Type | Elements | Status | Purpose |
|---------|------|---------------|--------------|----------|--------|---------|
| **Svedala IGM** | 7.3 MB | CGMES 3.0 | Small (Sweden) | 97 lines, 39 gen, 73 loads, 57 subs | ✅ Active | Fast iteration, baseline tests |
| **RealGrid** | 86.5 MB (3.7 MB compressed) | CGMES 2.4.15 | Large (Pan-European) | 10,000+ elements | ✅ Active | Scalability, real-world TSO scenarios |
| **NC Profiles** | ~50-100 MB | CGMES 3.0 | Medium (ENTSO-E) | TBD | 📋 Planned | Network Code validation, cross-border |

## 🐳 Podman Containerization

**Isolated, reproducible benchmark environment per tool using uv-managed Python environments.**

- One container per tool with exact Python version and dependencies (`tool-configs/{tool}/pyproject.toml`)
- Benchmarks always run **sequentially** — parallel execution would let tools skew each other's measurements
- Source directories (`benchmarks/`, `parsers/`) are volume-mounted read-only, so **code changes never require image rebuilds**
- Dependency downloads are cached across builds (uv and Maven cache mounts), and the build context excludes datasets/results
- Rootless Podman: no daemon, no root privileges

### Quick Start
```bash
# Build all Podman images (or just some: ./docker/setup.sh triplets rdflib)
./docker/setup.sh

# Run all benchmarks in containers (sequential, includes reports/graphs/site generation)
./docker/run_benchmark.sh

# Run a subset of tools, skip already-benchmarked ones
./docker/run_benchmark.sh --tools triplets,rdflib --skip-existing

# Run a single tool+dataset (also refreshes reports/graphs/site with all prior results)
./docker/run_single.sh triplets svedala

# SHACL validation: separate engines and data, see validation/README.md
./docker/validation.sh benchmark    # every file and model, with the results compared
./docker/validation.sh scenarios    # one-off, as a service, with 2, 4 and 8 cores

# Regenerate reports/comparison/graphs/site without running anything
./docker/generate_outputs.sh
```

Every run — full or single-tool — regenerates the markdown reports, the comparison
summary, the SVG graphs, and the [results site](https://haigutus.github.io/cim-bench/)
(`docs/`, published via GitHub Pages) from **all** JSON results on disk. Rerunning one
tool is enough to refresh everything.

### Architecture
```
docker/
├── base.dockerfile              # Debian + uv (no source - mounted at runtime)
├── tools/{tool}.dockerfile      # Per-tool deps (Python via uv, Java via Maven, C++ builds)
├── docker-compose.yml           # Single source of truth for benchmarks
├── setup.sh                     # Build images (all, or named tools as args)
├── run_benchmark.sh             # Run benchmarks (--tools, --skip-existing) + outputs
├── run_single.sh                # Run one tool+dataset, then regenerate outputs
├── validation.sh                # SHACL validation: prepare, check, benchmark
└── generate_outputs.sh          # Reports + comparison + graphs + site from existing JSONs

tool-configs/{tool}/pyproject.toml   # Exact Python version + dependencies per tool
```

Containerized benchmarks validated against native execution (5-8% overhead; see `CONTAINERIZATION_VALIDATION.md`).

## Getting Started

### Prerequisites

This repository uses **Git LFS** for large dataset files. Install it before cloning:

```bash
# Ubuntu/Debian: sudo apt-get install git-lfs   |   macOS: brew install git-lfs
git lfs install
```

For containerized execution install Podman, and podman-compose 1.1 or newer (Ubuntu 24.04 and Debian 12 have older ones: `uv tool install podman-compose`):

```bash
# Fedora: sudo dnf install podman podman-compose
# Ubuntu/Debian: sudo apt-get install podman
# macOS: brew install podman podman-compose
```

### Quick Setup

```bash
git clone --recurse-submodules https://github.com/Haigutus/cim-bench.git
cd cim-bench

# Automated: installs uv, Git LFS, pulls submodules and LFS files, installs dependencies
./setup.sh

# Optional: visualization dependencies (matplotlib for graphs)
uv sync --extra visualization
```

### Running Benchmarks (native)

```bash
./run_benchmarks.sh                    # all native benchmarks + reports + graphs
./run_benchmarks.sh --quick            # fewer rounds, faster iteration
./run_benchmarks.sh --skip-existing    # skip benchmarks with existing results
```

Results land in `results/` (native) as pytest-benchmark JSON plus generated markdown
reports and `results/graphs/*.svg`. Tools that need a JVM, .NET or a compiled wrapper (`docker_*`
benchmark files) only run containerized. The published results are from the containers. The native
environment follows `uv.lock`, so it can have other versions.

Manual execution:
```bash
uv run pytest benchmarks/triplets_svedala_benchmark.py --benchmark-only
uv run python tools/generate_report.py results/output.json results/output_report.md
uv run python tools/generate_comparison.py results/*.json results/comparison.md
uv run python tools/generate_graphs.py results
uv run python tools/generate_site.py results-docker docs
```

### Running Benchmarks with Podman

See [Quick Start](#quick-start) above. Manual single-container execution:

```bash
podman run --rm \
  -v $(pwd)/benchmarks:/benchmarks:ro,z \
  -v $(pwd)/parsers:/benchmarks/parsers:ro,z \
  -v $(pwd)/data:/benchmarks/data:ro,z \
  -v $(pwd)/results-docker:/output:z \
  cim-bench/triplets:latest \
  pytest triplets_svedala_benchmark.py --benchmark-only --benchmark-min-rounds=3
```

**Note**: the source mounts are required — images do not bake in `benchmarks/`/`parsers/`.
The `:z` flag enables SELinux relabeling (required on Fedora/RHEL).

## Contributing

Each new tool integration lives on its own git branch (e.g. `cimgo`, `gmss`) and is
merged to master when validated. Add adapters and benchmark files in `parsers/` and
`benchmarks/` following the adapter pattern — see `CLAUDE.md` for the full workflow,
including tool tags, CLI-only tools, and language bridges (JPype, pythonnet, PyO3, pybind11).
