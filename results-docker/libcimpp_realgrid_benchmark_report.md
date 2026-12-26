# Benchmark Report

**Generated from**: `results-docker/libcimpp_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Libcimpp Load Realgrid

- **Mean time**: 3.00 s
- **Min time**: 2.95 s
- **Max time**: 3.06 s
- **Std dev**: 47.6 ms
- **Rounds**: 5

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Tags: ['parser', 'serializer', 'query', 'typed-model', 'c++']
- Library Version: 2.3.1
- Library Dependencies: {}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Memory Mb: 132.9
- Peak Memory Mb: 132.9

### Libcimpp Get Lines

- **Mean time**: 4.6 ms
- **Min time**: 4.1 ms
- **Max time**: 11.1 ms
- **Std dev**: 1.0 ms
- **Rounds**: 215

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Query Type: get_lines
- Line Count: 7561

### Libcimpp Get Generators

- **Mean time**: 4.8 ms
- **Min time**: 4.4 ms
- **Max time**: 7.1 ms
- **Std dev**: 448.5 μs
- **Rounds**: 181

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Query Type: get_generators
- Generator Count: 1347

### Libcimpp Get Loads

- **Mean time**: 4.9 ms
- **Min time**: 4.4 ms
- **Max time**: 10.9 ms
- **Std dev**: 721.2 μs
- **Rounds**: 190

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Query Type: get_loads
- Load Count: 6687

### Libcimpp Get Substations

- **Mean time**: 4.9 ms
- **Min time**: 4.3 ms
- **Max time**: 10.1 ms
- **Std dev**: 665.5 μs
- **Rounds**: 181

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Query Type: get_substations
- Substation Count: 4875

### Libcimpp Export Realgrid

- **Mean time**: 4.32 s
- **Min time**: 4.30 s
- **Max time**: 4.36 s
- **Std dev**: 23.9 ms
- **Rounds**: 5

**Metrics**:
- Library: libcimpp
- Dataset: realgrid
- Display Name: libcimpp
- Color: #000000
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 87.5
