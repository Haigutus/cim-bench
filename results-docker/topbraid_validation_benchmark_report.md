# Benchmark Report

**Generated from**: `results-docker/topbraid_validation_benchmark.json`

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Results

### Validation[Realgrid-Eq]

- **Mean time**: 3.58 s
- **Min time**: 3.39 s
- **Max time**: 3.99 s
- **Std dev**: 247.9 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: realgrid
- Entry: eq
- Label: RealGrid EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: uses one CPU core
- Triples: 892139
- Large: True
- Expected Results: 31
- Steps: {'load': 1.3036, 'compile': 0.021599999999999998, 'validate': 2.2552}
- Peak Memory Mb: 1259.0
- Results: 31
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Ssh]

- **Mean time**: 315.1 ms
- **Min time**: 301.8 ms
- **Max time**: 344.1 ms
- **Std dev**: 16.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: realgrid
- Entry: ssh
- Label: RealGrid SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: uses one CPU core
- Triples: 100561
- Large: True
- Expected Results: 0
- Steps: {'load': 0.11320000000000001, 'compile': 0.0032, 'validate': 0.19820000000000002}
- Peak Memory Mb: 386.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Tp]

- **Mean time**: 361.3 ms
- **Min time**: 326.6 ms
- **Max time**: 398.3 ms
- **Std dev**: 29.8 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: realgrid
- Entry: tp
- Label: RealGrid TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: uses one CPU core
- Triples: 84274
- Large: True
- Expected Results: 0
- Steps: {'load': 0.095, 'compile': 0.002, 'validate': 0.2646}
- Peak Memory Mb: 398.1
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Sv]

- **Mean time**: 188.5 ms
- **Min time**: 180.3 ms
- **Max time**: 201.1 ms
- **Std dev**: 7.6 ms
- **Rounds**: 6

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: realgrid
- Entry: sv
- Label: RealGrid SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: uses one CPU core
- Triples: 69209
- Large: True
- Expected Results: 1
- Steps: {'load': 0.09866666666666667, 'compile': 0.002, 'validate': 0.08783333333333333}
- Peak Memory Mb: 298.7
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Realgrid-Model]

- **Mean time**: 4.25 s
- **Min time**: 4.14 s
- **Max time**: 4.38 s
- **Std dev**: 100.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: realgrid
- Entry: model
- Label: RealGrid, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 2.4.15
- Input: N-Quads
- Note: uses one CPU core
- Triples: 1080282
- Large: True
- Expected Results: 0
- Steps: {'load': 1.6514, 'compile': 0.0222, 'validate': 2.5782}
- Peak Memory Mb: 1357.8
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Espheim-Portheim]

- **Mean time**: 24.0 ms
- **Min time**: 19.6 ms
- **Max time**: 98.8 ms
- **Std dev**: 12.0 ms
- **Rounds**: 44

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-espheim-portheim
- Label: Border-Espheim-Portheim
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 89
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0009545454545454546, 'compile': 0.016636363636363637, 'validate': 0.006772727272727273}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Belgovia]

- **Mean time**: 24.8 ms
- **Min time**: 20.6 ms
- **Max time**: 138.4 ms
- **Std dev**: 17.3 ms
- **Rounds**: 45

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-galia-belgovia
- Label: Border-Galia-Belgovia
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 134
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.019311111111111112, 'validate': 0.005022222222222222}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Britheim]

- **Mean time**: 23.4 ms
- **Min time**: 19.7 ms
- **Max time**: 25.4 ms
- **Std dev**: 1.0 ms
- **Rounds**: 41

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-galia-britheim
- Label: Border-Galia-Britheim
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 33
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0006341463414634147, 'compile': 0.01675609756097561, 'validate': 0.005951219512195122}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Galia-Nordheim]

- **Mean time**: 22.0 ms
- **Min time**: 20.0 ms
- **Max time**: 34.3 ms
- **Std dev**: 2.0 ms
- **Rounds**: 48

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-galia-nordheim
- Label: Border-Galia-Nordheim
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 63
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00016666666666666666, 'compile': 0.016479166666666666, 'validate': 0.0051875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Belgovia]

- **Mean time**: 22.0 ms
- **Min time**: 18.4 ms
- **Max time**: 33.9 ms
- **Std dev**: 2.1 ms
- **Rounds**: 48

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-svedala-belgovia
- Label: Border-Svedala-Belgovia
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 86
- Large: False
- Expected Results: 0
- Steps: {'load': 8.333333333333333e-05, 'compile': 0.016854166666666667, 'validate': 0.00475}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Border-Svedala-Espheim]

- **Mean time**: 21.6 ms
- **Min time**: 19.0 ms
- **Max time**: 23.2 ms
- **Std dev**: 878.9 μs
- **Rounds**: 48

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: border-svedala-espheim
- Label: Border-Svedala-Espheim
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 137
- Large: False
- Expected Results: 0
- Steps: {'load': 2.0833333333333333e-05, 'compile': 0.016479166666666666, 'validate': 0.004729166666666667}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Commondata-Cgm-Cd]

- **Mean time**: 21.8 ms
- **Min time**: 19.3 ms
- **Max time**: 38.1 ms
- **Std dev**: 2.6 ms
- **Rounds**: 43

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: commondata-cgm-cd
- Label: CommonData CGM-CD
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 176
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0004186046511627907, 'compile': 0.0166046511627907, 'validate': 0.004511627906976744}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Boundary]

- **Mean time**: 52.6 ms
- **Min time**: 44.7 ms
- **Max time**: 59.8 ms
- **Std dev**: 6.6 ms
- **Rounds**: 10

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: boundary
- Label: Common and boundary data
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 718
- Large: False
- Expected Results: 76
- Steps: {'load': 0.001, 'compile': 0.0247, 'validate': 0.0268}
- Peak Memory Mb: None
- Results: 76
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Ssh]

- **Mean time**: 9.8 ms
- **Min time**: 8.7 ms
- **Max time**: 26.5 ms
- **Std dev**: 2.1 ms
- **Rounds**: 69

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: belgovia-ssh
- Label: Belgovia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 559
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.004333333333333333, 'validate': 0.004289855072463768}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Sv]

- **Mean time**: 7.9 ms
- **Min time**: 7.3 ms
- **Max time**: 20.3 ms
- **Std dev**: 1.2 ms
- **Rounds**: 128

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: belgovia-sv
- Label: Belgovia SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 693
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0011171875000000001, 'compile': 0.003015625, 'validate': 0.003609375}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Tp]

- **Mean time**: 4.9 ms
- **Min time**: 4.4 ms
- **Max time**: 16.6 ms
- **Std dev**: 856.7 μs
- **Rounds**: 203

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: belgovia-tp
- Label: Belgovia TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 345
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.0015073891625615764, 'validate': 0.0030049261083743843}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia-Eq]

- **Mean time**: 37.1 ms
- **Min time**: 35.5 ms
- **Max time**: 48.0 ms
- **Std dev**: 2.6 ms
- **Rounds**: 23

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: belgovia-eq
- Label: Belgovia EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 2123
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0025652173913043477, 'compile': 0.02082608695652174, 'validate': 0.01391304347826087}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Belgovia]

- **Mean time**: 138.2 ms
- **Min time**: 134.4 ms
- **Max time**: 143.9 ms
- **Std dev**: 3.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: belgovia
- Label: Belgovia, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 3780
- Large: False
- Expected Results: 104
- Steps: {'load': 0.0082, 'compile': 0.033, 'validate': 0.097}
- Peak Memory Mb: None
- Results: 104
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Ssh]

- **Mean time**: 8.4 ms
- **Min time**: 7.8 ms
- **Max time**: 27.0 ms
- **Std dev**: 2.2 ms
- **Rounds**: 117

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: britheim-ssh
- Label: Britheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 182
- Large: False
- Expected Results: 10
- Steps: {'load': 5.1282051282051286e-05, 'compile': 0.004230769230769231, 'validate': 0.003905982905982906}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Sv]

- **Mean time**: 6.6 ms
- **Min time**: 6.2 ms
- **Max time**: 18.8 ms
- **Std dev**: 1.6 ms
- **Rounds**: 156

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: britheim-sv
- Label: Britheim SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 158
- Large: False
- Expected Results: 0
- Steps: {'load': 6.410256410256411e-06, 'compile': 0.003064102564102564, 'validate': 0.0031538461538461538}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Tp]

- **Mean time**: 4.4 ms
- **Min time**: 4.0 ms
- **Max time**: 16.3 ms
- **Std dev**: 1.5 ms
- **Rounds**: 234

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: britheim-tp
- Label: Britheim TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 126
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.001346153846153846, 'validate': 0.0022222222222222222}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim-Eq]

- **Mean time**: 35.1 ms
- **Min time**: 32.1 ms
- **Max time**: 50.7 ms
- **Std dev**: 3.8 ms
- **Rounds**: 27

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: britheim-eq
- Label: Britheim EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 732
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.021111111111111112, 'validate': 0.012925925925925926}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Britheim]

- **Mean time**: 83.4 ms
- **Min time**: 77.4 ms
- **Max time**: 98.3 ms
- **Std dev**: 5.8 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: britheim
- Label: Britheim, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 1314
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.030454545454545453, 'validate': 0.05136363636363636}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Ssh]

- **Mean time**: 30.8 ms
- **Min time**: 28.9 ms
- **Max time**: 39.2 ms
- **Std dev**: 2.3 ms
- **Rounds**: 32

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: espheim-ssh
- Label: Espheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 14742
- Large: False
- Expected Results: 326
- Steps: {'load': 0.01815625, 'compile': 0.00396875, 'validate': 0.008718749999999999}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Sv]

- **Mean time**: 45.6 ms
- **Min time**: 42.6 ms
- **Max time**: 58.7 ms
- **Std dev**: 3.5 ms
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: espheim-sv
- Label: Espheim SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 21815
- Large: False
- Expected Results: 0
- Steps: {'load': 0.029045454545454544, 'compile': 0.003, 'validate': 0.013727272727272727}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Tp]

- **Mean time**: 25.1 ms
- **Min time**: 22.7 ms
- **Max time**: 39.9 ms
- **Std dev**: 2.8 ms
- **Rounds**: 47

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: espheim-tp
- Label: Espheim TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 10157
- Large: False
- Expected Results: 0
- Steps: {'load': 0.013765957446808511, 'compile': 0.0018510638297872342, 'validate': 0.009872340425531914}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim-Eq]

- **Mean time**: 126.7 ms
- **Min time**: 123.1 ms
- **Max time**: 135.0 ms
- **Std dev**: 3.7 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: espheim-eq
- Label: Espheim EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 46974
- Large: False
- Expected Results: 0
- Steps: {'load': 0.053875, 'compile': 0.019, 'validate': 0.0535}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Espheim]

- **Mean time**: 913.0 ms
- **Min time**: 900.5 ms
- **Max time**: 924.4 ms
- **Std dev**: 9.0 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: espheim
- Label: Espheim, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 83931
- Large: True
- Expected Results: 2106
- Steps: {'load': 0.11320000000000001, 'compile': 0.029, 'validate': 0.7712}
- Peak Memory Mb: 754.0
- Results: 2106
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Ssh]

- **Mean time**: 8.5 ms
- **Min time**: 7.8 ms
- **Max time**: 24.5 ms
- **Std dev**: 1.6 ms
- **Rounds**: 125

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: galia-ssh
- Label: Galia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 416
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.004, 'validate': 0.003624}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Sv]

- **Mean time**: 7.1 ms
- **Min time**: 6.7 ms
- **Max time**: 21.0 ms
- **Std dev**: 1.6 ms
- **Rounds**: 145

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: galia-sv
- Label: Galia SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 509
- Large: False
- Expected Results: 0
- Steps: {'load': 0.001, 'compile': 0.003, 'validate': 0.0031862068965517244}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Tp]

- **Mean time**: 4.4 ms
- **Min time**: 4.1 ms
- **Max time**: 19.4 ms
- **Std dev**: 1.1 ms
- **Rounds**: 228

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: galia-tp
- Label: Galia TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 254
- Large: False
- Expected Results: 0
- Steps: {'load': 0.00011403508771929824, 'compile': 0.0012456140350877193, 'validate': 0.0021271929824561403}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia-Eq]

- **Mean time**: 35.8 ms
- **Min time**: 33.9 ms
- **Max time**: 50.8 ms
- **Std dev**: 3.3 ms
- **Rounds**: 28

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: galia-eq
- Label: Galia EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 2049
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0026785714285714286, 'compile': 0.020392857142857143, 'validate': 0.012428571428571428}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Galia]

- **Mean time**: 89.5 ms
- **Min time**: 85.8 ms
- **Max time**: 102.4 ms
- **Std dev**: 4.9 ms
- **Rounds**: 12

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: galia
- Label: Galia, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 3393
- Large: False
- Expected Results: 80
- Steps: {'load': 0.004083333333333334, 'compile': 0.03116666666666667, 'validate': 0.05416666666666667}
- Peak Memory Mb: None
- Results: 80
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 7.7 ms
- **Min time**: 7.3 ms
- **Max time**: 20.9 ms
- **Std dev**: 1.2 ms
- **Rounds**: 122

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-ssh
- Label: HVDC Espheim-Svedala SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 144
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.0040245901639344266, 'validate': 0.003114754098360656}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Sv]

- **Mean time**: 6.4 ms
- **Min time**: 6.1 ms
- **Max time**: 21.2 ms
- **Std dev**: 1.2 ms
- **Rounds**: 157

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-sv
- Label: HVDC Espheim-Svedala SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 166
- Large: False
- Expected Results: 0
- Steps: {'load': 6.369426751592357e-06, 'compile': 0.003, 'validate': 0.0030955414012738855}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Tp]

- **Mean time**: 4.2 ms
- **Min time**: 4.0 ms
- **Max time**: 17.1 ms
- **Std dev**: 1.2 ms
- **Rounds**: 235

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-tp
- Label: HVDC Espheim-Svedala TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 122
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.0010851063829787233, 'validate': 0.002123404255319149}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala-Eq]

- **Mean time**: 33.3 ms
- **Min time**: 30.8 ms
- **Max time**: 42.4 ms
- **Std dev**: 2.0 ms
- **Rounds**: 29

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala-eq
- Label: HVDC Espheim-Svedala EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 598
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.02117241379310345, 'validate': 0.011379310344827585}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Espheim-Svedala]

- **Mean time**: 71.6 ms
- **Min time**: 68.3 ms
- **Max time**: 85.9 ms
- **Std dev**: 4.4 ms
- **Rounds**: 13

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-espheim-svedala
- Label: HVDC Espheim-Svedala, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 1261
- Large: False
- Expected Results: 30
- Steps: {'load': 0.002, 'compile': 0.03023076923076923, 'validate': 0.039615384615384615}
- Peak Memory Mb: None
- Results: 30
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 8.0 ms
- **Min time**: 7.5 ms
- **Max time**: 19.3 ms
- **Std dev**: 1.1 ms
- **Rounds**: 127

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-ssh
- Label: HVDC Nordheim-Galia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 238
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0002598425196850394, 'compile': 0.004133858267716535, 'validate': 0.0031338582677165354}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Sv]

- **Mean time**: 6.6 ms
- **Min time**: 6.2 ms
- **Max time**: 17.8 ms
- **Std dev**: 1.3 ms
- **Rounds**: 149

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-sv
- Label: HVDC Nordheim-Galia SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 225
- Large: False
- Expected Results: 0
- Steps: {'load': 6.040268456375839e-05, 'compile': 0.003087248322147651, 'validate': 0.003093959731543624}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Tp]

- **Mean time**: 4.3 ms
- **Min time**: 4.0 ms
- **Max time**: 17.0 ms
- **Std dev**: 1.1 ms
- **Rounds**: 237

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-tp
- Label: HVDC Nordheim-Galia TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 178
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.0010632911392405063, 'validate': 0.0021518987341772153}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia-Eq]

- **Mean time**: 33.2 ms
- **Min time**: 30.9 ms
- **Max time**: 44.3 ms
- **Std dev**: 2.5 ms
- **Rounds**: 29

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia-eq
- Label: HVDC Nordheim-Galia EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 984
- Large: False
- Expected Results: 1
- Steps: {'load': 0.001, 'compile': 0.02089655172413793, 'validate': 0.011172413793103448}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Hvdc-Nordheim-Galia]

- **Mean time**: 73.7 ms
- **Min time**: 70.7 ms
- **Max time**: 83.4 ms
- **Std dev**: 3.1 ms
- **Rounds**: 14

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: hvdc-nordheim-galia
- Label: HVDC Nordheim-Galia, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 1734
- Large: False
- Expected Results: 21
- Steps: {'load': 0.002, 'compile': 0.02907142857142857, 'validate': 0.04242857142857143}
- Peak Memory Mb: None
- Results: 21
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Ssh]

- **Mean time**: 7.4 ms
- **Min time**: 7.0 ms
- **Max time**: 19.9 ms
- **Std dev**: 1.1 ms
- **Rounds**: 134

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: nordheim-ssh
- Label: Nordheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 41
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.004, 'validate': 0.0031119402985074628}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Sv]

- **Mean time**: 6.0 ms
- **Min time**: 5.6 ms
- **Max time**: 18.6 ms
- **Std dev**: 1.3 ms
- **Rounds**: 171

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: nordheim-sv
- Label: Nordheim SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 38
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.003005847953216374, 'validate': 0.0031403508771929824}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Tp]

- **Mean time**: 3.8 ms
- **Min time**: 3.6 ms
- **Max time**: 14.4 ms
- **Std dev**: 679.6 μs
- **Rounds**: 260

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: nordheim-tp
- Label: Nordheim TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 21
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.0010615384615384616, 'validate': 0.002053846153846154}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim-Eq]

- **Mean time**: 31.6 ms
- **Min time**: 29.5 ms
- **Max time**: 49.3 ms
- **Std dev**: 3.3 ms
- **Rounds**: 32

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: nordheim-eq
- Label: Nordheim EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 124
- Large: False
- Expected Results: 1
- Steps: {'load': 0.0, 'compile': 0.02228125, 'validate': 0.00903125}
- Peak Memory Mb: None
- Results: 1
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Nordheim]

- **Mean time**: 55.3 ms
- **Min time**: 53.2 ms
- **Max time**: 70.1 ms
- **Std dev**: 3.9 ms
- **Rounds**: 17

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: nordheim
- Label: Nordheim, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 430
- Large: False
- Expected Results: 10
- Steps: {'load': 0.001, 'compile': 0.02911764705882353, 'validate': 0.02547058823529412}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Ssh]

- **Mean time**: 31.2 ms
- **Min time**: 29.4 ms
- **Max time**: 46.9 ms
- **Std dev**: 3.0 ms
- **Rounds**: 34

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: svedala-ssh
- Label: Svedala SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 15899
- Large: False
- Expected Results: 279
- Steps: {'load': 0.01902941176470588, 'compile': 0.0037647058823529413, 'validate': 0.008411764705882353}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Sv]

- **Mean time**: 42.7 ms
- **Min time**: 39.7 ms
- **Max time**: 57.6 ms
- **Std dev**: 4.2 ms
- **Rounds**: 16

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: svedala-sv
- Label: Svedala SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 20571
- Large: False
- Expected Results: 0
- Steps: {'load': 0.02825, 'compile': 0.0030625, 'validate': 0.0115625}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Tp]

- **Mean time**: 25.0 ms
- **Min time**: 22.7 ms
- **Max time**: 33.8 ms
- **Std dev**: 1.7 ms
- **Rounds**: 44

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: svedala-tp
- Label: Svedala TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 10649
- Large: False
- Expected Results: 0
- Steps: {'load': 0.014204545454545454, 'compile': 0.0011818181818181819, 'validate': 0.009318181818181817}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala-Eq]

- **Mean time**: 127.2 ms
- **Min time**: 124.0 ms
- **Max time**: 129.8 ms
- **Std dev**: 1.8 ms
- **Rounds**: 8

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: svedala-eq
- Label: Svedala EQ
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 47710
- Large: False
- Expected Results: 0
- Steps: {'load': 0.05525, 'compile': 0.019, 'validate': 0.052875}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Svedala]

- **Mean time**: 931.8 ms
- **Min time**: 917.7 ms
- **Max time**: 965.3 ms
- **Std dev**: 19.7 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: svedala
- Label: Svedala, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 84705
- Large: True
- Expected Results: 2215
- Steps: {'load': 0.1144, 'compile': 0.0294, 'validate': 0.7882}
- Peak Memory Mb: 742.1
- Results: 2215
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Belgovia-Ssh]

- **Mean time**: 8.7 ms
- **Min time**: 8.0 ms
- **Max time**: 22.0 ms
- **Std dev**: 1.4 ms
- **Rounds**: 117

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-belgovia-ssh
- Label: CGM Belgovia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 560
- Large: False
- Expected Results: 24
- Steps: {'load': 0.001, 'compile': 0.004, 'validate': 0.003923076923076923}
- Peak Memory Mb: None
- Results: 24
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Britheim-Ssh]

- **Mean time**: 7.9 ms
- **Min time**: 7.6 ms
- **Max time**: 21.0 ms
- **Std dev**: 1.2 ms
- **Rounds**: 127

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-britheim-ssh
- Label: CGM Britheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 183
- Large: False
- Expected Results: 10
- Steps: {'load': 0.0, 'compile': 0.004007874015748031, 'validate': 0.0033700787401574803}
- Peak Memory Mb: None
- Results: 10
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Espheim-Ssh]

- **Mean time**: 29.7 ms
- **Min time**: 27.7 ms
- **Max time**: 47.4 ms
- **Std dev**: 3.3 ms
- **Rounds**: 33

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-espheim-ssh
- Label: CGM Espheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 14717
- Large: False
- Expected Results: 326
- Steps: {'load': 0.017272727272727273, 'compile': 0.003787878787878788, 'validate': 0.008727272727272728}
- Peak Memory Mb: None
- Results: 326
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Galia-Ssh]

- **Mean time**: 8.2 ms
- **Min time**: 7.7 ms
- **Max time**: 23.4 ms
- **Std dev**: 1.4 ms
- **Rounds**: 133

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-galia-ssh
- Label: CGM Galia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 417
- Large: False
- Expected Results: 15
- Steps: {'load': 0.001, 'compile': 0.004037593984962406, 'validate': 0.003360902255639098}
- Peak Memory Mb: None
- Results: 15
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Espheim-Svedala-Ssh]

- **Mean time**: 7.5 ms
- **Min time**: 7.2 ms
- **Max time**: 20.9 ms
- **Std dev**: 1.2 ms
- **Rounds**: 134

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-hvdc-espheim-svedala-ssh
- Label: CGM HVDC Espheim-Svedala SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 147
- Large: False
- Expected Results: 9
- Steps: {'load': 0.0, 'compile': 0.004, 'validate': 0.0031044776119402984}
- Peak Memory Mb: None
- Results: 9
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Hvdc-Nordheim-Galia-Ssh]

- **Mean time**: 7.8 ms
- **Min time**: 7.5 ms
- **Max time**: 20.0 ms
- **Std dev**: 1.1 ms
- **Rounds**: 130

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-hvdc-nordheim-galia-ssh
- Label: CGM HVDC Nordheim-Galia SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 239
- Large: False
- Expected Results: 14
- Steps: {'load': 0.0, 'compile': 0.0040846153846153845, 'validate': 0.0030692307692307694}
- Peak Memory Mb: None
- Results: 14
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Sv]

- **Mean time**: 93.5 ms
- **Min time**: 90.4 ms
- **Max time**: 105.1 ms
- **Std dev**: 4.1 ms
- **Rounds**: 11

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-sv
- Label: CGM SV
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 43989
- Large: False
- Expected Results: 0
- Steps: {'load': 0.06118181818181818, 'compile': 0.0030909090909090908, 'validate': 0.029363636363636363}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Tp]

- **Mean time**: 46.6 ms
- **Min time**: 44.1 ms
- **Max time**: 59.4 ms
- **Std dev**: 3.1 ms
- **Rounds**: 22

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-tp
- Label: CGM TP
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 21687
- Large: False
- Expected Results: 0
- Steps: {'load': 0.02759090909090909, 'compile': 0.0010454545454545454, 'validate': 0.017454545454545455}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Nordheim-Ssh]

- **Mean time**: 7.3 ms
- **Min time**: 6.8 ms
- **Max time**: 20.7 ms
- **Std dev**: 1.1 ms
- **Rounds**: 150

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-nordheim-ssh
- Label: CGM Nordheim SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 42
- Large: False
- Expected Results: 0
- Steps: {'load': 0.0, 'compile': 0.004013333333333333, 'validate': 0.0030933333333333334}
- Peak Memory Mb: None
- Results: 0
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm-Svedala-Ssh]

- **Mean time**: 31.5 ms
- **Min time**: 29.3 ms
- **Max time**: 47.7 ms
- **Std dev**: 3.3 ms
- **Rounds**: 30

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm-svedala-ssh
- Label: CGM Svedala SSH
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 15900
- Large: False
- Expected Results: 279
- Steps: {'load': 0.018566666666666665, 'compile': 0.004433333333333333, 'validate': 0.008766666666666666}
- Peak Memory Mb: None
- Results: 279
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []

### Validation[Relicapgrid-Cgm]

- **Mean time**: 940.3 ms
- **Min time**: 863.4 ms
- **Max time**: 1.02 s
- **Std dev**: 68.6 ms
- **Rounds**: 5

**Metrics**:
- Tool Type: validation
- Library: topbraid
- Dataset: relicapgrid
- Entry: cgm
- Label: CGM, whole model
- Display Name: TopBraid SHACL
- Color: #17becf
- Tags: ['validator', 'java']
- Library Version: 1.5.0
- Cgmes Version: 3.0
- Input: N-Quads
- Note: uses one CPU core
- Triples: 178320
- Large: True
- Expected Results: 4496
- Steps: {'load': 0.257, 'compile': 0.007, 'validate': 0.6756}
- Peak Memory Mb: 777.0
- Results: 4496
- Missing Results: 0
- Extra Results: 0
- Skipped Rules: 0
- Differences: []
