# Benchmark Comparison Report

## Environment

- **CPU**: AMD Ryzen AI 9 HX 370 w/ Radeon 890M
- **Cores**: 24
- **Python**: 3.14.11
- **System**: Linux 7.3.8-300.fc45.x86_64

## Performance Comparison

### Load Performance

| Library | Load Time (mean) | Memory (MB) | Peak Memory (MB) | Elements | Notes |
|---------|------------------|-------------|------------------|----------|-------|
| CIM-Graph (Realgrid) | 18.72 s | 590.5 | 590.5 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| CIM-Graph (Svedala) | 638.2 ms | 61.3 | 61.3 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| cimoxide (Realgrid) | 353.9 ms | 201.5 | 285.2 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| cimoxide (Svedala) | 26.4 ms | 23.6 | 25.9 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| fastrdf (maplib) (Realgrid) | 360.0 ms | 174.0 | 476.6 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| fastrdf (maplib) (Svedala) | 88.9 ms | 81.1 | 81.1 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| GMSS CIM (Realgrid) | 15.71 s | 2766.7 | 2766.7 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| GMSS CIM (Svedala) | 1.30 s | 275.1 | 275.1 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| GraphDB (Realgrid) | 4.98 s | 1291.9 | 1291.9 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| GraphDB (Svedala) | 474.8 ms | 777.2 | 777.2 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| Apache Jena (Realgrid) | 1.46 s | 811.5 | 811.5 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| Apache Jena (Svedala) | 118.5 ms | 210.4 | 210.4 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| libcimpp (Realgrid) | 3.00 s | 132.9 | 132.9 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| libcimpp (Svedala) | 96.1 ms | 11.2 | 11.2 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| OpenCGMES (Realgrid) | 1.27 s | 850.2 | 850.2 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| OpenCGMES (Svedala) | 91.4 ms | 206.7 | 206.7 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| PowSyBL CGMES (Realgrid) | 1.69 s | 782.7 | 782.7 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| PowSyBL CGMES (Svedala) | 190.0 ms | 247.1 | 247.1 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| PyPowSyBl (Realgrid) | 2.92 s | 1204.6 | 1204.6 | 7561 lines, 1347 gen, 6687 loads, 4791 subs | Dataset: 86.5 MB |
| PyPowSyBl (Svedala) | 302.0 ms | 192.2 | 192.2 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| Eclipse RDF4J (Realgrid) | 1.70 s | 771.0 | 771.0 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| Eclipse RDF4J (Svedala) | 185.2 ms | 230.0 | 230.0 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| RDFlib (Realgrid) | 19.57 s | 399.8 | 399.8 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| RDFlib (Svedala) | 1.58 s | 52.2 | 52.2 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| rudof (Realgrid) | 3.48 s | 1146.5 | 1255.9 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| rudof (Svedala) | 218.3 ms | 110.3 | 110.3 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| triplets (Realgrid) | 92.6 ms | 203.5 | 282.6 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| triplets (Svedala) | 8.4 ms | 40.9 | 40.9 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| VeraGrid (Realgrid) | 17.63 s | 293.7 | 293.7 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| VeraGrid (Svedala) | 667.4 ms | 25.6 | 25.6 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |

### Query Performance

| Query Type | CIM-Graph (Realgrid) | CIM-Graph (Svedala) | cimoxide (Realgrid) | cimoxide (Svedala) | fastrdf (maplib) (Realgrid) | fastrdf (maplib) (Svedala) | GMSS CIM (Realgrid) | GMSS CIM (Svedala) | GraphDB (Realgrid) | GraphDB (Svedala) | Apache Jena (Realgrid) | Apache Jena (Svedala) | libcimpp (Realgrid) | libcimpp (Svedala) | OpenCGMES (Realgrid) | OpenCGMES (Svedala) | PowSyBL CGMES (Realgrid) | PowSyBL CGMES (Svedala) | PyPowSyBl (Realgrid) | PyPowSyBl (Svedala) | Eclipse RDF4J (Realgrid) | Eclipse RDF4J (Svedala) | RDFlib (Realgrid) | RDFlib (Svedala) | rudof (Realgrid) | rudof (Svedala) | triplets (Realgrid) | triplets (Svedala) | VeraGrid (Realgrid) | VeraGrid (Svedala) |
|------------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_generators | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 18.5 ms | 8.1 ms | 59.6 ms | 2.5 ms | 64.1 ms | 5.7 ms | 34.8 ms | 2.7 ms | 4.8 ms | 265.8 μs | 30.9 ms | 2.5 ms | 19.9 ms | 2.6 ms | 2.3 ms | 243.5 μs | 12.2 ms | 2.4 ms | 5.48 s | 5.9 ms | 5.90 s | 16.6 ms | 7.0 ms | 1.6 ms | 9.3 μs | 0.5 μs |
| get_lines | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 26.9 ms | 4.5 ms | N/A | 2.45 s | 261.7 ms | 6.0 ms | 185.2 ms | 4.3 ms | 4.6 ms | 267.0 μs | 213.0 ms | 7.7 ms | 252.7 ms | 5.6 ms | 28.4 ms | 412.8 μs | 64.2 ms | 3.3 ms | 420.6 ms | 9.1 ms | 224.95 s | 45.6 ms | 10.5 ms | 4.1 ms | 51.1 μs | 0.9 μs |
| get_loads | 0.4 μs | 0.4 μs | 0.5 μs | 0.5 μs | 26.5 ms | 16.7 ms | 1.09 s | 33.3 ms | 115.1 ms | 908.6 μs | 101.1 ms | 690.1 μs | 4.9 ms | 262.3 μs | 110.5 ms | 818.5 μs | 40.9 ms | 539.9 μs | 16.7 ms | 168.7 μs | 33.4 ms | 614.8 μs | 703.6 ms | 15.0 ms | 223.0 ms | 776.9 μs | 10.3 ms | 2.0 ms | 44.9 μs | 1.0 μs |
| get_substations | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 9.0 ms | 2.7 ms | 92.9 ms | 697.8 μs | 55.3 ms | 1.2 ms | 31.2 ms | 957.9 μs | 4.9 ms | 264.8 μs | 36.6 ms | 1.0 ms | 14.7 ms | 480.8 μs | 3.2 ms | 108.2 μs | 23.6 ms | 636.3 μs | 21.54 s | 19.2 ms | 26.22 s | 24.5 ms | 6.0 ms | 1.2 ms | 31.5 μs | 0.6 μs |

## SHACL Validation: One-off, Service and More Cores

All engines run on the same cores of 3.3 GHz, each with the fastest documented setting that needs no preparation. cimoxide, fastrdf (maplib), triplets read CIM XML, the others N-Quads. Writing N-Quads from CIM XML is not in any time, with triplets it takes at least 0.1 s for Svedala, whole model and 0.5 s for RealGrid EQ. Missing or extra: compared with the expected results. Apache Jena SHACL: uses one CPU core. CimPal: Jena's engine on all CPU cores. Eclipse RDF4J: reports equal results once. GraphDB: reports equal results once, the free license uses one CPU core. TopBraid SHACL: uses one CPU core. cimoxide: runs its own version of most rules, and only the SPARQL rules of the shapes. On whole models it leaves out, by choice, a rule with a known error that gives almost all results here.

### One-off: a new process validates one model

From the start of the process to the results, with 2 cores: start of Python or Java, load the data, load the rules, validate. For a user who checks a model now and then. The files are already in memory, and the engine has run once before in its container.

| Engine | Svedala, whole model | CGM, whole model | RealGrid, whole model |
|--------|---|---|---|
| cimoxide | 0.96 s (2,195 missing) | 1.54 s (4,473 missing, 8 extra) | – |
| triplets | 1.63 s | 1.85 s (2 extra) | 1.39 s |
| fastrdf (maplib) | 2.59 s | 1.65 s | 3.33 s |
| TopBraid SHACL | 5.44 s | 4.78 s | 8.62 s |
| Apache Jena SHACL | 6.20 s | 4.44 s (1 missing) | 5.14 s |
| CimPal | 6.23 s | 4.57 s (1 missing) | 5.13 s |
| Eclipse RDF4J | 7.21 s | 4.65 s | 8.50 s |
| GraphDB | 12.94 s | 10.57 s (1 missing) | 17.29 s |
| rudof | 29.52 s (4 missing) | 2.11 s (23 missing) | 14.98 s |
| pySHACL | – | 98.22 s | 120.54 s |

### Service: a running process gets a new model

The process has validated other grids with the same rules, and never this one. 2 cores. Load the data, validate, and load the rules if the engine cannot keep them. For a central system that gets models all day.

| Engine | Svedala, whole model | Espheim, whole model |
|--------|---|---|
| cimoxide | 0.65 s (2,195 missing) | 0.62 s (2,085 missing) |
| CimPal | 0.66 s | 0.64 s |
| triplets | 1.04 s | 0.94 s |
| Apache Jena SHACL | 1.08 s | 1.03 s |
| TopBraid SHACL | 1.28 s | 1.22 s |
| Eclipse RDF4J | 1.32 s | 1.25 s (1 missing) |
| fastrdf (maplib) | 2.44 s | 2.40 s |
| GraphDB | 3.03 s | 3.11 s (1 missing) |
| rudof | 28.62 s (4 missing) | 25.20 s (7 missing) |
| pySHACL | – | – |

### More cores: Svedala, whole model

The service of the table above. An engine that uses one core (see the notes) has a gain only by chance.

![More cores: Svedala, whole model](graphs/validation_scaling_svedala_whole_model.svg)

| Engine | 2 cores | 4 cores | 8 cores | Gain |
|--------|---|---|---|---|
| cimoxide | 0.65 s (2,195 missing) | 0.63 s (2,195 missing) | 0.63 s (2,195 missing) | 1.0 × |
| CimPal | 0.66 s | 0.47 s | 0.40 s | 1.6 × |
| triplets | 1.04 s | 0.87 s | 0.85 s | 1.2 × |
| Apache Jena SHACL | 1.08 s | 1.08 s | 1.06 s | 1.0 × |
| TopBraid SHACL | 1.28 s | 1.27 s | 1.25 s | 1.0 × |
| Eclipse RDF4J | 1.32 s | 0.87 s | 0.83 s | 1.6 × |
| fastrdf (maplib) | 2.44 s | 2.20 s | 2.20 s | 1.1 × |
| GraphDB | 3.03 s | 2.96 s | 2.99 s | 1.0 × |
| rudof | 28.62 s (4 missing) | 23.49 s (4 missing) | 23.04 s (4 missing) | 1.2 × |
| pySHACL | – | – | – | – |

### More cores: RealGrid EQ

A large file with simple rules. No other grid here has its rules, so the process gets the same file again and again.

![More cores: RealGrid EQ](graphs/validation_scaling_realgrid_eq.svg)

| Engine | 2 cores | 4 cores | 8 cores | Gain |
|--------|---|---|---|---|
| CimPal | 1.90 s | 1.54 s | 1.37 s | 1.4 × |
| Apache Jena SHACL | 2.39 s | 2.25 s | 2.21 s | 1.1 × |
| Eclipse RDF4J | 3.30 s (5 missing) | 2.66 s (5 missing) | 2.41 s (5 missing) | 1.4 × |
| triplets | 3.60 s | 2.94 s | 2.79 s | 1.3 × |
| fastrdf (maplib) | 4.23 s | 3.30 s | 3.30 s | 1.3 × |
| TopBraid SHACL | 5.21 s | 4.99 s | 4.69 s | 1.1 × |
| GraphDB | 9.36 s (5 missing) | 8.57 s (5 missing) | 8.57 s (5 missing) | 1.1 × |
| rudof | 14.66 s | 11.77 s | 12.76 s | 1.1 × |
| cimoxide | – | – | – | – |
| pySHACL | – | – | – | – |

### Where the time goes

| Scenario | Model | Engine | Start | Load | Rules | Validate | Total | Range | Memory (MB) | Results |
|---|---|---|---|---|---|---|---|---|---|---|
| one-off, 2 cores | Svedala, whole model | cimoxide | 0.05 s | – | – | 0.91 s | 0.96 s | 0.95 to 1.00 s | 146 | 2,195 missing |
| one-off, 2 cores | Svedala, whole model | triplets | 0.33 s | 0.03 s | 0.14 s | 1.12 s | 1.63 s | 1.59 to 1.65 s | 533 | all 2,215, skips 6 rules |
| one-off, 2 cores | Svedala, whole model | fastrdf (maplib) | 0.10 s | 0.14 s | 0.02 s | 2.33 s | 2.59 s | 2.56 to 2.65 s | 445 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | TopBraid SHACL | 0.22 s | 0.95 s | 0.25 s | 4.02 s | 5.44 s | 5.33 to 5.65 s | 712 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | Apache Jena SHACL | 0.22 s | 0.86 s | 1.57 s | 3.55 s | 6.20 s | 5.84 to 6.33 s | 897 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | CimPal | 0.21 s | 0.83 s | 1.62 s | 3.56 s | 6.23 s | 6.06 to 6.59 s | 940 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | Eclipse RDF4J | 0.24 s | 1.10 s | 0.43 s | 5.43 s | 7.21 s | 7.13 to 7.55 s | 1,096 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | GraphDB | 0.28 s | 3.21 s | 0.43 s | 9.03 s | 12.94 s | 12.54 to 13.62 s | 1,137 | all 2,215 |
| one-off, 2 cores | Svedala, whole model | rudof | 0.06 s | 0.28 s | 0.52 s | 28.64 s | 29.52 s | 28.27 to 29.69 s | 351 | 4 missing |
| one-off, 2 cores | Svedala, whole model | pySHACL | – | – | – | – | – | – | – | more than 5 minutes |
| one-off, 2 cores | CGM, whole model | cimoxide | 0.05 s | – | – | 1.48 s | 1.54 s | 1.52 to 1.56 s | 192 | 4,473 missing, 8 extra |
| one-off, 2 cores | CGM, whole model | fastrdf (maplib) | 0.10 s | 0.30 s | 0.01 s | 1.24 s | 1.65 s | 1.63 to 1.66 s | 318 | all 4,496 |
| one-off, 2 cores | CGM, whole model | triplets | 0.33 s | 0.04 s | 0.07 s | 1.40 s | 1.85 s | 1.76 to 1.86 s | 659 | 2 extra, skips 6 rules |
| one-off, 2 cores | CGM, whole model | rudof | 0.06 s | 0.59 s | 0.08 s | 1.37 s | 2.11 s | 2.10 to 2.12 s | 559 | 23 missing |
| one-off, 2 cores | CGM, whole model | Apache Jena SHACL | 0.22 s | 1.09 s | 0.78 s | 2.35 s | 4.44 s | 4.12 to 4.73 s | 730 | 1 missing |
| one-off, 2 cores | CGM, whole model | CimPal | 0.22 s | 1.00 s | 0.74 s | 2.61 s | 4.57 s | 4.56 to 4.75 s | 735 | 1 missing |
| one-off, 2 cores | CGM, whole model | Eclipse RDF4J | 0.23 s | 1.47 s | 0.15 s | 2.79 s | 4.65 s | 4.59 to 4.98 s | 749 | all 4,496 |
| one-off, 2 cores | CGM, whole model | TopBraid SHACL | 0.22 s | 1.25 s | 0.13 s | 3.18 s | 4.78 s | 4.69 to 5.00 s | 724 | all 4,496 |
| one-off, 2 cores | CGM, whole model | GraphDB | 0.28 s | 4.25 s | 0.18 s | 5.87 s | 10.57 s | 9.93 to 10.69 s | 1,134 | 1 missing |
| one-off, 2 cores | CGM, whole model | pySHACL | 0.15 s | 2.76 s | 0.07 s | 95.24 s | 98.22 s | 96.14 to 98.22 s | 356 | all 4,496 |
| one-off, 2 cores | RealGrid, whole model | triplets | 0.34 s | 0.17 s | 0.11 s | 0.78 s | 1.39 s | 1.38 to 1.41 s | 782 | none expected, skips 6 rules |
| one-off, 2 cores | RealGrid, whole model | fastrdf (maplib) | 0.10 s | 1.12 s | 0.01 s | 2.09 s | 3.33 s | 3.32 to 3.36 s | 399 | none expected |
| one-off, 2 cores | RealGrid, whole model | CimPal | 0.22 s | 2.48 s | 0.35 s | 2.08 s | 5.13 s | 4.67 to 5.90 s | 1,552 | none expected |
| one-off, 2 cores | RealGrid, whole model | Apache Jena SHACL | 0.22 s | 2.53 s | 0.33 s | 2.06 s | 5.14 s | 5.04 to 5.57 s | 1,394 | none expected |
| one-off, 2 cores | RealGrid, whole model | Eclipse RDF4J | 0.23 s | 3.86 s | 0.66 s | 3.76 s | 8.50 s | 8.15 to 8.53 s | 1,487 | none expected |
| one-off, 2 cores | RealGrid, whole model | TopBraid SHACL | 0.21 s | 3.40 s | 0.21 s | 4.79 s | 8.62 s | 8.48 to 8.85 s | 1,513 | none expected |
| one-off, 2 cores | RealGrid, whole model | rudof | 0.07 s | 4.32 s | 0.37 s | 10.23 s | 14.98 s | 14.92 to 15.01 s | 2,955 | none expected |
| one-off, 2 cores | RealGrid, whole model | GraphDB | 0.26 s | 9.99 s | 0.39 s | 6.65 s | 17.29 s | 17.14 to 17.51 s | 1,479 | none expected |
| one-off, 2 cores | RealGrid, whole model | pySHACL | 0.15 s | 19.25 s | 0.18 s | 100.97 s | 120.54 s | 120.43 to 120.54 s | 1,402 | none expected |
| one-off, 2 cores | RealGrid, whole model | cimoxide | – | – | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| service, 2 cores | Svedala, whole model | cimoxide | – | – | – | 0.65 s | 0.65 s | 0.64 to 0.67 s | – | 2,195 missing |
| service, 2 cores | Svedala, whole model | CimPal | – | 0.16 s | – | 0.50 s | 0.66 s | 0.65 to 0.66 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | triplets | – | 0.01 s | – | 1.02 s | 1.04 s | 1.03 to 1.05 s | – | all 2,215, skips 6 rules |
| service, 2 cores | Svedala, whole model | Apache Jena SHACL | – | 0.15 s | – | 0.93 s | 1.08 s | 1.08 to 1.08 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | TopBraid SHACL | – | 0.18 s | – | 1.11 s | 1.28 s | 1.24 to 1.41 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | Eclipse RDF4J | – | 0.20 s | 0.09 s | 1.04 s | 1.32 s | 1.29 to 1.36 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | fastrdf (maplib) | – | 0.13 s | 0.02 s | 2.29 s | 2.44 s | 2.41 to 2.46 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | GraphDB | – | 0.63 s | – | 2.40 s | 3.03 s | 2.99 to 3.04 s | – | all 2,215 |
| service, 2 cores | Svedala, whole model | rudof | – | 0.27 s | – | 28.35 s | 28.62 s | 28.62 to 28.64 s | – | 4 missing |
| service, 2 cores | Svedala, whole model | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 5 minutes |
| service, 2 cores | Espheim, whole model | cimoxide | – | – | – | 0.62 s | 0.62 s | 0.61 to 0.63 s | – | 2,085 missing |
| service, 2 cores | Espheim, whole model | CimPal | – | 0.14 s | – | 0.50 s | 0.64 s | 0.63 to 0.64 s | – | all 2,106 |
| service, 2 cores | Espheim, whole model | triplets | – | 0.01 s | – | 0.93 s | 0.94 s | 0.92 to 0.94 s | – | all 2,106, skips 6 rules |
| service, 2 cores | Espheim, whole model | Apache Jena SHACL | – | 0.15 s | – | 0.88 s | 1.03 s | 1.02 to 1.04 s | – | all 2,106 |
| service, 2 cores | Espheim, whole model | TopBraid SHACL | – | 0.17 s | – | 1.05 s | 1.22 s | 1.18 to 1.30 s | – | all 2,106 |
| service, 2 cores | Espheim, whole model | Eclipse RDF4J | – | 0.19 s | 0.09 s | 0.98 s | 1.25 s | 1.11 to 1.27 s | – | 1 missing |
| service, 2 cores | Espheim, whole model | fastrdf (maplib) | – | 0.14 s | 0.02 s | 2.25 s | 2.40 s | 2.38 to 2.45 s | – | all 2,106 |
| service, 2 cores | Espheim, whole model | GraphDB | – | 0.85 s | – | 2.25 s | 3.11 s | 3.10 to 3.17 s | – | 1 missing |
| service, 2 cores | Espheim, whole model | rudof | – | 0.28 s | – | 24.91 s | 25.20 s | 25.20 to 25.38 s | – | 7 missing |
| service, 2 cores | Espheim, whole model | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 5 minutes |
| scaling, 2 cores | RealGrid EQ | CimPal | – | 1.10 s | – | 0.79 s | 1.90 s | 1.77 to 2.11 s | – | all 31 |
| scaling, 2 cores | RealGrid EQ | Apache Jena SHACL | – | 1.24 s | – | 1.15 s | 2.39 s | 2.28 to 2.59 s | – | all 31 |
| scaling, 2 cores | RealGrid EQ | Eclipse RDF4J | – | 2.40 s | 0.06 s | 0.85 s | 3.30 s | 3.26 to 3.60 s | – | 5 missing |
| scaling, 2 cores | RealGrid EQ | triplets | – | 0.11 s | – | 3.49 s | 3.60 s | 3.56 to 3.62 s | – | all 31, skips 3 rules |
| scaling, 2 cores | RealGrid EQ | fastrdf (maplib) | – | 0.88 s | 0.01 s | 3.35 s | 4.23 s | 4.11 to 4.46 s | – | all 31 |
| scaling, 2 cores | RealGrid EQ | TopBraid SHACL | – | 1.88 s | – | 3.33 s | 5.21 s | 5.15 to 5.29 s | – | all 31 |
| scaling, 2 cores | RealGrid EQ | GraphDB | – | 4.99 s | 0.13 s | 4.24 s | 9.36 s | 9.23 to 9.57 s | – | 5 missing |
| scaling, 2 cores | RealGrid EQ | rudof | – | 3.59 s | – | 11.07 s | 14.66 s | 14.52 to 14.86 s | – | all 31 |
| scaling, 2 cores | RealGrid EQ | cimoxide | – | – | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| scaling, 2 cores | RealGrid EQ | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 2 minutes |
| scaling, 4 cores | Svedala, whole model | CimPal | – | 0.15 s | – | 0.32 s | 0.47 s | 0.47 to 0.48 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | cimoxide | – | – | – | 0.63 s | 0.63 s | 0.62 to 0.64 s | – | 2,195 missing |
| scaling, 4 cores | Svedala, whole model | triplets | – | 0.01 s | – | 0.86 s | 0.87 s | 0.85 to 0.90 s | – | all 2,215, skips 6 rules |
| scaling, 4 cores | Svedala, whole model | Eclipse RDF4J | – | 0.20 s | 0.08 s | 0.59 s | 0.87 s | 0.81 to 0.96 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | Apache Jena SHACL | – | 0.15 s | – | 0.92 s | 1.08 s | 1.07 to 1.08 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | TopBraid SHACL | – | 0.17 s | – | 1.10 s | 1.27 s | 1.25 to 1.28 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | fastrdf (maplib) | – | 0.11 s | 0.01 s | 2.09 s | 2.20 s | 2.17 to 2.21 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | GraphDB | – | 0.56 s | – | 2.41 s | 2.96 s | 2.94 to 3.02 s | – | all 2,215 |
| scaling, 4 cores | Svedala, whole model | rudof | – | 0.26 s | – | 23.22 s | 23.49 s | 22.91 to 23.57 s | – | 4 missing |
| scaling, 4 cores | Svedala, whole model | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 5 minutes |
| scaling, 4 cores | RealGrid EQ | CimPal | – | 1.12 s | – | 0.42 s | 1.54 s | 1.48 to 1.56 s | – | all 31 |
| scaling, 4 cores | RealGrid EQ | Apache Jena SHACL | – | 1.24 s | – | 1.01 s | 2.25 s | 2.18 to 2.40 s | – | all 31 |
| scaling, 4 cores | RealGrid EQ | Eclipse RDF4J | – | 2.22 s | 0.06 s | 0.37 s | 2.66 s | 2.50 to 3.29 s | – | 5 missing |
| scaling, 4 cores | RealGrid EQ | triplets | – | 0.11 s | – | 2.83 s | 2.94 s | 2.82 to 3.11 s | – | all 31, skips 3 rules |
| scaling, 4 cores | RealGrid EQ | fastrdf (maplib) | – | 0.51 s | 0.01 s | 2.78 s | 3.30 s | 3.22 to 3.36 s | – | all 31 |
| scaling, 4 cores | RealGrid EQ | TopBraid SHACL | – | 1.77 s | – | 3.22 s | 4.99 s | 4.69 to 5.22 s | – | all 31 |
| scaling, 4 cores | RealGrid EQ | GraphDB | – | 4.84 s | 0.13 s | 3.60 s | 8.57 s | 8.49 to 8.75 s | – | 5 missing |
| scaling, 4 cores | RealGrid EQ | rudof | – | 3.59 s | – | 8.18 s | 11.77 s | 11.68 to 11.89 s | – | all 31 |
| scaling, 4 cores | RealGrid EQ | cimoxide | – | – | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| scaling, 4 cores | RealGrid EQ | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 2 minutes |
| scaling, 8 cores | Svedala, whole model | CimPal | – | 0.16 s | – | 0.24 s | 0.40 s | 0.37 to 0.53 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | cimoxide | – | – | – | 0.63 s | 0.63 s | 0.63 to 0.63 s | – | 2,195 missing |
| scaling, 8 cores | Svedala, whole model | Eclipse RDF4J | – | 0.20 s | 0.08 s | 0.54 s | 0.83 s | 0.80 to 0.83 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | triplets | – | 0.01 s | – | 0.84 s | 0.85 s | 0.83 to 0.85 s | – | all 2,215, skips 6 rules |
| scaling, 8 cores | Svedala, whole model | Apache Jena SHACL | – | 0.16 s | – | 0.90 s | 1.06 s | 1.04 to 1.08 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | TopBraid SHACL | – | 0.18 s | – | 1.08 s | 1.25 s | 1.25 to 1.26 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | fastrdf (maplib) | – | 0.10 s | 0.01 s | 2.08 s | 2.20 s | 2.15 to 2.21 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | GraphDB | – | 0.58 s | – | 2.41 s | 2.99 s | 2.94 to 2.99 s | – | all 2,215 |
| scaling, 8 cores | Svedala, whole model | rudof | – | 0.27 s | – | 22.78 s | 23.04 s | 22.32 to 23.50 s | – | 4 missing |
| scaling, 8 cores | Svedala, whole model | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 5 minutes |
| scaling, 8 cores | RealGrid EQ | CimPal | – | 1.11 s | – | 0.26 s | 1.37 s | 1.32 to 1.38 s | – | all 31 |
| scaling, 8 cores | RealGrid EQ | Apache Jena SHACL | – | 1.17 s | – | 1.04 s | 2.21 s | 2.04 to 2.41 s | – | all 31 |
| scaling, 8 cores | RealGrid EQ | Eclipse RDF4J | – | 2.07 s | 0.06 s | 0.28 s | 2.41 s | 2.37 to 2.57 s | – | 5 missing |
| scaling, 8 cores | RealGrid EQ | triplets | – | 0.11 s | – | 2.67 s | 2.79 s | 2.76 to 2.80 s | – | all 31, skips 3 rules |
| scaling, 8 cores | RealGrid EQ | fastrdf (maplib) | – | 0.45 s | 0.01 s | 2.85 s | 3.30 s | 2.97 to 3.36 s | – | all 31 |
| scaling, 8 cores | RealGrid EQ | TopBraid SHACL | – | 1.68 s | – | 3.01 s | 4.69 s | 4.33 to 5.20 s | – | all 31 |
| scaling, 8 cores | RealGrid EQ | GraphDB | – | 4.74 s | 0.13 s | 3.71 s | 8.57 s | 8.41 to 8.68 s | – | 5 missing |
| scaling, 8 cores | RealGrid EQ | rudof | – | 3.61 s | – | 9.14 s | 12.76 s | 12.69 to 12.91 s | – | all 31 |
| scaling, 8 cores | RealGrid EQ | cimoxide | – | – | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| scaling, 8 cores | RealGrid EQ | pySHACL | – | – | – | – | – | – | – | not run, one-off: more than 2 minutes |

## SHACL Validation

Total: load the data, load the shapes, validate. Input: CIM XML for cimoxide, fastrdf (maplib), triplets. For the others N-Quads that triplets wrote before. A step without a time (–) is part of Validate. An entry where no results are expected shows how fast an engine is, but not that it is correct. Apache Jena SHACL: uses one CPU core. CimPal: Jena's engine on all CPU cores. Eclipse RDF4J: reports equal results once. GraphDB: reports equal results once, the free license uses one CPU core. TopBraid SHACL: uses one CPU core. cimoxide: runs its own version of most rules, and only the SPARQL rules of the shapes. Compare times only between engines with the expected results.

### Load the data, load the shapes, validate

From the files to the results. The start of Java or Python is not included.

| Engine | RealGrid, whole model | RealGrid EQ | CGM, whole model | Svedala, whole model | Espheim, whole model | Entries with the expected results |
|--------|---|---|---|---|---|---|
| triplets | 0.53 s | 2.23 s | 0.94 s * | 0.85 s | 0.80 s | 62 of 64 |
| CimPal | 1.28 s | 1.20 s | 0.49 s * | 0.69 s | 0.71 s | 58 of 64 |
| Apache Jena SHACL | 2.01 s | 1.74 s | 0.69 s * | 1.15 s | 1.14 s | 58 of 64 |
| Eclipse RDF4J | 2.23 s | 1.85 s * | 0.49 s | 0.56 s | 0.57 s * | 62 of 64 |
| fastrdf (maplib) | 2.66 s | 3.35 s | 2.04 s | 3.31 s | 2.97 s | 63 of 64 |
| TopBraid SHACL | 4.25 s | 3.58 s | 0.94 s | 0.93 s | 0.91 s | 64 of 64 |
| GraphDB | 7.79 s | 6.14 s * | 2.15 s * | 2.37 s | 2.28 s * | 56 of 64 |
| rudof | 9.90 s | 10.40 s | 1.14 s * | 16.28 s * | 13.33 s * | 55 of 64 |
| pySHACL | 89.05 s | 137.42 s | 66.02 s | – | – | 62 of 64 |
| cimoxide | – | – | 0.86 s * | 0.46 s * | 0.44 s * | 35 of 59 |

\* Not exactly the expected results.

### Without loading the data

For data that is already in the engine. The shapes are in both tables, because some engines process them only while they validate. An engine that loads and validates in one call has no time here.

| Engine | RealGrid, whole model | RealGrid EQ | CGM, whole model | Svedala, whole model | Espheim, whole model | Entries with the expected results |
|--------|---|---|---|---|---|---|
| CimPal | 0.20 s | 0.27 s | 0.27 s * | 0.59 s | 0.61 s | 58 of 64 |
| Eclipse RDF4J | 0.39 s | 0.35 s * | 0.20 s | 0.42 s | 0.44 s * | 62 of 64 |
| triplets | 0.43 s | 2.14 s | 0.91 s * | 0.82 s | 0.78 s | 62 of 64 |
| Apache Jena SHACL | 0.89 s | 0.89 s | 0.48 s * | 1.05 s | 1.04 s | 58 of 64 |
| fastrdf (maplib) | 2.31 s | 3.12 s | 1.82 s | 3.21 s | 2.87 s | 63 of 64 |
| TopBraid SHACL | 2.60 s | 2.28 s | 0.68 s | 0.82 s | 0.80 s | 64 of 64 |
| GraphDB | 3.15 s | 2.78 s * | 1.22 s * | 2.00 s | 1.90 s * | 56 of 64 |
| rudof | 6.86 s | 7.99 s | 0.73 s * | 16.09 s * | 13.15 s * | 55 of 64 |
| pySHACL | 72.51 s | 119.86 s | 64.16 s | – | – | 62 of 64 |
| cimoxide | – | – | – | – | – | 35 of 59 |

\* Not exactly the expected results.

### All steps

| Entry | Engine | Total | Load | Shapes | Validate | Peak Memory (MB) | Results |
|-------|--------|-------|------|--------|----------|------------------|---------|
| RealGrid, whole model (1,080,282 triples) | triplets | 531.9 ms | 101.0 ms | 46.6 ms | 384.6 ms | 777.4 | none expected, skips 6 rules |
| RealGrid, whole model (1,080,282 triples) | CimPal | 1.28 s | 1.08 s | 28.4 ms | 171.6 ms | 1175.7 | none expected |
| RealGrid, whole model (1,080,282 triples) | Apache Jena SHACL | 2.01 s | 1.12 s | 27.6 ms | 862.2 ms | 1215.5 | none expected |
| RealGrid, whole model (1,080,282 triples) | Eclipse RDF4J | 2.23 s | 1.84 s | 47.4 ms | 344.0 ms | 1184.6 | none expected |
| RealGrid, whole model (1,080,282 triples) | fastrdf (maplib) | 2.66 s | 345.8 ms | 6.0 ms | 2.30 s | 496.1 | none expected |
| RealGrid, whole model (1,080,282 triples) | TopBraid SHACL | 4.25 s | 1.65 s | 22.2 ms | 2.58 s | 1357.8 | none expected |
| RealGrid, whole model (1,080,282 triples) | GraphDB | 7.79 s | 4.64 s | 103.2 ms | 3.05 s | 1491.7 | none expected |
| RealGrid, whole model (1,080,282 triples) | rudof | 9.90 s | 3.05 s | 305.8 ms | 6.55 s | 3652.9 | none expected |
| RealGrid, whole model (1,080,282 triples) | pySHACL | 89.05 s | 16.55 s | 123.0 ms | 72.38 s | 1362.1 | none expected |
| RealGrid, whole model (1,080,282 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| RealGrid EQ (892,139 triples) | CimPal | 1.20 s | 932.4 ms | 43.4 ms | 227.0 ms | 1098.8 | all 31 |
| RealGrid EQ (892,139 triples) | Apache Jena SHACL | 1.74 s | 848.8 ms | 35.0 ms | 852.2 ms | 1181.5 | all 31 |
| RealGrid EQ (892,139 triples) | Eclipse RDF4J | 1.85 s | 1.50 s | 45.6 ms | 302.0 ms | 1621.4 | 5 missing |
| RealGrid EQ (892,139 triples) | triplets | 2.23 s | 89.0 ms | 44.2 ms | 2.10 s | 1805.3 | all 31, skips 3 rules |
| RealGrid EQ (892,139 triples) | fastrdf (maplib) | 3.35 s | 226.4 ms | 7.8 ms | 3.11 s | 977.8 | all 31 |
| RealGrid EQ (892,139 triples) | TopBraid SHACL | 3.58 s | 1.30 s | 21.6 ms | 2.26 s | 1259.0 | all 31 |
| RealGrid EQ (892,139 triples) | GraphDB | 6.14 s | 3.36 s | 97.8 ms | 2.68 s | 1722.6 | 5 missing |
| RealGrid EQ (892,139 triples) | rudof | 10.40 s | 2.42 s | 365.4 ms | 7.62 s | 2998.5 | all 31 |
| RealGrid EQ (892,139 triples) | pySHACL | 137.42 s | 17.56 s | 113.0 ms | 119.75 s | 1128.6 | all 31 |
| RealGrid EQ (892,139 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| CGM, whole model (178,320 triples) | CimPal | 485.6 ms | 220.2 ms | 78.4 ms | 186.8 ms | 725.5 | 1 missing |
| CGM, whole model (178,320 triples) | Eclipse RDF4J | 494.3 ms | 299.2 ms | 17.0 ms | 178.2 ms | 760.5 | all 4,496 |
| CGM, whole model (178,320 triples) | Apache Jena SHACL | 689.6 ms | 210.4 ms | 73.0 ms | 406.6 ms | 720.6 | 1 missing |
| CGM, whole model (178,320 triples) | cimoxide | 857.4 ms | – | – | 857.2 ms | 159.3 | 4,473 missing, 8 extra |
| CGM, whole model (178,320 triples) | TopBraid SHACL | 940.3 ms | 257.0 ms | 7.0 ms | 675.6 ms | 777.0 | all 4,496 |
| CGM, whole model (178,320 triples) | triplets | 942.2 ms | 32.4 ms | 23.8 ms | 885.8 ms | 603.7 | 2 extra, skips 6 rules |
| CGM, whole model (178,320 triples) | rudof | 1.14 s | 406.0 ms | 63.0 ms | 666.6 ms | 633.9 | 23 missing |
| CGM, whole model (178,320 triples) | fastrdf (maplib) | 2.04 s | 222.6 ms | 7.4 ms | 1.81 s | 400.7 | all 4,496 |
| CGM, whole model (178,320 triples) | GraphDB | 2.15 s | 920.4 ms | 38.8 ms | 1.19 s | 998.0 | 1 missing |
| CGM, whole model (178,320 triples) | pySHACL | 66.02 s | 1.86 s | 48.0 ms | 64.11 s | 293.4 | all 4,496 |
| RealGrid SSH (100,561 triples) | triplets | 120.8 ms | 18.2 ms | 13.4 ms | 89.0 ms | 264.9 | none expected, skips 3 rules |
| RealGrid SSH (100,561 triples) | CimPal | 131.8 ms | 89.8 ms | 5.2 ms | 36.9 ms | 500.8 | none expected |
| RealGrid SSH (100,561 triples) | Apache Jena SHACL | 180.9 ms | 89.6 ms | 5.0 ms | 86.2 ms | 401.9 | none expected |
| RealGrid SSH (100,561 triples) | Eclipse RDF4J | 206.3 ms | 165.4 ms | 7.8 ms | 33.0 ms | 541.9 | none expected |
| RealGrid SSH (100,561 triples) | TopBraid SHACL | 315.1 ms | 113.2 ms | 3.2 ms | 198.2 ms | 386.1 | none expected |
| RealGrid SSH (100,561 triples) | fastrdf (maplib) | 420.2 ms | 40.6 ms | 3.0 ms | 376.4 ms | 275.4 | none expected |
| RealGrid SSH (100,561 triples) | GraphDB | 781.7 ms | 386.0 ms | 18.4 ms | 377.4 ms | 833.2 | none expected |
| RealGrid SSH (100,561 triples) | rudof | 1.11 s | 242.2 ms | 25.0 ms | 847.2 ms | 506.1 | none expected |
| RealGrid SSH (100,561 triples) | pySHACL | 14.30 s | 1.08 s | 21.2 ms | 13.19 s | 143.0 | none expected |
| RealGrid SSH (100,561 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| Svedala, whole model (84,705 triples) | cimoxide | 456.4 ms | – | – | 456.4 ms | 105.2 | 2,195 missing |
| Svedala, whole model (84,705 triples) | Eclipse RDF4J | 555.8 ms | 138.8 ms | 59.6 ms | 357.0 ms | 1285.5 | all 2,215 |
| Svedala, whole model (84,705 triples) | CimPal | 693.8 ms | 102.8 ms | 411.0 ms | 180.0 ms | 899.0 | all 2,215 |
| Svedala, whole model (84,705 triples) | triplets | 845.9 ms | 23.0 ms | 71.2 ms | 750.8 ms | 448.1 | all 2,215, skips 6 rules |
| Svedala, whole model (84,705 triples) | TopBraid SHACL | 931.8 ms | 114.4 ms | 29.4 ms | 788.2 ms | 742.1 | all 2,215 |
| Svedala, whole model (84,705 triples) | Apache Jena SHACL | 1.15 s | 101.0 ms | 382.6 ms | 668.0 ms | 737.6 | all 2,215 |
| Svedala, whole model (84,705 triples) | GraphDB | 2.37 s | 374.8 ms | 130.4 ms | 1.87 s | 1184.5 | all 2,215 |
| Svedala, whole model (84,705 triples) | fastrdf (maplib) | 3.31 s | 99.0 ms | 9.8 ms | 3.20 s | 538.3 | all 2,215 |
| Svedala, whole model (84,705 triples) | rudof | 16.28 s | 191.4 ms | 428.4 ms | 15.66 s | 394.0 | 4 missing |
| Svedala, whole model (84,705 triples) | pySHACL | – | – | – | – | – | more than 15 minutes |
| RealGrid TP (84,274 triples) | triplets | 101.8 ms | 17.1 ms | 9.2 ms | 75.3 ms | 239.7 | none expected, skips 3 rules |
| RealGrid TP (84,274 triples) | CimPal | 113.0 ms | 75.5 ms | 2.0 ms | 35.0 ms | 543.7 | none expected |
| RealGrid TP (84,274 triples) | Eclipse RDF4J | 138.9 ms | 116.8 ms | 4.0 ms | 18.4 ms | 452.3 | none expected |
| RealGrid TP (84,274 triples) | Apache Jena SHACL | 163.0 ms | 74.2 ms | 2.3 ms | 86.3 ms | 455.1 | none expected |
| RealGrid TP (84,274 triples) | fastrdf (maplib) | 205.2 ms | 40.4 ms | 2.6 ms | 162.4 ms | 236.1 | none expected |
| RealGrid TP (84,274 triples) | TopBraid SHACL | 361.3 ms | 95.0 ms | 2.0 ms | 264.6 ms | 398.1 | none expected |
| RealGrid TP (84,274 triples) | GraphDB | 590.7 ms | 412.6 ms | 10.8 ms | 167.4 ms | 901.5 | none expected |
| RealGrid TP (84,274 triples) | rudof | 1.06 s | 208.8 ms | 7.0 ms | 839.4 ms | 596.5 | none expected |
| RealGrid TP (84,274 triples) | pySHACL | 11.50 s | 773.4 ms | 9.0 ms | 10.72 s | 118.7 | none expected |
| RealGrid TP (84,274 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| Espheim, whole model (83,931 triples) | cimoxide | 436.7 ms | – | – | 436.8 ms | 105.0 | 2,085 missing |
| Espheim, whole model (83,931 triples) | Eclipse RDF4J | 574.8 ms | 139.6 ms | 61.2 ms | 373.4 ms | 1244.7 | 1 missing |
| Espheim, whole model (83,931 triples) | CimPal | 709.0 ms | 100.0 ms | 420.0 ms | 189.0 ms | 829.3 | all 2,106 |
| Espheim, whole model (83,931 triples) | triplets | 804.8 ms | 22.8 ms | 70.4 ms | 711.4 ms | 443.4 | all 2,106, skips 6 rules |
| Espheim, whole model (83,931 triples) | TopBraid SHACL | 913.0 ms | 113.2 ms | 29.0 ms | 771.2 ms | 754.0 | all 2,106 |
| Espheim, whole model (83,931 triples) | Apache Jena SHACL | 1.14 s | 100.8 ms | 390.2 ms | 651.0 ms | 744.2 | all 2,106 |
| Espheim, whole model (83,931 triples) | GraphDB | 2.28 s | 379.4 ms | 133.2 ms | 1.77 s | 1172.1 | 1 missing |
| Espheim, whole model (83,931 triples) | fastrdf (maplib) | 2.97 s | 97.8 ms | 10.2 ms | 2.86 s | 535.3 | all 2,106 |
| Espheim, whole model (83,931 triples) | rudof | 13.33 s | 188.4 ms | 426.6 ms | 12.72 s | 390.9 | 7 missing |
| Espheim, whole model (83,931 triples) | pySHACL | – | – | – | – | – | more than 15 minutes |
| RealGrid SV (69,209 triples) | CimPal | 101.3 ms | 80.3 ms | 3.0 ms | 18.0 ms | 336.0 | all 1 |
| RealGrid SV (69,209 triples) | triplets | 102.8 ms | 16.0 ms | 10.2 ms | 76.4 ms | 224.0 | all 1, skips 3 rules |
| RealGrid SV (69,209 triples) | Apache Jena SHACL | 127.5 ms | 81.4 ms | 3.1 ms | 42.9 ms | 308.0 | all 1 |
| RealGrid SV (69,209 triples) | Eclipse RDF4J | 145.0 ms | 122.6 ms | 5.0 ms | 17.6 ms | 456.4 | all 1 |
| RealGrid SV (69,209 triples) | fastrdf (maplib) | 174.8 ms | 39.3 ms | 2.8 ms | 132.7 ms | 214.8 | all 1 |
| RealGrid SV (69,209 triples) | TopBraid SHACL | 188.5 ms | 98.7 ms | 2.0 ms | 87.8 ms | 298.7 | all 1 |
| RealGrid SV (69,209 triples) | rudof | 490.2 ms | 171.0 ms | 10.2 ms | 308.8 ms | 308.7 | all 1 |
| RealGrid SV (69,209 triples) | GraphDB | 589.0 ms | 411.0 ms | 12.6 ms | 165.4 ms | 904.1 | all 1 |
| RealGrid SV (69,209 triples) | pySHACL | 4.64 s | 746.4 ms | 12.2 ms | 3.88 s | 100.4 | all 1 |
| RealGrid SV (69,209 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |

### Entries with exactly the expected results

| Engine | Version | realgrid | relicapgrid |
|--------|---------|---|---|
| Apache Jena SHACL | 6.4.0 | 5 of 5 | 53 of 59 |
| CimPal | 2026.10.30.3 | 5 of 5 | 53 of 59 |
| Eclipse RDF4J | 6.1.0 | 4 of 5 | 58 of 59 |
| GraphDB | 10.8.14 | 4 of 5 | 52 of 59 |
| TopBraid SHACL | 1.5.0 | 5 of 5 | 59 of 59 |
| cimoxide | 0.8.1 | no shapes for CGMES 2.4.15 | 35 of 59 |
| fastrdf (maplib) | 0.37.6 | 5 of 5 | 58 of 59 |
| pySHACL | 0.40.2 | 5 of 5 | 57 of 59, 2 × more than 15 minutes |
| rudof | 0.3.50 | 5 of 5 | 50 of 59 |
| triplets | 0.3.2 | 5 of 5 | 57 of 59 |

Per-tool details: see the `*_benchmark_report.md` files in this directory.
