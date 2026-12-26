# Benchmark Report

**Generated from**: `results-docker/cimgraph_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Cimgraph Load Svedala

- **Mean time**: 638.2 ms
- **Min time**: 629.3 ms
- **Max time**: 648.2 ms
- **Std dev**: 7.6 ms
- **Rounds**: 5

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Tags: ['parser', 'serializer', 'query', 'typed-model', 'python']
- Library Version: 0.6.1
- Library Dependencies: {'cim-profiles': '0.2.0', 'defusedxml': '0.7.1'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Objects: 14804
- Memory Mb: 61.3
- Peak Memory Mb: 61.3

### Cimgraph Get Lines

- **Mean time**: 0.3 μs
- **Min time**: 0.2 μs
- **Max time**: 2.2 μs
- **Std dev**: 0.0 μs
- **Rounds**: 183483

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_lines
- Line Count: 97

### Cimgraph Get Generators

- **Mean time**: 0.3 μs
- **Min time**: 0.2 μs
- **Max time**: 100.1 μs
- **Std dev**: 0.2 μs
- **Rounds**: 179178

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_generators
- Generator Count: 39

### Cimgraph Get Loads

- **Mean time**: 0.4 μs
- **Min time**: 0.4 μs
- **Max time**: 4.3 μs
- **Std dev**: 0.0 μs
- **Rounds**: 193050

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_loads
- Load Count: 73

### Cimgraph Get Substations

- **Mean time**: 0.3 μs
- **Min time**: 0.3 μs
- **Max time**: 4.0 μs
- **Std dev**: 0.0 μs
- **Rounds**: 196077

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_substations
- Substation Count: 57

### Cimgraph Export Svedala

- **Mean time**: 160.6 ms
- **Min time**: 159.9 ms
- **Max time**: 162.2 ms
- **Std dev**: 812.2 μs
- **Rounds**: 7

**Metrics**:
- Library: cimgraph
- Dataset: svedala
- Display Name: CIM-Graph
- Color: #9467bd
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 6.5
