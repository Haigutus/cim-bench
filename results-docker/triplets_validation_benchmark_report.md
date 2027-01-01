# Benchmark Report

**Generated from**: `results-docker/triplets_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 2.23 s
- **Min time**: 2.19 s
- **Max time**: 2.27 s
- **Std dev**: 29.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 0.089, 'compile': 0.044199999999999996, 'validate': 2.0996}
- Peak Memory Mb: 1805.3
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 120.8 ms
- **Min time**: 118.7 ms
- **Max time**: 127.8 ms
- **Std dev**: 3.0 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.018222222222222223, 'compile': 0.013444444444444445, 'validate': 0.089}
- Peak Memory Mb: 264.9
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 101.8 ms
- **Min time**: 100.1 ms
- **Max time**: 103.7 ms
- **Std dev**: 1.2 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0171, 'compile': 0.0092, 'validate': 0.07529999999999999}
- Peak Memory Mb: 239.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 102.8 ms
- **Min time**: 100.2 ms
- **Max time**: 104.8 ms
- **Std dev**: 1.4 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.016, 'compile': 0.0102, 'validate': 0.0764}
- Peak Memory Mb: 224.0
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 531.9 ms
- **Min time**: 523.1 ms
- **Max time**: 537.2 ms
- **Std dev**: 5.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 0.101, 'compile': 0.0466, 'validate': 0.3846}
- Peak Memory Mb: 777.4
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 108.8 ms
- **Min time**: 107.5 ms
- **Max time**: 110.4 ms
- **Std dev**: 919.2 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0121, 'compile': 0.0324, 'validate': 0.0645}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 109.5 ms
- **Min time**: 108.4 ms
- **Max time**: 111.1 ms
- **Std dev**: 878.6 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0125, 'compile': 0.032600000000000004, 'validate': 0.0644}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 110.5 ms
- **Min time**: 107.7 ms
- **Max time**: 113.6 ms
- **Std dev**: 1.8 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012199999999999999, 'compile': 0.0334, 'validate': 0.0648}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 113.0 ms
- **Min time**: 108.1 ms
- **Max time**: 134.8 ms
- **Std dev**: 8.3 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012333333333333333, 'compile': 0.03344444444444444, 'validate': 0.06722222222222222}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 110.4 ms
- **Min time**: 108.7 ms
- **Max time**: 111.7 ms
- **Std dev**: 930.6 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012, 'compile': 0.0329, 'validate': 0.0653}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 110.3 ms
- **Min time**: 109.6 ms
- **Max time**: 112.9 ms
- **Std dev**: 978.9 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0125, 'compile': 0.0325, 'validate': 0.06520000000000001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 110.4 ms
- **Min time**: 108.4 ms
- **Max time**: 111.9 ms
- **Std dev**: 1.1 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012, 'compile': 0.03277777777777778, 'validate': 0.06566666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 286.7 ms
- **Min time**: 283.1 ms
- **Max time**: 290.2 ms
- **Std dev**: 3.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.014, 'compile': 0.055600000000000004, 'validate': 0.2172}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 72.6 ms
- **Min time**: 71.0 ms
- **Max time**: 74.5 ms
- **Std dev**: 982.1 μs
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0125, 'compile': 0.013714285714285714, 'validate': 0.0465}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 62.7 ms
- **Min time**: 61.7 ms
- **Max time**: 64.1 ms
- **Std dev**: 698.2 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0121875, 'compile': 0.0111875, 'validate': 0.0390625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 59.7 ms
- **Min time**: 57.8 ms
- **Max time**: 62.9 ms
- **Std dev**: 1.4 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012411764705882353, 'compile': 0.009117647058823529, 'validate': 0.038}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 160.7 ms
- **Min time**: 157.6 ms
- **Max time**: 163.3 ms
- **Std dev**: 2.2 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013857142857142858, 'compile': 0.039285714285714285, 'validate': 0.1077142857142857}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 515.9 ms
- **Min time**: 505.4 ms
- **Max time**: 526.3 ms
- **Std dev**: 7.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.014, 'compile': 0.069, 'validate': 0.4332}
- Peak Memory Mb: None
- Results: 108
- Missing Results: 0
- Extra Results: 4
- Skipped Rules: 6
- Differences: [['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['8632eceb-c510-40bb-ab2c-542733b9fb58', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['f2d3f250-f39f-4545-86fe-d3bdbe1dea0b', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 72.0 ms
- **Min time**: 69.9 ms
- **Max time**: 74.9 ms
- **Std dev**: 1.3 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.012285714285714285, 'compile': 0.013642857142857142, 'validate': 0.046142857142857145}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 62.4 ms
- **Min time**: 60.8 ms
- **Max time**: 64.4 ms
- **Std dev**: 956.7 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01225, 'compile': 0.011625, 'validate': 0.0383125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 59.6 ms
- **Min time**: 58.5 ms
- **Max time**: 63.8 ms
- **Std dev**: 1.2 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012352941176470589, 'compile': 0.009235294117647059, 'validate': 0.03776470588235294}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 164.2 ms
- **Min time**: 161.8 ms
- **Max time**: 165.4 ms
- **Std dev**: 1.4 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.013428571428571429, 'compile': 0.03957142857142857, 'validate': 0.11142857142857143}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 506.7 ms
- **Min time**: 505.4 ms
- **Max time**: 510.4 ms
- **Std dev**: 2.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.014199999999999999, 'compile': 0.0684, 'validate': 0.4236}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 83.0 ms
- **Min time**: 80.5 ms
- **Max time**: 88.9 ms
- **Std dev**: 2.0 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.013846153846153847, 'compile': 0.014153846153846154, 'validate': 0.05515384615384616}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 77.8 ms
- **Min time**: 75.3 ms
- **Max time**: 83.6 ms
- **Std dev**: 2.0 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015, 'compile': 0.011692307692307693, 'validate': 0.051230769230769226}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 66.7 ms
- **Min time**: 63.9 ms
- **Max time**: 70.7 ms
- **Std dev**: 1.7 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0135625, 'compile': 0.0094375, 'validate': 0.0436875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 251.7 ms
- **Min time**: 248.6 ms
- **Max time**: 255.2 ms
- **Std dev**: 3.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0172, 'compile': 0.0402, 'validate': 0.194}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 804.8 ms
- **Min time**: 793.2 ms
- **Max time**: 821.1 ms
- **Std dev**: 10.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.0228, 'compile': 0.0704, 'validate': 0.7113999999999999}
- Peak Memory Mb: 443.4
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 73.5 ms
- **Min time**: 71.7 ms
- **Max time**: 79.3 ms
- **Std dev**: 2.1 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.013285714285714286, 'compile': 0.013928571428571429, 'validate': 0.04642857142857143}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 63.8 ms
- **Min time**: 61.9 ms
- **Max time**: 68.2 ms
- **Std dev**: 1.6 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012625, 'compile': 0.0116875, 'validate': 0.0393125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 60.8 ms
- **Min time**: 59.5 ms
- **Max time**: 63.0 ms
- **Std dev**: 1.2 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012705882352941176, 'compile': 0.009470588235294118, 'validate': 0.03864705882352941}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 176.8 ms
- **Min time**: 169.5 ms
- **Max time**: 192.3 ms
- **Std dev**: 8.0 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0135, 'compile': 0.0415, 'validate': 0.122}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 476.8 ms
- **Min time**: 468.4 ms
- **Max time**: 480.2 ms
- **Std dev**: 4.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0146, 'compile': 0.06960000000000001, 'validate': 0.3926}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 72.3 ms
- **Min time**: 70.3 ms
- **Max time**: 74.5 ms
- **Std dev**: 1.1 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.012571428571428572, 'compile': 0.014, 'validate': 0.045785714285714284}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 63.5 ms
- **Min time**: 62.3 ms
- **Max time**: 65.4 ms
- **Std dev**: 872.2 μs
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0126, 'compile': 0.0118, 'validate': 0.0392}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 60.0 ms
- **Min time**: 58.4 ms
- **Max time**: 62.4 ms
- **Std dev**: 1.0 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012470588235294117, 'compile': 0.009588235294117647, 'validate': 0.03805882352941176}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 169.4 ms
- **Min time**: 166.2 ms
- **Max time**: 175.1 ms
- **Std dev**: 3.2 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.013, 'compile': 0.04016666666666667, 'validate': 0.11583333333333334}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 470.8 ms
- **Min time**: 462.0 ms
- **Max time**: 477.7 ms
- **Std dev**: 6.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.014, 'compile': 0.0698, 'validate': 0.3872}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 72.5 ms
- **Min time**: 71.0 ms
- **Max time**: 79.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.012357142857142856, 'compile': 0.014, 'validate': 0.04614285714285714}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 63.4 ms
- **Min time**: 61.7 ms
- **Max time**: 65.5 ms
- **Std dev**: 1.2 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012647058823529412, 'compile': 0.011823529411764705, 'validate': 0.03888235294117647}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 61.5 ms
- **Min time**: 59.5 ms
- **Max time**: 64.8 ms
- **Std dev**: 1.5 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01276470588235294, 'compile': 0.009352941176470588, 'validate': 0.039058823529411764}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 171.6 ms
- **Min time**: 167.2 ms
- **Max time**: 177.6 ms
- **Std dev**: 3.7 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0135, 'compile': 0.04016666666666667, 'validate': 0.118}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 482.9 ms
- **Min time**: 475.8 ms
- **Max time**: 488.5 ms
- **Std dev**: 5.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0146, 'compile': 0.0698, 'validate': 0.3986}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 69.0 ms
- **Min time**: 66.7 ms
- **Max time**: 71.8 ms
- **Std dev**: 1.6 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012857142857142857, 'compile': 0.014, 'validate': 0.04221428571428572}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 62.9 ms
- **Min time**: 61.5 ms
- **Max time**: 65.7 ms
- **Std dev**: 1.0 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0125, 'compile': 0.0118125, 'validate': 0.0385625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 59.8 ms
- **Min time**: 58.3 ms
- **Max time**: 61.7 ms
- **Std dev**: 1.1 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012294117647058823, 'compile': 0.009294117647058822, 'validate': 0.03788235294117647}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 167.3 ms
- **Min time**: 164.3 ms
- **Max time**: 175.0 ms
- **Std dev**: 3.9 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.013, 'compile': 0.041, 'validate': 0.11333333333333334}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 436.0 ms
- **Min time**: 416.2 ms
- **Max time**: 446.8 ms
- **Std dev**: 12.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0144, 'compile': 0.0716, 'validate': 0.35}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 84.6 ms
- **Min time**: 82.8 ms
- **Max time**: 86.3 ms
- **Std dev**: 1.1 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.014, 'compile': 0.014, 'validate': 0.05683333333333333}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 76.9 ms
- **Min time**: 74.8 ms
- **Max time**: 80.9 ms
- **Std dev**: 1.7 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014384615384615385, 'compile': 0.011923076923076923, 'validate': 0.05076923076923077}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 69.1 ms
- **Min time**: 66.3 ms
- **Max time**: 74.5 ms
- **Std dev**: 2.4 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014125, 'compile': 0.0091875, 'validate': 0.0455625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 259.8 ms
- **Min time**: 255.7 ms
- **Max time**: 265.7 ms
- **Std dev**: 4.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.017, 'compile': 0.040600000000000004, 'validate': 0.2022}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 845.9 ms
- **Min time**: 839.2 ms
- **Max time**: 851.0 ms
- **Std dev**: 4.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.023, 'compile': 0.0712, 'validate': 0.7508}
- Peak Memory Mb: 448.1
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 73.8 ms
- **Min time**: 72.4 ms
- **Max time**: 76.0 ms
- **Std dev**: 900.1 μs
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0125, 'compile': 0.014, 'validate': 0.047357142857142855}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 72.8 ms
- **Min time**: 71.0 ms
- **Max time**: 74.9 ms
- **Std dev**: 1.1 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.012428571428571428, 'compile': 0.014, 'validate': 0.04642857142857143}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 84.4 ms
- **Min time**: 81.7 ms
- **Max time**: 86.8 ms
- **Std dev**: 1.5 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.014416666666666666, 'compile': 0.013916666666666667, 'validate': 0.05616666666666667}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 74.3 ms
- **Min time**: 72.0 ms
- **Max time**: 79.1 ms
- **Std dev**: 1.8 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.0125, 'compile': 0.014, 'validate': 0.047785714285714286}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 72.7 ms
- **Min time**: 70.6 ms
- **Max time**: 74.2 ms
- **Std dev**: 1.1 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.012428571428571428, 'compile': 0.013928571428571429, 'validate': 0.046214285714285715}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 73.6 ms
- **Min time**: 71.6 ms
- **Max time**: 82.4 ms
- **Std dev**: 2.7 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.012571428571428572, 'compile': 0.014071428571428572, 'validate': 0.04692857142857143}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 87.3 ms
- **Min time**: 84.2 ms
- **Max time**: 92.2 ms
- **Std dev**: 2.2 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.016363636363636365, 'compile': 0.012090909090909091, 'validate': 0.05881818181818182}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 77.2 ms
- **Min time**: 72.7 ms
- **Max time**: 88.4 ms
- **Std dev**: 3.9 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.016307692307692308, 'compile': 0.009538461538461539, 'validate': 0.05138461538461538}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 69.5 ms
- **Min time**: 67.4 ms
- **Max time**: 72.4 ms
- **Std dev**: 1.6 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012785714285714286, 'compile': 0.013928571428571429, 'validate': 0.04278571428571429}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 84.6 ms
- **Min time**: 82.4 ms
- **Max time**: 86.8 ms
- **Std dev**: 1.6 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.014166666666666666, 'compile': 0.014083333333333333, 'validate': 0.05658333333333333}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 942.2 ms
- **Min time**: 929.8 ms
- **Max time**: 953.8 ms
- **Std dev**: 10.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.2
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.0324, 'compile': 0.0238, 'validate': 0.8858}
- Peak Memory Mb: 603.7
- Results: 4498
- Missing Results: 0
- Extra Results: 2
- Skipped Rules: 6
- Differences: [['03e76bc6-be5b-4436-8eea-27eae2dcbf9d', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]
