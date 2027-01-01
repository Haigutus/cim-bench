# Benchmark Report

**Generated from**: `results-docker/rudof_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rudof Load Realgrid

- **Mean time**: 4.09 s
- **Min time**: 4.05 s
- **Max time**: 4.18 s
- **Std dev**: 54.8 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'python', 'rust']
- Library Version: 0.3.57
- Library Dependencies: {}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triples: 1080282
- Memory Mb: 1232.3
- Peak Memory Mb: 1257.2

### Rudof Get Lines

- **Mean time**: 227.56 s
- **Min time**: 227.56 s
- **Max time**: 227.56 s
- **Std dev**: 0.0 μs
- **Rounds**: 1

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_lines
- Line Count: 7561

### Rudof Get Generators

- **Mean time**: 5.95 s
- **Min time**: 5.92 s
- **Max time**: 6.00 s
- **Std dev**: 34.1 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_generators
- Generator Count: 1347

### Rudof Get Loads

- **Mean time**: 223.7 ms
- **Min time**: 212.5 ms
- **Max time**: 234.0 ms
- **Std dev**: 9.9 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_loads
- Load Count: 6687

### Rudof Get Substations

- **Mean time**: 26.97 s
- **Min time**: 26.40 s
- **Max time**: 28.65 s
- **Std dev**: 954.2 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_substations
- Substation Count: 4875

### Rudof Export Realgrid

- **Mean time**: 975.5 ms
- **Min time**: 950.0 ms
- **Max time**: 1.01 s
- **Std dev**: 23.3 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 135.6
