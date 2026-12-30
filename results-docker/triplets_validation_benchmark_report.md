# Benchmark Report

**Generated from**: `results-docker/triplets_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 3.18 s
- **Min time**: 3.17 s
- **Max time**: 3.19 s
- **Std dev**: 13.3 ms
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
- Steps: {'load': 0.08739999999999999, 'compile': 0.5508000000000001, 'validate': 2.5412}
- Peak Memory Mb: 1830.0
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 217.8 ms
- **Min time**: 216.4 ms
- **Max time**: 219.3 ms
- **Std dev**: 1.3 ms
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
- Steps: {'load': 0.0192, 'compile': 0.1056, 'validate': 0.093}
- Peak Memory Mb: 269.0
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 142.2 ms
- **Min time**: 138.8 ms
- **Max time**: 146.8 ms
- **Std dev**: 2.4 ms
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
- Steps: {'load': 0.01814285714285714, 'compile': 0.04142857142857143, 'validate': 0.08257142857142857}
- Peak Memory Mb: 241.3
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 147.7 ms
- **Min time**: 146.4 ms
- **Max time**: 149.2 ms
- **Std dev**: 1.2 ms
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
- Steps: {'load': 0.017857142857142856, 'compile': 0.048285714285714286, 'validate': 0.08157142857142857}
- Peak Memory Mb: 223.1
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 1.08 s
- **Min time**: 1.07 s
- **Max time**: 1.09 s
- **Std dev**: 5.9 ms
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
- Steps: {'load': 0.1168, 'compile': 0.5488000000000001, 'validate': 0.41019999999999995}
- Peak Memory Mb: 808.3
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 484.0 ms
- **Min time**: 482.5 ms
- **Max time**: 486.9 ms
- **Std dev**: 1.8 ms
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
- Steps: {'load': 0.0144, 'compile': 0.39580000000000004, 'validate': 0.0736}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 483.2 ms
- **Min time**: 479.8 ms
- **Max time**: 489.7 ms
- **Std dev**: 3.9 ms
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
- Steps: {'load': 0.0138, 'compile': 0.394, 'validate': 0.075}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 483.8 ms
- **Min time**: 479.4 ms
- **Max time**: 488.9 ms
- **Std dev**: 3.5 ms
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
- Steps: {'load': 0.014, 'compile': 0.39480000000000004, 'validate': 0.0752}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 483.4 ms
- **Min time**: 480.6 ms
- **Max time**: 486.5 ms
- **Std dev**: 2.1 ms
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
- Steps: {'load': 0.0136, 'compile': 0.39540000000000003, 'validate': 0.0742}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 483.9 ms
- **Min time**: 481.7 ms
- **Max time**: 487.0 ms
- **Std dev**: 2.2 ms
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
- Steps: {'load': 0.0138, 'compile': 0.39580000000000004, 'validate': 0.0746}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 494.0 ms
- **Min time**: 483.7 ms
- **Max time**: 513.6 ms
- **Std dev**: 13.7 ms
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
- Steps: {'load': 0.014199999999999999, 'compile': 0.4036, 'validate': 0.076}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 488.1 ms
- **Min time**: 482.9 ms
- **Max time**: 491.1 ms
- **Std dev**: 3.4 ms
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
- Steps: {'load': 0.0138, 'compile': 0.399, 'validate': 0.0754}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 964.1 ms
- **Min time**: 955.1 ms
- **Max time**: 974.8 ms
- **Std dev**: 7.2 ms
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
- Steps: {'load': 0.0154, 'compile': 0.7023999999999999, 'validate': 0.2464}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 155.7 ms
- **Min time**: 152.3 ms
- **Max time**: 160.8 ms
- **Std dev**: 2.9 ms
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
- Steps: {'load': 0.013571428571428571, 'compile': 0.0962857142857143, 'validate': 0.04585714285714285}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 122.9 ms
- **Min time**: 120.3 ms
- **Max time**: 125.8 ms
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
- Steps: {'load': 0.013888888888888888, 'compile': 0.06988888888888889, 'validate': 0.03911111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 91.6 ms
- **Min time**: 88.8 ms
- **Max time**: 94.2 ms
- **Std dev**: 2.0 ms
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
- Steps: {'load': 0.013333333333333332, 'compile': 0.03625, 'validate': 0.041916666666666665}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 627.6 ms
- **Min time**: 621.4 ms
- **Max time**: 635.3 ms
- **Std dev**: 5.6 ms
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
- Steps: {'load': 0.0138, 'compile': 0.4846, 'validate': 0.129}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 1.64 s
- **Min time**: 1.62 s
- **Max time**: 1.65 s
- **Std dev**: 10.7 ms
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
- Steps: {'load': 0.0158, 'compile': 0.8942, 'validate': 0.7258}
- Peak Memory Mb: None
- Results: 108
- Missing Results: 0
- Extra Results: 4
- Skipped Rules: 6
- Differences: [['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['8632eceb-c510-40bb-ab2c-542733b9fb58', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['f2d3f250-f39f-4545-86fe-d3bdbe1dea0b', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 152.8 ms
- **Min time**: 151.0 ms
- **Max time**: 154.8 ms
- **Std dev**: 1.2 ms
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
- Steps: {'load': 0.013285714285714286, 'compile': 0.09471428571428571, 'validate': 0.045142857142857144}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 120.1 ms
- **Min time**: 118.2 ms
- **Max time**: 124.4 ms
- **Std dev**: 2.1 ms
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
- Steps: {'load': 0.012777777777777777, 'compile': 0.06877777777777778, 'validate': 0.03844444444444444}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 90.3 ms
- **Min time**: 87.9 ms
- **Max time**: 94.0 ms
- **Std dev**: 1.6 ms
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
- Steps: {'load': 0.013166666666666667, 'compile': 0.03608333333333333, 'validate': 0.041}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 625.8 ms
- **Min time**: 623.3 ms
- **Max time**: 629.8 ms
- **Std dev**: 3.1 ms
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
- Steps: {'load': 0.0144, 'compile': 0.4868, 'validate': 0.1248}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 1.60 s
- **Min time**: 1.57 s
- **Max time**: 1.62 s
- **Std dev**: 16.6 ms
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
- Steps: {'load': 0.016, 'compile': 0.8922, 'validate': 0.6946}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 165.3 ms
- **Min time**: 161.4 ms
- **Max time**: 169.0 ms
- **Std dev**: 2.7 ms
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
- Steps: {'load': 0.015, 'compile': 0.0955, 'validate': 0.05483333333333333}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 136.9 ms
- **Min time**: 135.5 ms
- **Max time**: 138.6 ms
- **Std dev**: 1.2 ms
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
- Steps: {'load': 0.015375, 'compile': 0.071, 'validate': 0.050749999999999997}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 99.6 ms
- **Min time**: 95.4 ms
- **Max time**: 115.8 ms
- **Std dev**: 6.9 ms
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
- Steps: {'load': 0.014090909090909091, 'compile': 0.036454545454545455, 'validate': 0.04909090909090909}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 744.0 ms
- **Min time**: 735.9 ms
- **Max time**: 758.4 ms
- **Std dev**: 8.8 ms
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
- Steps: {'load': 0.0182, 'compile': 0.48919999999999997, 'validate': 0.2362}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 2.13 s
- **Min time**: 2.12 s
- **Max time**: 2.14 s
- **Std dev**: 8.1 ms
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
- Steps: {'load': 0.024, 'compile': 0.9016000000000001, 'validate': 1.1994}
- Peak Memory Mb: 471.9
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 154.3 ms
- **Min time**: 153.2 ms
- **Max time**: 155.2 ms
- **Std dev**: 734.4 μs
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
- Steps: {'load': 0.012857142857142857, 'compile': 0.09528571428571429, 'validate': 0.046}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 121.6 ms
- **Min time**: 120.2 ms
- **Max time**: 125.6 ms
- **Std dev**: 1.7 ms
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
- Steps: {'load': 0.013, 'compile': 0.06966666666666667, 'validate': 0.03877777777777778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 90.2 ms
- **Min time**: 87.9 ms
- **Max time**: 92.4 ms
- **Std dev**: 1.5 ms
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
- Steps: {'load': 0.013, 'compile': 0.03609090909090909, 'validate': 0.041}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 644.1 ms
- **Min time**: 629.1 ms
- **Max time**: 668.0 ms
- **Std dev**: 15.0 ms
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
- Steps: {'load': 0.0144, 'compile': 0.4956, 'validate': 0.134}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 1.60 s
- **Min time**: 1.59 s
- **Max time**: 1.61 s
- **Std dev**: 10.1 ms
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
- Steps: {'load': 0.016, 'compile': 0.8994, 'validate': 0.6804}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 153.1 ms
- **Min time**: 151.2 ms
- **Max time**: 156.0 ms
- **Std dev**: 1.6 ms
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
- Steps: {'load': 0.013285714285714286, 'compile': 0.09471428571428571, 'validate': 0.04471428571428571}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 121.9 ms
- **Min time**: 119.8 ms
- **Max time**: 124.0 ms
- **Std dev**: 1.8 ms
- **Rounds**: 9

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
- Steps: {'load': 0.013444444444444445, 'compile': 0.06988888888888889, 'validate': 0.03877777777777778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 90.6 ms
- **Min time**: 88.6 ms
- **Max time**: 93.3 ms
- **Std dev**: 1.4 ms
- **Rounds**: 12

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
- Steps: {'load': 0.013333333333333332, 'compile': 0.03625, 'validate': 0.04125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 630.8 ms
- **Min time**: 623.3 ms
- **Max time**: 643.2 ms
- **Std dev**: 7.5 ms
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
- Steps: {'load': 0.0144, 'compile': 0.4886, 'validate': 0.1278}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 1.60 s
- **Min time**: 1.57 s
- **Max time**: 1.67 s
- **Std dev**: 38.4 ms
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
- Steps: {'load': 0.016, 'compile': 0.901, 'validate': 0.687}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 153.9 ms
- **Min time**: 151.4 ms
- **Max time**: 155.5 ms
- **Std dev**: 1.4 ms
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
- Steps: {'load': 0.013142857142857142, 'compile': 0.09528571428571429, 'validate': 0.045142857142857144}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 122.3 ms
- **Min time**: 120.2 ms
- **Max time**: 124.2 ms
- **Std dev**: 1.6 ms
- **Rounds**: 9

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
- Steps: {'load': 0.013333333333333332, 'compile': 0.06933333333333333, 'validate': 0.03955555555555556}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 91.2 ms
- **Min time**: 88.6 ms
- **Max time**: 95.4 ms
- **Std dev**: 2.1 ms
- **Rounds**: 11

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
- Steps: {'load': 0.014181818181818183, 'compile': 0.036, 'validate': 0.04118181818181818}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 631.3 ms
- **Min time**: 625.9 ms
- **Max time**: 635.8 ms
- **Std dev**: 4.3 ms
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
- Steps: {'load': 0.014199999999999999, 'compile': 0.4884, 'validate': 0.1286}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 1.59 s
- **Min time**: 1.56 s
- **Max time**: 1.62 s
- **Std dev**: 21.1 ms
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
- Steps: {'load': 0.0156, 'compile': 0.8936000000000001, 'validate': 0.6794}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 151.1 ms
- **Min time**: 148.3 ms
- **Max time**: 153.4 ms
- **Std dev**: 1.7 ms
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
- Steps: {'load': 0.013714285714285714, 'compile': 0.09471428571428571, 'validate': 0.04242857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 121.8 ms
- **Min time**: 120.3 ms
- **Max time**: 123.2 ms
- **Std dev**: 1.1 ms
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
- Steps: {'load': 0.013444444444444445, 'compile': 0.06955555555555556, 'validate': 0.03888888888888889}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 90.1 ms
- **Min time**: 88.3 ms
- **Max time**: 92.4 ms
- **Std dev**: 1.3 ms
- **Rounds**: 12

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
- Steps: {'load': 0.013166666666666667, 'compile': 0.03641666666666667, 'validate': 0.04041666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 628.2 ms
- **Min time**: 624.6 ms
- **Max time**: 632.3 ms
- **Std dev**: 3.6 ms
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
- Steps: {'load': 0.0148, 'compile': 0.48819999999999997, 'validate': 0.1256}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 1.53 s
- **Min time**: 1.52 s
- **Max time**: 1.55 s
- **Std dev**: 10.0 ms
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
- Steps: {'load': 0.014199999999999999, 'compile': 0.8958, 'validate': 0.6242}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 166.8 ms
- **Min time**: 164.6 ms
- **Max time**: 169.6 ms
- **Std dev**: 1.9 ms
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
- Steps: {'load': 0.015, 'compile': 0.09583333333333334, 'validate': 0.05616666666666667}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 137.1 ms
- **Min time**: 135.0 ms
- **Max time**: 141.0 ms
- **Std dev**: 1.9 ms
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
- Steps: {'load': 0.01525, 'compile': 0.071, 'validate': 0.050875000000000004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 98.6 ms
- **Min time**: 95.8 ms
- **Max time**: 101.1 ms
- **Std dev**: 1.9 ms
- **Rounds**: 11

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
- Steps: {'load': 0.014090909090909091, 'compile': 0.03636363636363636, 'validate': 0.048}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 754.9 ms
- **Min time**: 747.0 ms
- **Max time**: 773.0 ms
- **Std dev**: 10.4 ms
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
- Steps: {'load': 0.0188, 'compile': 0.4926, 'validate': 0.2434}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 2.19 s
- **Min time**: 2.16 s
- **Max time**: 2.21 s
- **Std dev**: 20.4 ms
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
- Steps: {'load': 0.0248, 'compile': 0.9062, 'validate': 1.257}
- Peak Memory Mb: 475.6
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 6
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 155.9 ms
- **Min time**: 153.1 ms
- **Max time**: 158.2 ms
- **Std dev**: 1.7 ms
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
- Steps: {'load': 0.013714285714285714, 'compile': 0.09557142857142857, 'validate': 0.046857142857142854}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 153.9 ms
- **Min time**: 153.2 ms
- **Max time**: 155.7 ms
- **Std dev**: 872.7 μs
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
- Steps: {'load': 0.013428571428571429, 'compile': 0.09542857142857143, 'validate': 0.04542857142857143}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 166.5 ms
- **Min time**: 163.5 ms
- **Max time**: 169.4 ms
- **Std dev**: 2.3 ms
- **Rounds**: 7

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
- Steps: {'load': 0.014285714285714285, 'compile': 0.09657142857142857, 'validate': 0.05557142857142857}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 155.0 ms
- **Min time**: 152.8 ms
- **Max time**: 157.5 ms
- **Std dev**: 2.0 ms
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
- Steps: {'load': 0.013142857142857142, 'compile': 0.09528571428571429, 'validate': 0.046285714285714284}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 153.9 ms
- **Min time**: 151.7 ms
- **Max time**: 155.7 ms
- **Std dev**: 1.4 ms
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
- Steps: {'load': 0.012714285714285714, 'compile': 0.09557142857142857, 'validate': 0.04542857142857143}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 153.7 ms
- **Min time**: 152.2 ms
- **Max time**: 155.5 ms
- **Std dev**: 1.2 ms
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
- Steps: {'load': 0.013, 'compile': 0.09514285714285714, 'validate': 0.04557142857142857}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 147.3 ms
- **Min time**: 145.6 ms
- **Max time**: 148.9 ms
- **Std dev**: 1.3 ms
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
- Steps: {'load': 0.01742857142857143, 'compile': 0.07157142857142856, 'validate': 0.05814285714285714}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 106.5 ms
- **Min time**: 104.4 ms
- **Max time**: 112.0 ms
- **Std dev**: 2.4 ms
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
- Steps: {'load': 0.016300000000000002, 'compile': 0.0363, 'validate': 0.0536}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 151.7 ms
- **Min time**: 150.0 ms
- **Max time**: 153.4 ms
- **Std dev**: 1.3 ms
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
- Steps: {'load': 0.013285714285714286, 'compile': 0.095, 'validate': 0.04342857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 167.4 ms
- **Min time**: 165.3 ms
- **Max time**: 169.0 ms
- **Std dev**: 1.8 ms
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
- Steps: {'load': 0.014666666666666666, 'compile': 0.09633333333333334, 'validate': 0.056}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 3
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 1.60 s
- **Min time**: 1.60 s
- **Max time**: 1.61 s
- **Std dev**: 5.5 ms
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
- Steps: {'load': 0.032, 'compile': 0.22740000000000002, 'validate': 1.3442}
- Peak Memory Mb: 592.5
- Results: 4498
- Missing Results: 0
- Extra Results: 2
- Skipped Rules: 6
- Differences: [['03e76bc6-be5b-4436-8eea-27eae2dcbf9d', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation'], ['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '', 'CGMES', 'http://iec.ch/TC57/61970-552/ModelDescription/Constraints#Model.modelingAuthoritySet-datatype', 'DatatypeConstraintComponent', 'Violation']]
