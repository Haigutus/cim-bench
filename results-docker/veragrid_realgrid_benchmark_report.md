# Benchmark Report

**Generated from**: `results-docker/veragrid_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Veragrid Load Realgrid

- **Mean time**: 17.63 s
- **Min time**: 17.48 s
- **Max time**: 17.71 s
- **Std dev**: 100.7 ms
- **Rounds**: 5

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Tags: ['parser', 'serializer', 'query', 'powerflow-tool', 'python']
- Library Version: 7.0.5
- Library Dependencies: {'numpy': '2.5.5', 'mcp': '2.4.1', 'PySide6': '6.12.1', 'requests': '2.34.2', 'urllib3': '2.8.1', 'websockets': '17.4', 'opencv-python': '5.1.0.95', 'packaging': '26.4', 'VeraGridEngine': '7.0.5'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Memory Mb: 293.7
- Peak Memory Mb: 293.7

### Veragrid Get Lines

- **Mean time**: 51.1 μs
- **Min time**: 46.6 μs
- **Max time**: 175.9 μs
- **Std dev**: 3.3 μs
- **Rounds**: 17657

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_lines
- Line Count: 7561

### Veragrid Get Generators

- **Mean time**: 9.3 μs
- **Min time**: 8.9 μs
- **Max time**: 54.8 μs
- **Std dev**: 0.6 μs
- **Rounds**: 89759

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_generators
- Generator Count: 1347

### Veragrid Get Loads

- **Mean time**: 44.9 μs
- **Min time**: 43.1 μs
- **Max time**: 125.8 μs
- **Std dev**: 1.9 μs
- **Rounds**: 19273

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_loads
- Load Count: 6687

### Veragrid Get Substations

- **Mean time**: 31.5 μs
- **Min time**: 29.5 μs
- **Max time**: 87.5 μs
- **Std dev**: 1.5 μs
- **Rounds**: 28220

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_substations
- Substation Count: 4875

### Veragrid Export Realgrid

- **Mean time**: 15.70 s
- **Min time**: 15.34 s
- **Max time**: 16.15 s
- **Std dev**: 383.7 ms
- **Rounds**: 5

**Metrics**:
- Library: veragrid
- Dataset: realgrid
- Display Name: VeraGrid
- Color: #2ca02c
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 40076}
- Export Differences: {'enumeration values': '40076 of 41423'}
- Exported Mb: 80.0
