# Benchmark Report

**Generated from**: `results-docker/triplets_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Triplets Load Svedala

- **Mean time**: 9.6 ms
- **Min time**: 8.9 ms
- **Max time**: 11.0 ms
- **Std dev**: 515.3 μs
- **Rounds**: 32

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Tags: ['parser', 'serializer', 'validator', 'query', 'python']
- Library Version: 0.3.0
- Library Dependencies: {'pandas': '3.1.2', 'lxml': '6.2.1', 'polars': '2.2.0', 'pyarrow': '25.0.1'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triplets Count: 95539
- Memory Mb: 40.6
- Peak Memory Mb: 40.6

### Triplets Get Lines

- **Mean time**: 4.3 ms
- **Min time**: 3.8 ms
- **Max time**: 6.2 ms
- **Std dev**: 400.5 μs
- **Rounds**: 164

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_lines
- Line Count: 97

### Triplets Get Generators

- **Mean time**: 1.6 ms
- **Min time**: 1.1 ms
- **Max time**: 5.5 ms
- **Std dev**: 308.1 μs
- **Rounds**: 637

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_generators
- Generator Count: 39

### Triplets Get Loads

- **Mean time**: 2.1 ms
- **Min time**: 1.5 ms
- **Max time**: 5.4 ms
- **Std dev**: 381.7 μs
- **Rounds**: 404

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_loads
- Load Count: 73

### Triplets Get Substations

- **Mean time**: 1.2 ms
- **Min time**: 887.0 μs
- **Max time**: 3.6 ms
- **Std dev**: 210.9 μs
- **Rounds**: 968

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_substations
- Substation Count: 57

### Triplets Export Svedala

- **Mean time**: 106.9 ms
- **Min time**: 102.9 ms
- **Max time**: 114.8 ms
- **Std dev**: 3.3 ms
- **Rounds**: 10

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 1.1
