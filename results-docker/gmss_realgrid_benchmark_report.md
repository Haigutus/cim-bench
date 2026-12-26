# Benchmark Report

**Generated from**: `results-docker/gmss_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Gmss Load Realgrid

- **Mean time**: 15.71 s
- **Min time**: 14.62 s
- **Max time**: 16.52 s
- **Std dev**: 720.4 ms
- **Rounds**: 5

**Metrics**:
- Library: gmss
- Dataset: realgrid
- Display Name: GMSS CIM
- Color: #512bd4
- Tags: ['parser', 'query', 'sparql', 'c#']
- Library Version: 10.1.1.229
- Library Dependencies: {'dotnet': '10.0.16', 'GridLab.Abp.Rdf': '10.1.1.585', 'Volo.Abp.Core': '10.1.1', 'dotNetRdf.Core': '3.5.1'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triples: 1080282
- Memory Mb: 2766.7
- Peak Memory Mb: 2766.7

### Gmss Get Generators

- **Mean time**: 59.6 ms
- **Min time**: 51.1 ms
- **Max time**: 78.0 ms
- **Std dev**: 7.4 ms
- **Rounds**: 17

**Metrics**:
- Library: gmss
- Dataset: realgrid
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_generators
- Generator Count: 1347

### Gmss Get Loads

- **Mean time**: 1.09 s
- **Min time**: 816.9 ms
- **Max time**: 1.51 s
- **Std dev**: 303.9 ms
- **Rounds**: 5

**Metrics**:
- Library: gmss
- Dataset: realgrid
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_loads
- Load Count: 6687

### Gmss Get Substations

- **Mean time**: 92.9 ms
- **Min time**: 82.4 ms
- **Max time**: 108.8 ms
- **Std dev**: 8.5 ms
- **Rounds**: 10

**Metrics**:
- Library: gmss
- Dataset: realgrid
- Display Name: GMSS CIM
- Color: #512bd4
- Query Type: get_substations
- Substation Count: 4875
