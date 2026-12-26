# Benchmark Report

**Generated from**: `results-docker/opencgmes_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Opencgmes Load Svedala

- **Mean time**: 91.4 ms
- **Min time**: 65.5 ms
- **Max time**: 187.8 ms
- **Std dev**: 54.0 ms
- **Rounds**: 5

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 1.4.0
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1', 'jena': '6.2.0'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triples: 84935
- Java Version: 25.0.5.1
- Memory Mb: 206.7
- Peak Memory Mb: 206.7

### Opencgmes Get Lines

- **Mean time**: 7.7 ms
- **Min time**: 3.1 ms
- **Max time**: 36.9 ms
- **Std dev**: 6.3 ms
- **Rounds**: 55

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_lines
- Line Count: 97

### Opencgmes Get Generators

- **Mean time**: 2.5 ms
- **Min time**: 1.4 ms
- **Max time**: 30.7 ms
- **Std dev**: 2.5 ms
- **Rounds**: 208

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_generators
- Generator Count: 39

### Opencgmes Get Loads

- **Mean time**: 818.5 μs
- **Min time**: 594.1 μs
- **Max time**: 12.6 ms
- **Std dev**: 1.2 ms
- **Rounds**: 773

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_loads
- Load Count: 73

### Opencgmes Get Substations

- **Mean time**: 1.0 ms
- **Min time**: 657.7 μs
- **Max time**: 5.9 ms
- **Std dev**: 595.6 μs
- **Rounds**: 270

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Query Type: get_substations
- Substation Count: 57

### Opencgmes Export Svedala

- **Mean time**: 406.8 ms
- **Min time**: 400.4 ms
- **Max time**: 415.5 ms
- **Std dev**: 6.0 ms
- **Rounds**: 5

**Metrics**:
- Library: opencgmes
- Dataset: svedala
- Display Name: OpenCGMES
- Color: #e91e63
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 7.2
