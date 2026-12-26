# Benchmark Report

**Generated from**: `results-docker/cimgraph_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Cimgraph Load Realgrid

- **Mean time**: 18.72 s
- **Min time**: 16.54 s
- **Max time**: 20.27 s
- **Std dev**: 1.38 s
- **Rounds**: 5

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Tags: ['parser', 'serializer', 'query', 'typed-model', 'python']
- Library Version: 0.6.1
- Library Dependencies: {'cim-profiles': '0.2.0', 'defusedxml': '0.7.1'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Objects: 149162
- Memory Mb: 590.5
- Peak Memory Mb: 590.5

### Cimgraph Get Lines

- **Mean time**: 0.3 μs
- **Min time**: 0.3 μs
- **Max time**: 3.2 μs
- **Std dev**: 0.0 μs
- **Rounds**: 172088

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_lines
- Line Count: 7561

### Cimgraph Get Generators

- **Mean time**: 0.3 μs
- **Min time**: 0.3 μs
- **Max time**: 3.7 μs
- **Std dev**: 0.0 μs
- **Rounds**: 196499

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_generators
- Generator Count: 1347

### Cimgraph Get Loads

- **Mean time**: 0.4 μs
- **Min time**: 0.4 μs
- **Max time**: 4.5 μs
- **Std dev**: 0.0 μs
- **Rounds**: 199641

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_loads
- Load Count: 6687

### Cimgraph Get Substations

- **Mean time**: 0.3 μs
- **Min time**: 0.3 μs
- **Max time**: 2.2 μs
- **Std dev**: 0.0 μs
- **Rounds**: 190115

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Query Type: get_substations
- Substation Count: 4875

### Cimgraph Export Realgrid

- **Mean time**: 2.40 s
- **Min time**: 2.39 s
- **Max time**: 2.42 s
- **Std dev**: 11.6 ms
- **Rounds**: 5

**Metrics**:
- Library: cimgraph
- Dataset: realgrid
- Display Name: CIM-Graph
- Color: #9467bd
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 98.5
