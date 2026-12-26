# Benchmark Report

**Generated from**: `results-docker/rudof_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rudof Load Svedala

- **Mean time**: 218.3 ms
- **Min time**: 215.6 ms
- **Max time**: 222.7 ms
- **Std dev**: 2.8 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'python', 'rust']
- Library Version: 0.3.50
- Library Dependencies: {}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Triples: 84976
- Memory Mb: 110.3
- Peak Memory Mb: 110.3

### Rudof Get Lines

- **Mean time**: 45.6 ms
- **Min time**: 44.4 ms
- **Max time**: 47.2 ms
- **Std dev**: 820.0 μs
- **Rounds**: 22

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_lines
- Line Count: 97

### Rudof Get Generators

- **Mean time**: 16.6 ms
- **Min time**: 15.7 ms
- **Max time**: 18.1 ms
- **Std dev**: 552.7 μs
- **Rounds**: 56

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_generators
- Generator Count: 39

### Rudof Get Loads

- **Mean time**: 776.9 μs
- **Min time**: 744.6 μs
- **Max time**: 1.1 ms
- **Std dev**: 31.0 μs
- **Rounds**: 926

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_loads
- Load Count: 73

### Rudof Get Substations

- **Mean time**: 24.5 ms
- **Min time**: 23.6 ms
- **Max time**: 25.8 ms
- **Std dev**: 538.8 μs
- **Rounds**: 41

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_substations
- Substation Count: 57

### Rudof Export Svedala

- **Mean time**: 63.1 ms
- **Min time**: 61.2 ms
- **Max time**: 64.8 ms
- **Std dev**: 978.0 μs
- **Rounds**: 15

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 10.2
