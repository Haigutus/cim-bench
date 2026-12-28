# Benchmark Report

**Generated from**: `results-docker/graphdb_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 6.14 s
- **Min time**: 5.88 s
- **Max time**: 6.54 s
- **Std dev**: 258.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 3.3552, 'compile': 0.0978, 'validate': 2.6844}
- Peak Memory Mb: 1722.6
- Results: 26
- Missing Results: 5
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '1', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '138', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '6687', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info']]

### Validation[Realgrid-Ssh]

- **Mean time**: 781.7 ms
- **Min time**: 772.6 ms
- **Max time**: 789.7 ms
- **Std dev**: 6.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.386, 'compile': 0.0184, 'validate': 0.3774}
- Peak Memory Mb: 833.2
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 590.7 ms
- **Min time**: 545.3 ms
- **Max time**: 699.2 ms
- **Std dev**: 63.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.4126, 'compile': 0.0108, 'validate': 0.1674}
- Peak Memory Mb: 901.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 589.0 ms
- **Min time**: 562.5 ms
- **Max time**: 622.3 ms
- **Std dev**: 23.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.411, 'compile': 0.0126, 'validate': 0.16540000000000002}
- Peak Memory Mb: 904.1
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 7.79 s
- **Min time**: 7.71 s
- **Max time**: 7.90 s
- **Std dev**: 71.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 4.6376, 'compile': 0.1032, 'validate': 3.0469999999999997}
- Peak Memory Mb: 1491.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 179.6 ms
- **Min time**: 173.7 ms
- **Max time**: 185.3 ms
- **Std dev**: 4.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0408, 'compile': 0.0716, 'validate': 0.0672}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 175.8 ms
- **Min time**: 164.3 ms
- **Max time**: 185.2 ms
- **Std dev**: 8.5 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.04083333333333333, 'compile': 0.07366666666666667, 'validate': 0.06116666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 171.5 ms
- **Min time**: 163.6 ms
- **Max time**: 184.2 ms
- **Std dev**: 7.4 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03966666666666667, 'compile': 0.06983333333333333, 'validate': 0.06183333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 173.4 ms
- **Min time**: 161.8 ms
- **Max time**: 179.8 ms
- **Std dev**: 6.1 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.04, 'compile': 0.06983333333333333, 'validate': 0.0635}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 173.9 ms
- **Min time**: 164.0 ms
- **Max time**: 185.3 ms
- **Std dev**: 8.8 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.04016666666666666, 'compile': 0.07183333333333333, 'validate': 0.062}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 168.4 ms
- **Min time**: 160.5 ms
- **Max time**: 173.5 ms
- **Std dev**: 5.8 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03966666666666667, 'compile': 0.06966666666666667, 'validate': 0.059}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 170.7 ms
- **Min time**: 162.0 ms
- **Max time**: 181.3 ms
- **Std dev**: 6.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.04016666666666666, 'compile': 0.069, 'validate': 0.06133333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 350.9 ms
- **Min time**: 301.5 ms
- **Max time**: 446.3 ms
- **Std dev**: 64.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.05, 'compile': 0.115, 'validate': 0.1856}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 81.7 ms
- **Min time**: 67.7 ms
- **Max time**: 108.0 ms
- **Std dev**: 12.7 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.04207142857142857, 'compile': 0.022214285714285714, 'validate': 0.017285714285714286}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 66.2 ms
- **Min time**: 57.9 ms
- **Max time**: 94.2 ms
- **Std dev**: 10.5 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03769230769230769, 'compile': 0.017692307692307695, 'validate': 0.010769230769230769}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 55.3 ms
- **Min time**: 43.8 ms
- **Max time**: 75.7 ms
- **Std dev**: 10.7 ms
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03752380952380952, 'compile': 0.010523809523809524, 'validate': 0.007380952380952381}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 227.1 ms
- **Min time**: 221.2 ms
- **Max time**: 235.4 ms
- **Std dev**: 5.4 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.05483333333333333, 'compile': 0.09683333333333333, 'validate': 0.07533333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 499.9 ms
- **Min time**: 440.1 ms
- **Max time**: 643.0 ms
- **Std dev**: 81.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0612, 'compile': 0.1388, 'validate': 0.2996}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 72.9 ms
- **Min time**: 61.8 ms
- **Max time**: 94.1 ms
- **Std dev**: 11.2 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.03518181818181818, 'compile': 0.021363636363636362, 'validate': 0.016272727272727272}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 63.2 ms
- **Min time**: 53.0 ms
- **Max time**: 84.4 ms
- **Std dev**: 11.6 ms
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03488888888888889, 'compile': 0.017666666666666667, 'validate': 0.010333333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 51.2 ms
- **Min time**: 41.6 ms
- **Max time**: 62.1 ms
- **Std dev**: 7.3 ms
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03325, 'compile': 0.010125, 'validate': 0.007833333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 214.3 ms
- **Min time**: 210.3 ms
- **Max time**: 216.6 ms
- **Std dev**: 2.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0432, 'compile': 0.0974, 'validate': 0.0734}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 381.7 ms
- **Min time**: 370.2 ms
- **Max time**: 397.7 ms
- **Std dev**: 11.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0516, 'compile': 0.1336, 'validate': 0.1966}
- Peak Memory Mb: None
- Results: 20
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 156.9 ms
- **Min time**: 142.5 ms
- **Max time**: 185.1 ms
- **Std dev**: 16.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.08785714285714286, 'compile': 0.02214285714285714, 'validate': 0.047}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 182.6 ms
- **Min time**: 170.6 ms
- **Max time**: 195.8 ms
- **Std dev**: 10.5 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1205, 'compile': 0.017333333333333333, 'validate': 0.04466666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 94.4 ms
- **Min time**: 82.4 ms
- **Max time**: 116.0 ms
- **Std dev**: 11.5 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.07008333333333333, 'compile': 0.010583333333333333, 'validate': 0.013833333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 494.0 ms
- **Min time**: 480.8 ms
- **Max time**: 527.4 ms
- **Std dev**: 18.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.232, 'compile': 0.0942, 'validate': 0.168}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 2.28 s
- **Min time**: 2.24 s
- **Max time**: 2.32 s
- **Std dev**: 29.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.3794, 'compile': 0.1332, 'validate': 1.7704}
- Peak Memory Mb: 1172.1
- Results: 2105
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1c5efa3e-fbce-31a7-aef1-8fabff676146', 'type', '220', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600-2/3.0#RegulatingControl-samePoint', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 72.1 ms
- **Min time**: 61.8 ms
- **Max time**: 102.1 ms
- **Std dev**: 12.5 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.0337, 'compile': 0.0237, 'validate': 0.0146}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 65.2 ms
- **Min time**: 52.3 ms
- **Max time**: 91.8 ms
- **Std dev**: 13.4 ms
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03573684210526316, 'compile': 0.01905263157894737, 'validate': 0.010263157894736842}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 53.2 ms
- **Min time**: 42.7 ms
- **Max time**: 73.7 ms
- **Std dev**: 11.0 ms
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.034608695652173914, 'compile': 0.010217391304347826, 'validate': 0.008521739130434783}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 219.3 ms
- **Min time**: 214.3 ms
- **Max time**: 222.0 ms
- **Std dev**: 3.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.048, 'compile': 0.09960000000000001, 'validate': 0.072}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Galia]

- **Mean time**: 423.9 ms
- **Min time**: 406.5 ms
- **Max time**: 440.7 ms
- **Std dev**: 14.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0598, 'compile': 0.136, 'validate': 0.2284}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 70.7 ms
- **Min time**: 60.3 ms
- **Max time**: 93.6 ms
- **Std dev**: 11.3 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0345, 'compile': 0.022333333333333334, 'validate': 0.01375}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 63.1 ms
- **Min time**: 52.1 ms
- **Max time**: 87.7 ms
- **Std dev**: 12.2 ms
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03426315789473684, 'compile': 0.01805263157894737, 'validate': 0.010789473684210526}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 52.5 ms
- **Min time**: 41.8 ms
- **Max time**: 72.6 ms
- **Std dev**: 12.0 ms
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03370833333333333, 'compile': 0.010875, 'validate': 0.008083333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 216.9 ms
- **Min time**: 207.4 ms
- **Max time**: 233.1 ms
- **Std dev**: 10.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.045, 'compile': 0.0984, 'validate': 0.0732}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 379.0 ms
- **Min time**: 366.2 ms
- **Max time**: 394.5 ms
- **Std dev**: 12.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.0466, 'compile': 0.1346, 'validate': 0.1974}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 75.2 ms
- **Min time**: 60.8 ms
- **Max time**: 93.7 ms
- **Std dev**: 11.9 ms
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.039, 'compile': 0.021400000000000002, 'validate': 0.0146}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 63.4 ms
- **Min time**: 52.2 ms
- **Max time**: 82.7 ms
- **Std dev**: 10.3 ms
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03626666666666667, 'compile': 0.016800000000000002, 'validate': 0.010133333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 55.0 ms
- **Min time**: 42.7 ms
- **Max time**: 72.2 ms
- **Std dev**: 10.0 ms
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.035833333333333335, 'compile': 0.011555555555555555, 'validate': 0.0074444444444444445}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 220.3 ms
- **Min time**: 215.9 ms
- **Max time**: 224.7 ms
- **Std dev**: 3.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0526, 'compile': 0.0984, 'validate': 0.0692}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 389.7 ms
- **Min time**: 375.1 ms
- **Max time**: 406.9 ms
- **Std dev**: 14.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.048, 'compile': 0.1374, 'validate': 0.2046}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 71.8 ms
- **Min time**: 59.1 ms
- **Max time**: 106.8 ms
- **Std dev**: 14.2 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03307692307692307, 'compile': 0.023076923076923078, 'validate': 0.01553846153846154}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 60.1 ms
- **Min time**: 49.7 ms
- **Max time**: 80.3 ms
- **Std dev**: 11.2 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03375, 'compile': 0.0170625, 'validate': 0.009375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 51.5 ms
- **Min time**: 40.3 ms
- **Max time**: 80.1 ms
- **Std dev**: 13.3 ms
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03476, 'compile': 0.00992, 'validate': 0.00688}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 211.7 ms
- **Min time**: 196.1 ms
- **Max time**: 229.1 ms
- **Std dev**: 12.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.04716666666666667, 'compile': 0.09766666666666667, 'validate': 0.0665}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 352.1 ms
- **Min time**: 339.0 ms
- **Max time**: 366.9 ms
- **Std dev**: 12.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0412, 'compile': 0.1354, 'validate': 0.1752}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 160.1 ms
- **Min time**: 142.6 ms
- **Max time**: 176.9 ms
- **Std dev**: 11.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.09057142857142857, 'compile': 0.021714285714285714, 'validate': 0.047714285714285716}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 176.9 ms
- **Min time**: 164.6 ms
- **Max time**: 182.3 ms
- **Std dev**: 6.2 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.11483333333333333, 'compile': 0.017166666666666667, 'validate': 0.045}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 92.1 ms
- **Min time**: 80.4 ms
- **Max time**: 117.7 ms
- **Std dev**: 10.3 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.06784615384615385, 'compile': 0.01023076923076923, 'validate': 0.013692307692307691}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 482.0 ms
- **Min time**: 474.5 ms
- **Max time**: 495.7 ms
- **Std dev**: 8.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.2216, 'compile': 0.0964, 'validate': 0.1636}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 2.37 s
- **Min time**: 2.36 s
- **Max time**: 2.38 s
- **Std dev**: 8.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.3748, 'compile': 0.13040000000000002, 'validate': 1.8664}
- Peak Memory Mb: 1184.5
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 72.9 ms
- **Min time**: 63.0 ms
- **Max time**: 83.5 ms
- **Std dev**: 7.6 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.035083333333333334, 'compile': 0.021333333333333333, 'validate': 0.016583333333333332}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 73.1 ms
- **Min time**: 60.1 ms
- **Max time**: 84.6 ms
- **Std dev**: 8.5 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.036, 'compile': 0.022647058823529412, 'validate': 0.014411764705882353}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 148.9 ms
- **Min time**: 142.1 ms
- **Max time**: 159.2 ms
- **Std dev**: 6.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.07957142857142857, 'compile': 0.021857142857142856, 'validate': 0.047714285714285716}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 75.1 ms
- **Min time**: 62.1 ms
- **Max time**: 90.5 ms
- **Std dev**: 9.9 ms
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.038, 'compile': 0.021533333333333335, 'validate': 0.015466666666666667}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 71.9 ms
- **Min time**: 59.5 ms
- **Max time**: 91.8 ms
- **Std dev**: 10.4 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.03461538461538462, 'compile': 0.021923076923076924, 'validate': 0.01553846153846154}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 72.8 ms
- **Min time**: 60.9 ms
- **Max time**: 95.9 ms
- **Std dev**: 10.5 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.035375, 'compile': 0.0229375, 'validate': 0.014375}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 325.8 ms
- **Min time**: 314.8 ms
- **Max time**: 344.4 ms
- **Std dev**: 11.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.2188, 'compile': 0.0174, 'validate': 0.0892}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 147.9 ms
- **Min time**: 131.9 ms
- **Max time**: 162.9 ms
- **Std dev**: 11.3 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.115125, 'compile': 0.010875, 'validate': 0.021875000000000002}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 70.9 ms
- **Min time**: 60.3 ms
- **Max time**: 96.3 ms
- **Std dev**: 9.7 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03376470588235294, 'compile': 0.021764705882352943, 'validate': 0.015411764705882352}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 160.9 ms
- **Min time**: 146.9 ms
- **Max time**: 171.0 ms
- **Std dev**: 10.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.08671428571428572, 'compile': 0.024142857142857143, 'validate': 0.05014285714285714}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 2.15 s
- **Min time**: 2.14 s
- **Max time**: 2.16 s
- **Std dev**: 7.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: graphdb
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: GraphDB
- Color: #2c3e50
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 10.8.14
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once, the free license uses one CPU core
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.9204, 'compile': 0.0388, 'validate': 1.1858}
- Peak Memory Mb: 998.0
- Results: 4495
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]
