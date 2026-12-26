# Benchmark Report

**Generated from**: `results-docker/opencgmes_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Opencgmes Load Realgrid

- **Mean time**: 1.27 s
- **Min time**: 1.20 s
- **Max time**: 1.33 s
- **Std dev**: 58.2 ms
- **Rounds**: 5

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 1.4.0
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1', 'jena': '6.2.0'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triples: 1080249
- Java Version: 25.0.5.1
- Memory Mb: 850.2
- Peak Memory Mb: 850.2

### Opencgmes Get Lines

- **Mean time**: 213.0 ms
- **Min time**: 205.0 ms
- **Max time**: 219.4 ms
- **Std dev**: 5.3 ms
- **Rounds**: 5

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_lines
- Line Count: 7561

### Opencgmes Get Generators

- **Mean time**: 30.9 ms
- **Min time**: 26.8 ms
- **Max time**: 43.5 ms
- **Std dev**: 3.9 ms
- **Rounds**: 25

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_generators
- Generator Count: 1347

### Opencgmes Get Loads

- **Mean time**: 110.5 ms
- **Min time**: 108.2 ms
- **Max time**: 113.6 ms
- **Std dev**: 2.0 ms
- **Rounds**: 10

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_loads
- Load Count: 6687

### Opencgmes Get Substations

- **Mean time**: 36.6 ms
- **Min time**: 30.9 ms
- **Max time**: 50.7 ms
- **Std dev**: 5.0 ms
- **Rounds**: 20

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_substations
- Substation Count: 4875

### Opencgmes Export Realgrid

- **Mean time**: 5.89 s
- **Min time**: 5.78 s
- **Max time**: 6.05 s
- **Std dev**: 113.6 ms
- **Rounds**: 5

**Metrics**:
- Library: opencgmes
- Dataset: realgrid
- Display Name: OpenCGMES
- Color: #e91e63
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 97.4
