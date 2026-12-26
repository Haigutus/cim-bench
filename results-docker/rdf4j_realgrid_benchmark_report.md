# Benchmark Report

**Generated from**: `results-docker/rdf4j_realgrid_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Rdf4J Load Realgrid

- **Mean time**: 1.70 s
- **Min time**: 1.60 s
- **Max time**: 1.78 s
- **Std dev**: 89.1 ms
- **Rounds**: 5

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['parser', 'serializer', 'validator', 'query', 'sparql', 'triplestore', 'java']
- Library Version: 6.1.0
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
- Memory Mb: 771.0
- Peak Memory Mb: 771.0

### Rdf4J Get Lines

- **Mean time**: 64.2 ms
- **Min time**: 56.3 ms
- **Max time**: 82.8 ms
- **Std dev**: 8.6 ms
- **Rounds**: 10

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_lines
- Line Count: 7561

### Rdf4J Get Generators

- **Mean time**: 12.2 ms
- **Min time**: 8.4 ms
- **Max time**: 20.7 ms
- **Std dev**: 3.2 ms
- **Rounds**: 35

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_generators
- Generator Count: 1347

### Rdf4J Get Loads

- **Mean time**: 33.4 ms
- **Min time**: 27.8 ms
- **Max time**: 44.1 ms
- **Std dev**: 4.3 ms
- **Rounds**: 28

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_loads
- Load Count: 6687

### Rdf4J Get Substations

- **Mean time**: 23.6 ms
- **Min time**: 17.7 ms
- **Max time**: 36.3 ms
- **Std dev**: 5.5 ms
- **Rounds**: 26

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Query Type: get_substations
- Substation Count: 4875

### Rdf4J Export Realgrid

- **Mean time**: 673.7 ms
- **Min time**: 649.5 ms
- **Max time**: 738.4 ms
- **Std dev**: 37.4 ms
- **Rounds**: 5

**Metrics**:
- Library: rdf4j
- Dataset: realgrid
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Operation: export
- Exported Counts: {'ACLineSegment.r': 7561, 'EnergyConsumer.p': 6687, 'SvVoltage.v': 6258, 'Terminal.TopologicalNode': 26488, 'enumeration values': 41423}
- Export Differences: {}
- Exported Mb: 105.7
