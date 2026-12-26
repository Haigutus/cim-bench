# Benchmark Report

**Generated from**: `results-docker/rdflib_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rdflib Load Svedala

- **Mean time**: 1.58 s
- **Min time**: 1.57 s
- **Max time**: 1.58 s
- **Std dev**: 3.3 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'python']
- Library Version: 7.6.0
- Library Dependencies: {'oxrdflib': '0.5.0', 'pyoxigraph': '0.5.14'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triples: 84976
- Memory Mb: 52.2
- Peak Memory Mb: 52.2

### Rdflib Get Lines

- **Mean time**: 9.1 ms
- **Min time**: 8.8 ms
- **Max time**: 10.4 ms
- **Std dev**: 330.1 μs
- **Rounds**: 99

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_lines
- Line Count: 97

### Rdflib Get Generators

- **Mean time**: 5.9 ms
- **Min time**: 5.7 ms
- **Max time**: 10.4 ms
- **Std dev**: 557.4 μs
- **Rounds**: 172

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_generators
- Generator Count: 39

### Rdflib Get Loads

- **Mean time**: 15.0 ms
- **Min time**: 14.7 ms
- **Max time**: 15.8 ms
- **Std dev**: 256.5 μs
- **Rounds**: 64

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_loads
- Load Count: 73

### Rdflib Get Substations

- **Mean time**: 19.2 ms
- **Min time**: 18.8 ms
- **Max time**: 19.9 ms
- **Std dev**: 289.9 μs
- **Rounds**: 55

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_substations
- Substation Count: 57

### Rdflib Export Svedala

- **Mean time**: 1.33 s
- **Min time**: 1.32 s
- **Max time**: 1.35 s
- **Std dev**: 10.8 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: svedala
- Display Name: RDFlib
- Color: #f1c40f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 10.9
