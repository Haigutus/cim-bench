# Benchmark Report

**Generated from**: `results-docker/triplets_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Triplets Load Realgrid

- **Mean time**: 92.6 ms
- **Min time**: 90.8 ms
- **Max time**: 94.6 ms
- **Std dev**: 1.5 ms
- **Rounds**: 9

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Tags: ['parser', 'serializer', 'validator', 'query', 'python']
- Library Version: 0.3.2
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
- Memory Mb: 203.5
- Peak Memory Mb: 282.6

### Triplets Get Lines

- **Mean time**: 10.5 ms
- **Min time**: 9.5 ms
- **Max time**: 11.9 ms
- **Std dev**: 463.8 μs
- **Rounds**: 83

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_lines
- Line Count: 7561

### Triplets Get Generators

- **Mean time**: 7.0 ms
- **Min time**: 6.2 ms
- **Max time**: 8.2 ms
- **Std dev**: 415.7 μs
- **Rounds**: 138

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_generators
- Generator Count: 1347

### Triplets Get Loads

- **Mean time**: 10.3 ms
- **Min time**: 9.4 ms
- **Max time**: 11.9 ms
- **Std dev**: 553.0 μs
- **Rounds**: 104

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_loads
- Load Count: 6687

### Triplets Get Substations

- **Mean time**: 6.0 ms
- **Min time**: 5.4 ms
- **Max time**: 7.0 ms
- **Std dev**: 336.5 μs
- **Rounds**: 154

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Query Type: get_substations
- Substation Count: 4875

### Triplets Export Realgrid

- **Mean time**: 453.0 ms
- **Min time**: 436.9 ms
- **Max time**: 466.6 ms
- **Std dev**: 12.0 ms
- **Rounds**: 5

**Metrics**:
- Library: triplets
- Dataset: realgrid
- Display Name: triplets
- Color: #1f77b4
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 89.0
