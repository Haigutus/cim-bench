# Benchmark Report

**Generated from**: `results-docker/rudof_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rudof Load Svedala

- **Mean time**: 356.7 ms
- **Min time**: 353.9 ms
- **Max time**: 362.0 ms
- **Std dev**: 3.2 ms
- **Rounds**: 5

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'python', 'rust']
- Library Version: 0.3.57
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
- Memory Mb: 160.4
- Peak Memory Mb: 160.4

### Rudof Get Lines

- **Mean time**: 44.2 ms
- **Min time**: 43.5 ms
- **Max time**: 45.3 ms
- **Std dev**: 439.1 μs
- **Rounds**: 23

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_lines
- Line Count: 97

### Rudof Get Generators

- **Mean time**: 16.8 ms
- **Min time**: 16.1 ms
- **Max time**: 17.6 ms
- **Std dev**: 371.0 μs
- **Rounds**: 56

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_generators
- Generator Count: 39

### Rudof Get Loads

- **Mean time**: 773.8 μs
- **Min time**: 740.9 μs
- **Max time**: 945.3 μs
- **Std dev**: 18.9 μs
- **Rounds**: 1039

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_loads
- Load Count: 73

### Rudof Get Substations

- **Mean time**: 25.4 ms
- **Min time**: 24.3 ms
- **Max time**: 26.4 ms
- **Std dev**: 509.2 μs
- **Rounds**: 41

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Query Type: get_substations
- Substation Count: 57

### Rudof Export Svedala

- **Mean time**: 70.0 ms
- **Min time**: 65.9 ms
- **Max time**: 104.9 ms
- **Std dev**: 9.7 ms
- **Rounds**: 15

**Metrics**:
- Library: rudof
- Dataset: svedala
- Display Name: rudof
- Color: #7f7f7f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 10.1
