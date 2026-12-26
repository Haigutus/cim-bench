# Benchmark Report

**Generated from**: `results-docker/jena_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Jena Load Realgrid

- **Mean time**: 1.46 s
- **Min time**: 1.39 s
- **Max time**: 1.53 s
- **Std dev**: 53.1 ms
- **Rounds**: 5

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 6.4.0
- Library Dependencies: {'jpype1': '1.8.1', 'java': '25.0.5.1'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triples: 1080282
- Java Version: 25.0.5.1
- Memory Mb: 811.5
- Peak Memory Mb: 811.5

### Jena Get Lines

- **Mean time**: 185.2 ms
- **Min time**: 172.4 ms
- **Max time**: 206.5 ms
- **Std dev**: 13.0 ms
- **Rounds**: 5

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_lines
- Line Count: 7561

### Jena Get Generators

- **Mean time**: 34.8 ms
- **Min time**: 29.7 ms
- **Max time**: 52.2 ms
- **Std dev**: 6.2 ms
- **Rounds**: 16

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_generators
- Generator Count: 1347

### Jena Get Loads

- **Mean time**: 101.1 ms
- **Min time**: 98.5 ms
- **Max time**: 107.2 ms
- **Std dev**: 3.2 ms
- **Rounds**: 10

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_loads
- Load Count: 6687

### Jena Get Substations

- **Mean time**: 31.2 ms
- **Min time**: 25.7 ms
- **Max time**: 43.6 ms
- **Std dev**: 5.3 ms
- **Rounds**: 22

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Query Type: get_substations
- Substation Count: 4875

### Jena Export Realgrid

- **Mean time**: 3.93 s
- **Min time**: 3.78 s
- **Max time**: 4.16 s
- **Std dev**: 152.6 ms
- **Rounds**: 5

**Metrics**:
- Library: jena
- Dataset: realgrid
- Display Name: Apache Jena
- Color: #d62728
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 99.6
