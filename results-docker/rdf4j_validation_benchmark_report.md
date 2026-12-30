# Benchmark Report

**Generated from**: `results-docker/rdf4j_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 1.85 s
- **Min time**: 1.66 s
- **Max time**: 1.95 s
- **Std dev**: 118.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 1.5028, 'compile': 0.0456, 'validate': 0.302}
- Peak Memory Mb: 1621.4
- Results: 26
- Missing Results: 5
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '1', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '138', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '6687', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info']]

### Validation[Realgrid-Ssh]

- **Mean time**: 206.3 ms
- **Min time**: 204.3 ms
- **Max time**: 208.8 ms
- **Std dev**: 2.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.16540000000000002, 'compile': 0.0078, 'validate': 0.033}
- Peak Memory Mb: 541.9
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 138.9 ms
- **Min time**: 132.3 ms
- **Max time**: 145.7 ms
- **Std dev**: 5.2 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.11675, 'compile': 0.004, 'validate': 0.018375}
- Peak Memory Mb: 452.3
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 145.0 ms
- **Min time**: 139.4 ms
- **Max time**: 158.0 ms
- **Std dev**: 6.8 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.12257142857142857, 'compile': 0.005, 'validate': 0.01757142857142857}
- Peak Memory Mb: 456.4
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 2.23 s
- **Min time**: 2.15 s
- **Max time**: 2.32 s
- **Std dev**: 79.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: reports equal results once
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.8428, 'compile': 0.0474, 'validate': 0.344}
- Peak Memory Mb: 1184.6
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 82.8 ms
- **Min time**: 70.3 ms
- **Max time**: 95.9 ms
- **Std dev**: 7.8 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.036625, 'validate': 0.045125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 73.2 ms
- **Min time**: 64.2 ms
- **Max time**: 105.8 ms
- **Std dev**: 10.9 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0034375, 'compile': 0.0325625, 'validate': 0.0373125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 69.2 ms
- **Min time**: 64.2 ms
- **Max time**: 104.7 ms
- **Std dev**: 10.1 ms
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.03153333333333334, 'validate': 0.036533333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 67.7 ms
- **Min time**: 63.3 ms
- **Max time**: 103.5 ms
- **Std dev**: 9.7 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.030875, 'validate': 0.035812500000000004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 69.1 ms
- **Min time**: 62.3 ms
- **Max time**: 124.7 ms
- **Std dev**: 15.0 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.0315625, 'validate': 0.036625000000000005}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 69.0 ms
- **Min time**: 63.3 ms
- **Max time**: 115.8 ms
- **Std dev**: 13.5 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.031214285714285715, 'validate': 0.03685714285714286}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 67.2 ms
- **Min time**: 62.4 ms
- **Max time**: 106.6 ms
- **Std dev**: 10.6 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.0306875, 'validate': 0.035375000000000004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 183.8 ms
- **Min time**: 146.7 ms
- **Max time**: 217.4 ms
- **Std dev**: 29.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.006, 'compile': 0.0594, 'validate': 0.1184}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 22.6 ms
- **Min time**: 19.1 ms
- **Max time**: 38.3 ms
- **Std dev**: 4.6 ms
- **Rounds**: 36

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0019722222222222224, 'compile': 0.009833333333333333, 'validate': 0.01113888888888889}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 17.3 ms
- **Min time**: 13.9 ms
- **Max time**: 31.4 ms
- **Std dev**: 4.4 ms
- **Rounds**: 56

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002017857142857143, 'compile': 0.006910714285714286, 'validate': 0.008535714285714285}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 10.0 ms
- **Min time**: 8.7 ms
- **Max time**: 26.5 ms
- **Std dev**: 3.3 ms
- **Rounds**: 95

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004010526315789474, 'validate': 0.004947368421052632}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 93.5 ms
- **Min time**: 83.5 ms
- **Max time**: 113.4 ms
- **Std dev**: 9.1 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.004090909090909091, 'compile': 0.04354545454545455, 'validate': 0.046}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 207.6 ms
- **Min time**: 191.0 ms
- **Max time**: 235.2 ms
- **Std dev**: 18.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0076, 'compile': 0.069, 'validate': 0.1308}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 20.4 ms
- **Min time**: 17.4 ms
- **Max time**: 35.4 ms
- **Std dev**: 3.4 ms
- **Rounds**: 42

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.009428571428571429, 'validate': 0.010047619047619047}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 15.5 ms
- **Min time**: 13.4 ms
- **Max time**: 29.2 ms
- **Std dev**: 3.5 ms
- **Rounds**: 68

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.007058823529411765, 'validate': 0.007735294117647059}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 9.4 ms
- **Min time**: 8.0 ms
- **Max time**: 24.2 ms
- **Std dev**: 3.0 ms
- **Rounds**: 113

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004088495575221239, 'validate': 0.00468141592920354}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 89.0 ms
- **Min time**: 83.1 ms
- **Max time**: 101.1 ms
- **Std dev**: 6.0 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0018333333333333333, 'compile': 0.042166666666666665, 'validate': 0.045}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 183.0 ms
- **Min time**: 172.9 ms
- **Max time**: 199.3 ms
- **Std dev**: 9.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.005833333333333334, 'compile': 0.06383333333333334, 'validate': 0.11316666666666667}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 45.2 ms
- **Min time**: 41.7 ms
- **Max time**: 60.1 ms
- **Std dev**: 4.8 ms
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.023142857142857142, 'compile': 0.00919047619047619, 'validate': 0.012666666666666666}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 54.9 ms
- **Min time**: 49.1 ms
- **Max time**: 68.2 ms
- **Std dev**: 6.6 ms
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03676190476190476, 'compile': 0.006380952380952381, 'validate': 0.011761904761904762}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 26.1 ms
- **Min time**: 22.9 ms
- **Max time**: 38.9 ms
- **Std dev**: 4.6 ms
- **Rounds**: 43

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015348837209302324, 'compile': 0.003953488372093024, 'validate': 0.007093023255813954}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 163.4 ms
- **Min time**: 155.2 ms
- **Max time**: 171.4 ms
- **Std dev**: 6.0 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.07614285714285714, 'compile': 0.04328571428571429, 'validate': 0.044}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 574.8 ms
- **Min time**: 534.2 ms
- **Max time**: 635.9 ms
- **Std dev**: 41.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.1396, 'compile': 0.061200000000000004, 'validate': 0.3734}
- Peak Memory Mb: 1244.7
- Results: 2105
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1c5efa3e-fbce-31a7-aef1-8fabff676146', 'type', '220', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600-2/3.0#RegulatingControl-samePoint', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 20.8 ms
- **Min time**: 18.0 ms
- **Max time**: 34.5 ms
- **Std dev**: 2.1 ms
- **Rounds**: 49

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.009795918367346938, 'validate': 0.010122448979591837}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 15.7 ms
- **Min time**: 13.8 ms
- **Max time**: 32.8 ms
- **Std dev**: 3.1 ms
- **Rounds**: 66

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001090909090909091, 'compile': 0.007, 'validate': 0.00746969696969697}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 9.2 ms
- **Min time**: 7.9 ms
- **Max time**: 27.3 ms
- **Std dev**: 2.6 ms
- **Rounds**: 97

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.003948453608247423, 'validate': 0.004463917525773196}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 88.2 ms
- **Min time**: 84.7 ms
- **Max time**: 98.9 ms
- **Std dev**: 3.9 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0032727272727272726, 'compile': 0.04090909090909091, 'validate': 0.04390909090909091}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 173.4 ms
- **Min time**: 167.9 ms
- **Max time**: 185.5 ms
- **Std dev**: 6.3 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.005833333333333334, 'compile': 0.059833333333333336, 'validate': 0.10816666666666666}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 20.6 ms
- **Min time**: 18.6 ms
- **Max time**: 34.4 ms
- **Std dev**: 2.8 ms
- **Rounds**: 53

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.001, 'compile': 0.00990566037735849, 'validate': 0.010264150943396227}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 15.1 ms
- **Min time**: 13.7 ms
- **Max time**: 34.3 ms
- **Std dev**: 3.4 ms
- **Rounds**: 69

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.007014492753623189, 'validate': 0.007594202898550725}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 9.2 ms
- **Min time**: 8.2 ms
- **Max time**: 28.6 ms
- **Std dev**: 2.9 ms
- **Rounds**: 116

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004017241379310345, 'validate': 0.004629310344827586}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 85.3 ms
- **Min time**: 82.1 ms
- **Max time**: 98.4 ms
- **Std dev**: 4.5 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.04083333333333333, 'validate': 0.043000000000000003}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 168.1 ms
- **Min time**: 162.8 ms
- **Max time**: 181.1 ms
- **Std dev**: 6.0 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.002285714285714286, 'compile': 0.06042857142857143, 'validate': 0.105}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 20.8 ms
- **Min time**: 18.7 ms
- **Max time**: 33.3 ms
- **Std dev**: 2.6 ms
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.00126, 'compile': 0.00984, 'validate': 0.0101}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 15.0 ms
- **Min time**: 13.2 ms
- **Max time**: 28.2 ms
- **Std dev**: 2.0 ms
- **Rounds**: 65

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.006969230769230769, 'validate': 0.007246153846153847}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 9.5 ms
- **Min time**: 8.4 ms
- **Max time**: 22.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 45

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004044444444444444, 'validate': 0.004733333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 90.7 ms
- **Min time**: 86.0 ms
- **Max time**: 102.2 ms
- **Std dev**: 5.7 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.002, 'compile': 0.04281818181818182, 'validate': 0.04572727272727273}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 172.5 ms
- **Min time**: 166.3 ms
- **Max time**: 190.3 ms
- **Std dev**: 9.4 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.003, 'compile': 0.064, 'validate': 0.10533333333333333}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 19.8 ms
- **Min time**: 18.0 ms
- **Max time**: 35.2 ms
- **Std dev**: 3.0 ms
- **Rounds**: 54

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0009814814814814814, 'compile': 0.009407407407407408, 'validate': 0.009796296296296296}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 15.2 ms
- **Min time**: 13.3 ms
- **Max time**: 29.4 ms
- **Std dev**: 3.2 ms
- **Rounds**: 70

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0008428571428571429, 'compile': 0.007314285714285714, 'validate': 0.0075}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 9.0 ms
- **Min time**: 7.7 ms
- **Max time**: 31.3 ms
- **Std dev**: 3.1 ms
- **Rounds**: 120

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00025, 'compile': 0.0038916666666666665, 'validate': 0.0047083333333333335}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 84.6 ms
- **Min time**: 81.8 ms
- **Max time**: 93.9 ms
- **Std dev**: 3.2 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.04175, 'validate': 0.042083333333333334}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 168.0 ms
- **Min time**: 162.0 ms
- **Max time**: 180.0 ms
- **Std dev**: 6.0 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.06085714285714285, 'validate': 0.10571428571428572}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 45.5 ms
- **Min time**: 43.5 ms
- **Max time**: 48.2 ms
- **Std dev**: 1.4 ms
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.024772727272727273, 'compile': 0.008772727272727272, 'validate': 0.011636363636363636}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 50.3 ms
- **Min time**: 46.9 ms
- **Max time**: 64.5 ms
- **Std dev**: 5.2 ms
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0336, 'compile': 0.00615, 'validate': 0.0106}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 26.4 ms
- **Min time**: 24.0 ms
- **Max time**: 43.3 ms
- **Std dev**: 3.7 ms
- **Rounds**: 41

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01578048780487805, 'compile': 0.003878048780487805, 'validate': 0.0066585365853658535}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 160.8 ms
- **Min time**: 156.4 ms
- **Max time**: 164.0 ms
- **Std dev**: 2.5 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.075, 'compile': 0.04071428571428572, 'validate': 0.04471428571428571}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 555.8 ms
- **Min time**: 546.3 ms
- **Max time**: 570.4 ms
- **Std dev**: 9.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.1388, 'compile': 0.0596, 'validate': 0.357}
- Peak Memory Mb: 1285.5
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 21.3 ms
- **Min time**: 19.6 ms
- **Max time**: 33.1 ms
- **Std dev**: 2.1 ms
- **Rounds**: 48

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.010354166666666666, 'validate': 0.009958333333333333}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 20.7 ms
- **Min time**: 17.6 ms
- **Max time**: 35.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.00974, 'validate': 0.01038}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 45.1 ms
- **Min time**: 41.6 ms
- **Max time**: 64.1 ms
- **Std dev**: 5.0 ms
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.02327272727272727, 'compile': 0.009045454545454546, 'validate': 0.012636363636363637}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 21.2 ms
- **Min time**: 17.9 ms
- **Max time**: 36.0 ms
- **Std dev**: 2.7 ms
- **Rounds**: 49

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.0010612244897959184, 'compile': 0.00983673469387755, 'validate': 0.010387755102040817}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 20.8 ms
- **Min time**: 18.0 ms
- **Max time**: 35.8 ms
- **Std dev**: 3.2 ms
- **Rounds**: 54

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.001, 'compile': 0.010037037037037037, 'validate': 0.010333333333333333}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 20.9 ms
- **Min time**: 18.8 ms
- **Max time**: 36.2 ms
- **Std dev**: 2.9 ms
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.001, 'compile': 0.00986, 'validate': 0.01046}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 90.5 ms
- **Min time**: 88.1 ms
- **Max time**: 93.5 ms
- **Std dev**: 1.7 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.07454545454545454, 'compile': 0.006272727272727273, 'validate': 0.009909090909090909}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 42.7 ms
- **Min time**: 40.3 ms
- **Max time**: 63.1 ms
- **Std dev**: 4.5 ms
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030583333333333334, 'compile': 0.0032916666666666667, 'validate': 0.008458333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 20.2 ms
- **Min time**: 18.1 ms
- **Max time**: 35.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 52

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0009230769230769231, 'compile': 0.009884615384615384, 'validate': 0.009846153846153846}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 45.8 ms
- **Min time**: 43.6 ms
- **Max time**: 52.0 ms
- **Std dev**: 1.8 ms
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.025380952380952383, 'compile': 0.008666666666666666, 'validate': 0.011619047619047619}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 494.3 ms
- **Min time**: 478.6 ms
- **Max time**: 515.4 ms
- **Std dev**: 13.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rdf4j
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: Eclipse RDF4J
- Color: #2f6f4f
- Tags: ['validator', 'query', 'triplestore', 'java']
- Library Version: 6.1.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: reports equal results once
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.29919999999999997, 'compile': 0.017, 'validate': 0.1782}
- Peak Memory Mb: 760.5
- Results: 4496
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []
