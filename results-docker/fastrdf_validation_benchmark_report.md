# Benchmark Report

**Generated from**: `results-docker/fastrdf_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 3.35 s
- **Min time**: 3.25 s
- **Max time**: 3.39 s
- **Std dev**: 58.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 0.22640000000000002, 'compile': 0.0078000000000000005, 'validate': 3.1138}
- Peak Memory Mb: 977.8
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 420.2 ms
- **Min time**: 413.1 ms
- **Max time**: 432.5 ms
- **Std dev**: 7.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0406, 'compile': 0.003, 'validate': 0.3764}
- Peak Memory Mb: 275.4
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 205.2 ms
- **Min time**: 196.6 ms
- **Max time**: 210.2 ms
- **Std dev**: 5.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0404, 'compile': 0.0026, 'validate': 0.16240000000000002}
- Peak Memory Mb: 236.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 174.8 ms
- **Min time**: 166.9 ms
- **Max time**: 181.3 ms
- **Std dev**: 4.8 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.03933333333333333, 'compile': 0.0028333333333333335, 'validate': 0.13266666666666668}
- Peak Memory Mb: 214.8
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 2.66 s
- **Min time**: 2.64 s
- **Max time**: 2.67 s
- **Std dev**: 13.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 2.4.15
- Input: CIM XML
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 0.3458, 'compile': 0.006, 'validate': 2.3042}
- Peak Memory Mb: 496.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 181.9 ms
- **Min time**: 174.7 ms
- **Max time**: 189.5 ms
- **Std dev**: 5.0 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.008, 'validate': 0.17116666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 186.0 ms
- **Min time**: 182.8 ms
- **Max time**: 190.7 ms
- **Std dev**: 3.5 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0026666666666666666, 'compile': 0.008166666666666666, 'validate': 0.1753333333333333}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 160.7 ms
- **Min time**: 156.0 ms
- **Max time**: 169.6 ms
- **Std dev**: 4.6 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002285714285714286, 'compile': 0.008, 'validate': 0.1504285714285714}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 238.9 ms
- **Min time**: 232.3 ms
- **Max time**: 248.3 ms
- **Std dev**: 6.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.0082, 'validate': 0.228}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 183.3 ms
- **Min time**: 181.8 ms
- **Max time**: 185.5 ms
- **Std dev**: 1.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0028333333333333335, 'compile': 0.007833333333333333, 'validate': 0.17283333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 188.2 ms
- **Min time**: 184.0 ms
- **Max time**: 191.8 ms
- **Std dev**: 3.2 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.008, 'validate': 0.17733333333333332}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 155.7 ms
- **Min time**: 153.1 ms
- **Max time**: 159.8 ms
- **Std dev**: 2.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0025714285714285713, 'compile': 0.007714285714285714, 'validate': 0.14514285714285713}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 523.6 ms
- **Min time**: 517.5 ms
- **Max time**: 530.1 ms
- **Std dev**: 5.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.0122, 'compile': 0.0092, 'validate': 0.502}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 160.9 ms
- **Min time**: 158.7 ms
- **Max time**: 162.8 ms
- **Std dev**: 1.7 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0035714285714285713, 'compile': 0.005857142857142858, 'validate': 0.15185714285714286}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 79.7 ms
- **Min time**: 72.6 ms
- **Max time**: 119.9 ms
- **Std dev**: 12.0 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.004142857142857143, 'compile': 0.005571428571428572, 'validate': 0.07}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 80.2 ms
- **Min time**: 75.4 ms
- **Max time**: 84.1 ms
- **Std dev**: 3.3 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.004923076923076923, 'validate': 0.07215384615384615}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 1.10 s
- **Min time**: 1.09 s
- **Max time**: 1.11 s
- **Std dev**: 5.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0068000000000000005, 'compile': 0.0092, 'validate': 1.086}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 2.01 s
- **Min time**: 1.99 s
- **Max time**: 2.02 s
- **Std dev**: 11.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0192, 'compile': 0.0108, 'validate': 1.9752}
- Peak Memory Mb: None
- Results: 105
- Missing Results: 0
- Extra Results: 1
- Skipped Rules: 0
- Differences: [['e3c6a976-734e-cd25-ba99-925c00aa1223', 'PhaseTapChangerAsymmetrical.windingConnectionAngle', '30', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-301/3.0#PhaseTapChangerAsymmetrical.windingConnectionAngle-valueRange', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 165.1 ms
- **Min time**: 157.9 ms
- **Max time**: 173.5 ms
- **Std dev**: 5.5 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.003142857142857143, 'compile': 0.0054285714285714284, 'validate': 0.15642857142857142}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 86.5 ms
- **Min time**: 83.0 ms
- **Max time**: 90.6 ms
- **Std dev**: 2.1 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0030833333333333333, 'compile': 0.005166666666666667, 'validate': 0.07816666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 126.6 ms
- **Min time**: 123.5 ms
- **Max time**: 130.5 ms
- **Std dev**: 2.0 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002875, 'compile': 0.00475, 'validate': 0.119}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 1.01 s
- **Min time**: 990.8 ms
- **Max time**: 1.06 s
- **Std dev**: 26.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.005, 'compile': 0.0094, 'validate': 0.9984}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 1.93 s
- **Min time**: 1.92 s
- **Max time**: 1.94 s
- **Std dev**: 6.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0148, 'compile': 0.0102, 'validate': 1.9032}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 241.3 ms
- **Min time**: 233.7 ms
- **Max time**: 253.4 ms
- **Std dev**: 7.4 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.0172, 'compile': 0.0048000000000000004, 'validate': 0.2196}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 132.2 ms
- **Min time**: 129.5 ms
- **Max time**: 135.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.028375, 'compile': 0.004375, 'validate': 0.099375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 95.8 ms
- **Min time**: 93.3 ms
- **Max time**: 98.6 ms
- **Std dev**: 1.8 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014363636363636363, 'compile': 0.004, 'validate': 0.07718181818181818}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 1.47 s
- **Min time**: 1.45 s
- **Max time**: 1.48 s
- **Std dev**: 11.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0308, 'compile': 0.0076, 'validate': 1.4274}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 2.97 s
- **Min time**: 2.95 s
- **Max time**: 2.99 s
- **Std dev**: 16.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.0978, 'compile': 0.0102, 'validate': 2.8606}
- Peak Memory Mb: 535.3
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 142.7 ms
- **Min time**: 137.0 ms
- **Max time**: 152.1 ms
- **Std dev**: 4.9 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.003125, 'compile': 0.0053750000000000004, 'validate': 0.133875}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 76.0 ms
- **Min time**: 71.4 ms
- **Max time**: 83.0 ms
- **Std dev**: 3.2 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003285714285714286, 'compile': 0.005, 'validate': 0.06757142857142857}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 76.8 ms
- **Min time**: 74.4 ms
- **Max time**: 81.3 ms
- **Std dev**: 1.9 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002857142857142857, 'compile': 0.0045000000000000005, 'validate': 0.06928571428571428}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 1.07 s
- **Min time**: 1.01 s
- **Max time**: 1.15 s
- **Std dev**: 56.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0062, 'compile': 0.008799999999999999, 'validate': 1.0512}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 1.91 s
- **Min time**: 1.89 s
- **Max time**: 1.97 s
- **Std dev**: 36.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0194, 'compile': 0.0104, 'validate': 1.8846}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 118.1 ms
- **Min time**: 114.7 ms
- **Max time**: 122.7 ms
- **Std dev**: 2.8 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.003, 'compile': 0.0054444444444444445, 'validate': 0.10955555555555556}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 92.7 ms
- **Min time**: 87.0 ms
- **Max time**: 99.1 ms
- **Std dev**: 4.2 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003181818181818182, 'compile': 0.005, 'validate': 0.08463636363636363}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 126.8 ms
- **Min time**: 124.7 ms
- **Max time**: 128.8 ms
- **Std dev**: 1.6 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0025, 'compile': 0.004625, 'validate': 0.119625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 927.7 ms
- **Min time**: 900.4 ms
- **Max time**: 947.7 ms
- **Std dev**: 19.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0046, 'compile': 0.0086, 'validate': 0.914}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 1.89 s
- **Min time**: 1.83 s
- **Max time**: 1.98 s
- **Std dev**: 54.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.0138, 'compile': 0.0102, 'validate': 1.8678000000000001}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 132.7 ms
- **Min time**: 128.4 ms
- **Max time**: 139.7 ms
- **Std dev**: 3.5 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.003, 'compile': 0.005625, 'validate': 0.124125}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 96.2 ms
- **Min time**: 90.4 ms
- **Max time**: 114.4 ms
- **Std dev**: 6.8 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0030909090909090908, 'compile': 0.004909090909090909, 'validate': 0.08827272727272727}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 129.5 ms
- **Min time**: 125.7 ms
- **Max time**: 134.3 ms
- **Std dev**: 3.0 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.003, 'compile': 0.004375, 'validate': 0.121875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 901.2 ms
- **Min time**: 883.0 ms
- **Max time**: 913.9 ms
- **Std dev**: 15.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0052, 'compile': 0.0086, 'validate': 0.8872}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 1.88 s
- **Min time**: 1.83 s
- **Max time**: 1.91 s
- **Std dev**: 31.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0148, 'compile': 0.0102, 'validate': 1.8538000000000001}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 94.2 ms
- **Min time**: 92.2 ms
- **Max time**: 96.5 ms
- **Std dev**: 1.5 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0027272727272727275, 'compile': 0.005545454545454545, 'validate': 0.086}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 61.5 ms
- **Min time**: 57.6 ms
- **Max time**: 66.1 ms
- **Std dev**: 2.5 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0025882352941176473, 'compile': 0.005, 'validate': 0.05382352941176471}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 70.1 ms
- **Min time**: 63.2 ms
- **Max time**: 88.4 ms
- **Std dev**: 7.9 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0025, 'compile': 0.004625, 'validate': 0.0628125}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 508.6 ms
- **Min time**: 492.7 ms
- **Max time**: 525.9 ms
- **Std dev**: 12.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0032, 'compile': 0.0094, 'validate': 0.4958}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 1.08 s
- **Min time**: 1.06 s
- **Max time**: 1.11 s
- **Std dev**: 20.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0116, 'compile': 0.0102, 'validate': 1.0612}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 240.0 ms
- **Min time**: 237.3 ms
- **Max time**: 243.5 ms
- **Std dev**: 2.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.0188, 'compile': 0.0044, 'validate': 0.2166}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 108.8 ms
- **Min time**: 104.8 ms
- **Max time**: 114.3 ms
- **Std dev**: 3.2 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0272, 'compile': 0.0046, 'validate': 0.0769}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 99.3 ms
- **Min time**: 97.0 ms
- **Max time**: 102.5 ms
- **Std dev**: 1.8 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01609090909090909, 'compile': 0.004, 'validate': 0.07936363636363636}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 1.52 s
- **Min time**: 1.49 s
- **Max time**: 1.53 s
- **Std dev**: 15.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0324, 'compile': 0.008, 'validate': 1.4758}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 3.31 s
- **Min time**: 3.22 s
- **Max time**: 3.38 s
- **Std dev**: 63.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.099, 'compile': 0.0098, 'validate': 3.2034}
- Peak Memory Mb: 538.3
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 166.1 ms
- **Min time**: 160.3 ms
- **Max time**: 173.5 ms
- **Std dev**: 4.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0037142857142857142, 'compile': 0.0054285714285714284, 'validate': 0.15685714285714286}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 170.9 ms
- **Min time**: 163.2 ms
- **Max time**: 180.2 ms
- **Std dev**: 6.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0033333333333333335, 'compile': 0.005333333333333333, 'validate': 0.16216666666666668}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 227.5 ms
- **Min time**: 220.5 ms
- **Max time**: 239.8 ms
- **Std dev**: 8.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.0176, 'compile': 0.0044, 'validate': 0.2052}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 251.4 ms
- **Min time**: 229.2 ms
- **Max time**: 275.0 ms
- **Std dev**: 21.1 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.003285714285714286, 'compile': 0.006, 'validate': 0.24185714285714285}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 186.2 ms
- **Min time**: 168.6 ms
- **Max time**: 195.1 ms
- **Std dev**: 9.5 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.003, 'compile': 0.006, 'validate': 0.17716666666666667}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 195.3 ms
- **Min time**: 135.4 ms
- **Max time**: 219.2 ms
- **Std dev**: 34.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0034000000000000002, 'compile': 0.006, 'validate': 0.1856}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 281.9 ms
- **Min time**: 263.8 ms
- **Max time**: 308.9 ms
- **Std dev**: 16.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0348, 'compile': 0.0052, 'validate': 0.242}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 188.5 ms
- **Min time**: 186.7 ms
- **Max time**: 191.6 ms
- **Std dev**: 1.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0285, 'compile': 0.004, 'validate': 0.15616666666666668}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 120.4 ms
- **Min time**: 93.2 ms
- **Max time**: 159.5 ms
- **Std dev**: 29.7 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.002818181818181818, 'compile': 0.005909090909090909, 'validate': 0.11181818181818182}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 379.9 ms
- **Min time**: 359.6 ms
- **Max time**: 389.6 ms
- **Std dev**: 12.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.019, 'compile': 0.0044, 'validate': 0.3566}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 2.04 s
- **Min time**: 1.94 s
- **Max time**: 2.13 s
- **Std dev**: 70.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: fastrdf
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: fastrdf (maplib)
- Color: #8b4513
- Tags: ['parser', 'validator', 'query', 'triplestore', 'python', 'rust']
- Library Version: 0.37.6
- Cgmes Version: 3.0
- Input: CIM XML
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.2226, 'compile': 0.0074, 'validate': 1.8138}
- Peak Memory Mb: 400.7
- Results: 4496
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []
