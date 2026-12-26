# Benchmark Report

**Generated from**: `results-docker/powsybl_cgmes_svedala_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Powsybl Cgmes Load Svedala

- **Mean time**: 190.0 ms
- **Min time**: 174.1 ms
- **Max time**: 230.5 ms
- **Std dev**: 23.5 ms
- **Rounds**: 5

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 7.5.1
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1'}
- Dataset Size Mb: 7.3
- Cgmes Version: 3.0
- Loaded Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'SynchronousMachine': 39, 'Substation': 57}
- Not Comparable: {}
- Lines: 97
- Generators: 39
- Loads: 73
- Substations: 57
- Java Version: 25.0.5.1
- Memory Mb: 247.1
- Peak Memory Mb: 247.1

### Powsybl Cgmes Get Lines

- **Mean time**: 5.6 ms
- **Min time**: 2.7 ms
- **Max time**: 15.3 ms
- **Std dev**: 3.0 ms
- **Rounds**: 48

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_lines
- Line Count: 97

### Powsybl Cgmes Get Generators

- **Mean time**: 2.6 ms
- **Min time**: 913.2 μs
- **Max time**: 36.3 ms
- **Std dev**: 2.9 ms
- **Rounds**: 168

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_generators
- Generator Count: 39

### Powsybl Cgmes Get Loads

- **Mean time**: 539.9 μs
- **Min time**: 317.5 μs
- **Max time**: 40.5 ms
- **Std dev**: 2.0 ms
- **Rounds**: 406

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_loads
- Load Count: 73

### Powsybl Cgmes Get Substations

- **Mean time**: 480.8 μs
- **Min time**: 244.6 μs
- **Max time**: 1.8 ms
- **Std dev**: 263.4 μs
- **Rounds**: 449

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_substations
- Substation Count: 57

### Powsybl Cgmes Export Svedala

- **Mean time**: 148.8 ms
- **Min time**: 129.7 ms
- **Max time**: 173.0 ms
- **Std dev**: 18.8 ms
- **Rounds**: 7

**Metrics**:
- Library: powsybl_cgmes
- Dataset: svedala
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Operation: export
- Exported Counts: {'ACLineSegment.r': 97, 'EnergyConsumer.p': 73, 'SvVoltage.v': 118, 'Terminal.TopologicalNode': 3536, 'BaseVoltage.nominalVoltage': 20, 'enumeration values': 399}
- Export Differences: {}
- Exported Mb: 7.3
