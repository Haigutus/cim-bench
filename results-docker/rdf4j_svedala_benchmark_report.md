# Benchmark Report

**Generated from**: `results-docker/rdf4j_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rdf4J Load Svedala

- **Mean time**: 185.2 ms
- **Min time**: 173.4 ms
- **Max time**: 221.5 ms
- **Std dev**: 20.6 ms
- **Rounds**: 5

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 6.1.0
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
- Memory Mb: 230.0
- Peak Memory Mb: 230.0

### Rdf4J Get Lines

- **Mean time**: 3.3 ms
- **Min time**: 965.7 μs
- **Max time**: 7.8 ms
- **Std dev**: 1.5 ms
- **Rounds**: 142

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_lines
- Line Count: 97

### Rdf4J Get Generators

- **Mean time**: 2.4 ms
- **Min time**: 1.4 ms
- **Max time**: 35.0 ms
- **Std dev**: 2.3 ms
- **Rounds**: 210

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_generators
- Generator Count: 39

### Rdf4J Get Loads

- **Mean time**: 614.8 μs
- **Min time**: 485.9 μs
- **Max time**: 25.9 ms
- **Std dev**: 760.2 μs
- **Rounds**: 1137

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_loads
- Load Count: 73

### Rdf4J Get Substations

- **Mean time**: 636.3 μs
- **Min time**: 368.4 μs
- **Max time**: 2.4 ms
- **Std dev**: 294.0 μs
- **Rounds**: 512

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_substations
- Substation Count: 57

### Rdf4J Export Svedala

- **Mean time**: 71.2 ms
- **Min time**: 64.3 ms
- **Max time**: 78.5 ms
- **Std dev**: 5.7 ms
- **Rounds**: 11

**Metrics**:
- Library: rdf4j
- Dataset: svedala
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 9.3
