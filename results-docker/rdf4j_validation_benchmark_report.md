# Benchmark Report

**Generated from**: `results-docker/rdf4j_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 2.41 s
- **Min time**: 2.33 s
- **Max time**: 2.68 s
- **Std dev**: 150.6 ms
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
- Steps: {'load': 1.4026, 'compile': 0.045, 'validate': 0.966}
- Peak Memory Mb: 1616.0
- Results: 26
- Missing Results: 5
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '1', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '138', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info'], ['68fbee20-b975-11e3-a5e2-0800200c9a66', 'type', '6687', 'https://common-constraints.eu/ClassCount-property', 'SPARQLConstraintComponent', 'Info']]

### Validation[Realgrid-Ssh]

- **Mean time**: 257.4 ms
- **Min time**: 240.0 ms
- **Max time**: 292.7 ms
- **Std dev**: 22.6 ms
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
- Steps: {'load': 0.1784, 'compile': 0.008, 'validate': 0.0708}
- Peak Memory Mb: 525.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 169.0 ms
- **Min time**: 164.3 ms
- **Max time**: 172.6 ms
- **Std dev**: 2.9 ms
- **Rounds**: 6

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
- Steps: {'load': 0.11883333333333333, 'compile': 0.004, 'validate': 0.04633333333333333}
- Peak Memory Mb: 385.6
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 171.6 ms
- **Min time**: 165.6 ms
- **Max time**: 187.0 ms
- **Std dev**: 7.9 ms
- **Rounds**: 6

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
- Steps: {'load': 0.12366666666666666, 'compile': 0.004666666666666667, 'validate': 0.043166666666666666}
- Peak Memory Mb: 412.4
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 3.10 s
- **Min time**: 2.96 s
- **Max time**: 3.21 s
- **Std dev**: 114.6 ms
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
- Steps: {'load': 1.7932000000000001, 'compile': 0.0588, 'validate': 1.252}
- Peak Memory Mb: 1134.2
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 92.9 ms
- **Min time**: 77.2 ms
- **Max time**: 124.8 ms
- **Std dev**: 17.8 ms
- **Rounds**: 6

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
- Steps: {'load': 0.001, 'compile': 0.03383333333333333, 'validate': 0.057999999999999996}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 82.6 ms
- **Min time**: 76.2 ms
- **Max time**: 95.1 ms
- **Std dev**: 7.9 ms
- **Rounds**: 13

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
- Steps: {'load': 0.001, 'compile': 0.03438461538461538, 'validate': 0.047}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 78.2 ms
- **Min time**: 74.5 ms
- **Max time**: 98.2 ms
- **Std dev**: 6.4 ms
- **Rounds**: 12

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
- Steps: {'load': 0.001, 'compile': 0.03325, 'validate': 0.044}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 76.8 ms
- **Min time**: 73.9 ms
- **Max time**: 80.5 ms
- **Std dev**: 2.1 ms
- **Rounds**: 12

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
- Steps: {'load': 0.001, 'compile': 0.0315, 'validate': 0.04441666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 76.8 ms
- **Min time**: 75.7 ms
- **Max time**: 79.1 ms
- **Std dev**: 1.2 ms
- **Rounds**: 11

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
- Steps: {'load': 0.001, 'compile': 0.03154545454545454, 'validate': 0.04454545454545454}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 79.1 ms
- **Min time**: 73.9 ms
- **Max time**: 97.6 ms
- **Std dev**: 6.9 ms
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
- Steps: {'load': 0.001, 'compile': 0.031, 'validate': 0.04707142857142857}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 77.2 ms
- **Min time**: 73.9 ms
- **Max time**: 96.4 ms
- **Std dev**: 5.9 ms
- **Rounds**: 14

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
- Steps: {'load': 0.001, 'compile': 0.0315, 'validate': 0.04457142857142857}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 215.6 ms
- **Min time**: 193.8 ms
- **Max time**: 255.3 ms
- **Std dev**: 26.2 ms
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
- Steps: {'load': 0.0062, 'compile': 0.0518, 'validate': 0.15739999999999998}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 23.3 ms
- **Min time**: 20.2 ms
- **Max time**: 44.8 ms
- **Std dev**: 5.9 ms
- **Rounds**: 27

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
- Steps: {'load': 0.0024814814814814816, 'compile': 0.01048148148148148, 'validate': 0.010666666666666666}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 16.6 ms
- **Min time**: 14.6 ms
- **Max time**: 39.1 ms
- **Std dev**: 4.2 ms
- **Rounds**: 57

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
- Steps: {'load': 0.002385964912280702, 'compile': 0.0071403508771929825, 'validate': 0.007403508771929824}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 9.8 ms
- **Min time**: 8.1 ms
- **Max time**: 35.7 ms
- **Std dev**: 3.9 ms
- **Rounds**: 90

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
- Steps: {'load': 0.001011111111111111, 'compile': 0.003922222222222222, 'validate': 0.0048222222222222225}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 108.6 ms
- **Min time**: 98.5 ms
- **Max time**: 128.2 ms
- **Std dev**: 10.9 ms
- **Rounds**: 8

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
- Steps: {'load': 0.004, 'compile': 0.04375, 'validate': 0.061}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 307.6 ms
- **Min time**: 290.3 ms
- **Max time**: 320.5 ms
- **Std dev**: 12.0 ms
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
- Steps: {'load': 0.0072, 'compile': 0.0642, 'validate': 0.236}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 22.6 ms
- **Min time**: 19.3 ms
- **Max time**: 48.0 ms
- **Std dev**: 6.2 ms
- **Rounds**: 49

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
- Steps: {'load': 0.0010204081632653062, 'compile': 0.009877551020408163, 'validate': 0.011755102040816326}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 15.2 ms
- **Min time**: 12.8 ms
- **Max time**: 36.5 ms
- **Std dev**: 4.3 ms
- **Rounds**: 76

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
- Steps: {'load': 0.001, 'compile': 0.0071842105263157895, 'validate': 0.007210526315789474}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 9.0 ms
- **Min time**: 7.6 ms
- **Max time**: 33.7 ms
- **Std dev**: 3.2 ms
- **Rounds**: 119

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
- Steps: {'load': 0.001, 'compile': 0.00426890756302521, 'validate': 0.004235294117647059}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 100.9 ms
- **Min time**: 94.2 ms
- **Max time**: 124.3 ms
- **Std dev**: 9.0 ms
- **Rounds**: 10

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
- Steps: {'load': 0.0021, 'compile': 0.0417, 'validate': 0.0576}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 244.7 ms
- **Min time**: 227.5 ms
- **Max time**: 272.4 ms
- **Std dev**: 17.4 ms
- **Rounds**: 5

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
- Steps: {'load': 0.0028, 'compile': 0.062, 'validate': 0.1804}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 47.9 ms
- **Min time**: 44.4 ms
- **Max time**: 64.2 ms
- **Std dev**: 5.5 ms
- **Rounds**: 20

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
- Steps: {'load': 0.0241, 'compile': 0.00895, 'validate': 0.01475}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 53.6 ms
- **Min time**: 51.5 ms
- **Max time**: 60.0 ms
- **Std dev**: 2.6 ms
- **Rounds**: 20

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
- Steps: {'load': 0.03585, 'compile': 0.0061, 'validate': 0.0114}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 24.6 ms
- **Min time**: 22.7 ms
- **Max time**: 39.8 ms
- **Std dev**: 2.6 ms
- **Rounds**: 44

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
- Steps: {'load': 0.015318181818181818, 'compile': 0.0038863636363636366, 'validate': 0.005636363636363636}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 189.4 ms
- **Min time**: 178.4 ms
- **Max time**: 203.7 ms
- **Std dev**: 10.0 ms
- **Rounds**: 6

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
- Steps: {'load': 0.07216666666666667, 'compile': 0.0445, 'validate': 0.07283333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 1.36 s
- **Min time**: 1.29 s
- **Max time**: 1.40 s
- **Std dev**: 40.2 ms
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
- Steps: {'load': 0.131, 'compile': 0.057800000000000004, 'validate': 1.1712}
- Peak Memory Mb: 977.7
- Results: 2105
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1c5efa3e-fbce-31a7-aef1-8fabff676146', 'type', '220', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600-2/3.0#RegulatingControl-samePoint', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 21.2 ms
- **Min time**: 19.9 ms
- **Max time**: 36.6 ms
- **Std dev**: 2.4 ms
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
- Steps: {'load': 0.001, 'compile': 0.009346938775510204, 'validate': 0.01053061224489796}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 15.0 ms
- **Min time**: 13.7 ms
- **Max time**: 33.9 ms
- **Std dev**: 2.4 ms
- **Rounds**: 67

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
- Steps: {'load': 0.001, 'compile': 0.006970149253731343, 'validate': 0.006880597014925373}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 8.6 ms
- **Min time**: 7.8 ms
- **Max time**: 21.1 ms
- **Std dev**: 1.2 ms
- **Rounds**: 115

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
- Steps: {'load': 0.001, 'compile': 0.003991304347826087, 'validate': 0.004104347826086957}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 96.0 ms
- **Min time**: 94.8 ms
- **Max time**: 98.4 ms
- **Std dev**: 1.3 ms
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
- Steps: {'load': 0.003, 'compile': 0.04072727272727273, 'validate': 0.051909090909090905}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 238.4 ms
- **Min time**: 237.1 ms
- **Max time**: 241.2 ms
- **Std dev**: 1.7 ms
- **Rounds**: 5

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
- Steps: {'load': 0.005, 'compile': 0.0586, 'validate': 0.17459999999999998}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 20.6 ms
- **Min time**: 18.6 ms
- **Max time**: 34.3 ms
- **Std dev**: 2.0 ms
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
- Steps: {'load': 0.001, 'compile': 0.009735849056603773, 'validate': 0.010283018867924529}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 14.1 ms
- **Min time**: 12.6 ms
- **Max time**: 24.7 ms
- **Std dev**: 1.3 ms
- **Rounds**: 76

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
- Steps: {'load': 0.001, 'compile': 0.006934210526315789, 'validate': 0.006394736842105263}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 8.3 ms
- **Min time**: 7.4 ms
- **Max time**: 9.6 ms
- **Std dev**: 251.8 μs
- **Rounds**: 119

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
- Steps: {'load': 0.001, 'compile': 0.003991596638655462, 'validate': 0.004016806722689076}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 93.6 ms
- **Min time**: 91.3 ms
- **Max time**: 96.9 ms
- **Std dev**: 1.6 ms
- **Rounds**: 10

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
- Steps: {'load': 0.001, 'compile': 0.0407, 'validate': 0.0513}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 213.4 ms
- **Min time**: 210.2 ms
- **Max time**: 217.2 ms
- **Std dev**: 2.6 ms
- **Rounds**: 5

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
- Steps: {'load': 0.0022, 'compile': 0.058, 'validate': 0.1528}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 20.3 ms
- **Min time**: 18.8 ms
- **Max time**: 22.1 ms
- **Std dev**: 758.1 μs
- **Rounds**: 49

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
- Steps: {'load': 0.001, 'compile': 0.009510204081632653, 'validate': 0.009979591836734693}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 14.4 ms
- **Min time**: 13.1 ms
- **Max time**: 30.9 ms
- **Std dev**: 2.1 ms
- **Rounds**: 66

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
- Steps: {'load': 0.001, 'compile': 0.006924242424242425, 'validate': 0.006651515151515151}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 8.5 ms
- **Min time**: 7.9 ms
- **Max time**: 22.1 ms
- **Std dev**: 1.3 ms
- **Rounds**: 115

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
- Steps: {'load': 0.001, 'compile': 0.004, 'validate': 0.004130434782608695}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 92.0 ms
- **Min time**: 90.1 ms
- **Max time**: 94.5 ms
- **Std dev**: 1.4 ms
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
- Steps: {'load': 0.002, 'compile': 0.040363636363636365, 'validate': 0.049818181818181824}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 220.6 ms
- **Min time**: 215.7 ms
- **Max time**: 232.2 ms
- **Std dev**: 6.6 ms
- **Rounds**: 5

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
- Steps: {'load': 0.003, 'compile': 0.061599999999999995, 'validate': 0.1558}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 20.1 ms
- **Min time**: 18.5 ms
- **Max time**: 34.9 ms
- **Std dev**: 2.1 ms
- **Rounds**: 53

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
- Steps: {'load': 0.0007924528301886792, 'compile': 0.009716981132075472, 'validate': 0.010056603773584905}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 14.0 ms
- **Min time**: 12.8 ms
- **Max time**: 29.5 ms
- **Std dev**: 1.9 ms
- **Rounds**: 71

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
- Steps: {'load': 0.0004507042253521127, 'compile': 0.007225352112676057, 'validate': 0.006042253521126761}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 8.1 ms
- **Min time**: 7.5 ms
- **Max time**: 8.6 ms
- **Std dev**: 145.6 μs
- **Rounds**: 121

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
- Steps: {'load': 5.785123966942149e-05, 'compile': 0.003991735537190083, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 91.3 ms
- **Min time**: 88.2 ms
- **Max time**: 96.4 ms
- **Std dev**: 2.1 ms
- **Rounds**: 11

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
- Steps: {'load': 0.001, 'compile': 0.04045454545454546, 'validate': 0.050090909090909096}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 205.1 ms
- **Min time**: 202.6 ms
- **Max time**: 209.2 ms
- **Std dev**: 2.8 ms
- **Rounds**: 5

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
- Steps: {'load': 0.001, 'compile': 0.0586, 'validate': 0.1454}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 47.3 ms
- **Min time**: 45.7 ms
- **Max time**: 65.3 ms
- **Std dev**: 4.1 ms
- **Rounds**: 21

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
- Steps: {'load': 0.02423809523809524, 'compile': 0.008714285714285714, 'validate': 0.014523809523809524}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 50.3 ms
- **Min time**: 48.9 ms
- **Max time**: 51.7 ms
- **Std dev**: 767.2 μs
- **Rounds**: 19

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
- Steps: {'load': 0.032842105263157895, 'compile': 0.006157894736842105, 'validate': 0.011}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 24.6 ms
- **Min time**: 23.4 ms
- **Max time**: 29.9 ms
- **Std dev**: 1.1 ms
- **Rounds**: 43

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
- Steps: {'load': 0.015209302325581394, 'compile': 0.0038372093023255815, 'validate': 0.005651162790697674}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 189.5 ms
- **Min time**: 175.7 ms
- **Max time**: 227.3 ms
- **Std dev**: 19.9 ms
- **Rounds**: 6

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
- Steps: {'load': 0.07516666666666666, 'compile': 0.044333333333333336, 'validate': 0.07}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 1.37 s
- **Min time**: 1.34 s
- **Max time**: 1.44 s
- **Std dev**: 43.3 ms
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
- Steps: {'load': 0.1322, 'compile': 0.0586, 'validate': 1.1745999999999999}
- Peak Memory Mb: 987.1
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 21.0 ms
- **Min time**: 19.8 ms
- **Max time**: 21.9 ms
- **Std dev**: 398.4 μs
- **Rounds**: 49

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
- Steps: {'load': 0.001, 'compile': 0.009571428571428571, 'validate': 0.010061224489795918}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 20.7 ms
- **Min time**: 20.0 ms
- **Max time**: 33.3 ms
- **Std dev**: 1.9 ms
- **Rounds**: 48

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
- Steps: {'load': 0.001, 'compile': 0.009895833333333333, 'validate': 0.010270833333333333}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 45.1 ms
- **Min time**: 43.0 ms
- **Max time**: 60.1 ms
- **Std dev**: 3.4 ms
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
- Steps: {'load': 0.02209090909090909, 'compile': 0.008727272727272728, 'validate': 0.01390909090909091}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 20.8 ms
- **Min time**: 19.9 ms
- **Max time**: 21.8 ms
- **Std dev**: 318.9 μs
- **Rounds**: 51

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
- Steps: {'load': 0.001, 'compile': 0.009686274509803921, 'validate': 0.01}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 20.5 ms
- **Min time**: 18.8 ms
- **Max time**: 35.1 ms
- **Std dev**: 2.2 ms
- **Rounds**: 49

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
- Steps: {'load': 0.001, 'compile': 0.009653061224489796, 'validate': 0.010285714285714285}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 20.5 ms
- **Min time**: 18.9 ms
- **Max time**: 35.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 48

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
- Steps: {'load': 0.001, 'compile': 0.009458333333333332, 'validate': 0.010291666666666668}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 96.0 ms
- **Min time**: 94.5 ms
- **Max time**: 99.3 ms
- **Std dev**: 1.4 ms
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
- Steps: {'load': 0.07163636363636364, 'compile': 0.006545454545454545, 'validate': 0.01790909090909091}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 41.2 ms
- **Min time**: 40.5 ms
- **Max time**: 42.8 ms
- **Std dev**: 486.3 μs
- **Rounds**: 25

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
- Steps: {'load': 0.03032, 'compile': 0.00348, 'validate': 0.007}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 20.2 ms
- **Min time**: 18.6 ms
- **Max time**: 35.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 54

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
- Steps: {'load': 0.0007592592592592593, 'compile': 0.01011111111111111, 'validate': 0.009925925925925927}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 47.6 ms
- **Min time**: 45.7 ms
- **Max time**: 64.5 ms
- **Std dev**: 3.9 ms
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
- Steps: {'load': 0.024142857142857143, 'compile': 0.008904761904761905, 'validate': 0.014714285714285714}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 776.6 ms
- **Min time**: 766.3 ms
- **Max time**: 790.0 ms
- **Std dev**: 10.0 ms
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
- Steps: {'load': 0.29059999999999997, 'compile': 0.0166, 'validate': 0.4696}
- Peak Memory Mb: 767.4
- Results: 4496
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []
