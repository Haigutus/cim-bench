# Benchmark Report

**Generated from**: `results-docker/pypowsybl_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Pypowsybl Load Realgrid

- **Mean time**: 2.92 s
- **Min time**: 2.83 s
- **Max time**: 2.99 s
- **Std dev**: 70.1 ms
- **Rounds**: 5

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Tags: ['parser', 'serializer', 'query', 'powerflow-tool', 'python', 'java']
- Library Version: 1.18.0
- Library Dependencies: {'prettytable': '3.19.0', 'pandas': '3.1.2', 'networkx': '3.7'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6051, 'Terminal.TopologicalNode': None, 'SynchronousMachine': 1347, 'Substation': 4791}
- Not Comparable: {'Substation': 'PowSyBl joins substations that a transformer connects', 'SvVoltage.v': 'one voltage per bus that PowSyBl calculates', 'Terminal.TopologicalNode': 'PowSyBl calculates the topology itself', 'BaseVoltage.nominalVoltage': 'becomes a value of the voltage level'}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4791
- Buses: 6051
- Memory Mb: 1204.6
- Peak Memory Mb: 1204.6

### Pypowsybl Get Lines

- **Mean time**: 28.4 ms
- **Min time**: 27.9 ms
- **Max time**: 29.6 ms
- **Std dev**: 372.3 μs
- **Rounds**: 36

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_lines
- Line Count: 7561

### Pypowsybl Get Generators

- **Mean time**: 2.3 ms
- **Min time**: 2.3 ms
- **Max time**: 3.0 ms
- **Std dev**: 67.2 μs
- **Rounds**: 340

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_generators
- Generator Count: 1347

### Pypowsybl Get Loads

- **Mean time**: 16.7 ms
- **Min time**: 15.7 ms
- **Max time**: 35.8 ms
- **Std dev**: 2.5 ms
- **Rounds**: 61

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_loads
- Load Count: 6687

### Pypowsybl Get Substations

- **Mean time**: 3.2 ms
- **Min time**: 3.1 ms
- **Max time**: 4.7 ms
- **Std dev**: 167.0 μs
- **Rounds**: 211

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_substations
- Substation Count: 4791

### Pypowsybl Export Realgrid

- **Mean time**: 1.41 s
- **Min time**: 1.41 s
- **Max time**: 1.42 s
- **Std dev**: 4.4 ms
- **Rounds**: 5

**Metrics**:
- Library: pypowsybl
- Dataset: realgrid
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6433, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 8496}
- Export Differences: {'EnergyConsumer.p': '6433 of 6687', 'enumeration values': '8496 of 41423'}
- Exported Mb: 81.5
