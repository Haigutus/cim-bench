# Benchmark Report

**Generated from**: `results-docker/pypowsybl_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Pypowsybl Load Svedala

- **Mean time**: 302.0 ms
- **Min time**: 260.4 ms
- **Max time**: 342.0 ms
- **Std dev**: 32.5 ms
- **Rounds**: 5

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Tags: ['parser', 'serializer', 'query', 'powerflow-tool', 'python', 'java']
- Library Version: 1.18.0
- Library Dependencies: {'prettytable': '3.19.0', 'pandas': '3.1.2', 'networkx': '3.7'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 100, 'Terminal.TopologicalNode': None, 'BaseVoltage.nominalVoltage': None, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {'Substation': 'PowSyBl joins substations that a transformer connects', 'SvVoltage.v': 'one voltage per bus that PowSyBl calculates', 'Terminal.TopologicalNode': 'PowSyBl calculates the topology itself', 'BaseVoltage.nominalVoltage': 'becomes a value of the voltage level'}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Buses: 105
- Memory Mb: 192.2
- Peak Memory Mb: 192.2

### Pypowsybl Get Lines

- **Mean time**: 412.8 μs
- **Min time**: 399.4 μs
- **Max time**: 690.2 μs
- **Std dev**: 16.6 μs
- **Rounds**: 2083

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_lines
- Line Count: 97

### Pypowsybl Get Generators

- **Mean time**: 243.5 μs
- **Min time**: 229.3 μs
- **Max time**: 1.6 ms
- **Std dev**: 41.7 μs
- **Rounds**: 3177

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_generators
- Generator Count: 39

### Pypowsybl Get Loads

- **Mean time**: 168.7 μs
- **Min time**: 162.4 μs
- **Max time**: 699.2 μs
- **Std dev**: 12.3 μs
- **Rounds**: 4105

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_loads
- Load Count: 73

### Pypowsybl Get Substations

- **Mean time**: 108.2 μs
- **Min time**: 97.3 μs
- **Max time**: 37.1 ms
- **Std dev**: 440.8 μs
- **Rounds**: 7042

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Query Type: get_substations
- Substation Count: 57

### Pypowsybl Export Svedala

- **Mean time**: 120.7 ms
- **Min time**: 119.3 ms
- **Max time**: 122.4 ms
- **Std dev**: 1.0 ms
- **Rounds**: 9

**Metrics**:
- Library: pypowsybl
- Dataset: svedala
- Display Name: PyPowSyBl
- Color: #ff7f0e
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 196, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 8, 'enumeration values': 270}
- Export Differences: {'SvVoltage.v': '196 of 118', 'BaseVoltage.nominalVoltage': '8 of 20', 'enumeration values': '270 of 399'}
- Exported Mb: 7.1
