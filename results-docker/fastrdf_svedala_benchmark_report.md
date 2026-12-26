# Benchmark Report

**Generated from**: `results-docker/fastrdf_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Fastrdf Load Svedala

- **Mean time**: 88.9 ms
- **Min time**: 84.8 ms
- **Max time**: 98.0 ms
- **Std dev**: 4.1 ms
- **Rounds**: 9

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Library Dependencies: {'polars': '2.2.0', 'pyarrow': '27.0.0', 'fastapi': '0.168.4', 'uvicorn': '0.58.0', 'python-multipart': '0.0.37', 'pydantic': '2.14.4', 'httpx': '0.29.0', 'pyjwt': '2.15.1', 'openpyxl': '3.1.5', 'beautifulsoup4': '4.15.0', 'pypdf': '7.4.2', 'starlette': '1.11.2', 'duckdb': '2.0.1', 'sqlalchemy': '2.0.59'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Memory Mb: 81.1
- Peak Memory Mb: 81.1

### Fastrdf Get Lines

- **Mean time**: 4.5 ms
- **Min time**: 4.1 ms
- **Max time**: 6.5 ms
- **Std dev**: 296.5 μs
- **Rounds**: 189

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_lines
- Line Count: 97

### Fastrdf Get Generators

- **Mean time**: 8.1 ms
- **Min time**: 7.6 ms
- **Max time**: 9.0 ms
- **Std dev**: 266.3 μs
- **Rounds**: 107

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_generators
- Generator Count: 39

### Fastrdf Get Loads

- **Mean time**: 16.7 ms
- **Min time**: 15.6 ms
- **Max time**: 18.8 ms
- **Std dev**: 559.1 μs
- **Rounds**: 61

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_loads
- Load Count: 73

### Fastrdf Get Substations

- **Mean time**: 2.7 ms
- **Min time**: 2.4 ms
- **Max time**: 3.7 ms
- **Std dev**: 132.0 μs
- **Rounds**: 354

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Query Type: get_substations
- Substation Count: 57

### Fastrdf Export Svedala

- **Mean time**: 290.9 ms
- **Min time**: 285.7 ms
- **Max time**: 294.6 ms
- **Std dev**: 3.9 ms
- **Rounds**: 5

**Metrics**:
- Library: fastrdf
- Dataset: svedala
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 9.7
