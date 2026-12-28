# Benchmark Report

**Generated from**: `results-docker/rudof_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 10.40 s
- **Min time**: 10.22 s
- **Max time**: 10.54 s
- **Std dev**: 129.9 ms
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
- Library Version: 0.3.50
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 2.4184, 'compile': 0.3654, 'validate': 7.621}
- Peak Memory Mb: 2998.5
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 1.11 s
- **Min time**: 1.10 s
- **Max time**: 1.13 s
- **Std dev**: 9.6 ms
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
- Library Version: 0.3.50
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.2422, 'compile': 0.025, 'validate': 0.8472}
- Peak Memory Mb: 506.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 1.06 s
- **Min time**: 1.04 s
- **Max time**: 1.07 s
- **Std dev**: 12.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.20879999999999999, 'compile': 0.007, 'validate': 0.8393999999999999}
- Peak Memory Mb: 596.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 490.2 ms
- **Min time**: 483.9 ms
- **Max time**: 497.7 ms
- **Std dev**: 5.2 ms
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
- Library Version: 0.3.50
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.171, 'compile': 0.0102, 'validate': 0.3088}
- Peak Memory Mb: 308.7
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 9.90 s
- **Min time**: 9.83 s
- **Max time**: 10.01 s
- **Std dev**: 66.7 ms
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
- Library Version: 0.3.50
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 3.0476, 'compile': 0.3058, 'validate': 6.5512}
- Peak Memory Mb: 3652.9
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 179.6 ms
- **Min time**: 168.1 ms
- **Max time**: 191.2 ms
- **Std dev**: 9.5 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.033, 'compile': 0.13133333333333333, 'validate': 0.0155}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 165.6 ms
- **Min time**: 162.2 ms
- **Max time**: 169.3 ms
- **Std dev**: 2.4 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0325, 'compile': 0.13066666666666668, 'validate': 0.0025}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 163.5 ms
- **Min time**: 160.5 ms
- **Max time**: 164.7 ms
- **Std dev**: 1.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032, 'compile': 0.13033333333333333, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 162.5 ms
- **Min time**: 160.7 ms
- **Max time**: 164.6 ms
- **Std dev**: 1.4 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03242857142857143, 'compile': 0.12885714285714286, 'validate': 0.001142857142857143}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 163.0 ms
- **Min time**: 161.7 ms
- **Max time**: 164.0 ms
- **Std dev**: 861.4 μs
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032, 'compile': 0.1295714285714286, 'validate': 0.0012857142857142856}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 163.6 ms
- **Min time**: 162.4 ms
- **Max time**: 164.7 ms
- **Std dev**: 908.1 μs
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032285714285714286, 'compile': 0.12971428571428573, 'validate': 0.0017142857142857144}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 164.4 ms
- **Min time**: 161.5 ms
- **Max time**: 172.1 ms
- **Std dev**: 3.8 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032285714285714286, 'compile': 0.13, 'validate': 0.0025714285714285713}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 296.7 ms
- **Min time**: 292.4 ms
- **Max time**: 298.7 ms
- **Std dev**: 2.5 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.0332, 'compile': 0.25780000000000003, 'validate': 0.0052}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 58.6 ms
- **Min time**: 57.4 ms
- **Max time**: 59.7 ms
- **Std dev**: 554.5 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.03283333333333333, 'compile': 0.0235, 'validate': 0.0022222222222222222}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 48.6 ms
- **Min time**: 47.7 ms
- **Max time**: 49.3 ms
- **Std dev**: 401.6 μs
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03304761904761905, 'compile': 0.012666666666666666, 'validate': 0.0029523809523809524}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 40.7 ms
- **Min time**: 40.0 ms
- **Max time**: 41.8 ms
- **Std dev**: 506.0 μs
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03283333333333333, 'compile': 0.005583333333333333, 'validate': 0.002375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 261.6 ms
- **Min time**: 259.4 ms
- **Max time**: 262.5 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0354, 'compile': 0.2184, 'validate': 0.007}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 490.0 ms
- **Min time**: 484.5 ms
- **Max time**: 494.4 ms
- **Std dev**: 4.9 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0386, 'compile': 0.4244, 'validate': 0.027}
- Peak Memory Mb: None
- Results: 100
- Missing Results: 4
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7e5e27b6-cb5a-4168-88bf-f395a19cbec1', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 57.6 ms
- **Min time**: 56.1 ms
- **Max time**: 59.0 ms
- **Std dev**: 737.4 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.03261111111111111, 'compile': 0.023666666666666666, 'validate': 0.0012777777777777779}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 46.1 ms
- **Min time**: 45.3 ms
- **Max time**: 47.0 ms
- **Std dev**: 437.9 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03231818181818182, 'compile': 0.012363636363636363, 'validate': 0.001090909090909091}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 39.2 ms
- **Min time**: 38.7 ms
- **Max time**: 40.3 ms
- **Std dev**: 361.7 μs
- **Rounds**: 26

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032192307692307694, 'compile': 0.0055, 'validate': 0.0011153846153846153}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 255.1 ms
- **Min time**: 252.3 ms
- **Max time**: 260.9 ms
- **Std dev**: 3.5 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.033, 'compile': 0.2188, 'validate': 0.003}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 467.7 ms
- **Min time**: 465.1 ms
- **Max time**: 472.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.033800000000000004, 'compile': 0.4244, 'validate': 0.0096}
- Peak Memory Mb: None
- Results: 18
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['33bd4875-01b7-4442-a5a2-dc04419143bf', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7205352b-3af5-4bb1-a008-aba810e8a35d', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 115.7 ms
- **Min time**: 113.6 ms
- **Max time**: 118.2 ms
- **Std dev**: 1.6 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.05611111111111111, 'compile': 0.023555555555555555, 'validate': 0.03588888888888889}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 160.1 ms
- **Min time**: 144.1 ms
- **Max time**: 186.1 ms
- **Std dev**: 16.4 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.07271428571428572, 'compile': 0.013285714285714286, 'validate': 0.074}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 100.8 ms
- **Min time**: 98.8 ms
- **Max time**: 109.6 ms
- **Std dev**: 3.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.048100000000000004, 'compile': 0.005, 'validate': 0.0472}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 541.5 ms
- **Min time**: 536.7 ms
- **Max time**: 544.4 ms
- **Std dev**: 3.1 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1154, 'compile': 0.2184, 'validate': 0.20759999999999998}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 13.33 s
- **Min time**: 13.26 s
- **Max time**: 13.38 s
- **Std dev**: 56.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.1884, 'compile': 0.4266, 'validate': 12.7182}
- Peak Memory Mb: 390.9
- Results: 2099
- Missing Results: 7
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['18883bbd-c850-48eb-8eb9-b6018decdb63', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1c5efa3e-fbce-31a7-aef1-8fabff676146', 'type', '220', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600-2/3.0#RegulatingControl-samePoint', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 59.6 ms
- **Min time**: 58.3 ms
- **Max time**: 61.5 ms
- **Std dev**: 883.8 μs
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.03311764705882353, 'compile': 0.02411764705882353, 'validate': 0.0021176470588235297}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 48.7 ms
- **Min time**: 47.1 ms
- **Max time**: 50.5 ms
- **Std dev**: 848.2 μs
- **Rounds**: 21

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03323809523809524, 'compile': 0.012952380952380951, 'validate': 0.002285714285714286}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 40.8 ms
- **Min time**: 39.5 ms
- **Max time**: 42.1 ms
- **Std dev**: 549.6 μs
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03288, 'compile': 0.00584, 'validate': 0.00212}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 262.3 ms
- **Min time**: 261.0 ms
- **Max time**: 265.5 ms
- **Std dev**: 1.9 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0354, 'compile': 0.22, 'validate': 0.0068000000000000005}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 489.6 ms
- **Min time**: 484.2 ms
- **Max time**: 493.3 ms
- **Std dev**: 3.6 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.038, 'compile': 0.43019999999999997, 'validate': 0.0214}
- Peak Memory Mb: None
- Results: 75
- Missing Results: 5
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['7205352b-3af5-4bb1-a008-aba810e8a35d', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 57.4 ms
- **Min time**: 55.7 ms
- **Max time**: 58.1 ms
- **Std dev**: 609.1 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0325, 'compile': 0.023666666666666666, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 46.6 ms
- **Min time**: 45.7 ms
- **Max time**: 48.6 ms
- **Std dev**: 728.8 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0325, 'compile': 0.012772727272727272, 'validate': 0.0010454545454545454}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 39.3 ms
- **Min time**: 38.8 ms
- **Max time**: 41.0 ms
- **Std dev**: 431.6 μs
- **Rounds**: 26

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032115384615384615, 'compile': 0.005576923076923077, 'validate': 0.0012692307692307692}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 258.8 ms
- **Min time**: 256.2 ms
- **Max time**: 261.1 ms
- **Std dev**: 1.7 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.033, 'compile': 0.223, 'validate': 0.003}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 465.8 ms
- **Min time**: 461.0 ms
- **Max time**: 475.1 ms
- **Std dev**: 5.4 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.034, 'compile': 0.4238, 'validate': 0.0086}
- Peak Memory Mb: None
- Results: 27
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['105893e4-668b-4b00-a351-0e436b53cbc9', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['af6450db-fe15-4caf-94a1-e22f3fced32e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 57.7 ms
- **Min time**: 56.7 ms
- **Max time**: 58.7 ms
- **Std dev**: 506.1 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0325, 'compile': 0.02372222222222222, 'validate': 0.0017222222222222222}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 46.6 ms
- **Min time**: 45.9 ms
- **Max time**: 47.6 ms
- **Std dev**: 570.3 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03240909090909091, 'compile': 0.012545454545454545, 'validate': 0.0013636363636363637}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 39.5 ms
- **Min time**: 38.7 ms
- **Max time**: 40.6 ms
- **Std dev**: 427.8 μs
- **Rounds**: 26

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03230769230769231, 'compile': 0.0053076923076923075, 'validate': 0.0015769230769230769}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 254.7 ms
- **Min time**: 252.9 ms
- **Max time**: 258.1 ms
- **Std dev**: 2.0 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.033, 'compile': 0.2174, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 467.3 ms
- **Min time**: 463.6 ms
- **Max time**: 470.9 ms
- **Std dev**: 3.5 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0344, 'compile': 0.421, 'validate': 0.0116}
- Peak Memory Mb: None
- Results: 18
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['9212d819-3f09-4062-aa13-82d4be4e2f4a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 56.7 ms
- **Min time**: 56.1 ms
- **Max time**: 57.8 ms
- **Std dev**: 392.4 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03216666666666667, 'compile': 0.02361111111111111, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 45.6 ms
- **Min time**: 44.8 ms
- **Max time**: 46.5 ms
- **Std dev**: 398.8 μs
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.032136363636363637, 'compile': 0.012636363636363637, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 38.3 ms
- **Min time**: 37.7 ms
- **Max time**: 39.2 ms
- **Std dev**: 390.0 μs
- **Rounds**: 27

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03203703703703704, 'compile': 0.005148148148148148, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 254.5 ms
- **Min time**: 250.9 ms
- **Max time**: 256.1 ms
- **Std dev**: 2.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.032600000000000004, 'compile': 0.2204, 'validate': 0.0016}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 457.7 ms
- **Min time**: 454.6 ms
- **Max time**: 462.5 ms
- **Std dev**: 3.4 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0322, 'compile': 0.42119999999999996, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 7
- Missing Results: 3
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['5f8c11a8-c61c-42c9-925d-8cdbc0146c1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['b2d38b16-0d3a-4d6d-8bf2-e894632a2912', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 117.9 ms
- **Min time**: 116.2 ms
- **Max time**: 119.7 ms
- **Std dev**: 1.2 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.057444444444444444, 'compile': 0.023, 'validate': 0.03722222222222222}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 134.4 ms
- **Min time**: 133.2 ms
- **Max time**: 135.8 ms
- **Std dev**: 985.9 μs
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.065625, 'compile': 0.012125, 'validate': 0.05675}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 102.8 ms
- **Min time**: 102.3 ms
- **Max time**: 104.0 ms
- **Std dev**: 631.3 μs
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0483, 'compile': 0.005, 'validate': 0.049100000000000005}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 553.0 ms
- **Min time**: 551.0 ms
- **Max time**: 557.3 ms
- **Std dev**: 2.6 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1164, 'compile': 0.2162, 'validate': 0.2202}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 16.28 s
- **Min time**: 16.19 s
- **Max time**: 16.35 s
- **Std dev**: 59.9 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.19140000000000001, 'compile': 0.4284, 'validate': 15.6584}
- Peak Memory Mb: 394.0
- Results: 2211
- Missing Results: 4
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['1b65ada7-39ca-42b8-a278-39c457ed82c3', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['af6450db-fe15-4caf-94a1-e22f3fced32e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['bea45848-a05d-496b-9ab2-f42c6714183e', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 59.6 ms
- **Min time**: 58.3 ms
- **Max time**: 60.6 ms
- **Std dev**: 690.7 μs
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.033, 'compile': 0.023875, 'validate': 0.0025625}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 57.8 ms
- **Min time**: 56.6 ms
- **Max time**: 58.9 ms
- **Std dev**: 469.3 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.03233333333333333, 'compile': 0.024, 'validate': 0.001388888888888889}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 114.4 ms
- **Min time**: 113.5 ms
- **Max time**: 115.3 ms
- **Std dev**: 640.6 μs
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.056, 'compile': 0.023444444444444445, 'validate': 0.035}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 58.4 ms
- **Min time**: 56.8 ms
- **Max time**: 59.5 ms
- **Std dev**: 728.7 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.03272222222222222, 'compile': 0.02372222222222222, 'validate': 0.002}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 57.8 ms
- **Min time**: 55.8 ms
- **Max time**: 60.9 ms
- **Std dev**: 1.2 ms
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.03272222222222222, 'compile': 0.023833333333333335, 'validate': 0.0010555555555555557}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 57.6 ms
- **Min time**: 56.1 ms
- **Max time**: 58.8 ms
- **Std dev**: 749.2 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.03222222222222222, 'compile': 0.0235, 'validate': 0.0018333333333333333}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 261.7 ms
- **Min time**: 258.0 ms
- **Max time**: 263.3 ms
- **Std dev**: 2.1 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.1114, 'compile': 0.012, 'validate': 0.138}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 185.9 ms
- **Min time**: 184.9 ms
- **Max time**: 187.1 ms
- **Std dev**: 849.9 μs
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.067, 'compile': 0.005166666666666667, 'validate': 0.1135}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 57.0 ms
- **Min time**: 56.5 ms
- **Max time**: 57.6 ms
- **Std dev**: 363.3 μs
- **Rounds**: 18

**Metrics**:
- Tool Type: validation
- Library: rudof
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: rudof
- Color: #7f7f7f
- Tags: ['validator', 'query', 'python', 'rust']
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.03216666666666667, 'compile': 0.024, 'validate': 0.001}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 119.4 ms
- **Min time**: 117.6 ms
- **Max time**: 122.0 ms
- **Std dev**: 1.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.05811111111111111, 'compile': 0.023666666666666666, 'validate': 0.03777777777777778}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 1.14 s
- **Min time**: 1.12 s
- **Max time**: 1.15 s
- **Std dev**: 10.3 ms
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
- Library Version: 0.3.50
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.406, 'compile': 0.063, 'validate': 0.6666000000000001}
- Peak Memory Mb: 633.9
- Results: 4473
- Missing Results: 23
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['05861a09-75d6-487d-bad3-9a94f312b9a5', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-600/3.0#All-DanglingReferences', 'MinCountConstraintComponent', 'Violation'], ['105893e4-668b-4b00-a351-0e436b53cbc9', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info'], ['15c8a8ad-08d5-4b59-8417-db80e273bd1a', '_:', '', 'http://iec.ch/TC57/ns/CIM/prof10/constraints/IEC61970-600-1/3.0#PROF10-EQ', 'HasValueConstraintComponent', 'Info']]
