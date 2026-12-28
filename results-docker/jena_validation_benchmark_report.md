# Benchmark Report

**Generated from**: `results-docker/jena_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 2.29 s
- **Min time**: 2.18 s
- **Max time**: 2.41 s
- **Std dev**: 88.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 1.2324, 'compile': 0.037200000000000004, 'validate': 1.0211999999999999}
- Peak Memory Mb: 1298.6
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 216.9 ms
- **Min time**: 213.1 ms
- **Max time**: 222.1 ms
- **Std dev**: 3.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.111, 'compile': 0.005, 'validate': 0.101}
- Peak Memory Mb: 413.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 198.3 ms
- **Min time**: 190.8 ms
- **Max time**: 210.1 ms
- **Std dev**: 7.1 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.09633333333333333, 'compile': 0.002, 'validate': 0.0995}
- Peak Memory Mb: 458.2
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 150.3 ms
- **Min time**: 146.4 ms
- **Max time**: 157.7 ms
- **Std dev**: 3.6 ms
- **Rounds**: 7

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.098, 'compile': 0.003, 'validate': 0.04971428571428571}
- Peak Memory Mb: 327.6
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 2.69 s
- **Min time**: 2.61 s
- **Max time**: 2.74 s
- **Std dev**: 48.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: 
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.543, 'compile': 0.026, 'validate': 1.1168}
- Peak Memory Mb: 1323.0
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 20.7 ms
- **Min time**: 19.6 ms
- **Max time**: 23.3 ms
- **Std dev**: 687.8 μs
- **Rounds**: 42

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0009761904761904762, 'compile': 0.01973809523809524, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 20.3 ms
- **Min time**: 19.5 ms
- **Max time**: 21.8 ms
- **Std dev**: 487.5 μs
- **Rounds**: 51

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.000980392156862745, 'compile': 0.019490196078431374, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 20.2 ms
- **Min time**: 19.3 ms
- **Max time**: 32.8 ms
- **Std dev**: 1.9 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.01957446808510638, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 19.8 ms
- **Min time**: 17.7 ms
- **Max time**: 20.9 ms
- **Std dev**: 508.7 μs
- **Rounds**: 51

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 3.9215686274509805e-05, 'compile': 0.01907843137254902, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 19.7 ms
- **Min time**: 17.8 ms
- **Max time**: 21.2 ms
- **Std dev**: 674.7 μs
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 2e-05, 'compile': 0.019119999999999998, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 20.1 ms
- **Min time**: 18.7 ms
- **Max time**: 23.5 ms
- **Std dev**: 975.8 μs
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0001, 'compile': 0.01942, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 19.9 ms
- **Min time**: 19.0 ms
- **Max time**: 21.5 ms
- **Std dev**: 433.0 μs
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 8.510638297872341e-05, 'compile': 0.019297872340425532, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 162.0 ms
- **Min time**: 143.9 ms
- **Max time**: 182.9 ms
- **Std dev**: 15.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.0038, 'compile': 0.1388, 'validate': 0.019}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 11.9 ms
- **Min time**: 10.3 ms
- **Max time**: 29.1 ms
- **Std dev**: 3.0 ms
- **Rounds**: 69

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0010144927536231885, 'compile': 0.005202898550724638, 'validate': 0.005739130434782609}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 10.3 ms
- **Min time**: 9.7 ms
- **Max time**: 21.3 ms
- **Std dev**: 1.6 ms
- **Rounds**: 96

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0011145833333333333, 'compile': 0.003989583333333334, 'validate': 0.005260416666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 6.0 ms
- **Min time**: 4.7 ms
- **Max time**: 27.7 ms
- **Std dev**: 2.6 ms
- **Rounds**: 180

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0012111111111111112, 'compile': 0.0020166666666666666, 'validate': 0.003188888888888889}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 41.6 ms
- **Min time**: 38.2 ms
- **Max time**: 51.9 ms
- **Std dev**: 3.0 ms
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0027916666666666667, 'compile': 0.02575, 'validate': 0.013166666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 468.0 ms
- **Min time**: 447.4 ms
- **Max time**: 492.7 ms
- **Std dev**: 16.3 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0052, 'compile': 0.3646, 'validate': 0.0984}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 11.0 ms
- **Min time**: 9.0 ms
- **Max time**: 21.0 ms
- **Std dev**: 2.9 ms
- **Rounds**: 33

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 0.00039393939393939396, 'compile': 0.005757575757575757, 'validate': 0.004818181818181819}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 9.7 ms
- **Min time**: 8.3 ms
- **Max time**: 21.9 ms
- **Std dev**: 3.2 ms
- **Rounds**: 113

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 8.849557522123894e-06, 'compile': 0.004221238938053097, 'validate': 0.005707964601769912}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 5.0 ms
- **Min time**: 4.3 ms
- **Max time**: 17.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 212

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.0020141509433962263, 'validate': 0.002528301886792453}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 44.0 ms
- **Min time**: 37.3 ms
- **Max time**: 59.2 ms
- **Std dev**: 6.6 ms
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.02824, 'validate': 0.0146}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 414.2 ms
- **Min time**: 407.7 ms
- **Max time**: 421.6 ms
- **Std dev**: 6.2 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.349, 'validate': 0.0632}
- Peak Memory Mb: None
- Results: 20
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 31.3 ms
- **Min time**: 28.6 ms
- **Max time**: 40.8 ms
- **Std dev**: 2.1 ms
- **Rounds**: 32

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.0190625, 'compile': 0.0049375, 'validate': 0.0073750000000000005}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 44.6 ms
- **Min time**: 42.1 ms
- **Max time**: 58.8 ms
- **Std dev**: 3.7 ms
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.030043478260869564, 'compile': 0.0036521739130434784, 'validate': 0.010608695652173913}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 21.9 ms
- **Min time**: 19.0 ms
- **Max time**: 35.1 ms
- **Std dev**: 2.9 ms
- **Rounds**: 50

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01416, 'compile': 0.00226, 'validate': 0.00576}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 115.5 ms
- **Min time**: 110.9 ms
- **Max time**: 130.6 ms
- **Std dev**: 7.0 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0552, 'compile': 0.0231, 'validate': 0.0373}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 1.18 s
- **Min time**: 1.13 s
- **Max time**: 1.20 s
- **Std dev**: 31.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.11560000000000001, 'compile': 0.36, 'validate': 0.7014}
- Peak Memory Mb: 770.9
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 9.7 ms
- **Min time**: 9.3 ms
- **Max time**: 22.5 ms
- **Std dev**: 1.7 ms
- **Rounds**: 110

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005118181818181819, 'validate': 0.004118181818181819}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 9.3 ms
- **Min time**: 8.9 ms
- **Max time**: 23.5 ms
- **Std dev**: 1.4 ms
- **Rounds**: 108

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.0040648148148148145, 'validate': 0.005}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 4.7 ms
- **Min time**: 4.4 ms
- **Max time**: 16.9 ms
- **Std dev**: 861.1 μs
- **Rounds**: 205

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 4.390243902439025e-05, 'compile': 0.002, 'validate': 0.0020634146341463413}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 40.3 ms
- **Min time**: 38.0 ms
- **Max time**: 54.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0022, 'compile': 0.02508, 'validate': 0.01292}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Galia]

- **Mean time**: 433.2 ms
- **Min time**: 426.1 ms
- **Max time**: 443.7 ms
- **Std dev**: 7.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.0042, 'compile': 0.3566, 'validate': 0.07239999999999999}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 9.3 ms
- **Min time**: 8.9 ms
- **Max time**: 22.5 ms
- **Std dev**: 1.3 ms
- **Rounds**: 115

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.005130434782608695, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 8.8 ms
- **Min time**: 8.3 ms
- **Max time**: 23.1 ms
- **Std dev**: 1.4 ms
- **Rounds**: 114

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 8.771929824561403e-06, 'compile': 0.003780701754385965, 'validate': 0.005070175438596491}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 4.5 ms
- **Min time**: 4.2 ms
- **Max time**: 18.8 ms
- **Std dev**: 997.4 μs
- **Rounds**: 221

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 9.049773755656109e-06, 'compile': 0.0020045248868778283, 'validate': 0.002099547511312217}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 38.1 ms
- **Min time**: 35.7 ms
- **Max time**: 46.9 ms
- **Std dev**: 2.1 ms
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0010400000000000001, 'compile': 0.02472, 'validate': 0.0124}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 413.6 ms
- **Min time**: 409.7 ms
- **Max time**: 419.7 ms
- **Std dev**: 3.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.002, 'compile': 0.352, 'validate': 0.0596}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 9.4 ms
- **Min time**: 8.9 ms
- **Max time**: 22.4 ms
- **Std dev**: 1.6 ms
- **Rounds**: 109

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.00010091743119266055, 'compile': 0.0050917431192660555, 'validate': 0.004119266055045871}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 8.7 ms
- **Min time**: 8.4 ms
- **Max time**: 18.4 ms
- **Std dev**: 926.4 μs
- **Rounds**: 115

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00014782608695652175, 'compile': 0.003756521739130435, 'validate': 0.0050086956521739135}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 4.6 ms
- **Min time**: 4.3 ms
- **Max time**: 15.2 ms
- **Std dev**: 743.3 μs
- **Rounds**: 217

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 1.8433179723502303e-05, 'compile': 0.002, 'validate': 0.0020921658986175116}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 37.7 ms
- **Min time**: 35.7 ms
- **Max time**: 40.5 ms
- **Std dev**: 1.1 ms
- **Rounds**: 26

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.024153846153846154, 'validate': 0.012076923076923077}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 417.1 ms
- **Min time**: 412.6 ms
- **Max time**: 425.9 ms
- **Std dev**: 5.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.351, 'validate': 0.0638}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 9.0 ms
- **Min time**: 8.6 ms
- **Max time**: 21.4 ms
- **Std dev**: 1.2 ms
- **Rounds**: 119

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005008403361344538, 'validate': 0.004100840336134454}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 8.4 ms
- **Min time**: 8.0 ms
- **Max time**: 17.7 ms
- **Std dev**: 878.6 μs
- **Rounds**: 119

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.003831932773109244, 'validate': 0.004621848739495798}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 4.3 ms
- **Min time**: 4.0 ms
- **Max time**: 16.9 ms
- **Std dev**: 1.1 ms
- **Rounds**: 231

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 5.6277056277056274e-05, 'compile': 0.002051948051948052, 'validate': 0.0020173160173160174}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 37.9 ms
- **Min time**: 35.3 ms
- **Max time**: 52.5 ms
- **Std dev**: 3.1 ms
- **Rounds**: 27

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0, 'compile': 0.025703703703703704, 'validate': 0.012}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 409.1 ms
- **Min time**: 401.5 ms
- **Max time**: 420.8 ms
- **Std dev**: 8.1 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.3544, 'validate': 0.0538}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 32.2 ms
- **Min time**: 30.4 ms
- **Max time**: 44.8 ms
- **Std dev**: 2.4 ms
- **Rounds**: 32

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.02, 'compile': 0.00471875, 'validate': 0.0074687500000000006}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 41.1 ms
- **Min time**: 39.7 ms
- **Max time**: 43.1 ms
- **Std dev**: 860.7 μs
- **Rounds**: 24

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.028083333333333335, 'compile': 0.003125, 'validate': 0.009666666666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 22.8 ms
- **Min time**: 21.5 ms
- **Max time**: 39.0 ms
- **Std dev**: 3.0 ms
- **Rounds**: 51

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.015294117647058823, 'compile': 0.002019607843137255, 'validate': 0.005627450980392157}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 113.3 ms
- **Min time**: 111.0 ms
- **Max time**: 114.6 ms
- **Std dev**: 1.3 ms
- **Rounds**: 9

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.05633333333333333, 'compile': 0.02311111111111111, 'validate': 0.03377777777777778}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 1.18 s
- **Min time**: 1.16 s
- **Max time**: 1.23 s
- **Std dev**: 31.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.11460000000000001, 'compile': 0.3594, 'validate': 0.7014}
- Peak Memory Mb: 757.1
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 9.7 ms
- **Min time**: 9.5 ms
- **Max time**: 10.3 ms
- **Std dev**: 158.9 μs
- **Rounds**: 99

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.005, 'validate': 0.004010101010101011}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 9.2 ms
- **Min time**: 8.8 ms
- **Max time**: 23.3 ms
- **Std dev**: 1.4 ms
- **Rounds**: 110

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.004127272727272728}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 30.6 ms
- **Min time**: 28.3 ms
- **Max time**: 42.0 ms
- **Std dev**: 2.1 ms
- **Rounds**: 33

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.01827272727272727, 'compile': 0.004787878787878788, 'validate': 0.007424242424242424}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 9.6 ms
- **Min time**: 9.2 ms
- **Max time**: 23.2 ms
- **Std dev**: 1.3 ms
- **Rounds**: 108

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005, 'validate': 0.00412962962962963}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 9.1 ms
- **Min time**: 8.7 ms
- **Max time**: 23.9 ms
- **Std dev**: 1.4 ms
- **Rounds**: 111

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.004135135135135136}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 9.2 ms
- **Min time**: 8.9 ms
- **Max time**: 21.1 ms
- **Std dev**: 1.2 ms
- **Rounds**: 110

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.0041090909090909095}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 85.5 ms
- **Min time**: 82.5 ms
- **Max time**: 94.7 ms
- **Std dev**: 3.8 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.06175, 'compile': 0.003, 'validate': 0.020416666666666666}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 39.8 ms
- **Min time**: 36.8 ms
- **Max time**: 53.0 ms
- **Std dev**: 2.9 ms
- **Rounds**: 27

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.028888888888888888, 'compile': 0.002, 'validate': 0.009111111111111111}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 8.8 ms
- **Min time**: 8.6 ms
- **Max time**: 10.9 ms
- **Std dev**: 267.4 μs
- **Rounds**: 113

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005008849557522124, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 32.0 ms
- **Min time**: 31.3 ms
- **Max time**: 33.0 ms
- **Std dev**: 439.7 μs
- **Rounds**: 25

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.01992, 'compile': 0.00488, 'validate': 0.0071600000000000006}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 790.5 ms
- **Min time**: 737.7 ms
- **Max time**: 821.3 ms
- **Std dev**: 31.5 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: jena
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: Apache Jena SHACL
- Color: #d62728
- Tags: ['validator', 'java']
- Library Version: 6.4.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: 
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.2572, 'compile': 0.065, 'validate': 0.4684}
- Peak Memory Mb: 736.9
- Results: 4495
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]
