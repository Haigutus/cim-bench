# Benchmark Report

**Generated from**: `results-docker/gmss_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Gmss Load Svedala

- **Mean time**: 1.30 s
- **Min time**: 1.17 s
- **Max time**: 1.44 s
- **Std dev**: 105.4 ms
- **Rounds**: 5

**Metrics**:
- Library: gmss
- Dataset: svedala
- Display Name: GMSS CIM
- Color: #512bd4
- Tags: ['parser', 'query', 'sparql', 'c#']
- Library Version: 10.1.1.229
- Library Dependencies: {'dotnet': '10.0.16', 'GridLab.Abp.Rdf': '10.1.1.585', 'Volo.Abp.Core': '10.1.1', 'dotNetRdf.Core': '3.5.1'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triples: 84976
- Memory Mb: 275.1
- Peak Memory Mb: 275.1

### Gmss Get Lines

- **Mean time**: 2.45 s
- **Min time**: 2.38 s
- **Max time**: 2.52 s
- **Std dev**: 68.1 ms
- **Rounds**: 5

**Metrics**:
- Library: gmss
- Dataset: svedala
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_lines
- Line Count: 97

### Gmss Get Generators

- **Mean time**: 2.5 ms
- **Min time**: 1.9 ms
- **Max time**: 4.3 ms
- **Std dev**: 358.3 μs
- **Rounds**: 368

**Metrics**:
- Library: gmss
- Dataset: svedala
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_generators
- Generator Count: 39

### Gmss Get Loads

- **Mean time**: 33.3 ms
- **Min time**: 28.3 ms
- **Max time**: 42.4 ms
- **Std dev**: 2.8 ms
- **Rounds**: 38

**Metrics**:
- Library: gmss
- Dataset: svedala
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_loads
- Load Count: 73

### Gmss Get Substations

- **Mean time**: 697.8 μs
- **Min time**: 504.4 μs
- **Max time**: 4.1 ms
- **Std dev**: 207.5 μs
- **Rounds**: 1107

**Metrics**:
- Library: gmss
- Dataset: svedala
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_substations
- Substation Count: 57
