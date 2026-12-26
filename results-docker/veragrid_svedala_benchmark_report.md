# Benchmark Report

**Generated from**: `results-docker/veragrid_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Veragrid Load Svedala

- **Mean time**: 667.4 ms
- **Min time**: 656.0 ms
- **Max time**: 674.9 ms
- **Std dev**: 7.2 ms
- **Rounds**: 5

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Tags: ['parser', 'serializer', 'query', 'powerflow-tool', 'python']
- Library Version: 7.0.5
- Library Dependencies: {'numpy': '2.5.5', 'mcp': '2.4.1', 'PySide6': '6.12.1', 'requests': '2.34.2', 'urllib3': '2.8.1', 'websockets': '17.4', 'opencv-python': '5.1.0.95', 'packaging': '26.4', 'VeraGridEngine': '7.0.5'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Memory Mb: 25.6
- Peak Memory Mb: 25.6

### Veragrid Get Lines

- **Mean time**: 0.9 μs
- **Min time**: 0.8 μs
- **Max time**: 4.3 μs
- **Std dev**: 0.1 μs
- **Rounds**: 103756

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_lines
- Line Count: 97

### Veragrid Get Generators

- **Mean time**: 0.5 μs
- **Min time**: 0.4 μs
- **Max time**: 4.9 μs
- **Std dev**: 0.0 μs
- **Rounds**: 185184

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_generators
- Generator Count: 39

### Veragrid Get Loads

- **Mean time**: 1.0 μs
- **Min time**: 0.9 μs
- **Max time**: 26.1 μs
- **Std dev**: 0.2 μs
- **Rounds**: 193799

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_loads
- Load Count: 73

### Veragrid Get Substations

- **Mean time**: 0.6 μs
- **Min time**: 0.5 μs
- **Max time**: 5.0 μs
- **Std dev**: 0.0 μs
- **Rounds**: 157432

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Query Type: get_substations
- Substation Count: 57

### Veragrid Export Svedala

- **Mean time**: 1.44 s
- **Min time**: 1.24 s
- **Max time**: 1.54 s
- **Std dev**: 117.5 ms
- **Rounds**: 5

**Metrics**:
- Library: veragrid
- Dataset: svedala
- Display Name: VeraGrid
- Color: #2ca02c
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 10, 'enumeration values': 399}
- Export Differences: {'BaseVoltage.nominalVoltage': '10 of 20'}
- Exported Mb: 6.8
