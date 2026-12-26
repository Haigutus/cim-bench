# Benchmark Report

**Generated from**: `results-docker/cimoxide_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Cimoxide Load Realgrid

- **Mean time**: 353.9 ms
- **Min time**: 342.9 ms
- **Max time**: 364.2 ms
- **Std dev**: 8.7 ms
- **Rounds**: 5

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Tags: ['parser', 'serializer', 'validator', 'query', 'typed-model', 'python', 'rust']
- Library Version: 0.8.1
- Library Dependencies: {}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Objects: 149166
- Memory Mb: 201.5
- Peak Memory Mb: 285.2

### Cimoxide Get Lines

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 7.0 μs
- **Std dev**: 0.0 μs
- **Rounds**: 83037

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_lines
- Line Count: 7561

### Cimoxide Get Generators

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 2.8 μs
- **Std dev**: 0.0 μs
- **Rounds**: 74991

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_generators
- Generator Count: 1347

### Cimoxide Get Loads

- **Mean time**: 0.5 μs
- **Min time**: 0.5 μs
- **Max time**: 13.6 μs
- **Std dev**: 0.1 μs
- **Rounds**: 174522

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_loads
- Load Count: 6687

### Cimoxide Get Substations

- **Mean time**: 0.1 μs
- **Min time**: 0.1 μs
- **Max time**: 0.8 μs
- **Std dev**: 0.0 μs
- **Rounds**: 75104

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Query Type: get_substations
- Substation Count: 4875

### Cimoxide Export Realgrid

- **Mean time**: 495.6 ms
- **Min time**: 489.7 ms
- **Max time**: 498.7 ms
- **Std dev**: 3.7 ms
- **Rounds**: 5

**Metrics**:
- Library: cimoxide
- Dataset: realgrid
- Display Name: cimoxide
- Color: #ce422b
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 0}
- Export Differences: {'enumeration values': '0 of 41423'}
- Exported Mb: 84.1
