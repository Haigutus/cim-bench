# Benchmark Report

**Generated from**: `results-docker/jena_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 1.74 s
- **Min time**: 1.63 s
- **Max time**: 1.90 s
- **Std dev**: 102.8 ms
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
- Note: uses one CPU core
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 0.8488, 'compile': 0.035, 'validate': 0.8522}
- Peak Memory Mb: 1181.5
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 180.9 ms
- **Min time**: 177.9 ms
- **Max time**: 184.3 ms
- **Std dev**: 2.7 ms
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
- Note: uses one CPU core
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.0896, 'compile': 0.005, 'validate': 0.0862}
- Peak Memory Mb: 401.9
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 163.0 ms
- **Min time**: 154.4 ms
- **Max time**: 171.0 ms
- **Std dev**: 6.2 ms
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
- Note: uses one CPU core
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.07416666666666666, 'compile': 0.0023333333333333335, 'validate': 0.08633333333333333}
- Peak Memory Mb: 455.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 127.5 ms
- **Min time**: 123.1 ms
- **Max time**: 130.6 ms
- **Std dev**: 2.6 ms
- **Rounds**: 8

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
- Note: uses one CPU core
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.081375, 'compile': 0.003125, 'validate': 0.042874999999999996}
- Peak Memory Mb: 308.0
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 2.01 s
- **Min time**: 1.95 s
- **Max time**: 2.05 s
- **Std dev**: 38.7 ms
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
- Note: uses one CPU core
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.1168, 'compile': 0.0276, 'validate': 0.8622}
- Peak Memory Mb: 1215.5
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 20.8 ms
- **Min time**: 19.2 ms
- **Max time**: 38.9 ms
- **Std dev**: 3.1 ms
- **Rounds**: 38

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
- Note: uses one CPU core
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0006842105263157894, 'compile': 0.01955263157894737, 'validate': 0.00047368421052631577}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 20.4 ms
- **Min time**: 19.6 ms
- **Max time**: 27.0 ms
- **Std dev**: 1.0 ms
- **Rounds**: 49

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
- Note: uses one CPU core
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0008979591836734694, 'compile': 0.01953061224489796, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 20.6 ms
- **Min time**: 19.0 ms
- **Max time**: 33.4 ms
- **Std dev**: 2.5 ms
- **Rounds**: 50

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
- Note: uses one CPU core
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 8e-05, 'compile': 0.02008, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 20.0 ms
- **Min time**: 18.9 ms
- **Max time**: 23.2 ms
- **Std dev**: 836.7 μs
- **Rounds**: 33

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
- Note: uses one CPU core
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00015151515151515152, 'compile': 0.019393939393939394, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 20.2 ms
- **Min time**: 18.2 ms
- **Max time**: 32.4 ms
- **Std dev**: 1.9 ms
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
- Note: uses one CPU core
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 2e-05, 'compile': 0.01954, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 20.4 ms
- **Min time**: 18.5 ms
- **Max time**: 32.2 ms
- **Std dev**: 2.2 ms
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
- Note: uses one CPU core
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 2e-05, 'compile': 0.01974, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 20.2 ms
- **Min time**: 17.7 ms
- **Max time**: 31.9 ms
- **Std dev**: 1.9 ms
- **Rounds**: 45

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
- Note: uses one CPU core
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 8.888888888888889e-05, 'compile': 0.0196, 'validate': 0.0}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 173.8 ms
- **Min time**: 158.3 ms
- **Max time**: 189.4 ms
- **Std dev**: 11.2 ms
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
- Note: uses one CPU core
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.0012000000000000001, 'compile': 0.1508, 'validate': 0.0216}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 11.6 ms
- **Min time**: 10.5 ms
- **Max time**: 23.8 ms
- **Std dev**: 2.1 ms
- **Rounds**: 68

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
- Note: uses one CPU core
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0010147058823529412, 'compile': 0.005382352941176471, 'validate': 0.005323529411764706}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 10.8 ms
- **Min time**: 9.8 ms
- **Max time**: 28.4 ms
- **Std dev**: 2.9 ms
- **Rounds**: 92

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
- Note: uses one CPU core
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0011630434782608696, 'compile': 0.004010869565217391, 'validate': 0.005706521739130435}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 5.4 ms
- **Min time**: 4.8 ms
- **Max time**: 19.7 ms
- **Std dev**: 1.8 ms
- **Rounds**: 193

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
- Note: uses one CPU core
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.002072538860103627, 'validate': 0.003005181347150259}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 44.7 ms
- **Min time**: 40.6 ms
- **Max time**: 59.3 ms
- **Std dev**: 4.7 ms
- **Rounds**: 23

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
- Note: uses one CPU core
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0026086956521739132, 'compile': 0.026782608695652174, 'validate': 0.015130434782608696}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 505.5 ms
- **Min time**: 495.0 ms
- **Max time**: 517.4 ms
- **Std dev**: 7.9 ms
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
- Note: uses one CPU core
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.004, 'compile': 0.40140000000000003, 'validate': 0.0994}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 9.9 ms
- **Min time**: 9.1 ms
- **Max time**: 22.2 ms
- **Std dev**: 1.9 ms
- **Rounds**: 95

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
- Note: uses one CPU core
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 3.157894736842105e-05, 'compile': 0.005347368421052632, 'validate': 0.0040526315789473685}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 9.1 ms
- **Min time**: 8.7 ms
- **Max time**: 19.4 ms
- **Std dev**: 1.3 ms
- **Rounds**: 112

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
- Note: uses one CPU core
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.004071428571428571, 'validate': 0.005098214285714286}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 4.7 ms
- **Min time**: 4.4 ms
- **Max time**: 15.6 ms
- **Std dev**: 1.3 ms
- **Rounds**: 211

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
- Note: uses one CPU core
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002004739336492891, 'validate': 0.002156398104265403}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 41.2 ms
- **Min time**: 39.0 ms
- **Max time**: 51.7 ms
- **Std dev**: 2.9 ms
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
- Note: uses one CPU core
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.0268, 'validate': 0.013439999999999999}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 455.0 ms
- **Min time**: 445.9 ms
- **Max time**: 473.8 ms
- **Std dev**: 11.3 ms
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
- Note: uses one CPU core
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.0018, 'compile': 0.3824, 'validate': 0.0712}
- Peak Memory Mb: None
- Results: 20
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 28.9 ms
- **Min time**: 27.2 ms
- **Max time**: 41.3 ms
- **Std dev**: 2.8 ms
- **Rounds**: 35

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
- Note: uses one CPU core
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.015428571428571429, 'compile': 0.0054571428571428575, 'validate': 0.007971428571428572}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 43.4 ms
- **Min time**: 41.6 ms
- **Max time**: 54.3 ms
- **Std dev**: 3.7 ms
- **Rounds**: 24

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
- Note: uses one CPU core
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.027125, 'compile': 0.0045000000000000005, 'validate': 0.011875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 19.7 ms
- **Min time**: 18.8 ms
- **Max time**: 31.3 ms
- **Std dev**: 2.3 ms
- **Rounds**: 52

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
- Note: uses one CPU core
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.012134615384615384, 'compile': 0.0020192307692307693, 'validate': 0.006}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 103.3 ms
- **Min time**: 100.8 ms
- **Max time**: 109.4 ms
- **Std dev**: 3.0 ms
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
- Note: uses one CPU core
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0482, 'compile': 0.0239, 'validate': 0.0314}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 1.14 s
- **Min time**: 1.10 s
- **Max time**: 1.18 s
- **Std dev**: 31.6 ms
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
- Note: uses one CPU core
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.1008, 'compile': 0.3902, 'validate': 0.651}
- Peak Memory Mb: 744.2
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 10.3 ms
- **Min time**: 9.4 ms
- **Max time**: 24.7 ms
- **Std dev**: 1.7 ms
- **Rounds**: 101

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
- Note: uses one CPU core
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.005217821782178218, 'validate': 0.004425742574257426}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 9.5 ms
- **Min time**: 9.1 ms
- **Max time**: 24.0 ms
- **Std dev**: 1.8 ms
- **Rounds**: 107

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
- Note: uses one CPU core
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.004, 'validate': 0.005252336448598131}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 4.8 ms
- **Min time**: 4.5 ms
- **Max time**: 19.5 ms
- **Std dev**: 1.4 ms
- **Rounds**: 213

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
- Note: uses one CPU core
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 2.347417840375587e-05, 'compile': 0.0020657276995305167, 'validate': 0.00207981220657277}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 42.1 ms
- **Min time**: 39.4 ms
- **Max time**: 54.2 ms
- **Std dev**: 2.7 ms
- **Rounds**: 24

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
- Note: uses one CPU core
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.002041666666666667, 'compile': 0.026458333333333334, 'validate': 0.01375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Galia]

- **Mean time**: 459.2 ms
- **Min time**: 452.5 ms
- **Max time**: 465.0 ms
- **Std dev**: 5.1 ms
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
- Note: uses one CPU core
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.004, 'compile': 0.3804, 'validate': 0.0752}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 9.5 ms
- **Min time**: 9.0 ms
- **Max time**: 19.0 ms
- **Std dev**: 1.3 ms
- **Rounds**: 114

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
- Note: uses one CPU core
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 8.771929824561403e-06, 'compile': 0.005166666666666667, 'validate': 0.004043859649122807}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 8.9 ms
- **Min time**: 8.6 ms
- **Max time**: 20.7 ms
- **Std dev**: 1.1 ms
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
- Note: uses one CPU core
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.003991228070175439, 'validate': 0.005105263157894737}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 4.5 ms
- **Min time**: 4.3 ms
- **Max time**: 16.4 ms
- **Std dev**: 823.0 μs
- **Rounds**: 222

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
- Note: uses one CPU core
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002, 'validate': 0.0020765765765765765}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 40.3 ms
- **Min time**: 38.9 ms
- **Max time**: 52.3 ms
- **Std dev**: 2.5 ms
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
- Note: uses one CPU core
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.02604, 'validate': 0.013519999999999999}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 451.0 ms
- **Min time**: 446.7 ms
- **Max time**: 463.8 ms
- **Std dev**: 7.4 ms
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
- Note: uses one CPU core
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.001, 'compile': 0.38480000000000003, 'validate': 0.0646}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 9.5 ms
- **Min time**: 9.1 ms
- **Max time**: 20.2 ms
- **Std dev**: 1.0 ms
- **Rounds**: 114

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
- Note: uses one CPU core
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 4.385964912280702e-05, 'compile': 0.0050087719298245615, 'validate': 0.004105263157894737}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 9.1 ms
- **Min time**: 8.7 ms
- **Max time**: 19.6 ms
- **Std dev**: 1.3 ms
- **Rounds**: 113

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
- Note: uses one CPU core
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 8.849557522123894e-05, 'compile': 0.004079646017699115, 'validate': 0.005053097345132744}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 4.7 ms
- **Min time**: 4.4 ms
- **Max time**: 17.1 ms
- **Std dev**: 1.1 ms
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
- Note: uses one CPU core
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 5.5299539170506914e-05, 'compile': 0.0020092165898617513, 'validate': 0.0020599078341013827}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 40.1 ms
- **Min time**: 38.7 ms
- **Max time**: 42.7 ms
- **Std dev**: 701.8 μs
- **Rounds**: 25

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
- Note: uses one CPU core
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.02608, 'validate': 0.013}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 446.6 ms
- **Min time**: 441.8 ms
- **Max time**: 449.8 ms
- **Std dev**: 3.1 ms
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
- Note: uses one CPU core
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.3774, 'validate': 0.06760000000000001}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 9.2 ms
- **Min time**: 8.8 ms
- **Max time**: 18.4 ms
- **Std dev**: 1.2 ms
- **Rounds**: 109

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
- Note: uses one CPU core
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.00508256880733945, 'validate': 0.00408256880733945}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 8.7 ms
- **Min time**: 8.3 ms
- **Max time**: 18.8 ms
- **Std dev**: 1.0 ms
- **Rounds**: 116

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
- Note: uses one CPU core
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 8.620689655172414e-06, 'compile': 0.004103448275862069, 'validate': 0.005017241379310345}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 4.3 ms
- **Min time**: 4.1 ms
- **Max time**: 14.3 ms
- **Std dev**: 671.2 μs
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
- Note: uses one CPU core
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.002, 'validate': 0.0020562770562770564}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 38.5 ms
- **Min time**: 35.9 ms
- **Max time**: 45.9 ms
- **Std dev**: 2.2 ms
- **Rounds**: 25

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
- Note: uses one CPU core
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 4e-05, 'compile': 0.02516, 'validate': 0.01312}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['SubstationCount', 'type', '', 'http://iec.ch/TC57/ns/CIM/Equipment-EU/constraints/IEC61970-600-2/3.0#Substation-count', 'SPARQLConstraintComponent', 'Warning']]

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 439.6 ms
- **Min time**: 432.7 ms
- **Max time**: 450.1 ms
- **Std dev**: 7.4 ms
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
- Note: uses one CPU core
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.3816, 'validate': 0.0574}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 30.2 ms
- **Min time**: 29.1 ms
- **Max time**: 43.6 ms
- **Std dev**: 2.3 ms
- **Rounds**: 35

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
- Note: uses one CPU core
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.017285714285714286, 'compile': 0.005028571428571428, 'validate': 0.007971428571428572}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 40.9 ms
- **Min time**: 38.3 ms
- **Max time**: 50.7 ms
- **Std dev**: 2.2 ms
- **Rounds**: 25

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
- Note: uses one CPU core
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.02604, 'compile': 0.00432, 'validate': 0.01092}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 20.5 ms
- **Min time**: 19.8 ms
- **Max time**: 31.1 ms
- **Std dev**: 1.6 ms
- **Rounds**: 50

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
- Note: uses one CPU core
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.01254, 'compile': 0.002, 'validate': 0.00598}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 102.9 ms
- **Min time**: 101.4 ms
- **Max time**: 106.5 ms
- **Std dev**: 1.6 ms
- **Rounds**: 10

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
- Note: uses one CPU core
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.048, 'compile': 0.0233, 'validate': 0.0314}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 1.15 s
- **Min time**: 1.12 s
- **Max time**: 1.20 s
- **Std dev**: 31.9 ms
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
- Note: uses one CPU core
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.10099999999999999, 'compile': 0.3826, 'validate': 0.668}
- Peak Memory Mb: 737.6
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 10.0 ms
- **Min time**: 9.6 ms
- **Max time**: 25.2 ms
- **Std dev**: 1.5 ms
- **Rounds**: 101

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
- Note: uses one CPU core
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.0011386138613861385, 'compile': 0.00500990099009901, 'validate': 0.00400990099009901}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 9.4 ms
- **Min time**: 9.1 ms
- **Max time**: 22.2 ms
- **Std dev**: 1.3 ms
- **Rounds**: 107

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
- Note: uses one CPU core
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0, 'compile': 0.005, 'validate': 0.004130841121495327}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 28.7 ms
- **Min time**: 27.8 ms
- **Max time**: 40.6 ms
- **Std dev**: 2.1 ms
- **Rounds**: 36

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
- Note: uses one CPU core
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.015083333333333332, 'compile': 0.005, 'validate': 0.008333333333333333}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 9.8 ms
- **Min time**: 9.4 ms
- **Max time**: 24.1 ms
- **Std dev**: 1.4 ms
- **Rounds**: 106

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
- Note: uses one CPU core
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.0011226415094339622, 'compile': 0.005028301886792453, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 9.4 ms
- **Min time**: 8.9 ms
- **Max time**: 22.8 ms
- **Std dev**: 1.3 ms
- **Rounds**: 108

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
- Note: uses one CPU core
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 9.259259259259259e-06, 'compile': 0.005, 'validate': 0.004157407407407407}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 9.5 ms
- **Min time**: 9.1 ms
- **Max time**: 23.3 ms
- **Std dev**: 1.4 ms
- **Rounds**: 104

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
- Note: uses one CPU core
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0, 'compile': 0.005134615384615385, 'validate': 0.00401923076923077}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 77.9 ms
- **Min time**: 75.2 ms
- **Max time**: 83.9 ms
- **Std dev**: 2.6 ms
- **Rounds**: 13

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
- Note: uses one CPU core
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.05507692307692308, 'compile': 0.0032307692307692306, 'validate': 0.019153846153846153}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 38.2 ms
- **Min time**: 36.6 ms
- **Max time**: 54.4 ms
- **Std dev**: 3.3 ms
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
- Note: uses one CPU core
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.026037037037037036, 'compile': 0.002, 'validate': 0.010296296296296296}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 9.1 ms
- **Min time**: 8.8 ms
- **Max time**: 21.2 ms
- **Std dev**: 1.2 ms
- **Rounds**: 111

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
- Note: uses one CPU core
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.005117117117117117, 'validate': 0.004}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 29.8 ms
- **Min time**: 29.2 ms
- **Max time**: 40.8 ms
- **Std dev**: 2.0 ms
- **Rounds**: 34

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
- Note: uses one CPU core
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.016647058823529414, 'compile': 0.005382352941176471, 'validate': 0.007970588235294118}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 689.6 ms
- **Min time**: 645.9 ms
- **Max time**: 713.4 ms
- **Std dev**: 28.8 ms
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
- Note: uses one CPU core
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.2104, 'compile': 0.073, 'validate': 0.4066}
- Peak Memory Mb: 720.6
- Results: 4495
- Missing Results: 1
- Extra Results: 0
- Skipped Rules: 0
- Differences: [['AngleReference', 'type', '', 'http://iec.ch/TC57/ns/CIM/SolvedMAS/constraints/IEC61970-456/3.0#Model-angleReference', 'SPARQLConstraintComponent', 'Violation']]
