# Benchmark Report

**Generated from**: `results-docker/graphdb_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Graphdb Load Realgrid

- **Mean time**: 4.98 s
- **Min time**: 4.91 s
- **Max time**: 5.06 s
- **Std dev**: 60.8 ms
- **Rounds**: 5

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 10.8.14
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
- Memory Mb: 1291.9
- Peak Memory Mb: 1291.9

### Graphdb Get Lines

- **Mean time**: 261.7 ms
- **Min time**: 257.6 ms
- **Max time**: 266.3 ms
- **Std dev**: 3.5 ms
- **Rounds**: 5

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_lines
- Line Count: 7561

### Graphdb Get Generators

- **Mean time**: 64.1 ms
- **Min time**: 36.3 ms
- **Max time**: 130.9 ms
- **Std dev**: 30.6 ms
- **Rounds**: 12

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_generators
- Generator Count: 1347

### Graphdb Get Loads

- **Mean time**: 115.1 ms
- **Min time**: 104.6 ms
- **Max time**: 128.8 ms
- **Std dev**: 8.3 ms
- **Rounds**: 9

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_loads
- Load Count: 6687

### Graphdb Get Substations

- **Mean time**: 55.3 ms
- **Min time**: 50.3 ms
- **Max time**: 77.9 ms
- **Std dev**: 7.9 ms
- **Rounds**: 14

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Query Type: get_substations
- Substation Count: 4875

### Graphdb Export Realgrid

- **Mean time**: 1.87 s
- **Min time**: 1.85 s
- **Max time**: 1.88 s
- **Std dev**: 9.4 ms
- **Rounds**: 5

**Metrics**:
- Library: graphdb
- Dataset: realgrid
- Display Name: GraphDB
- Color: #2c3e50
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 181.4
