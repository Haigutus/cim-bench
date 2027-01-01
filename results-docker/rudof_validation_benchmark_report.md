# Benchmark Report

**Generated from**: `results-docker/rudof_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 10.19 s
- **Min time**: 10.10 s
- **Max time**: 10.26 s
- **Std dev**: 58.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 2.41, 'compile': 0.271, 'validate': 7.5094}
- Peak Memory Mb: 3032.1
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 1.11 s
- **Min time**: 1.10 s
- **Max time**: 1.12 s
- **Std dev**: 7.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.2336, 'compile': 0.022, 'validate': 0.857}
- Peak Memory Mb: 506.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 1.07 s
- **Min time**: 1.05 s
- **Max time**: 1.08 s
- **Std dev**: 16.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.202, 'compile': 0.007, 'validate': 0.8588}
- Peak Memory Mb: 588.6
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 493.5 ms
- **Min time**: 487.2 ms
- **Max time**: 501.0 ms
- **Std dev**: 5.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.16720000000000002, 'compile': 0.0098, 'validate': 0.3162}
- Peak Memory Mb: 305.7
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 9.92 s
- **Min time**: 9.84 s
- **Max time**: 10.00 s
- **Std dev**: 56.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 2.9899999999999998, 'compile': 0.2266, 'validate': 6.7024}
- Peak Memory Mb: 3687.2
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 139.1 ms
- **Min time**: 131.5 ms
- **Max time**: 157.0 ms
- **Std dev**: 8.9 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030714285714285715, 'compile': 0.10014285714285714, 'validate': 0.008571428571428572}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 133.7 ms
- **Min time**: 131.1 ms
- **Max time**: 136.6 ms
- **Std dev**: 1.9 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03014285714285714, 'compile': 0.09914285714285714, 'validate': 0.004142857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 130.2 ms
- **Min time**: 128.0 ms
- **Max time**: 131.2 ms
- **Std dev**: 1.2 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030625, 'compile': 0.09825, 'validate': 0.00125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 130.9 ms
- **Min time**: 129.1 ms
- **Max time**: 132.8 ms
- **Std dev**: 1.3 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.031, 'compile': 0.097875, 'validate': 0.0022500000000000003}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 131.9 ms
- **Min time**: 129.7 ms
- **Max time**: 133.2 ms
- **Std dev**: 1.2 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03075, 'compile': 0.099625, 'validate': 0.002}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 131.4 ms
- **Min time**: 129.1 ms
- **Max time**: 135.4 ms
- **Std dev**: 2.0 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0305, 'compile': 0.098375, 'validate': 0.0025}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 130.3 ms
- **Min time**: 128.4 ms
- **Max time**: 131.8 ms
- **Std dev**: 1.1 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03, 'compile': 0.097625, 'validate': 0.0025}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 235.5 ms
- **Min time**: 234.0 ms
- **Max time**: 239.0 ms
- **Std dev**: 2.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.0314, 'compile': 0.1978, 'validate': 0.0064}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 53.4 ms
- **Min time**: 52.3 ms
- **Max time**: 54.6 ms
- **Std dev**: 706.3 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.030470588235294117, 'compile': 0.02011764705882353, 'validate': 0.0024705882352941176}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 45.6 ms
- **Min time**: 44.6 ms
- **Max time**: 46.9 ms
- **Std dev**: 732.0 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.031210526315789473, 'compile': 0.011736842105263158, 'validate': 0.003}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 38.2 ms
- **Min time**: 37.5 ms
- **Max time**: 39.5 ms
- **Std dev**: 513.9 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030318181818181817, 'compile': 0.005318181818181818, 'validate': 0.0023636363636363638}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 205.3 ms
- **Min time**: 203.8 ms
- **Max time**: 206.4 ms
- **Std dev**: 1.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0328, 'compile': 0.164, 'validate': 0.0082}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 372.9 ms
- **Min time**: 368.9 ms
- **Max time**: 378.0 ms
- **Std dev**: 3.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.036399999999999995, 'compile': 0.3108, 'validate': 0.0258}
- Peak Memory Mb: None
- Results: 100
- Missing Results: 4
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7e5e27b6-cb5a-4168-88bf-f395a19cbec1', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 51.6 ms
- **Min time**: 50.1 ms
- **Max time**: 53.0 ms
- **Std dev**: 704.5 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.030294117647058822, 'compile': 0.019882352941176473, 'validate': 0.0015294117647058824}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 42.9 ms
- **Min time**: 41.9 ms
- **Max time**: 44.0 ms
- **Std dev**: 671.5 μs
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0301, 'compile': 0.01145, 'validate': 0.0011}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 37.7 ms
- **Min time**: 35.9 ms
- **Max time**: 47.1 ms
- **Std dev**: 2.2 ms
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.031045454545454546, 'compile': 0.005090909090909091, 'validate': 0.0010454545454545454}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 198.5 ms
- **Min time**: 196.9 ms
- **Max time**: 200.1 ms
- **Std dev**: 1.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0312, 'compile': 0.1632, 'validate': 0.0042}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 350.0 ms
- **Min time**: 346.8 ms
- **Max time**: 353.7 ms
- **Std dev**: 3.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0316, 'compile': 0.3072, 'validate': 0.0106}
- Peak Memory Mb: None
- Results: 18
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['33bd4875-01b7-4442-a5a2-dc04419143bf', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7205352b-3af5-4bb1-a008-aba810e8a35d', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 108.7 ms
- **Min time**: 107.5 ms
- **Max time**: 109.7 ms
- **Std dev**: 720.8 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.0538, 'compile': 0.0196, 'validate': 0.0354}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 142.5 ms
- **Min time**: 141.1 ms
- **Max time**: 143.7 ms
- **Std dev**: 825.7 μs
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0662857142857143, 'compile': 0.011857142857142858, 'validate': 0.06442857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 97.0 ms
- **Min time**: 95.8 ms
- **Max time**: 97.7 ms
- **Std dev**: 626.9 μs
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0452, 'compile': 0.005, 'validate': 0.0466}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 487.5 ms
- **Min time**: 482.0 ms
- **Max time**: 492.5 ms
- **Std dev**: 4.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1118, 'compile': 0.1628, 'validate': 0.213}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 1.15 s
- **Min time**: 1.14 s
- **Max time**: 1.17 s
- **Std dev**: 9.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.1854, 'compile': 0.3168, 'validate': 0.652}
- Peak Memory Mb: 398.9
- Results: 2099
- Missing Results: 7
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['18883bbd-c850-48eb-8eb9-b6018decdb63', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1c5efa3e-fbce-31a7-aef1-8fabff676146', 'type', '220', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600-2/3.0#RegulatingControl-samePoint', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 53.8 ms
- **Min time**: 52.3 ms
- **Max time**: 55.8 ms
- **Std dev**: 1.1 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.030625, 'compile': 0.020375, 'validate': 0.00275}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 45.1 ms
- **Min time**: 44.0 ms
- **Max time**: 46.3 ms
- **Std dev**: 745.2 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030842105263157893, 'compile': 0.011789473684210527, 'validate': 0.0025263157894736842}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 38.1 ms
- **Min time**: 36.7 ms
- **Max time**: 39.0 ms
- **Std dev**: 651.7 μs
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030523809523809523, 'compile': 0.005333333333333333, 'validate': 0.0020952380952380953}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 206.7 ms
- **Min time**: 203.6 ms
- **Max time**: 208.3 ms
- **Std dev**: 2.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0334, 'compile': 0.1656, 'validate': 0.0078000000000000005}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 368.1 ms
- **Min time**: 363.2 ms
- **Max time**: 375.5 ms
- **Std dev**: 4.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0356, 'compile': 0.3108, 'validate': 0.0216}
- Peak Memory Mb: None
- Results: 75
- Missing Results: 5
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7205352b-3af5-4bb1-a008-aba810e8a35d', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 51.8 ms
- **Min time**: 51.0 ms
- **Max time**: 53.8 ms
- **Std dev**: 862.7 μs
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0304, 'compile': 0.019933333333333334, 'validate': 0.0012666666666666666}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 43.0 ms
- **Min time**: 42.1 ms
- **Max time**: 44.3 ms
- **Std dev**: 648.6 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030210526315789472, 'compile': 0.01131578947368421, 'validate': 0.0011578947368421054}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 37.0 ms
- **Min time**: 35.8 ms
- **Max time**: 37.9 ms
- **Std dev**: 664.4 μs
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030304347826086955, 'compile': 0.0052173913043478265, 'validate': 0.0012608695652173913}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 198.3 ms
- **Min time**: 196.9 ms
- **Max time**: 200.4 ms
- **Std dev**: 1.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0308, 'compile': 0.1636, 'validate': 0.0038}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 349.4 ms
- **Min time**: 345.4 ms
- **Max time**: 351.7 ms
- **Std dev**: 2.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.0322, 'compile': 0.3072, 'validate': 0.01}
- Peak Memory Mb: None
- Results: 27
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['105893e4-668b-4b00-a351-0e436b53cbc9', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['af6450db-fe15-4caf-94a1-e22f3fced32e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 52.1 ms
- **Min time**: 51.1 ms
- **Max time**: 53.1 ms
- **Std dev**: 568.1 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.030470588235294117, 'compile': 0.019705882352941177, 'validate': 0.0018823529411764706}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 43.7 ms
- **Min time**: 42.3 ms
- **Max time**: 45.5 ms
- **Std dev**: 823.8 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03063157894736842, 'compile': 0.011526315789473683, 'validate': 0.0016315789473684212}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 37.3 ms
- **Min time**: 36.2 ms
- **Max time**: 38.1 ms
- **Std dev**: 610.1 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030272727272727274, 'compile': 0.005, 'validate': 0.0016363636363636363}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 199.6 ms
- **Min time**: 196.1 ms
- **Max time**: 201.3 ms
- **Std dev**: 2.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0314, 'compile': 0.16340000000000002, 'validate': 0.0046}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 352.9 ms
- **Min time**: 349.7 ms
- **Max time**: 355.8 ms
- **Std dev**: 2.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0322, 'compile': 0.3078, 'validate': 0.012799999999999999}
- Peak Memory Mb: None
- Results: 18
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['9212d819-3f09-4062-aa13-82d4be4e2f4a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 51.3 ms
- **Min time**: 50.4 ms
- **Max time**: 52.1 ms
- **Std dev**: 607.8 μs
- **Rounds**: 15

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030266666666666667, 'compile': 0.020066666666666667, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 44.9 ms
- **Min time**: 41.7 ms
- **Max time**: 49.8 ms
- **Std dev**: 2.8 ms
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03215, 'compile': 0.0118, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 36.6 ms
- **Min time**: 35.4 ms
- **Max time**: 37.8 ms
- **Std dev**: 596.7 μs
- **Rounds**: 28

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030571428571428572, 'compile': 0.005071428571428571, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 195.9 ms
- **Min time**: 193.5 ms
- **Max time**: 198.0 ms
- **Std dev**: 1.8 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.030666666666666665, 'compile': 0.1625, 'validate': 0.0026666666666666666}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 347.6 ms
- **Min time**: 340.3 ms
- **Max time**: 363.6 ms
- **Std dev**: 9.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.03, 'compile': 0.3124, 'validate': 0.005}
- Peak Memory Mb: None
- Results: 7
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['b2d38b16-0d3a-4d6d-8bf2-e894632a2912', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 114.0 ms
- **Min time**: 113.0 ms
- **Max time**: 115.4 ms
- **Std dev**: 784.5 μs
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.05555555555555556, 'compile': 0.01977777777777778, 'validate': 0.03866666666666667}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 132.7 ms
- **Min time**: 130.2 ms
- **Max time**: 135.0 ms
- **Std dev**: 1.3 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0635, 'compile': 0.011125, 'validate': 0.057875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 102.4 ms
- **Min time**: 100.7 ms
- **Max time**: 104.4 ms
- **Std dev**: 1.2 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0467, 'compile': 0.005, 'validate': 0.0507}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 488.0 ms
- **Min time**: 482.2 ms
- **Max time**: 494.3 ms
- **Std dev**: 4.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1126, 'compile': 0.161, 'validate': 0.2144}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 1.21 s
- **Min time**: 1.17 s
- **Max time**: 1.26 s
- **Std dev**: 36.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.1878, 'compile': 0.3128, 'validate': 0.7078}
- Peak Memory Mb: 414.0
- Results: 2211
- Missing Results: 4
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['af6450db-fe15-4caf-94a1-e22f3fced32e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['bea45848-a05d-496b-9ab2-f42c6714183e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 54.3 ms
- **Min time**: 52.9 ms
- **Max time**: 55.5 ms
- **Std dev**: 870.9 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0310625, 'compile': 0.020125, 'validate': 0.0030625}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 52.2 ms
- **Min time**: 51.0 ms
- **Max time**: 53.7 ms
- **Std dev**: 888.9 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.03052941176470588, 'compile': 0.02011764705882353, 'validate': 0.0015294117647058824}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 109.6 ms
- **Min time**: 108.0 ms
- **Max time**: 111.5 ms
- **Std dev**: 1.1 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.05322222222222222, 'compile': 0.02, 'validate': 0.03611111111111111}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 53.1 ms
- **Min time**: 51.4 ms
- **Max time**: 54.1 ms
- **Std dev**: 805.2 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.030736842105263156, 'compile': 0.020105263157894737, 'validate': 0.002}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 51.9 ms
- **Min time**: 50.7 ms
- **Max time**: 53.1 ms
- **Std dev**: 692.8 μs
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0305, 'compile': 0.01995, 'validate': 0.0013}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 52.3 ms
- **Min time**: 50.7 ms
- **Max time**: 53.4 ms
- **Std dev**: 678.8 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.030736842105263156, 'compile': 0.01994736842105263, 'validate': 0.0017894736842105263}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 260.5 ms
- **Min time**: 255.9 ms
- **Max time**: 264.7 ms
- **Std dev**: 3.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.108, 'compile': 0.011, 'validate': 0.1412}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 186.7 ms
- **Min time**: 184.1 ms
- **Max time**: 196.8 ms
- **Std dev**: 5.0 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.06416666666666666, 'compile': 0.005, 'validate': 0.11666666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 51.7 ms
- **Min time**: 50.5 ms
- **Max time**: 53.6 ms
- **Std dev**: 926.2 μs
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0305, 'compile': 0.0201, 'validate': 0.00105}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 114.4 ms
- **Min time**: 112.6 ms
- **Max time**: 120.1 ms
- **Std dev**: 2.6 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.05544444444444444, 'compile': 0.02, 'validate': 0.039}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 1.13 s
- **Min time**: 1.12 s
- **Max time**: 1.14 s
- **Std dev**: 8.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.57
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.3976, 'compile': 0.051399999999999994, 'validate': 0.6828}
- Peak Memory Mb: 633.1
- Results: 4473
- Missing Results: 23
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['05861a09-75d6-487d-bad3-9a94f312b9a5', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600/3.0#All-DanglingReferences', 'MinCountConstraintComponent', 'Violation'], ['105893e4-668b-4b00-a351-0e436b53cbc9', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]
