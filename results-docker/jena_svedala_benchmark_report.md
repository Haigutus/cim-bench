# Benchmark Report

**Generated from**: `results-docker/jena_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Jena Load Svedala

- **Mean time**: 118.5 ms
- **Min time**: 105.2 ms
- **Max time**: 140.3 ms
- **Std dev**: 13.3 ms
- **Rounds**: 5

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 6.4.0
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
- Memory Mb: 210.4
- Peak Memory Mb: 210.4

### Jena Get Lines

- **Mean time**: 4.3 ms
- **Min time**: 2.2 ms
- **Max time**: 36.1 ms
- **Std dev**: 4.4 ms
- **Rounds**: 109

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_lines
- Line Count: 97

### Jena Get Generators

- **Mean time**: 2.7 ms
- **Min time**: 1.3 ms
- **Max time**: 24.2 ms
- **Std dev**: 2.5 ms
- **Rounds**: 155

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_generators
- Generator Count: 39

### Jena Get Loads

- **Mean time**: 690.1 μs
- **Min time**: 504.0 μs
- **Max time**: 16.2 ms
- **Std dev**: 1.2 ms
- **Rounds**: 735

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_loads
- Load Count: 73

### Jena Get Substations

- **Mean time**: 957.9 μs
- **Min time**: 453.6 μs
- **Max time**: 18.9 ms
- **Std dev**: 1.2 ms
- **Rounds**: 283

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_substations
- Substation Count: 57

### Jena Export Svedala

- **Mean time**: 318.6 ms
- **Min time**: 293.0 ms
- **Max time**: 391.6 ms
- **Std dev**: 41.1 ms
- **Rounds**: 5

**Metrics**:
- Library: jena
- Dataset: svedala
- Display Name: Apache Jena
- Color: #d62728
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 7.5
