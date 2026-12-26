# Benchmark Report

**Generated from**: `results-docker/graphdb_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Graphdb Load Svedala

- **Mean time**: 474.8 ms
- **Min time**: 448.1 ms
- **Max time**: 548.7 ms
- **Std dev**: 42.2 ms
- **Rounds**: 5

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 10.8.14
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triples: 84976
- Java Version: 25.0.5.1
- Memory Mb: 777.2
- Peak Memory Mb: 777.2

### Graphdb Get Lines

- **Mean time**: 6.0 ms
- **Min time**: 3.7 ms
- **Max time**: 18.8 ms
- **Std dev**: 3.2 ms
- **Rounds**: 80

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_lines
- Line Count: 97

### Graphdb Get Generators

- **Mean time**: 5.7 ms
- **Min time**: 3.2 ms
- **Max time**: 32.6 ms
- **Std dev**: 3.2 ms
- **Rounds**: 86

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_generators
- Generator Count: 39

### Graphdb Get Loads

- **Mean time**: 908.6 μs
- **Min time**: 653.9 μs
- **Max time**: 22.4 ms
- **Std dev**: 1.1 ms
- **Rounds**: 726

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_loads
- Load Count: 73

### Graphdb Get Substations

- **Mean time**: 1.2 ms
- **Min time**: 691.0 μs
- **Max time**: 22.4 ms
- **Std dev**: 1.1 ms
- **Rounds**: 395

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_substations
- Substation Count: 57

### Graphdb Export Svedala

- **Mean time**: 164.6 ms
- **Min time**: 159.1 ms
- **Max time**: 170.0 ms
- **Std dev**: 3.3 ms
- **Rounds**: 7

**Metrics**:
- Library: graphdb
- Dataset: svedala
- Display Name: GraphDB
- Color: #2c3e50
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 15.6
