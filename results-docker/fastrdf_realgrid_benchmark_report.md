# Benchmark Report

**Generated from**: `results-docker/fastrdf_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Fastrdf Load Realgrid

- **Mean time**: 360.0 ms
- **Min time**: 349.0 ms
- **Max time**: 372.0 ms
- **Std dev**: 8.8 ms
- **Rounds**: 5

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Library Dependencies: {'polars': '2.2.0', 'pyarrow': '27.0.0', 'fastapi': '0.168.4', 'uvicorn': '0.58.0', 'python-multipart': '0.0.37', 'pydantic': '2.14.4', 'httpx': '0.29.0', 'pyjwt': '2.15.1', 'openpyxl': '3.1.5', 'beautifulsoup4': '4.15.0', 'pypdf': '7.4.2', 'starlette': '1.11.2', 'duckdb': '2.0.1', 'sqlalchemy': '2.0.59'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Memory Mb: 174.0
- Peak Memory Mb: 476.6

### Fastrdf Get Lines

- **Mean time**: 26.9 ms
- **Min time**: 23.7 ms
- **Max time**: 42.0 ms
- **Std dev**: 3.4 ms
- **Rounds**: 37

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_lines
- Line Count: 7561

### Fastrdf Get Generators

- **Mean time**: 18.5 ms
- **Min time**: 15.0 ms
- **Max time**: 30.5 ms
- **Std dev**: 3.6 ms
- **Rounds**: 57

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_generators
- Generator Count: 1347

### Fastrdf Get Loads

- **Mean time**: 26.5 ms
- **Min time**: 24.4 ms
- **Max time**: 33.0 ms
- **Std dev**: 1.5 ms
- **Rounds**: 36

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_loads
- Load Count: 6687

### Fastrdf Get Substations

- **Mean time**: 9.0 ms
- **Min time**: 8.4 ms
- **Max time**: 10.4 ms
- **Std dev**: 378.1 μs
- **Rounds**: 98

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_substations
- Substation Count: 4875

### Fastrdf Export Realgrid

- **Mean time**: 909.5 ms
- **Min time**: 893.7 ms
- **Max time**: 934.2 ms
- **Std dev**: 15.9 ms
- **Rounds**: 5

**Metrics**:
- Library: fastrdf
- Dataset: realgrid
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 97.1
