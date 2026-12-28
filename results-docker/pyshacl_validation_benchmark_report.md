# Benchmark Report

**Generated from**: `results-docker/pyshacl_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 137.42 s
- **Min time**: 137.42 s
- **Max time**: 137.42 s
- **Std dev**: 0.0 μs
- **Rounds**: 1

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 17.559, 'compile': 0.113, 'validate': 119.746}
- Peak Memory Mb: 1128.6
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 14.30 s
- **Min time**: 14.24 s
- **Max time**: 14.34 s
- **Std dev**: 43.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 1.0804, 'compile': 0.0212, 'validate': 13.194799999999999}
- Peak Memory Mb: 143.0
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 11.50 s
- **Min time**: 11.43 s
- **Max time**: 11.60 s
- **Std dev**: 69.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.7734, 'compile': 0.009, 'validate': 10.7182}
- Peak Memory Mb: 118.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 4.64 s
- **Min time**: 4.62 s
- **Max time**: 4.66 s
- **Std dev**: 16.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.7464, 'compile': 0.0122, 'validate': 3.882}
- Peak Memory Mb: 100.4
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 89.05 s
- **Min time**: 89.05 s
- **Max time**: 89.05 s
- **Std dev**: 0.0 μs
- **Rounds**: 1

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 16.547, 'compile': 0.123, 'validate': 72.383}
- Peak Memory Mb: 1362.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 115.2 ms
- **Min time**: 112.8 ms
- **Max time**: 118.3 ms
- **Std dev**: 1.7 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.08566666666666667, 'validate': 0.028}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 119.9 ms
- **Min time**: 116.2 ms
- **Max time**: 124.2 ms
- **Std dev**: 2.5 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.08688888888888889, 'validate': 0.03144444444444444}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 110.5 ms
- **Min time**: 107.6 ms
- **Max time**: 113.1 ms
- **Std dev**: 1.8 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.086, 'validate': 0.023666666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 112.3 ms
- **Min time**: 109.9 ms
- **Max time**: 116.9 ms
- **Std dev**: 2.3 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.08510000000000001, 'validate': 0.026099999999999998}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 112.4 ms
- **Min time**: 110.7 ms
- **Max time**: 114.0 ms
- **Std dev**: 1.1 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.08411111111111112, 'validate': 0.02711111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 116.7 ms
- **Min time**: 115.3 ms
- **Max time**: 118.1 ms
- **Std dev**: 869.3 μs
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.08422222222222223, 'validate': 0.030666666666666665}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 120.5 ms
- **Min time**: 118.7 ms
- **Max time**: 123.1 ms
- **Std dev**: 1.4 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.08522222222222223, 'validate': 0.03311111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 750.4 ms
- **Min time**: 747.0 ms
- **Max time**: 752.8 ms
- **Std dev**: 2.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.007, 'compile': 0.1242, 'validate': 0.619}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 75.7 ms
- **Min time**: 75.1 ms
- **Max time**: 77.4 ms
- **Std dev**: 721.6 μs
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.006, 'compile': 0.024, 'validate': 0.045538461538461535}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 71.9 ms
- **Min time**: 70.7 ms
- **Max time**: 74.7 ms
- **Std dev**: 945.7 μs
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.007, 'compile': 0.018, 'validate': 0.047357142857142855}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 59.4 ms
- **Min time**: 58.7 ms
- **Max time**: 60.2 ms
- **Std dev**: 383.1 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.01, 'validate': 0.046294117647058826}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 314.3 ms
- **Min time**: 313.6 ms
- **Max time**: 316.8 ms
- **Std dev**: 1.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0206, 'compile': 0.1134, 'validate': 0.18059999999999998}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 6.93 s
- **Min time**: 6.88 s
- **Max time**: 7.00 s
- **Std dev**: 55.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0408, 'compile': 0.161, 'validate': 6.7252}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 62.6 ms
- **Min time**: 61.9 ms
- **Max time**: 63.5 ms
- **Std dev**: 474.3 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.002, 'compile': 0.0231875, 'validate': 0.0370625}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 53.6 ms
- **Min time**: 52.5 ms
- **Max time**: 60.8 ms
- **Std dev**: 1.8 ms
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.018105263157894735, 'validate': 0.033842105263157896}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 44.9 ms
- **Min time**: 44.1 ms
- **Max time**: 45.5 ms
- **Std dev**: 307.1 μs
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0010434782608695653, 'compile': 0.01, 'validate': 0.03365217391304348}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 227.2 ms
- **Min time**: 226.3 ms
- **Max time**: 229.5 ms
- **Std dev**: 1.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0074, 'compile': 0.1124, 'validate': 0.1074}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 2.14 s
- **Min time**: 2.12 s
- **Max time**: 2.16 s
- **Std dev**: 13.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0138, 'compile': 0.16, 'validate': 1.9678}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 587.8 ms
- **Min time**: 584.2 ms
- **Max time**: 592.7 ms
- **Std dev**: 3.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.1582, 'compile': 0.024, 'validate': 0.4056}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 870.7 ms
- **Min time**: 865.5 ms
- **Max time**: 875.4 ms
- **Std dev**: 3.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.229, 'compile': 0.0192, 'validate': 0.6224}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 753.8 ms
- **Min time**: 741.0 ms
- **Max time**: 765.7 ms
- **Std dev**: 9.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.091, 'compile': 0.0106, 'validate': 0.652}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 3.38 s
- **Min time**: 3.34 s
- **Max time**: 3.40 s
- **Std dev**: 21.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.4724, 'compile': 0.111, 'validate': 2.7916}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 71.1 ms
- **Min time**: 70.0 ms
- **Max time**: 74.7 ms
- **Std dev**: 1.4 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.004428571428571428, 'compile': 0.0235, 'validate': 0.04321428571428571}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 65.4 ms
- **Min time**: 65.0 ms
- **Max time**: 66.4 ms
- **Std dev**: 376.5 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.005, 'compile': 0.018, 'validate': 0.042624999999999996}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 53.3 ms
- **Min time**: 52.7 ms
- **Max time**: 54.6 ms
- **Std dev**: 408.5 μs
- **Rounds**: 20

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0024000000000000002, 'compile': 0.01, 'validate': 0.041}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 319.7 ms
- **Min time**: 307.4 ms
- **Max time**: 345.5 ms
- **Std dev**: 14.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0214, 'compile': 0.1278, 'validate': 0.1706}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 5.09 s
- **Min time**: 5.06 s
- **Max time**: 5.12 s
- **Std dev**: 28.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0382, 'compile': 0.1724, 'validate': 4.8778}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 60.5 ms
- **Min time**: 59.6 ms
- **Max time**: 62.0 ms
- **Std dev**: 528.4 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.002, 'compile': 0.023, 'validate': 0.035375000000000004}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 54.0 ms
- **Min time**: 53.5 ms
- **Max time**: 55.5 ms
- **Std dev**: 486.9 μs
- **Rounds**: 19

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.017842105263157895, 'validate': 0.03426315789473684}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 44.5 ms
- **Min time**: 44.1 ms
- **Max time**: 44.9 ms
- **Std dev**: 222.9 μs
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0011304347826086958, 'compile': 0.01, 'validate': 0.033}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 225.8 ms
- **Min time**: 222.6 ms
- **Max time**: 228.0 ms
- **Std dev**: 2.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.006, 'compile': 0.1182, 'validate': 0.1012}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 1.86 s
- **Min time**: 1.85 s
- **Max time**: 1.86 s
- **Std dev**: 4.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.013, 'compile': 0.16820000000000002, 'validate': 1.6765999999999999}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 64.8 ms
- **Min time**: 63.5 ms
- **Max time**: 69.3 ms
- **Std dev**: 1.6 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.003125, 'compile': 0.0231875, 'validate': 0.0385625}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 55.8 ms
- **Min time**: 55.2 ms
- **Max time**: 56.4 ms
- **Std dev**: 341.4 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.017777777777777778, 'validate': 0.035333333333333335}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 48.9 ms
- **Min time**: 48.3 ms
- **Max time**: 50.0 ms
- **Std dev**: 396.7 μs
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.01, 'validate': 0.03709523809523809}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 244.4 ms
- **Min time**: 243.6 ms
- **Max time**: 245.4 ms
- **Std dev**: 639.0 μs
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.01, 'compile': 0.1158, 'validate': 0.1186}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 2.75 s
- **Min time**: 2.74 s
- **Max time**: 2.77 s
- **Std dev**: 14.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.018199999999999997, 'compile': 0.1638, 'validate': 2.5706}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 56.1 ms
- **Min time**: 55.1 ms
- **Max time**: 57.2 ms
- **Std dev**: 500.0 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.023166666666666665, 'validate': 0.03205555555555556}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 48.7 ms
- **Min time**: 47.9 ms
- **Max time**: 58.5 ms
- **Std dev**: 2.2 ms
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.017904761904761902, 'validate': 0.030238095238095238}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 36.9 ms
- **Min time**: 36.3 ms
- **Max time**: 39.7 ms
- **Std dev**: 627.2 μs
- **Rounds**: 28

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.01, 'validate': 0.026214285714285714}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 189.9 ms
- **Min time**: 186.6 ms
- **Max time**: 191.6 ms
- **Std dev**: 2.0 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.002, 'compile': 0.11516666666666667, 'validate': 0.07316666666666666}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 736.8 ms
- **Min time**: 731.4 ms
- **Max time**: 741.2 ms
- **Std dev**: 4.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.005, 'compile': 0.1628, 'validate': 0.5691999999999999}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 637.8 ms
- **Min time**: 631.0 ms
- **Max time**: 644.7 ms
- **Std dev**: 5.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.17179999999999998, 'compile': 0.025, 'validate': 0.441}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 814.9 ms
- **Min time**: 800.8 ms
- **Max time**: 828.6 ms
- **Std dev**: 11.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.2182, 'compile': 0.019, 'validate': 0.5778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 822.3 ms
- **Min time**: 801.3 ms
- **Max time**: 869.1 ms
- **Std dev**: 27.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1002, 'compile': 0.012199999999999999, 'validate': 0.7101999999999999}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 3.41 s
- **Min time**: 3.39 s
- **Max time**: 3.42 s
- **Std dev**: 9.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.49319999999999997, 'compile': 0.1108, 'validate': 2.8058}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 76.5 ms
- **Min time**: 74.5 ms
- **Max time**: 78.6 ms
- **Std dev**: 1.0 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.006, 'compile': 0.025076923076923077, 'validate': 0.04569230769230769}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 62.7 ms
- **Min time**: 62.0 ms
- **Max time**: 63.6 ms
- **Std dev**: 467.2 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.002, 'compile': 0.0230625, 'validate': 0.03725}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 601.4 ms
- **Min time**: 597.6 ms
- **Max time**: 609.2 ms
- **Std dev**: 4.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.1676, 'compile': 0.025, 'validate': 0.4084}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 71.1 ms
- **Min time**: 69.8 ms
- **Max time**: 73.9 ms
- **Std dev**: 1.0 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.004928571428571429, 'compile': 0.023214285714285715, 'validate': 0.043071428571428566}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 61.0 ms
- **Min time**: 60.0 ms
- **Max time**: 61.7 ms
- **Std dev**: 387.8 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.002058823529411765, 'compile': 0.023058823529411764, 'validate': 0.03588235294117647}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 64.5 ms
- **Min time**: 63.6 ms
- **Max time**: 66.1 ms
- **Std dev**: 648.4 μs
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.003, 'compile': 0.0231875, 'validate': 0.0383125}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 1.69 s
- **Min time**: 1.68 s
- **Max time**: 1.71 s
- **Std dev**: 12.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.4572, 'compile': 0.018, 'validate': 1.217}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 1.61 s
- **Min time**: 1.59 s
- **Max time**: 1.63 s
- **Std dev**: 17.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.20140000000000002, 'compile': 0.011, 'validate': 1.3992}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 57.1 ms
- **Min time**: 56.0 ms
- **Max time**: 62.2 ms
- **Std dev**: 1.4 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.023411764705882354, 'validate': 0.03252941176470588}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 637.2 ms
- **Min time**: 632.5 ms
- **Max time**: 642.3 ms
- **Std dev**: 4.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.174, 'compile': 0.025, 'validate': 0.4382}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 66.02 s
- **Min time**: 66.02 s
- **Max time**: 66.02 s
- **Std dev**: 0.0 μs
- **Rounds**: 1

**Metrics**:
- Tool Type: validation
- Library: pyshacl
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: pySHACL
- Color: #bcbd22
- Tags: ['validator', 'python']
- Library Version: 0.40.2
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 1.865, 'compile': 0.048, 'validate': 64.11}
- Peak Memory Mb: 293.4
- Results: 4496
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []
