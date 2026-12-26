# Benchmark Report

**Generated from**: `results-docker/rdflib_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rdflib Load Realgrid

- **Mean time**: 19.57 s
- **Min time**: 19.26 s
- **Max time**: 20.08 s
- **Std dev**: 376.8 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Tags: ['parser', 'serializer', 'query', 'sparql', 'triplestore', 'python']
- Library Version: 7.6.0
- Library Dependencies: {'oxrdflib': '0.5.0', 'pyoxigraph': '0.5.14'}
- Dataset Size Mb: 86.5
- Cgmes Version: 2.4.15
- Loaded Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'SynchronousMachine': 1347, 'Substation': 4875}
- Not Comparable: {}
- Lines: 7561
- Generators: 1347
- Loads: 6687
- Substations: 4875
- Triples: 1080282
- Memory Mb: 399.8
- Peak Memory Mb: 399.8

### Rdflib Get Lines

- **Mean time**: 420.6 ms
- **Min time**: 399.6 ms
- **Max time**: 432.5 ms
- **Std dev**: 13.4 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_lines
- Line Count: 7561

### Rdflib Get Generators

- **Mean time**: 5.48 s
- **Min time**: 5.44 s
- **Max time**: 5.53 s
- **Std dev**: 34.7 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_generators
- Generator Count: 1347

### Rdflib Get Loads

- **Mean time**: 703.6 ms
- **Min time**: 682.3 ms
- **Max time**: 726.8 ms
- **Std dev**: 16.8 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_loads
- Load Count: 6687

### Rdflib Get Substations

- **Mean time**: 21.54 s
- **Min time**: 21.47 s
- **Max time**: 21.60 s
- **Std dev**: 50.5 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Query Type: get_substations
- Substation Count: 4875

### Rdflib Export Realgrid

- **Mean time**: 17.23 s
- **Min time**: 17.09 s
- **Max time**: 17.35 s
- **Std dev**: 124.7 ms
- **Rounds**: 5

**Metrics**:
- Library: rdflib
- Dataset: realgrid
- Display Name: RDFlib
- Color: #f1c40f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 139.2
