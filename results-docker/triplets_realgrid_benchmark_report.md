# Benchmark Report

**Generated from**: `results-docker/triplets_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Triplets Load Realgrid

- **Mean time**: 103.6 ms
- **Min time**: 101.3 ms
- **Max time**: 107.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 8

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Tags: ['parser', 'serializer', 'validator', 'query', 'python']
- Library Version: 0.3.0
- Library Dependencies: {'pandas': '3.1.2', 'lxml': '6.2.1', 'polars': '2.2.0', 'pyarrow': '25.0.1'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triplets Count: 1146215
- Memory Mb: 201.6
- Peak Memory Mb: 278.7

### Triplets Get Lines

- **Mean time**: 10.4 ms
- **Min time**: 9.4 ms
- **Max time**: 11.5 ms
- **Std dev**: 441.2 μs
- **Rounds**: 86

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_lines
- Line Count: 7561

### Triplets Get Generators

- **Mean time**: 7.1 ms
- **Min time**: 6.3 ms
- **Max time**: 8.1 ms
- **Std dev**: 386.4 μs
- **Rounds**: 150

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_generators
- Generator Count: 1347

### Triplets Get Loads

- **Mean time**: 10.2 ms
- **Min time**: 9.6 ms
- **Max time**: 11.4 ms
- **Std dev**: 452.7 μs
- **Rounds**: 91

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_loads
- Load Count: 6687

### Triplets Get Substations

- **Mean time**: 6.0 ms
- **Min time**: 5.3 ms
- **Max time**: 7.4 ms
- **Std dev**: 360.7 μs
- **Rounds**: 156

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_substations
- Substation Count: 4875

### Triplets Export Realgrid

- **Mean time**: 698.1 ms
- **Min time**: 686.4 ms
- **Max time**: 718.7 ms
- **Std dev**: 14.5 ms
- **Rounds**: 5

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 4.1
