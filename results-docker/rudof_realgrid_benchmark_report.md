# Benchmark Report

**Generated from**: `results-docker/rudof_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rudof Load Realgrid

- **Mean time**: 3.48 s
- **Min time**: 3.46 s
- **Max time**: 3.50 s
- **Std dev**: 16.1 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'python', 'rust']
- Library Version: 0.3.50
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
- Memory Mb: 1146.5
- Peak Memory Mb: 1255.9

### Rudof Get Lines

- **Mean time**: 224.95 s
- **Min time**: 224.95 s
- **Max time**: 224.95 s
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

- **Mean time**: 5.90 s
- **Min time**: 5.87 s
- **Max time**: 5.94 s
- **Std dev**: 25.0 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_generators
- Generator Count: 1347

### Rudof Get Loads

- **Mean time**: 223.0 ms
- **Min time**: 216.8 ms
- **Max time**: 230.4 ms
- **Std dev**: 5.7 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_loads
- Load Count: 6687

### Rudof Get Substations

- **Mean time**: 26.22 s
- **Min time**: 26.03 s
- **Max time**: 26.38 s
- **Std dev**: 126.5 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_substations
- Substation Count: 4875

### Rudof Export Realgrid

- **Mean time**: 959.4 ms
- **Min time**: 949.4 ms
- **Max time**: 971.7 ms
- **Std dev**: 9.3 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: realgrid
- Display Name: rudof
- Color: #7f7f7f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 137.1
