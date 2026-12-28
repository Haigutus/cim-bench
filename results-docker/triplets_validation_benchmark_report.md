# Benchmark Report

**Generated from**: `results-docker/triplets_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 3.04 s
- **Min time**: 3.00 s
- **Max time**: 3.06 s
- **Std dev**: 24.7 ms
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
- Library Version: 0.3.1
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 0.0838, 'compile': 0.5671999999999999, 'validate': 2.3892}
- Peak Memory Mb: 1810.0
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 221.3 ms
- **Min time**: 218.7 ms
- **Max time**: 225.0 ms
- **Std dev**: 2.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0188, 'compile': 0.109, 'validate': 0.0934}
- Peak Memory Mb: 272.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 145.7 ms
- **Min time**: 144.0 ms
- **Max time**: 148.1 ms
- **Std dev**: 1.7 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.017857142857142856, 'compile': 0.04314285714285714, 'validate': 0.08471428571428571}
- Peak Memory Mb: 237.6
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 152.5 ms
- **Min time**: 148.6 ms
- **Max time**: 155.1 ms
- **Std dev**: 2.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.017285714285714286, 'compile': 0.05, 'validate': 0.08542857142857142}
- Peak Memory Mb: 221.2
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 1.09 s
- **Min time**: 1.07 s
- **Max time**: 1.11 s
- **Std dev**: 14.6 ms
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
- Library Version: 0.3.1
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 0.1004, 'compile': 0.5668, 'validate': 0.4248}
- Peak Memory Mb: 806.8
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 504.4 ms
- **Min time**: 498.8 ms
- **Max time**: 509.7 ms
- **Std dev**: 3.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0138, 'compile': 0.414, 'validate': 0.0764}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 503.6 ms
- **Min time**: 495.6 ms
- **Max time**: 511.7 ms
- **Std dev**: 6.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0138, 'compile': 0.413, 'validate': 0.077}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 501.1 ms
- **Min time**: 494.0 ms
- **Max time**: 513.0 ms
- **Std dev**: 8.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015, 'compile': 0.4112, 'validate': 0.075}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 506.3 ms
- **Min time**: 500.0 ms
- **Max time**: 512.5 ms
- **Std dev**: 5.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014199999999999999, 'compile': 0.4164, 'validate': 0.0754}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 499.8 ms
- **Min time**: 490.9 ms
- **Max time**: 509.0 ms
- **Std dev**: 6.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0136, 'compile': 0.4108, 'validate': 0.07579999999999999}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 496.8 ms
- **Min time**: 492.0 ms
- **Max time**: 501.0 ms
- **Std dev**: 3.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0132, 'compile': 0.4082, 'validate': 0.0752}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 497.7 ms
- **Min time**: 487.7 ms
- **Max time**: 503.8 ms
- **Std dev**: 6.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0136, 'compile': 0.4082, 'validate': 0.07579999999999999}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 999.0 ms
- **Min time**: 995.0 ms
- **Max time**: 1.00 s
- **Std dev**: 4.0 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.015, 'compile': 0.7146, 'validate': 0.269}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 157.7 ms
- **Min time**: 152.1 ms
- **Max time**: 163.0 ms
- **Std dev**: 3.8 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.014, 'compile': 0.09671428571428571, 'validate': 0.047142857142857146}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 124.9 ms
- **Min time**: 122.2 ms
- **Max time**: 127.6 ms
- **Std dev**: 1.9 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013222222222222222, 'compile': 0.07055555555555555, 'validate': 0.04111111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 92.0 ms
- **Min time**: 89.8 ms
- **Max time**: 94.7 ms
- **Std dev**: 1.9 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013416666666666667, 'compile': 0.03666666666666667, 'validate': 0.042}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 649.6 ms
- **Min time**: 640.6 ms
- **Max time**: 665.2 ms
- **Std dev**: 9.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0142, 'compile': 0.5042, 'validate': 0.1312}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 1.75 s
- **Min time**: 1.74 s
- **Max time**: 1.77 s
- **Std dev**: 9.4 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0156, 'compile': 0.911, 'validate': 0.8274}
- Peak Memory Mb: None
- Results: 108
- Missing Results: 0
- Extra Results: 4
- Skipped Rules: 6
- Differences: [['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['8632eceb-c510-40bb-ab2c-542733b9fb58', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['f2d3f250-f39f-4545-86fe-d3bdbe1dea0b', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 155.5 ms
- **Min time**: 151.5 ms
- **Max time**: 158.3 ms
- **Std dev**: 2.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.013285714285714284, 'compile': 0.0962857142857143, 'validate': 0.046142857142857145}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 123.8 ms
- **Min time**: 120.2 ms
- **Max time**: 126.5 ms
- **Std dev**: 2.4 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013222222222222222, 'compile': 0.07066666666666667, 'validate': 0.04011111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 91.8 ms
- **Min time**: 89.0 ms
- **Max time**: 96.2 ms
- **Std dev**: 2.1 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013166666666666667, 'compile': 0.03675, 'validate': 0.041666666666666664}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 639.5 ms
- **Min time**: 631.8 ms
- **Max time**: 647.3 ms
- **Std dev**: 7.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.014, 'compile': 0.4966, 'validate': 0.129}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 1.72 s
- **Min time**: 1.70 s
- **Max time**: 1.74 s
- **Std dev**: 15.8 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0162, 'compile': 0.913, 'validate': 0.7886000000000001}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 167.3 ms
- **Min time**: 165.9 ms
- **Max time**: 168.7 ms
- **Std dev**: 1.0 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.014666666666666666, 'compile': 0.09666666666666666, 'validate': 0.05566666666666667}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 137.7 ms
- **Min time**: 135.0 ms
- **Max time**: 141.3 ms
- **Std dev**: 2.4 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015375, 'compile': 0.07125, 'validate': 0.05125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 98.6 ms
- **Min time**: 96.3 ms
- **Max time**: 103.3 ms
- **Std dev**: 1.9 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014272727272727272, 'compile': 0.03654545454545454, 'validate': 0.04790909090909091}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 751.4 ms
- **Min time**: 735.5 ms
- **Max time**: 759.5 ms
- **Std dev**: 9.4 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0184, 'compile': 0.4992, 'validate': 0.2338}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 2.41 s
- **Min time**: 2.36 s
- **Max time**: 2.44 s
- **Std dev**: 32.8 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.023, 'compile': 0.915, 'validate': 1.4682}
- Peak Memory Mb: 457.9
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 159.8 ms
- **Min time**: 154.0 ms
- **Max time**: 170.5 ms
- **Std dev**: 6.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.014, 'compile': 0.09871428571428571, 'validate': 0.046857142857142854}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 124.6 ms
- **Min time**: 121.3 ms
- **Max time**: 128.6 ms
- **Std dev**: 2.2 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012888888888888889, 'compile': 0.07044444444444445, 'validate': 0.04088888888888889}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 92.3 ms
- **Min time**: 90.4 ms
- **Max time**: 98.2 ms
- **Std dev**: 2.3 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012909090909090908, 'compile': 0.03736363636363636, 'validate': 0.04209090909090909}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 648.1 ms
- **Min time**: 639.0 ms
- **Max time**: 659.4 ms
- **Std dev**: 8.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0154, 'compile': 0.5004, 'validate': 0.13240000000000002}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 1.70 s
- **Min time**: 1.69 s
- **Max time**: 1.71 s
- **Std dev**: 9.4 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0166, 'compile': 0.9124, 'validate': 0.7716000000000001}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 158.4 ms
- **Min time**: 155.3 ms
- **Max time**: 162.1 ms
- **Std dev**: 2.7 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.013571428571428571, 'compile': 0.09885714285714287, 'validate': 0.046}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 123.6 ms
- **Min time**: 122.3 ms
- **Max time**: 125.6 ms
- **Std dev**: 1.3 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01325, 'compile': 0.07050000000000001, 'validate': 0.04}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 91.7 ms
- **Min time**: 89.6 ms
- **Max time**: 95.2 ms
- **Std dev**: 1.8 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01309090909090909, 'compile': 0.03654545454545454, 'validate': 0.042}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 644.4 ms
- **Min time**: 640.5 ms
- **Max time**: 650.9 ms
- **Std dev**: 4.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.014199999999999999, 'compile': 0.4998, 'validate': 0.1306}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 1.68 s
- **Min time**: 1.67 s
- **Max time**: 1.70 s
- **Std dev**: 14.4 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.0162, 'compile': 0.9132, 'validate': 0.7542}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 155.9 ms
- **Min time**: 154.1 ms
- **Max time**: 160.0 ms
- **Std dev**: 2.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.013, 'compile': 0.09714285714285714, 'validate': 0.045714285714285714}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 123.6 ms
- **Min time**: 120.1 ms
- **Max time**: 129.2 ms
- **Std dev**: 2.8 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013125, 'compile': 0.07125, 'validate': 0.0395}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 91.9 ms
- **Min time**: 89.0 ms
- **Max time**: 96.5 ms
- **Std dev**: 2.5 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013166666666666667, 'compile': 0.03641666666666667, 'validate': 0.042083333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 647.8 ms
- **Min time**: 634.8 ms
- **Max time**: 659.1 ms
- **Std dev**: 10.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.014, 'compile': 0.5004, 'validate': 0.1332}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 1.68 s
- **Min time**: 1.67 s
- **Max time**: 1.69 s
- **Std dev**: 7.6 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0152, 'compile': 0.9146000000000001, 'validate': 0.7522}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 155.4 ms
- **Min time**: 151.9 ms
- **Max time**: 159.6 ms
- **Std dev**: 2.9 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013857142857142858, 'compile': 0.09614285714285714, 'validate': 0.04557142857142857}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 122.4 ms
- **Min time**: 119.3 ms
- **Max time**: 128.7 ms
- **Std dev**: 2.9 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013111111111111112, 'compile': 0.07044444444444445, 'validate': 0.03877777777777778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 91.6 ms
- **Min time**: 89.5 ms
- **Max time**: 93.8 ms
- **Std dev**: 1.3 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013363636363636364, 'compile': 0.03654545454545454, 'validate': 0.04172727272727273}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 639.9 ms
- **Min time**: 633.2 ms
- **Max time**: 649.4 ms
- **Std dev**: 6.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.014199999999999999, 'compile': 0.5, 'validate': 0.1258}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 1.60 s
- **Min time**: 1.60 s
- **Max time**: 1.61 s
- **Std dev**: 7.1 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0152, 'compile': 0.9164, 'validate': 0.669}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 170.1 ms
- **Min time**: 168.3 ms
- **Max time**: 172.5 ms
- **Std dev**: 1.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.015166666666666667, 'compile': 0.09666666666666666, 'validate': 0.058499999999999996}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 139.2 ms
- **Min time**: 135.4 ms
- **Max time**: 146.4 ms
- **Std dev**: 3.7 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015625, 'compile': 0.07125, 'validate': 0.05225}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 99.2 ms
- **Min time**: 96.5 ms
- **Max time**: 102.3 ms
- **Std dev**: 1.8 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014, 'compile': 0.0365, 'validate': 0.048600000000000004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 764.2 ms
- **Min time**: 753.1 ms
- **Max time**: 771.4 ms
- **Std dev**: 7.5 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0186, 'compile': 0.505, 'validate': 0.2408}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 2.51 s
- **Min time**: 2.49 s
- **Max time**: 2.54 s
- **Std dev**: 21.9 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.025, 'compile': 0.9252, 'validate': 1.558}
- Peak Memory Mb: 464.5
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 163.0 ms
- **Min time**: 157.1 ms
- **Max time**: 175.6 ms
- **Std dev**: 6.2 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.013857142857142856, 'compile': 0.09914285714285714, 'validate': 0.05028571428571429}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 159.6 ms
- **Min time**: 154.7 ms
- **Max time**: 167.7 ms
- **Std dev**: 4.4 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.013285714285714284, 'compile': 0.09842857142857143, 'validate': 0.04757142857142857}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 173.3 ms
- **Min time**: 168.1 ms
- **Max time**: 177.9 ms
- **Std dev**: 3.3 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.015166666666666667, 'compile': 0.09983333333333333, 'validate': 0.058166666666666665}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 163.8 ms
- **Min time**: 157.0 ms
- **Max time**: 172.1 ms
- **Std dev**: 5.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.013428571428571429, 'compile': 0.1, 'validate': 0.05042857142857143}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 157.9 ms
- **Min time**: 154.5 ms
- **Max time**: 163.9 ms
- **Std dev**: 3.2 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.013142857142857142, 'compile': 0.0972857142857143, 'validate': 0.04742857142857143}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 159.1 ms
- **Min time**: 156.9 ms
- **Max time**: 162.0 ms
- **Std dev**: 1.6 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.013428571428571429, 'compile': 0.098, 'validate': 0.04757142857142857}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 150.8 ms
- **Min time**: 148.4 ms
- **Max time**: 153.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01742857142857143, 'compile': 0.07328571428571429, 'validate': 0.06}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 108.9 ms
- **Min time**: 105.4 ms
- **Max time**: 116.5 ms
- **Std dev**: 3.5 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0163, 'compile': 0.037399999999999996, 'validate': 0.0553}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 155.8 ms
- **Min time**: 152.9 ms
- **Max time**: 158.2 ms
- **Std dev**: 1.7 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013428571428571429, 'compile': 0.09828571428571428, 'validate': 0.04442857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 171.1 ms
- **Min time**: 169.5 ms
- **Max time**: 175.9 ms
- **Std dev**: 2.4 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: triplets
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: triplets
- Color: #3498db
- Tags: ['parser', 'validator', 'python']
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.015333333333333332, 'compile': 0.09816666666666667, 'validate': 0.0575}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 1.77 s
- **Min time**: 1.75 s
- **Max time**: 1.78 s
- **Std dev**: 12.6 ms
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
- Library Version: 0.3.1
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.034, 'compile': 0.2318, 'validate': 1.503}
- Peak Memory Mb: 579.8
- Results: 4498
- Missing Results: 0
- Extra Results: 2
- Skipped Rules: 6
- Differences: [['03e76bc6-be5b-4436-8eea-27eae2dcbf9d', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]
