# Benchmark Report

**Generated from**: `results-docker/cimpal_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 1.20 s
- **Min time**: 1.06 s
- **Max time**: 1.30 s
- **Std dev**: 88.3 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 0.9324, 'compile': 0.0434, 'validate': 0.227}
- Peak Memory Mb: 1098.8
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 131.8 ms
- **Min time**: 125.1 ms
- **Max time**: 140.7 ms
- **Std dev**: 5.0 ms
- **Rounds**: 8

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
- Note: Jena's engine on all CPU cores
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.08975, 'compile': 0.00525, 'validate': 0.036875}
- Peak Memory Mb: 500.8
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 113.0 ms
- **Min time**: 105.4 ms
- **Max time**: 119.1 ms
- **Std dev**: 4.8 ms
- **Rounds**: 8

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
- Note: Jena's engine on all CPU cores
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0755, 'compile': 0.002, 'validate': 0.035}
- Peak Memory Mb: 543.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 101.3 ms
- **Min time**: 97.6 ms
- **Max time**: 114.3 ms
- **Std dev**: 5.3 ms
- **Rounds**: 9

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
- Note: Jena's engine on all CPU cores
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.08033333333333334, 'compile': 0.003, 'validate': 0.018}
- Peak Memory Mb: 336.0
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 1.28 s
- **Min time**: 1.26 s
- **Max time**: 1.30 s
- **Std dev**: 16.5 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.0758, 'compile': 0.0284, 'validate': 0.1716}
- Peak Memory Mb: 1175.7
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 21.9 ms
- **Min time**: 19.9 ms
- **Max time**: 40.3 ms
- **Std dev**: 3.3 ms
- **Rounds**: 36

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
- Note: Jena's engine on all CPU cores
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0008611111111111111, 'compile': 0.019194444444444445, 'validate': 0.0020555555555555557}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 22.1 ms
- **Min time**: 20.0 ms
- **Max time**: 35.2 ms
- **Std dev**: 3.3 ms
- **Rounds**: 34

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
- Note: Jena's engine on all CPU cores
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.019117647058823527, 'validate': 0.0023529411764705885}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 21.1 ms
- **Min time**: 19.4 ms
- **Max time**: 34.7 ms
- **Std dev**: 2.4 ms
- **Rounds**: 36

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
- Note: Jena's engine on all CPU cores
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00022222222222222223, 'compile': 0.01888888888888889, 'validate': 0.0016666666666666668}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 21.6 ms
- **Min time**: 19.3 ms
- **Max time**: 34.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 35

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
- Note: Jena's engine on all CPU cores
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.01897142857142857, 'validate': 0.0021142857142857144}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 21.3 ms
- **Min time**: 19.8 ms
- **Max time**: 33.5 ms
- **Std dev**: 2.2 ms
- **Rounds**: 34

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
- Note: Jena's engine on all CPU cores
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 8.823529411764706e-05, 'compile': 0.019, 'validate': 0.0017941176470588236}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 21.8 ms
- **Min time**: 19.5 ms
- **Max time**: 34.8 ms
- **Std dev**: 3.3 ms
- **Rounds**: 36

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
- Note: Jena's engine on all CPU cores
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00011111111111111112, 'compile': 0.019, 'validate': 0.0021666666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 21.4 ms
- **Min time**: 19.1 ms
- **Max time**: 33.9 ms
- **Std dev**: 3.2 ms
- **Rounds**: 34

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
- Note: Jena's engine on all CPU cores
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00023529411764705883, 'compile': 0.018470588235294117, 'validate': 0.0020882352941176473}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 170.1 ms
- **Min time**: 160.2 ms
- **Max time**: 195.7 ms
- **Std dev**: 14.9 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.001, 'compile': 0.157, 'validate': 0.012}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 10.2 ms
- **Min time**: 8.9 ms
- **Max time**: 25.1 ms
- **Std dev**: 2.7 ms
- **Rounds**: 46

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
- Note: Jena's engine on all CPU cores
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.005130434782608695, 'validate': 0.003934782608695652}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 8.5 ms
- **Min time**: 7.2 ms
- **Max time**: 18.0 ms
- **Std dev**: 1.8 ms
- **Rounds**: 58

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
- Note: Jena's engine on all CPU cores
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.003965517241379311, 'validate': 0.00346551724137931}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 4.9 ms
- **Min time**: 4.2 ms
- **Max time**: 16.4 ms
- **Std dev**: 1.9 ms
- **Rounds**: 77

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
- Note: Jena's engine on all CPU cores
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.000987012987012987, 'compile': 0.002, 'validate': 0.0023636363636363638}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 35.4 ms
- **Min time**: 33.1 ms
- **Max time**: 45.0 ms
- **Std dev**: 2.5 ms
- **Rounds**: 24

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
- Note: Jena's engine on all CPU cores
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002, 'compile': 0.027166666666666665, 'validate': 0.005916666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 454.6 ms
- **Min time**: 445.8 ms
- **Max time**: 468.1 ms
- **Std dev**: 9.9 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0048000000000000004, 'compile': 0.41859999999999997, 'validate': 0.031}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 7.8 ms
- **Max time**: 18.1 ms
- **Std dev**: 1.6 ms
- **Rounds**: 40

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
- Note: Jena's engine on all CPU cores
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.000125, 'compile': 0.005125, 'validate': 0.0033}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 7.9 ms
- **Min time**: 6.8 ms
- **Max time**: 16.7 ms
- **Std dev**: 1.9 ms
- **Rounds**: 64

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
- Note: Jena's engine on all CPU cores
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00015625, 'compile': 0.004046875, 'validate': 0.003453125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 4.9 ms
- **Min time**: 3.8 ms
- **Max time**: 20.4 ms
- **Std dev**: 2.7 ms
- **Rounds**: 82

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
- Note: Jena's engine on all CPU cores
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 1.2195121951219513e-05, 'compile': 0.0020365853658536586, 'validate': 0.002634146341463415}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 33.0 ms
- **Min time**: 30.8 ms
- **Max time**: 44.1 ms
- **Std dev**: 2.5 ms
- **Rounds**: 25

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
- Note: Jena's engine on all CPU cores
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.026359999999999998, 'validate': 0.00564}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 429.8 ms
- **Min time**: 425.9 ms
- **Max time**: 433.1 ms
- **Std dev**: 3.5 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.408, 'validate': 0.0198}
- Peak Memory Mb: None
- Results: 20
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 26.9 ms
- **Min time**: 24.3 ms
- **Max time**: 35.9 ms
- **Std dev**: 2.5 ms
- **Rounds**: 28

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
- Note: Jena's engine on all CPU cores
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.015678571428571427, 'compile': 0.005071428571428571, 'validate': 0.005821428571428571}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 37.7 ms
- **Min time**: 35.0 ms
- **Max time**: 49.3 ms
- **Std dev**: 2.6 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.027478260869565216, 'compile': 0.004, 'validate': 0.006434782608695652}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 18.7 ms
- **Min time**: 17.3 ms
- **Max time**: 29.3 ms
- **Std dev**: 2.6 ms
- **Rounds**: 37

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
- Note: Jena's engine on all CPU cores
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012216216216216217, 'compile': 0.002027027027027027, 'validate': 0.004513513513513513}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 87.2 ms
- **Min time**: 83.2 ms
- **Max time**: 94.7 ms
- **Std dev**: 3.1 ms
- **Rounds**: 11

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
- Note: Jena's engine on all CPU cores
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.04872727272727273, 'compile': 0.02581818181818182, 'validate': 0.012545454545454545}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 709.0 ms
- **Min time**: 684.3 ms
- **Max time**: 738.1 ms
- **Std dev**: 21.4 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.1, 'compile': 0.42, 'validate': 0.189}
- Peak Memory Mb: 829.3
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 9.2 ms
- **Min time**: 8.1 ms
- **Max time**: 23.3 ms
- **Std dev**: 2.6 ms
- **Rounds**: 55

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
- Note: Jena's engine on all CPU cores
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.0051090909090909095, 'validate': 0.0034727272727272727}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 7.9 ms
- **Min time**: 6.9 ms
- **Max time**: 19.1 ms
- **Std dev**: 1.9 ms
- **Rounds**: 65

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
- Note: Jena's engine on all CPU cores
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004046153846153846, 'validate': 0.0033692307692307693}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 4.6 ms
- **Min time**: 3.8 ms
- **Max time**: 18.4 ms
- **Std dev**: 2.1 ms
- **Rounds**: 78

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
- Note: Jena's engine on all CPU cores
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0001923076923076923, 'compile': 0.0020256410256410257, 'validate': 0.0023333333333333335}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 35.1 ms
- **Min time**: 32.6 ms
- **Max time**: 49.4 ms
- **Std dev**: 3.6 ms
- **Rounds**: 19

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
- Note: Jena's engine on all CPU cores
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0020526315789473684, 'compile': 0.027, 'validate': 0.006}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Galia]

- **Mean time**: 440.2 ms
- **Min time**: 428.5 ms
- **Max time**: 454.0 ms
- **Std dev**: 9.9 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.003, 'compile': 0.4184, 'validate': 0.0184}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 8.9 ms
- **Min time**: 7.9 ms
- **Max time**: 19.3 ms
- **Std dev**: 2.3 ms
- **Rounds**: 56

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
- Note: Jena's engine on all CPU cores
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 1.785714285714286e-05, 'compile': 0.005017857142857143, 'validate': 0.0035714285714285713}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 7.6 ms
- **Min time**: 6.4 ms
- **Max time**: 17.0 ms
- **Std dev**: 2.0 ms
- **Rounds**: 67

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
- Note: Jena's engine on all CPU cores
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 1.4925373134328359e-05, 'compile': 0.003970149253731343, 'validate': 0.003447761194029851}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 4.5 ms
- **Min time**: 3.9 ms
- **Max time**: 15.5 ms
- **Std dev**: 1.8 ms
- **Rounds**: 74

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
- Note: Jena's engine on all CPU cores
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002, 'validate': 0.0022972972972972973}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 33.9 ms
- **Min time**: 31.5 ms
- **Max time**: 44.4 ms
- **Std dev**: 3.2 ms
- **Rounds**: 24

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
- Note: Jena's engine on all CPU cores
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.027041666666666665, 'validate': 0.006}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 435.5 ms
- **Min time**: 432.7 ms
- **Max time**: 439.0 ms
- **Std dev**: 2.7 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.001, 'compile': 0.4144, 'validate': 0.0194}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 8.9 ms
- **Min time**: 7.6 ms
- **Max time**: 19.6 ms
- **Std dev**: 1.9 ms
- **Rounds**: 58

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
- Note: Jena's engine on all CPU cores
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0002931034482758621, 'compile': 0.005068965517241379, 'validate': 0.003293103448275862}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 8.0 ms
- **Min time**: 6.7 ms
- **Max time**: 17.9 ms
- **Std dev**: 2.3 ms
- **Rounds**: 64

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
- Note: Jena's engine on all CPU cores
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.000171875, 'compile': 0.003890625, 'validate': 0.003640625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 4.6 ms
- **Min time**: 3.7 ms
- **Max time**: 13.8 ms
- **Std dev**: 1.9 ms
- **Rounds**: 72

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
- Note: Jena's engine on all CPU cores
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002, 'validate': 0.002375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 34.3 ms
- **Min time**: 31.5 ms
- **Max time**: 51.1 ms
- **Std dev**: 4.1 ms
- **Rounds**: 24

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
- Note: Jena's engine on all CPU cores
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0015416666666666667, 'compile': 0.026791666666666665, 'validate': 0.005833333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 434.2 ms
- **Min time**: 426.7 ms
- **Max time**: 445.2 ms
- **Std dev**: 7.3 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.4128, 'validate': 0.0196}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 8.8 ms
- **Min time**: 7.6 ms
- **Max time**: 18.3 ms
- **Std dev**: 2.2 ms
- **Rounds**: 41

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
- Note: Jena's engine on all CPU cores
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005097560975609756, 'validate': 0.0034878048780487805}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 7.4 ms
- **Min time**: 6.2 ms
- **Max time**: 23.7 ms
- **Std dev**: 2.1 ms
- **Rounds**: 110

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
- Note: Jena's engine on all CPU cores
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.003790909090909091, 'validate': 0.003363636363636364}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 4.4 ms
- **Min time**: 3.6 ms
- **Max time**: 16.0 ms
- **Std dev**: 2.0 ms
- **Rounds**: 238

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
- Note: Jena's engine on all CPU cores
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.0020546218487394957, 'validate': 0.0023403361344537816}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 33.5 ms
- **Min time**: 31.1 ms
- **Max time**: 48.5 ms
- **Std dev**: 4.1 ms
- **Rounds**: 25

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
- Note: Jena's engine on all CPU cores
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0, 'compile': 0.02736, 'validate': 0.00576}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 438.5 ms
- **Min time**: 426.8 ms
- **Max time**: 456.3 ms
- **Std dev**: 11.5 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.4198, 'validate': 0.0182}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 28.3 ms
- **Min time**: 25.7 ms
- **Max time**: 40.1 ms
- **Std dev**: 3.5 ms
- **Rounds**: 29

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
- Note: Jena's engine on all CPU cores
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.016724137931034482, 'compile': 0.005068965517241379, 'validate': 0.006413793103448276}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 35.9 ms
- **Min time**: 33.7 ms
- **Max time**: 47.8 ms
- **Std dev**: 2.7 ms
- **Rounds**: 23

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
- Note: Jena's engine on all CPU cores
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.02643478260869565, 'compile': 0.003956521739130435, 'validate': 0.005478260869565217}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 19.5 ms
- **Min time**: 18.3 ms
- **Max time**: 30.5 ms
- **Std dev**: 2.2 ms
- **Rounds**: 36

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
- Note: Jena's engine on all CPU cores
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012888888888888889, 'compile': 0.0020277777777777777, 'validate': 0.004555555555555556}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 90.5 ms
- **Min time**: 87.7 ms
- **Max time**: 98.7 ms
- **Std dev**: 3.3 ms
- **Rounds**: 9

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
- Note: Jena's engine on all CPU cores
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.051333333333333335, 'compile': 0.025666666666666667, 'validate': 0.013555555555555555}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 693.8 ms
- **Min time**: 682.1 ms
- **Max time**: 708.6 ms
- **Std dev**: 10.3 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.1028, 'compile': 0.411, 'validate': 0.18}
- Peak Memory Mb: 899.0
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 9.3 ms
- **Min time**: 8.2 ms
- **Max time**: 22.8 ms
- **Std dev**: 2.0 ms
- **Rounds**: 56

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
- Note: Jena's engine on all CPU cores
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.00525, 'validate': 0.0032500000000000003}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 8.0 ms
- **Max time**: 24.8 ms
- **Std dev**: 2.6 ms
- **Rounds**: 61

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
- Note: Jena's engine on all CPU cores
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.00013114754098360657, 'compile': 0.005180327868852459, 'validate': 0.0034426229508196723}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 27.7 ms
- **Min time**: 24.8 ms
- **Max time**: 43.0 ms
- **Std dev**: 3.3 ms
- **Rounds**: 38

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
- Note: Jena's engine on all CPU cores
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.015763157894736844, 'compile': 0.005236842105263158, 'validate': 0.006447368421052631}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 9.4 ms
- **Min time**: 7.9 ms
- **Max time**: 23.9 ms
- **Std dev**: 2.9 ms
- **Rounds**: 55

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
- Note: Jena's engine on all CPU cores
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005236363636363636, 'validate': 0.003490909090909091}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 8.7 ms
- **Min time**: 7.6 ms
- **Max time**: 21.9 ms
- **Std dev**: 2.4 ms
- **Rounds**: 58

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
- Note: Jena's engine on all CPU cores
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.0034310344827586207}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 8.9 ms
- **Min time**: 7.7 ms
- **Max time**: 20.3 ms
- **Std dev**: 2.2 ms
- **Rounds**: 60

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
- Note: Jena's engine on all CPU cores
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.00045, 'compile': 0.005016666666666667, 'validate': 0.0031666666666666666}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 71.7 ms
- **Min time**: 66.7 ms
- **Max time**: 79.6 ms
- **Std dev**: 3.1 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.05691666666666667, 'compile': 0.004, 'validate': 0.011166666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 37.8 ms
- **Min time**: 34.7 ms
- **Max time**: 47.0 ms
- **Std dev**: 3.0 ms
- **Rounds**: 22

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
- Note: Jena's engine on all CPU cores
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.026590909090909092, 'compile': 0.002, 'validate': 0.00909090909090909}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 8.6 ms
- **Min time**: 7.3 ms
- **Max time**: 19.5 ms
- **Std dev**: 2.0 ms
- **Rounds**: 58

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
- Note: Jena's engine on all CPU cores
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005086206896551725, 'validate': 0.0033448275862068967}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 28.0 ms
- **Min time**: 26.4 ms
- **Max time**: 38.8 ms
- **Std dev**: 2.9 ms
- **Rounds**: 23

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
- Note: Jena's engine on all CPU cores
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.01717391304347826, 'compile': 0.0052173913043478265, 'validate': 0.005521739130434783}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 485.6 ms
- **Min time**: 468.6 ms
- **Max time**: 498.8 ms
- **Std dev**: 12.4 ms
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
- Note: Jena's engine on all CPU cores
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.2202, 'compile': 0.0784, 'validate': 0.1868}
- Peak Memory Mb: 725.5
- Results: 4495
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]
