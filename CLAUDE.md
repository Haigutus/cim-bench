# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

**cim-bench** is a performance benchmarking suite for CIM (Common Information Model) parsers and serializers. It measures load time, memory usage, and query performance of different libraries parsing CGMES (Common Grid Model Exchange Standard) XML/RDF files.

The goal of every test, what it times and what is checked afterwards is in one place: the table ["What each test measures"](README.md#what-each-test-measures) in the README. Update it when a test changes.

## Architecture

### Adapter Pattern (Core Design)

The codebase uses an adapter pattern to standardize benchmarking across different parsers:

1. **`parsers/parser_adapter.py`**: Abstract interface all parsers must implement
   - `load()`, `count_loaded()`, `get_lines()`, `get_values()`, etc.
   - `get_display_name()`, `get_color()`: Return display name and color for graphs

2. **Parser adapters** (e.g., `pypowsybl_adapter.py`, `triplets_adapter.py`):
   - Implement ParserAdapter interface
   - Define display name and color as class methods
   - Handle parser-specific data structures
   - SPARQL tools share `sparql_adapter.py`, so they all run the same queries

3. **`benchmarks/benchmark_template.py`**: Dynamic test generator
   - `create_benchmarks()` injects tests into caller's module namespace
   - Embeds display_name and color from adapter into JSON extra_info
   - Creates 1 load test, 4 query tests, and 1 export test if the adapter has `export()`
   - Checks every load and query against the dataset's expected counts and totals; a wrong result leaves no timing

4. **Individual benchmark files** (~15 lines each):
   ```python
   from triplets_adapter import TripletsAdapter
   from benchmark_template import create_benchmarks

   create_benchmarks(
       adapter=TripletsAdapter(),
       dataset_key="svedala_igm_cgmes_3",
       parser_name="triplets",
       dataset_name="svedala"
   )
   ```

### Data Flow

```
Adapter (display_name, color, tags)
    ↓
Benchmark template (embeds in extra_info)
    ↓
pytest-benchmark JSON results
    ↓
benchmark_data.py (shared loader, reads JSON only)
    ↓                          ↓
generate_graphs.py      generate_site.py
(SVG visualizations)    (docs/index.html - GitHub Pages,
                         sortable/filterable, tag chips)
```

**Key insight**: Display names, colors and tags are embedded in JSON reports, so the graph/site generators never import adapters—they just read JSON files (`tools/benchmark_data.py` is the shared loader).

**Tool tags**: each adapter declares `get_tags()` (capability + language, e.g. `["parser", "serializer", "query", "python"]`; CLI template always adds `"cli"`). Vocabulary: `parser`, `serializer`, `validator`, `query`, `sparql`, `powerflow-tool`, `triplestore`, `typed-model`, `cli` + language tags (`python`, `java`, `c++`, `rust`, `go`, `c#`). Tags drive the filter chips on the results site.

### Dataset Configuration

**`parsers/datasets.py`**: Central registry with two datasets:
- **svedala_igm_cgmes_3**: Small (7.3 MB, CGMES 3.0)
- **realgrid_cgmes_2_4**: Large (86.5 MB, CGMES 2.4.15)

Each dataset includes file paths, CGMES version, size, and the expected counts that every load is checked against.

## Common Commands

### Running Benchmarks

```bash
# Run all benchmarks with full pipeline
./run_benchmarks.sh

# Quick mode (fewer rounds, faster)
./run_benchmarks.sh --quick

# Run specific benchmark
uv run pytest benchmarks/triplets_svedala_benchmark.py --benchmark-only

# Test the harness itself (seconds, needs no benchmarked tool)
uv run pytest tests/

# Run with JSON output
uv run pytest benchmarks/ --benchmark-only --benchmark-json=results/output.json
```

### Report Generation

```bash
# Generate markdown report from JSON
uv run python tools/generate_report.py results/benchmark.json results/report.md

# Generate comparison from multiple JSONs
uv run python tools/generate_comparison.py results/file1.json results/file2.json results/comparison.md

# Generate all graphs (reads all JSONs in results/)
uv run python tools/generate_graphs.py

# Generate the results site for GitHub Pages (reads all JSONs, writes docs/)
uv run python tools/generate_site.py results-docker docs
```

### Environment Setup

```bash
# Initial setup
./setup.sh

# Sync dependencies
uv sync

# Install with visualization (matplotlib)
uv sync --extra visualization
```

## Podman Containerization

The project supports Podman-based benchmarking using uv-managed Python environments. Each tool runs in its own container with isolated dependencies.

### Containerization Architecture

- **Base image** (`debian:bookworm-slim`): Multi-language support (Python via uv, Java, C++, Rust) + all source files
- **Per-tool images**: Each parser has its own container with Python 3.14 and exact dependency versions
- **uv-managed environments**: Python versions and packages managed by uv (no Python in base image)
- **Tool configurations**: Each tool defines exact dependencies in `tool-configs/{tool}/pyproject.toml`
- **Optimized structure**: Source files in base image, tool images only install dependencies
- **Best practices**: Follows official uv Docker guide - copies binary from official image, uses `uv sync`
- **Rootless execution**: Podman runs without root privileges, no daemon required

### Directory Structure

```
docker/
├── base.dockerfile              # Multi-lang base with uv + source files
├── tools/
│   ├── triplets.dockerfile      # Install deps (Python 3.14 from pyproject.toml)
│   ├── pypowsybl.dockerfile     # Install deps (Python 3.14)
│   ├── veragrid.dockerfile      # Install deps (Python 3.14)
│   ├── cimgraph.dockerfile      # Install deps (Python 3.14)
│   └── rdflib.dockerfile        # Install deps (Python 3.14)
├── docker-compose.yml           # Single source of truth for benchmarks
├── setup.sh                     # Build images (all, or named tools as args)
├── run_benchmark.sh             # Run benchmarks (--tools, --skip-existing) + outputs
├── run_single.sh                # Run one tool+dataset, then regenerate outputs
└── generate_outputs.sh          # Reports + comparison + graphs from existing JSONs

tool-configs/
├── triplets/pyproject.toml      # Python ==3.14.* + dependencies
├── pypowsybl/pyproject.toml     # Python ==3.14.* + dependencies
├── veragrid/pyproject.toml      # Python ==3.14.* + dependencies
├── cimgraph/pyproject.toml      # Python ==3.14.* + dependencies
└── rdflib/pyproject.toml        # Python ==3.14.* + dependencies
```

**Key Design:**
- `docker-compose.yml` is the single source of truth for benchmarks
- `tool-configs/*/pyproject.toml` is the single source of truth for Python versions and dependencies
- `setup.sh` dynamically discovers tools from docker-compose.yml
- `run_benchmark.sh` orchestrates podman-compose execution and generates reports/graphs
- Source files in base image are overridden at runtime: `benchmarks/` and `parsers/` are volume-mounted read-only into containers, so code changes never require image rebuilds
- Every tool, and the engine that does its work (`pyoxigraph`, `polars`, `pyarrow`), is pinned exactly (`==`). Other indirect dependencies, base images, Java, .NET and the Python patch version are those of the build day; the results record the versions that matter. `uv run python tools/check_versions.py` lists pins that have a newer stable release. Do not pin release candidates
- `uv sync` reads Python version from `requires-python` in pyproject.toml (no --python flag needed)
- Results saved to `results-docker/` for easy comparison with native execution

### Containerization Commands

Benchmarks always run **sequentially** - parallel execution is not supported because concurrent tools would skew each other's measurements.

```bash
# Build all Podman images, or just the named ones
./docker/setup.sh
./docker/setup.sh gmss cimgo    # base built only if missing (--rebuild to force)

# Run all benchmarks in containers (sequential, includes report/graph generation)
./docker/run_benchmark.sh

# Granular runs: subset of tools and/or skip already-benchmarked ones
./docker/run_benchmark.sh --tools triplets,rdflib --skip-existing

# Run single tool-dataset combination (for adding/debugging a tool);
# also regenerates reports/comparison/graphs with ALL existing results included
./docker/run_single.sh triplets svedala
./docker/run_single.sh jena realgrid

# Does it work? One round per test, results in temp/quick. Exit code 1 if a test failed
./docker/run_single.sh triplets svedala --quick
./docker/run_benchmark.sh --quick

# Regenerate reports/comparison/graphs from existing JSONs without running anything
./docker/generate_outputs.sh    # default: results-docker

# Using podman-compose directly
podman-compose -f docker/docker-compose.yml run --rm triplets-svedala  # Single

# Run specific tool via Podman (source mounts REQUIRED - images bake no source)
podman run --rm \
  -v $(pwd)/benchmarks:/benchmarks:ro,z \
  -v $(pwd)/parsers:/benchmarks/parsers:ro,z \
  -v $(pwd)/data:/benchmarks/data:ro,z \
  -v $(pwd)/results-docker:/output:z \
  cim-bench/triplets:latest

# Build specific image
podman build -f docker/tools/triplets.dockerfile -t cim-bench/triplets:latest .
```

**Note**: The `:z` flag in volume mounts enables SELinux relabeling (required on Fedora/RHEL).

**To add a new benchmark:**
1. Create a git branch named after the tool (convention: one branch per tool integration, e.g. `cimgo`, `gmss`); merge to master when validated
2. Create the tool adapter and benchmark files (see "Adding a New Parser")
3. Create `tool-configs/{tool}/pyproject.toml` with dependencies
4. Create `docker/tools/{tool}.dockerfile`
5. Add services to `docker/docker-compose.yml`
6. Build and iterate with a single tool: `./docker/setup.sh {tool}` + `./docker/run_single.sh {tool} svedala` - each run refreshes reports/comparison/graphs with all previously saved results, so there is NO need to rerun the other tools
7. A full `./docker/run_benchmark.sh` rerun is only needed when the *environment* changes (new hardware, OS upgrade), not when adding a tool

**For debugging:** Use `./docker/run_single.sh {tool} {dataset}` to quickly test a specific tool-dataset combination without running the entire benchmark suite. Source is volume-mounted, so code edits take effect without rebuilding images.

**Language bridges** - how non-Python tools are integrated in-process (preferred, enables the full load+query benchmark suite):
- **Java**: JPype/JVM in the tool image (jena, opencgmes, powsybl-cgmes)
- **C++**: pybind11 wrapper compiled in the dockerfile (libcimpp)
- **C#/.NET**: pythonnet hosting CoreCLR + published NuGet DLLs (gmss)
- **Rust**: PyO3/maturin wrapper crate compiled in the dockerfile (the way pyoxigraph wraps Oxigraph; planned for cimoxide)

**CLI-only tools** (no library API, e.g. cimgo, cimd, pocket-rdf) use `benchmarks/cli_benchmark_template.py` instead of the adapter interface: each CLI operation becomes one timed subprocess test with peak-RSS measurement (`parsers/subprocess_memory.py`). Their results are tagged `extra_info["tool_type"] = "cli"` and form a **separate benchmark family**: separate `cli_*.svg` graphs and a separate comparison section, never mixed with in-process library numbers (a subprocess includes full process lifecycle and cannot be compared fairly). They are **disabled by default**: their compose services carry `profiles: [cli]`, so `setup.sh` and `run_benchmark.sh` skip them, and `run_benchmarks.sh` skips every file that uses the CLI template. Run one with `./docker/run_single.sh {tool} {dataset}`.

**SHACL validation** is a third family (`extra_info["tool_type"] = "validation"`), with its own data, engines and command: `./docker/validation.sh` (see `validation/README.md`). `benchmarks/shacl_validation.py` times all entries and compares their results, `benchmarks/validation_scenarios.py` times how an engine is used (one-off process, warm service with a new model, more cores). An engine is a `Validator` class in `parsers/{tool}_validator.py` (interface: `parsers/shacl_validator.py`) plus a `{tool}-validation` service with `profiles: [validation]`. The manifests `validation/*.ttl` and the reports in `validation/expected/` are generated, do not edit them. The rule about caches and schemas (see "Rules for `load()`") also holds here. Only the service and scaling scenarios keep schema and rules, because that is what they measure. An engine that finds other results than the manifest is not a failing test: the reports show the difference next to its time.

### Container Image Sizes

Most images have 300 to 700 MB, triplets and fastrdf about 1 GB, and VeraGrid 3 GB (`podman images`).

### Validated Performance

Containerized benchmarks validated on Podman 5.7.1 / Fedora 43:

**Load Test Overhead** (Primary Metric):
- **triplets**: +7.66% (acceptable)
- **rdflib**: -48% 🚀 (FASTER in container due to Python 3.14 improvements!)
- **pypowsybl**: +5.95% (acceptable)

All overhead within acceptable range. Python 3.14 provides significant performance benefits.

See `CONTAINERIZATION_VALIDATION.md` for detailed validation results.

## Adding a New Parser

Follow this 3-step pattern:

### 1. Create adapter in `parsers/`

```python
# parsers/cimpy_adapter.py
from datasets import dataset_files
from parser_adapter import ParserAdapter

class CimpyAdapter(ParserAdapter):
    @classmethod
    def get_display_name(cls):
        return "CIMpy"

    @classmethod
    def get_color(cls):
        return "#9b59b6"  # Purple

    @classmethod
    def get_tags(cls):
        return ["parser", "typed-model", "python"]

    def load(self, dataset_key):
        self.model = cimpy.load([str(path) for path in dataset_files(dataset_key)])
        return self

    def count_loaded(self, loaded_obj, name):
        """Used by the harness to check that everything was loaded."""
        # name is a class ("Substation") or a property ("SvVoltage.v")

    def get_lines(self, loaded_obj):
        """Timed query, returns a list of tables. Also get_generators, get_loads, get_substations."""
        return [self.model.to_dataframe("ACLineSegment")]

    def get_values(self, table, name):
        """One column of such a table, for the check. Not timed."""
        return table[name].to_list()

    # Optional: export(), cleanup(), get_load_metrics(), get_version(), get_dependencies()
```

A tool that answers SPARQL extends `SparqlAdapter` (`parsers/sparql_adapter.py`)
instead. It then needs only `load()`, `select(query)` and `read_value(row, variable)`,
and runs exactly the same queries as the other SPARQL tools.

#### Rules for `load()`

It is the timed call, so it must do the same work for every tool:

- **Start from `dataset_files(dataset_key)`** (or `dataset_dir`, for a tool that
  reads a directory): plain XML files that are already unpacked. Do not unzip or
  zip anything in `load()`
- **Load every file.** All CGMES profiles and the boundary, not a selection
- **Return one model.** An object described in EQ and in SSH must be one object
  with the properties of both. RDF tools need the same base IRI for every file
  (`BASE_IRI`), because EQ says `rdf:ID="_x"` and SSH `rdf:about="#_x"`
- **Keep state on `self`, return `self`.** The harness makes a new adapter for
  every round, so nothing is left over from the round before
- **Start without the tool's caches.** A schema file that the tool needs (RDFS,
  JSON) is read again in every round and is part of the time, in `load()` or in
  `export()`, where the tool needs it. Switch off what the tool keeps from an
  earlier round, in memory or on disk, or clear it in `__init__`, which is not
  timed. The process itself is warm: libraries are imported and the JIT has run
  once. Classes generated from a schema are open, see #53. If a tool cannot
  follow this, say so in the README
- If the tool cannot load every file, raise `IncompleteLoadError` with the
  reason. The benchmark is then skipped

#### Rules for the queries

The goal is to get the data out of the model, as for an analysis, and not to count it:

- **Return the data of every object, with every property that the tool has of it.** Not
  a selection: a tool that reads only five values would look faster than the others.
  SPARQL tools return what PowSyBl's queries ask for
- **Return finished tables**, in the form that the tool gives its users: a DataFrame,
  records, or a complete result in Java, .NET or C++. Nothing may be left for later (an
  iterator, a lazy query), because that work is then not in the time
- **Do not convert the result**, for example to a DataFrame of another library or from
  Java to Python. `get_values()` does that for the check, which is not timed
- If the tool can only count, or a query takes too long, raise `QueryUnsupported` with
  the reason. The tool then has no time for that query

#### How the results are checked

`parsers/datasets.py` has the `expected` counts and the `totals` of each dataset,
taken from the XML itself (`python tools/dataset_truth.py` checks them). After the
timing the harness compares `count_loaded()` with the counts.
A load that misses something **fails and leaves no timing in the results**. The
rows of a query that have a name (or an ID, if the tool keeps no names) are counted
and checked in the same way, and its total: the sum of r of the lines, and of ratedS
of the generators (`totals`).

A tool that converts CIM to a model of its own can count by another rule. It
lists those names in `NOT_COMPARABLE` with the reason (a total is called
`sum of ACLineSegment.r`; see
`pypowsybl_adapter.py`). The check then asks for more than 0, and the reason
goes in the results.

### 2. Create benchmark files in `benchmarks/`

```python
# benchmarks/cimpy_svedala_benchmark.py
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

from cimpy_adapter import CimpyAdapter
from benchmark_template import create_benchmarks

create_benchmarks(
    adapter=CimpyAdapter(),
    dataset_key="svedala_igm_cgmes_3",
    parser_name="cimpy",
    dataset_name="svedala"
)
```

### 3. Create Podman configuration (optional)

If using Podman, create `tool-configs/cimpy/pyproject.toml`:
```toml
[project]
name = "cim-bench-cimpy"
version = "0.1.0"
requires-python = "==3.14.*"  # Use exact version for reproducibility
dependencies = [
    "cimpy==1.0.0",  # exact pins everywhere
    "pytest==9.2.0",
    "pytest-benchmark==5.3.1",
    "psutil==7.2.2"
]
```

Create `docker/tools/cimpy.dockerfile`:
```dockerfile
FROM cim-bench/base:latest

# Install Python and dependencies via uv sync (reads Python version from pyproject.toml)
WORKDIR /app
COPY tool-configs/cimpy/pyproject.toml .
RUN uv sync

# Source files already in base image
ENV PATH="/app/.venv/bin:${PATH}"
WORKDIR /benchmarks

CMD ["pytest", "cimpy_svedala_benchmark.py", "--benchmark-only", \
     "--benchmark-json=/output/cimpy_svedala_benchmark.json"]
```

Add service to `docker/docker-compose.yml`:
```yaml
  cimpy-svedala:
    <<: *common
    image: cim-bench/cimpy:latest
    command: pytest cimpy_svedala_benchmark.py --benchmark-only --benchmark-json=/output/cimpy_svedala_benchmark.json

  cimpy-realgrid:
    <<: *common
    image: cim-bench/cimpy:latest
    command: pytest cimpy_realgrid_benchmark.py --benchmark-only --benchmark-json=/output/cimpy_realgrid_benchmark.json
```

### 4. Run benchmarks

```bash
# Native execution
./run_benchmarks.sh

# Podman execution (if configured)
./docker/setup.sh      # Automatically discovers cimpy from docker-compose.yml
./docker/run_benchmark.sh
```

**That's it!** The script auto-discovers all `benchmarks/*_benchmark.py` files and runs them. Graphs will automatically include the new parser using its display name and color from the JSON reports.

**No configuration needed** - just create the benchmark files and run the script!

## Key Implementation Details

### Benchmark Test Generation

Tests are generated at import time and injected into the module namespace. This allows:
- Custom test names: `test_{parser}_load_{dataset}`
- Fixture sharing: All query tests share the `loaded_object` fixture
- Automatic cleanup: `cleanup()` of the adapter is called after use

### Timing

- One untimed warm-up, then at least 5 rounds and at least 1 second (pytest-benchmark's defaults)
- Every load round starts with a new adapter. Freeing the previous load is not timed
- A round slower than 60 seconds is timed once
- The adapter's checks run after the timing

### Memory Measurement

- `benchmarks/load_memory.py` runs one load in a process of its own
- `memory_mb`: RSS after the load minus RSS before it
- `peak_memory_mb`: highest RSS during the load minus RSS before it (Linux only)
- For JVM and .NET tools both include garbage that is not collected yet

### Graph Generation

`tools/generate_graphs.py` is fully automatic:
- **`load_benchmarks()`**: Discovers all `*_benchmark.json`, organizes by dataset → tool
- **`plot_dataset()`**: Generates comparison + detailed charts per dataset
- **`plot_cross_dataset()`**: Generates 3 cross-dataset charts (import, memory, query)
- **No configuration needed**: Reads display names and colors from JSON

### Results Structure

**Native execution** (`./run_benchmarks.sh`):
```
results/
├── {parser}_{dataset}_benchmark.json    # Raw pytest-benchmark output
├── {parser}_{dataset}_report.md         # Individual report
├── comparison_summary.md                # Cross-parser comparison
└── graphs/
    ├── import_comparison.svg
    ├── memory_comparison.svg
    ├── query_comparison.svg
    ├── svedala_comparison.svg
    ├── svedala_detailed.svg
    ├── realgrid_comparison.svg
    └── realgrid_detailed.svg
```

**Containerized execution** (`./docker/run_benchmark.sh`):
```
results-docker/
├── {parser}_{dataset}_benchmark.json    # Raw pytest-benchmark output
├── {parser}_{dataset}_report.md         # Individual report
├── comparison_summary.md                # Cross-parser comparison
└── graphs/
    ├── import_comparison.svg
    ├── memory_comparison.svg
    ├── query_comparison.svg
    ├── svedala_comparison.svg
    ├── svedala_detailed.svg
    ├── realgrid_comparison.svg
    └── realgrid_detailed.svg
```

## Git LFS Requirement

Large dataset files are stored using Git LFS:

```bash
git lfs install
git lfs pull
git submodule foreach --recursive git lfs pull
```

## Design Principles

1. **Zero-configuration extensibility**: Adding a parser requires no changes to graph generation or report tooling
2. **Data-driven**: Display metadata (names, colors) flows through JSON reports to all consumers
3. **Single source of truth**: Adapter defines metadata once; benchmark embeds it; tools read it
4. **Dynamic discovery**: Graph generator finds all JSONs automatically—no manual file mapping
5. **Parser isolation**: Each adapter is independent. Shared code is only what makes the comparison fair: the dataset files and the SPARQL queries

## Code Style

### Guiding Principles

- **Short and concise, not cryptic** - Prioritize readability over cleverness
- **Logic should fit one screen** (~40-60 lines) - Keep concepts comprehensible at a glance
- **Limited lines > comprehensive features** - This is a benchmarking tool, not production-critical software
- **Let things fail with clear errors** - No defensive exception handling unless truly needed
- **Avoid over-engineering** - Introduce complexity only when needed

### General Patterns

**Prefer flat structures over nested:**
```python
# Good - flat list of dictionaries
tools = [
    {"name": "triplets", "color": "#3498db"},
    {"name": "pypowsybl", "color": "#e74c3c"},
]

# Avoid - nested structure
tools = {
    "triplets": {"color": "#3498db"},
    "pypowsybl": {"color": "#e74c3c"},
}
```

**Use comprehensions for simple operations:**
```python
json_files = [f for f in files if f.endswith(".json")]
colors = [tool_data.get("color", "#999") for tool_data in tools]
```

**Walrus operator for assignment + condition:**
```python
if (display_name := extra.get("display_name")):
    use_display_name(display_name)
```

**Type hints only when helpful:**
```python
# Add if it clarifies without clutter
def load(self, dataset_key: str) -> Any:
    pass

# Skip for obvious cases
def get_color(cls):  # Return type obvious from name
    return "#3498db"
```

### Function Design

**Single responsibility** - Functions do one thing well:
```python
def plot_dataset(dataset_name, tools_data, output_dir):
    """Generate comparison charts for a dataset."""
    # Just plotting logic here
    # Data loading is separate
    # File discovery is separate
```

**Make functions intuitive** - Accept both single items and lists where it makes sense:
```python
def extract_data(benchmark_json):
    # User might pass string or Path
    if isinstance(benchmark_json, str):
        benchmark_json = Path(benchmark_json)
```

**Docstrings with clear return structure:**
```python
def load_benchmarks(results_dir):
    """
    Load all benchmark JSONs and organize by dataset.

    Returns:
        dict: Nested dict organized as data[dataset][tool][metric]
    """
```

**Accumulate results, then concatenate:**
```python
# Good - accumulate then combine
data_list = []
for file in files:
    df = load_data(file)
    data_list.append(df)
return pd.concat(data_list, ignore_index=True)

# Avoid - growing DataFrame in loop
result = pd.DataFrame()
for file in files:
    result = pd.concat([result, load_data(file)])
```

### What to Avoid

**No hardcoded tool names** - Use data from adapters/JSON:
```python
# Bad
if tool == "triplets":
    color = "#3498db"

# Good
color = tool_data.get("color", "#999999")
```

**No complex exception handling** - Let failures be obvious:
```python
# Bad - hiding errors
try:
    value = data["key"]
except KeyError:
    value = None

# Good - let it fail or use .get()
value = data.get("key")  # Only for optional values
value = data["key"]      # For required values - let KeyError happen
```

**No unnecessary classes** - Use functions unless you need state/inheritance:
```python
# Good - simple function
def generate_graph(data, output_path):
    pass

# Avoid - unnecessary class wrapper
class GraphGenerator:
    def generate(self, data, output_path):
        pass
```

**No duplicate logic** - Extract to shared utilities:
```python
# If you find yourself writing similar code twice,
# extract it to a common function/module
```

## Important Files

- `benchmarks/benchmark_template.py`: Test generator, timing and checks
- `parsers/datasets.py`: Dataset files, their expected counts and totals
- `parsers/parser_adapter.py`: Abstract interface with display name/color methods
- `parsers/sparql_adapter.py`: Queries shared by all SPARQL tools
- `tools/generate_graphs.py`: Fully automatic graph generation from JSON
- `run_benchmarks.sh`: Orchestrates benchmark → report → graph pipeline
