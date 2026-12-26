# Benchmark Report

**Generated from**: `results-docker/powsybl_cgmes_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Powsybl Cgmes Load Realgrid

- **Mean time**: 1.69 s
- **Min time**: 1.63 s
- **Max time**: 1.76 s
- **Std dev**: 55.3 ms
- **Rounds**: 5

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 7.5.1
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Java Version: 25.0.5.1
- Memory Mb: 782.7
- Peak Memory Mb: 782.7

### Powsybl Cgmes Get Lines

- **Mean time**: 252.7 ms
- **Min time**: 227.8 ms
- **Max time**: 288.2 ms
- **Std dev**: 25.8 ms
- **Rounds**: 5

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_lines
- Line Count: 7561

### Powsybl Cgmes Get Generators

- **Mean time**: 19.9 ms
- **Min time**: 14.1 ms
- **Max time**: 33.7 ms
- **Std dev**: 5.7 ms
- **Rounds**: 21

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_generators
- Generator Count: 1347

### Powsybl Cgmes Get Loads

- **Mean time**: 40.9 ms
- **Min time**: 35.6 ms
- **Max time**: 49.3 ms
- **Std dev**: 3.1 ms
- **Rounds**: 24

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_loads
- Load Count: 6687

### Powsybl Cgmes Get Substations

- **Mean time**: 14.7 ms
- **Min time**: 10.5 ms
- **Max time**: 25.9 ms
- **Std dev**: 4.5 ms
- **Rounds**: 36

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Query Type: get_substations
- Substation Count: 4875

### Powsybl Cgmes Export Realgrid

- **Mean time**: 2.09 s
- **Min time**: 1.97 s
- **Max time**: 2.21 s
- **Std dev**: 107.9 ms
- **Rounds**: 5

**Metrics**:
- Library: powsybl_cgmes
- Dataset: realgrid
- Display Name: PowSyBL CGMES
- Color: #17a2b8
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 85.1
