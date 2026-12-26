# Benchmark Report

**Generated from**: `results-docker/libcimpp_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Libcimpp Load Svedala

- **Mean time**: 96.1 ms
- **Min time**: 94.2 ms
- **Max time**: 98.7 ms
- **Std dev**: 1.4 ms
- **Rounds**: 11

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Tags: ['parser', 'serializer', 'query', 'typed-model', 'c++']
- Library Version: 2.3.1
- Library Dependencies: {}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Memory Mb: 11.2
- Peak Memory Mb: 11.2

### Libcimpp Get Lines

- **Mean time**: 267.0 μs
- **Min time**: 252.0 μs
- **Max time**: 349.6 μs
- **Std dev**: 5.9 μs
- **Rounds**: 3804

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Query Type: get_lines
- Line Count: 97

### Libcimpp Get Generators

- **Mean time**: 265.8 μs
- **Min time**: 242.6 μs
- **Max time**: 428.1 μs
- **Std dev**: 10.3 μs
- **Rounds**: 3617

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Query Type: get_generators
- Generator Count: 39

### Libcimpp Get Loads

- **Mean time**: 262.3 μs
- **Min time**: 249.1 μs
- **Max time**: 357.1 μs
- **Std dev**: 6.0 μs
- **Rounds**: 3843

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Query Type: get_loads
- Load Count: 73

### Libcimpp Get Substations

- **Mean time**: 264.8 μs
- **Min time**: 253.1 μs
- **Max time**: 389.7 μs
- **Std dev**: 5.3 μs
- **Rounds**: 3661

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Query Type: get_substations
- Substation Count: 57

### Libcimpp Export Svedala

- **Mean time**: 257.3 ms
- **Min time**: 255.3 ms
- **Max time**: 258.4 ms
- **Std dev**: 1.2 ms
- **Rounds**: 5

**Metrics**:
- Library: libcimpp
- Dataset: svedala
- Display Name: libcimpp
- Color: #000000
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 6.9
