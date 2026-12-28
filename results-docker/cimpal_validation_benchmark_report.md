# Benchmark Report

**Generated from**: `results-docker/cimpal_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 1.56 s
- **Min time**: 1.47 s
- **Max time**: 1.70 s
- **Std dev**: 88.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 1.2690000000000001, 'compile': 0.039599999999999996, 'validate': 0.255}
- Peak Memory Mb: 1261.9
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 167.7 ms
- **Min time**: 155.2 ms
- **Max time**: 181.5 ms
- **Std dev**: 11.7 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.1215, 'compile': 0.005, 'validate': 0.04116666666666667}
- Peak Memory Mb: 500.3
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 147.0 ms
- **Min time**: 138.0 ms
- **Max time**: 157.5 ms
- **Std dev**: 7.0 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.09671428571428571, 'compile': 0.002142857142857143, 'validate': 0.047857142857142855}
- Peak Memory Mb: 511.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 120.8 ms
- **Min time**: 116.6 ms
- **Max time**: 126.3 ms
- **Std dev**: 3.2 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.100375, 'compile': 0.003, 'validate': 0.0175}
- Peak Memory Mb: 349.0
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 1.75 s
- **Min time**: 1.74 s
- **Max time**: 1.77 s
- **Std dev**: 14.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.5476, 'compile': 0.0266, 'validate': 0.17880000000000001}
- Peak Memory Mb: 1247.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 23.0 ms
- **Min time**: 21.4 ms
- **Max time**: 40.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 35

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.02002857142857143, 'validate': 0.002342857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 22.7 ms
- **Min time**: 21.2 ms
- **Max time**: 35.5 ms
- **Std dev**: 2.5 ms
- **Rounds**: 43

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.02013953488372093, 'validate': 0.0019534883720930232}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 21.9 ms
- **Min time**: 20.1 ms
- **Max time**: 36.2 ms
- **Std dev**: 2.2 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00014893617021276596, 'compile': 0.019595744680851065, 'validate': 0.001702127659574468}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 23.2 ms
- **Min time**: 21.0 ms
- **Max time**: 42.9 ms
- **Std dev**: 4.6 ms
- **Rounds**: 45

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00015555555555555556, 'compile': 0.020444444444444446, 'validate': 0.002177777777777778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 22.3 ms
- **Min time**: 21.1 ms
- **Max time**: 36.7 ms
- **Std dev**: 2.8 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 6.382978723404255e-05, 'compile': 0.019659574468085108, 'validate': 0.002}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 22.0 ms
- **Min time**: 20.6 ms
- **Max time**: 35.9 ms
- **Std dev**: 2.8 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 2.1276595744680852e-05, 'compile': 0.019595744680851065, 'validate': 0.0018085106382978724}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 22.2 ms
- **Min time**: 20.4 ms
- **Max time**: 35.2 ms
- **Std dev**: 2.7 ms
- **Rounds**: 45

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00044444444444444447, 'compile': 0.019577777777777777, 'validate': 0.0018444444444444446}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 180.5 ms
- **Min time**: 157.7 ms
- **Max time**: 232.7 ms
- **Std dev**: 30.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.001, 'compile': 0.1664, 'validate': 0.013}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 10.3 ms
- **Min time**: 8.9 ms
- **Max time**: 28.3 ms
- **Std dev**: 2.8 ms
- **Rounds**: 76

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.00525, 'validate': 0.003868421052631579}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 8.7 ms
- **Min time**: 7.7 ms
- **Max time**: 21.2 ms
- **Std dev**: 1.9 ms
- **Rounds**: 114

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001043859649122807, 'compile': 0.004219298245614035, 'validate': 0.0033596491228070177}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 5.0 ms
- **Min time**: 4.1 ms
- **Max time**: 20.3 ms
- **Std dev**: 2.2 ms
- **Rounds**: 209

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001043062200956938, 'compile': 0.0020239234449760768, 'validate': 0.0023923444976076554}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 37.2 ms
- **Min time**: 33.1 ms
- **Max time**: 48.5 ms
- **Std dev**: 4.0 ms
- **Rounds**: 28

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003142857142857143, 'compile': 0.02775, 'validate': 0.0066071428571428574}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 455.9 ms
- **Min time**: 442.6 ms
- **Max time**: 469.8 ms
- **Std dev**: 12.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0052, 'compile': 0.4188, 'validate': 0.0318}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 8.0 ms
- **Max time**: 27.4 ms
- **Std dev**: 2.4 ms
- **Rounds**: 103

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.00023300970873786408, 'compile': 0.005087378640776699, 'validate': 0.0034271844660194177}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 7.7 ms
- **Min time**: 6.5 ms
- **Max time**: 18.6 ms
- **Std dev**: 1.8 ms
- **Rounds**: 137

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00010218978102189781, 'compile': 0.004087591240875913, 'validate': 0.003364963503649635}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 4.6 ms
- **Min time**: 3.8 ms
- **Max time**: 18.9 ms
- **Std dev**: 2.1 ms
- **Rounds**: 227

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002061674008810573, 'validate': 0.002312775330396476}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 34.5 ms
- **Min time**: 30.4 ms
- **Max time**: 46.3 ms
- **Std dev**: 3.0 ms
- **Rounds**: 30

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.027733333333333332, 'validate': 0.005666666666666667}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 438.7 ms
- **Min time**: 433.8 ms
- **Max time**: 443.1 ms
- **Std dev**: 3.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0022, 'compile': 0.4196, 'validate': 0.0174}
- Peak Memory Mb: None
- Results: 20
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 30.8 ms
- **Min time**: 28.6 ms
- **Max time**: 44.2 ms
- **Std dev**: 2.7 ms
- **Rounds**: 31

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.01935483870967742, 'compile': 0.005, 'validate': 0.00632258064516129}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 43.2 ms
- **Min time**: 41.1 ms
- **Max time**: 52.9 ms
- **Std dev**: 2.4 ms
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03321739130434783, 'compile': 0.004043478260869565, 'validate': 0.0061304347826086954}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 21.7 ms
- **Min time**: 19.3 ms
- **Max time**: 31.1 ms
- **Std dev**: 2.6 ms
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0146, 'compile': 0.0021, 'validate': 0.00488}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 95.6 ms
- **Min time**: 93.1 ms
- **Max time**: 104.5 ms
- **Std dev**: 3.4 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0574, 'compile': 0.025, 'validate': 0.0131}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 718.5 ms
- **Min time**: 705.2 ms
- **Max time**: 736.5 ms
- **Std dev**: 14.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.12079999999999999, 'compile': 0.4108, 'validate': 0.1866}
- Peak Memory Mb: 920.4
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 7.9 ms
- **Max time**: 23.4 ms
- **Std dev**: 1.9 ms
- **Rounds**: 103

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005116504854368932, 'validate': 0.003242718446601942}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 8.0 ms
- **Min time**: 7.1 ms
- **Max time**: 22.6 ms
- **Std dev**: 2.2 ms
- **Rounds**: 133

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0010075187969924811, 'compile': 0.004022556390977444, 'validate': 0.0033834586466165413}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 4.7 ms
- **Min time**: 3.9 ms
- **Max time**: 18.0 ms
- **Std dev**: 2.2 ms
- **Rounds**: 209

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0003827751196172249, 'compile': 0.002028708133971292, 'validate': 0.00238755980861244}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 36.0 ms
- **Min time**: 34.0 ms
- **Max time**: 49.5 ms
- **Std dev**: 2.8 ms
- **Rounds**: 27

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.002148148148148148, 'compile': 0.027666666666666666, 'validate': 0.005703703703703704}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Galia]

- **Mean time**: 442.9 ms
- **Min time**: 434.8 ms
- **Max time**: 449.5 ms
- **Std dev**: 5.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.004, 'compile': 0.4204, 'validate': 0.0186}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 8.8 ms
- **Min time**: 8.0 ms
- **Max time**: 21.0 ms
- **Std dev**: 2.1 ms
- **Rounds**: 126

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 4.761904761904762e-05, 'compile': 0.005079365079365079, 'validate': 0.003380952380952381}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 7.8 ms
- **Min time**: 6.7 ms
- **Max time**: 19.4 ms
- **Std dev**: 2.0 ms
- **Rounds**: 137

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00018978102189781023, 'compile': 0.004102189781021898, 'validate': 0.003386861313868613}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 4.8 ms
- **Min time**: 3.7 ms
- **Max time**: 16.3 ms
- **Std dev**: 2.5 ms
- **Rounds**: 227

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 8.81057268722467e-06, 'compile': 0.0020572687224669605, 'validate': 0.002568281938325991}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 34.9 ms
- **Min time**: 32.6 ms
- **Max time**: 46.2 ms
- **Std dev**: 3.1 ms
- **Rounds**: 29

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.027758620689655174, 'validate': 0.006137931034482759}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 441.4 ms
- **Min time**: 434.3 ms
- **Max time**: 448.0 ms
- **Std dev**: 5.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.002, 'compile': 0.4244, 'validate': 0.0154}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 8.1 ms
- **Max time**: 18.9 ms
- **Std dev**: 1.6 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0005957446808510638, 'compile': 0.005148936170212766, 'validate': 0.0032340425531914895}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 7.7 ms
- **Min time**: 6.7 ms
- **Max time**: 23.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 134

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00038059701492537315, 'compile': 0.004111940298507462, 'validate': 0.0033507462686567166}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 4.8 ms
- **Min time**: 3.8 ms
- **Max time**: 16.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 215

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 7.441860465116279e-05, 'compile': 0.0021534883720930233, 'validate': 0.002358139534883721}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 35.7 ms
- **Min time**: 32.8 ms
- **Max time**: 46.8 ms
- **Std dev**: 2.9 ms
- **Rounds**: 28

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0010714285714285715, 'compile': 0.028535714285714286, 'validate': 0.005857142857142858}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 448.1 ms
- **Min time**: 438.5 ms
- **Max time**: 459.6 ms
- **Std dev**: 7.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.42719999999999997, 'validate': 0.0188}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 8.7 ms
- **Min time**: 7.4 ms
- **Max time**: 25.0 ms
- **Std dev**: 2.3 ms
- **Rounds**: 118

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005152542372881356, 'validate': 0.0033220338983050847}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 7.4 ms
- **Min time**: 6.4 ms
- **Max time**: 21.6 ms
- **Std dev**: 2.1 ms
- **Rounds**: 144

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.004055555555555555, 'validate': 0.003361111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 4.5 ms
- **Min time**: 3.5 ms
- **Max time**: 27.5 ms
- **Std dev**: 2.5 ms
- **Rounds**: 229

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 5.240174672489083e-05, 'compile': 0.0021746724890829693, 'validate': 0.0023624454148471617}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 34.1 ms
- **Min time**: 31.1 ms
- **Max time**: 51.0 ms
- **Std dev**: 3.9 ms
- **Rounds**: 29

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0, 'compile': 0.028275862068965516, 'validate': 0.005517241379310345}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 441.6 ms
- **Min time**: 437.3 ms
- **Max time**: 449.6 ms
- **Std dev**: 5.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.4246, 'validate': 0.0158}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 31.7 ms
- **Min time**: 29.9 ms
- **Max time**: 41.9 ms
- **Std dev**: 2.5 ms
- **Rounds**: 31

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.021258064516129032, 'compile': 0.005032258064516129, 'validate': 0.005548387096774194}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 41.8 ms
- **Min time**: 38.1 ms
- **Max time**: 53.7 ms
- **Std dev**: 3.6 ms
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0318, 'compile': 0.004, 'validate': 0.00604}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 22.7 ms
- **Min time**: 20.6 ms
- **Max time**: 33.0 ms
- **Std dev**: 2.3 ms
- **Rounds**: 49

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015448979591836734, 'compile': 0.002, 'validate': 0.005061224489795919}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 99.7 ms
- **Min time**: 96.6 ms
- **Max time**: 103.2 ms
- **Std dev**: 2.3 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.061181818181818184, 'compile': 0.025363636363636366, 'validate': 0.012909090909090908}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 728.1 ms
- **Min time**: 712.3 ms
- **Max time**: 743.9 ms
- **Std dev**: 12.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.1242, 'compile': 0.41859999999999997, 'validate': 0.1852}
- Peak Memory Mb: 886.8
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 9.1 ms
- **Min time**: 8.1 ms
- **Max time**: 22.1 ms
- **Std dev**: 2.0 ms
- **Rounds**: 101

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.0051782178217821785, 'validate': 0.0031485148514851487}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 8.7 ms
- **Min time**: 7.6 ms
- **Max time**: 21.9 ms
- **Std dev**: 2.4 ms
- **Rounds**: 123

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 2.4390243902439026e-05, 'compile': 0.005130081300813008, 'validate': 0.003203252032520325}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 30.8 ms
- **Min time**: 28.1 ms
- **Max time**: 43.3 ms
- **Std dev**: 2.4 ms
- **Rounds**: 33

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.019333333333333334, 'compile': 0.005090909090909091, 'validate': 0.006242424242424243}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 8.9 ms
- **Min time**: 8.0 ms
- **Max time**: 21.6 ms
- **Std dev**: 2.1 ms
- **Rounds**: 109

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005055045871559633, 'validate': 0.0032201834862385322}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 8.6 ms
- **Min time**: 7.6 ms
- **Max time**: 20.4 ms
- **Std dev**: 2.0 ms
- **Rounds**: 124

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.0032661290322580647}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 8.6 ms
- **Min time**: 7.8 ms
- **Max time**: 18.6 ms
- **Std dev**: 1.4 ms
- **Rounds**: 119

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.00014285714285714287, 'compile': 0.005067226890756302, 'validate': 0.003084033613445378}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 81.4 ms
- **Min time**: 79.0 ms
- **Max time**: 89.5 ms
- **Std dev**: 2.8 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.06766666666666667, 'compile': 0.004083333333333334, 'validate': 0.009833333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 43.6 ms
- **Min time**: 39.6 ms
- **Max time**: 54.4 ms
- **Std dev**: 2.6 ms
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03229166666666667, 'compile': 0.002, 'validate': 0.009208333333333332}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 8.4 ms
- **Min time**: 7.5 ms
- **Max time**: 20.5 ms
- **Std dev**: 2.0 ms
- **Rounds**: 116

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005043103448275862, 'validate': 0.003206896551724138}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 32.1 ms
- **Min time**: 29.0 ms
- **Max time**: 42.4 ms
- **Std dev**: 2.7 ms
- **Rounds**: 31

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.020967741935483872, 'compile': 0.005161290322580645, 'validate': 0.005806451612903226}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 587.7 ms
- **Min time**: 565.9 ms
- **Max time**: 609.3 ms
- **Std dev**: 15.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: cimpal
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: CimPal
- Color: #e377c2
- Tags: ['validator', 'java']
- Library Version: 2026.10.30.3
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.2782, 'compile': 0.0786, 'validate': 0.2308}
- Peak Memory Mb: 723.2
- Results: 4495
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]
