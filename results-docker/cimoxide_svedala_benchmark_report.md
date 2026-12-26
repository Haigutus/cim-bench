# Benchmark Report

**Generated from**: `results-docker/cimoxide_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Cimoxide Load Svedala

- **Mean time**: 26.4 ms
- **Min time**: 21.1 ms
- **Max time**: 29.1 ms
- **Std dev**: 2.4 ms
- **Rounds**: 30

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Tags: ['parser', 'serializer', 'validator', 'query', 'typed-model', 'python', 'rust']
- Library Version: 0.8.1
- Library Dependencies: {}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Objects: 14530
- Memory Mb: 23.6
- Peak Memory Mb: 25.9

### Cimoxide Get Lines

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 0.7 μs
- **Std dev**: 0.0 μs
- **Rounds**: 84154

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_lines
- Line Count: 97

### Cimoxide Get Generators

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 2.4 μs
- **Std dev**: 0.0 μs
- **Rounds**: 76075

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_generators
- Generator Count: 39

### Cimoxide Get Loads

- **Mean time**: 0.5 μs
- **Min time**: 0.4 μs
- **Max time**: 9.4 μs
- **Std dev**: 0.1 μs
- **Rounds**: 189394

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_loads
- Load Count: 73

### Cimoxide Get Substations

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 0.5 μs
- **Std dev**: 0.0 μs
- **Rounds**: 76424

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_substations
- Substation Count: 57

### Cimoxide Export Svedala

- **Mean time**: 35.7 ms
- **Min time**: 34.1 ms
- **Max time**: 45.6 ms
- **Std dev**: 2.2 ms
- **Rounds**: 31

**Metrics**:
- Library: cimoxide
- Dataset: svedala
- Display Name: cimoxide
- Color: #ce422b
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 6.7
