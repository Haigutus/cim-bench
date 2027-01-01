# Benchmark Report

**Generated from**: `results-docker/triplets_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Triplets Load Svedala

- **Mean time**: 8.4 ms
- **Min time**: 7.7 ms
- **Max time**: 10.1 ms
- **Std dev**: 457.0 μs
- **Rounds**: 52

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Tags: ['parser', 'serializer', 'validator', 'query', 'python']
- Library Version: 0.3.2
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
- Memory Mb: 40.9
- Peak Memory Mb: 40.9

### Triplets Get Lines

- **Mean time**: 4.1 ms
- **Min time**: 3.7 ms
- **Max time**: 5.1 ms
- **Std dev**: 254.6 μs
- **Rounds**: 189

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_lines
- Line Count: 97

### Triplets Get Generators

- **Mean time**: 1.6 ms
- **Min time**: 1.2 ms
- **Max time**: 3.1 ms
- **Std dev**: 250.5 μs
- **Rounds**: 645

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_generators
- Generator Count: 39

### Triplets Get Loads

- **Mean time**: 2.0 ms
- **Min time**: 1.5 ms
- **Max time**: 3.3 ms
- **Std dev**: 285.4 μs
- **Rounds**: 424

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_loads
- Load Count: 73

### Triplets Get Substations

- **Mean time**: 1.2 ms
- **Min time**: 862.6 μs
- **Max time**: 2.4 ms
- **Std dev**: 175.3 μs
- **Rounds**: 781

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_substations
- Substation Count: 57

### Triplets Export Svedala

- **Mean time**: 64.3 ms
- **Min time**: 59.8 ms
- **Max time**: 79.7 ms
- **Std dev**: 5.2 ms
- **Rounds**: 16

**Metrics**:
- Library: triplets
- Dataset: svedala
- Display Name: triplets
- Color: #1f77b4
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 7.7
