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
| triplets (Realgrid) | 103.6 ms | 201.6 | 278.7 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| triplets (Svedala) | 9.6 ms | 40.6 | 40.6 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |
| VeraGrid (Realgrid) | 17.63 s | 293.7 | 293.7 | 7561 lines, 1347 gen, 6687 loads, 4875 subs | Dataset: 86.5 MB |
| VeraGrid (Svedala) | 667.4 ms | 25.6 | 25.6 | 97 lines, 39 gen, 73 loads, 57 subs | Dataset: 7.3 MB |

### Query Performance

| Query Type | CIM-Graph (Realgrid) | CIM-Graph (Svedala) | cimoxide (Realgrid) | cimoxide (Svedala) | fastrdf (maplib) (Realgrid) | fastrdf (maplib) (Svedala) | GMSS CIM (Realgrid) | GMSS CIM (Svedala) | GraphDB (Realgrid) | GraphDB (Svedala) | Apache Jena (Realgrid) | Apache Jena (Svedala) | libcimpp (Realgrid) | libcimpp (Svedala) | OpenCGMES (Realgrid) | OpenCGMES (Svedala) | PowSyBL CGMES (Realgrid) | PowSyBL CGMES (Svedala) | PyPowSyBl (Realgrid) | PyPowSyBl (Svedala) | Eclipse RDF4J (Realgrid) | Eclipse RDF4J (Svedala) | RDFlib (Realgrid) | RDFlib (Svedala) | rudof (Realgrid) | rudof (Svedala) | triplets (Realgrid) | triplets (Svedala) | VeraGrid (Realgrid) | VeraGrid (Svedala) |
|------------|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| get_generators | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 18.5 ms | 8.1 ms | 59.6 ms | 2.5 ms | 64.1 ms | 5.7 ms | 34.8 ms | 2.7 ms | 4.8 ms | 265.8 μs | 30.9 ms | 2.5 ms | 19.9 ms | 2.6 ms | 2.3 ms | 243.5 μs | 12.2 ms | 2.4 ms | 5.48 s | 5.9 ms | 5.90 s | 16.6 ms | 7.1 ms | 1.6 ms | 9.3 μs | 0.5 μs |
| get_lines | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 26.9 ms | 4.5 ms | N/A | 2.45 s | 261.7 ms | 6.0 ms | 185.2 ms | 4.3 ms | 4.6 ms | 267.0 μs | 213.0 ms | 7.7 ms | 252.7 ms | 5.6 ms | 28.4 ms | 412.8 μs | 64.2 ms | 3.3 ms | 420.6 ms | 9.1 ms | 224.95 s | 45.6 ms | 10.4 ms | 4.3 ms | 51.1 μs | 0.9 μs |
| get_loads | 0.4 μs | 0.4 μs | 0.5 μs | 0.5 μs | 26.5 ms | 16.7 ms | 1.09 s | 33.3 ms | 115.1 ms | 908.6 μs | 101.1 ms | 690.1 μs | 4.9 ms | 262.3 μs | 110.5 ms | 818.5 μs | 40.9 ms | 539.9 μs | 16.7 ms | 168.7 μs | 33.4 ms | 614.8 μs | 703.6 ms | 15.0 ms | 223.0 ms | 776.9 μs | 10.2 ms | 2.1 ms | 44.9 μs | 1.0 μs |
| get_substations | 0.3 μs | 0.3 μs | 0.1 μs | 0.1 μs | 9.0 ms | 2.7 ms | 92.9 ms | 697.8 μs | 55.3 ms | 1.2 ms | 31.2 ms | 957.9 μs | 4.9 ms | 264.8 μs | 36.6 ms | 1.0 ms | 14.7 ms | 480.8 μs | 3.2 ms | 108.2 μs | 23.6 ms | 636.3 μs | 21.54 s | 19.2 ms | 26.22 s | 24.5 ms | 6.0 ms | 1.2 ms | 31.5 μs | 0.6 μs |

## SHACL Validation

First results: some engines have a faster setting that is not used yet, see validation/README.md. Total: load the data, load the shapes, validate. Input: CIM XML for cimoxide, fastrdf (maplib), triplets. For the others N-Quads that triplets wrote before. A step without a time (–) is part of Validate. An entry where no results are expected shows how fast an engine is, but not that it is correct. Eclipse RDF4J: reports equal results once. GraphDB: reports equal results once, the free license uses one CPU core. cimoxide: runs its own version of most rules, and only the SPARQL rules of the shapes. Compare times only between engines with the expected results.

### Load the data, load the shapes, validate

From the files to the results. The start of Java or Python is not included.

| Engine | RealGrid, whole model | RealGrid EQ | CGM, whole model | Svedala, whole model | Espheim, whole model | Entries with the expected results |
|--------|---|---|---|---|---|---|
| triplets | 1.09 s | 3.04 s | 1.77 s * | 2.51 s | 2.41 s | 62 of 64 |
| CimPal | 1.75 s | 1.56 s | 0.59 s * | 0.73 s | 0.72 s | 58 of 64 |
| fastrdf (maplib) | 2.66 s | 3.35 s | 2.04 s | 3.31 s | 2.97 s | 63 of 64 |
| Apache Jena SHACL | 2.69 s | 2.29 s | 0.79 s * | 1.18 s | 1.18 s | 58 of 64 |
| Eclipse RDF4J | 3.10 s | 2.41 s * | 0.78 s | 1.37 s | 1.36 s * | 62 of 64 |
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
| CimPal | 0.21 s | 0.29 s | 0.31 s * | 0.60 s | 0.60 s | 58 of 64 |
| triplets | 0.99 s | 2.96 s | 1.73 s * | 2.48 s | 2.38 s | 62 of 64 |
| Apache Jena SHACL | 1.14 s | 1.06 s | 0.53 s * | 1.06 s | 1.06 s | 58 of 64 |
| Eclipse RDF4J | 1.31 s | 1.01 s * | 0.49 s | 1.23 s | 1.23 s * | 62 of 64 |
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
| RealGrid, whole model (1,080,282 triples) | triplets | 1.09 s | 100.4 ms | 566.8 ms | 424.8 ms | 806.8 | none expected, skips 6 rules |
| RealGrid, whole model (1,080,282 triples) | CimPal | 1.75 s | 1.55 s | 26.6 ms | 178.8 ms | 1247.7 | none expected |
| RealGrid, whole model (1,080,282 triples) | fastrdf (maplib) | 2.66 s | 345.8 ms | 6.0 ms | 2.30 s | 496.1 | none expected |
| RealGrid, whole model (1,080,282 triples) | Apache Jena SHACL | 2.69 s | 1.54 s | 26.0 ms | 1.12 s | 1323.0 | none expected |
| RealGrid, whole model (1,080,282 triples) | Eclipse RDF4J | 3.10 s | 1.79 s | 58.8 ms | 1.25 s | 1134.2 | none expected |
| RealGrid, whole model (1,080,282 triples) | TopBraid SHACL | 4.25 s | 1.65 s | 22.2 ms | 2.58 s | 1357.8 | none expected |
| RealGrid, whole model (1,080,282 triples) | GraphDB | 7.79 s | 4.64 s | 103.2 ms | 3.05 s | 1491.7 | none expected |
| RealGrid, whole model (1,080,282 triples) | rudof | 9.90 s | 3.05 s | 305.8 ms | 6.55 s | 3652.9 | none expected |
| RealGrid, whole model (1,080,282 triples) | pySHACL | 89.05 s | 16.55 s | 123.0 ms | 72.38 s | 1362.1 | none expected |
| RealGrid, whole model (1,080,282 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| RealGrid EQ (892,139 triples) | CimPal | 1.56 s | 1.27 s | 39.6 ms | 255.0 ms | 1261.9 | all 31 |
| RealGrid EQ (892,139 triples) | Apache Jena SHACL | 2.29 s | 1.23 s | 37.2 ms | 1.02 s | 1298.6 | all 31 |
| RealGrid EQ (892,139 triples) | Eclipse RDF4J | 2.41 s | 1.40 s | 45.0 ms | 966.0 ms | 1616.0 | 5 missing |
| RealGrid EQ (892,139 triples) | triplets | 3.04 s | 83.8 ms | 567.2 ms | 2.39 s | 1810.0 | all 31, skips 3 rules |
| RealGrid EQ (892,139 triples) | fastrdf (maplib) | 3.35 s | 226.4 ms | 7.8 ms | 3.11 s | 977.8 | all 31 |
| RealGrid EQ (892,139 triples) | TopBraid SHACL | 3.58 s | 1.30 s | 21.6 ms | 2.26 s | 1259.0 | all 31 |
| RealGrid EQ (892,139 triples) | GraphDB | 6.14 s | 3.36 s | 97.8 ms | 2.68 s | 1722.6 | 5 missing |
| RealGrid EQ (892,139 triples) | rudof | 10.40 s | 2.42 s | 365.4 ms | 7.62 s | 2998.5 | all 31 |
| RealGrid EQ (892,139 triples) | pySHACL | 137.42 s | 17.56 s | 113.0 ms | 119.75 s | 1128.6 | all 31 |
| RealGrid EQ (892,139 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| CGM, whole model (178,320 triples) | CimPal | 587.7 ms | 278.2 ms | 78.6 ms | 230.8 ms | 723.2 | 1 missing |
| CGM, whole model (178,320 triples) | Eclipse RDF4J | 776.6 ms | 290.6 ms | 16.6 ms | 469.6 ms | 767.4 | all 4,496 |
| CGM, whole model (178,320 triples) | Apache Jena SHACL | 790.5 ms | 257.2 ms | 65.0 ms | 468.4 ms | 736.9 | 1 missing |
| CGM, whole model (178,320 triples) | cimoxide | 857.4 ms | – | – | 857.2 ms | 159.3 | 4,473 missing, 8 extra |
| CGM, whole model (178,320 triples) | TopBraid SHACL | 940.3 ms | 257.0 ms | 7.0 ms | 675.6 ms | 777.0 | all 4,496 |
| CGM, whole model (178,320 triples) | rudof | 1.14 s | 406.0 ms | 63.0 ms | 666.6 ms | 633.9 | 23 missing |
| CGM, whole model (178,320 triples) | triplets | 1.77 s | 34.0 ms | 231.8 ms | 1.50 s | 579.8 | 2 extra, skips 6 rules |
| CGM, whole model (178,320 triples) | fastrdf (maplib) | 2.04 s | 222.6 ms | 7.4 ms | 1.81 s | 400.7 | all 4,496 |
| CGM, whole model (178,320 triples) | GraphDB | 2.15 s | 920.4 ms | 38.8 ms | 1.19 s | 998.0 | 1 missing |
| CGM, whole model (178,320 triples) | pySHACL | 66.02 s | 1.86 s | 48.0 ms | 64.11 s | 293.4 | all 4,496 |
| RealGrid SSH (100,561 triples) | CimPal | 167.7 ms | 121.5 ms | 5.0 ms | 41.2 ms | 500.3 | none expected |
| RealGrid SSH (100,561 triples) | Apache Jena SHACL | 216.9 ms | 111.0 ms | 5.0 ms | 101.0 ms | 413.5 | none expected |
| RealGrid SSH (100,561 triples) | triplets | 221.3 ms | 18.8 ms | 109.0 ms | 93.4 ms | 272.1 | none expected, skips 3 rules |
| RealGrid SSH (100,561 triples) | Eclipse RDF4J | 257.4 ms | 178.4 ms | 8.0 ms | 70.8 ms | 525.5 | none expected |
| RealGrid SSH (100,561 triples) | TopBraid SHACL | 315.1 ms | 113.2 ms | 3.2 ms | 198.2 ms | 386.1 | none expected |
| RealGrid SSH (100,561 triples) | fastrdf (maplib) | 420.2 ms | 40.6 ms | 3.0 ms | 376.4 ms | 275.4 | none expected |
| RealGrid SSH (100,561 triples) | GraphDB | 781.7 ms | 386.0 ms | 18.4 ms | 377.4 ms | 833.2 | none expected |
| RealGrid SSH (100,561 triples) | rudof | 1.11 s | 242.2 ms | 25.0 ms | 847.2 ms | 506.1 | none expected |
| RealGrid SSH (100,561 triples) | pySHACL | 14.30 s | 1.08 s | 21.2 ms | 13.19 s | 143.0 | none expected |
| RealGrid SSH (100,561 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| Svedala, whole model (84,705 triples) | cimoxide | 456.4 ms | – | – | 456.4 ms | 105.2 | 2,195 missing |
| Svedala, whole model (84,705 triples) | CimPal | 728.1 ms | 124.2 ms | 418.6 ms | 185.2 ms | 886.8 | all 2,215 |
| Svedala, whole model (84,705 triples) | TopBraid SHACL | 931.8 ms | 114.4 ms | 29.4 ms | 788.2 ms | 742.1 | all 2,215 |
| Svedala, whole model (84,705 triples) | Apache Jena SHACL | 1.18 s | 114.6 ms | 359.4 ms | 701.4 ms | 757.1 | all 2,215 |
| Svedala, whole model (84,705 triples) | Eclipse RDF4J | 1.37 s | 132.2 ms | 58.6 ms | 1.17 s | 987.1 | all 2,215 |
| Svedala, whole model (84,705 triples) | GraphDB | 2.37 s | 374.8 ms | 130.4 ms | 1.87 s | 1184.5 | all 2,215 |
| Svedala, whole model (84,705 triples) | triplets | 2.51 s | 25.0 ms | 925.2 ms | 1.56 s | 464.5 | all 2,215, skips 6 rules |
| Svedala, whole model (84,705 triples) | fastrdf (maplib) | 3.31 s | 99.0 ms | 9.8 ms | 3.20 s | 538.3 | all 2,215 |
| Svedala, whole model (84,705 triples) | rudof | 16.28 s | 191.4 ms | 428.4 ms | 15.66 s | 394.0 | 4 missing |
| Svedala, whole model (84,705 triples) | pySHACL | – | – | – | – | – | more than 15 minutes |
| RealGrid TP (84,274 triples) | triplets | 145.7 ms | 17.9 ms | 43.1 ms | 84.7 ms | 237.6 | none expected, skips 3 rules |
| RealGrid TP (84,274 triples) | CimPal | 147.0 ms | 96.7 ms | 2.1 ms | 47.9 ms | 511.7 | none expected |
| RealGrid TP (84,274 triples) | Eclipse RDF4J | 169.0 ms | 118.8 ms | 4.0 ms | 46.3 ms | 385.6 | none expected |
| RealGrid TP (84,274 triples) | Apache Jena SHACL | 198.3 ms | 96.3 ms | 2.0 ms | 99.5 ms | 458.2 | none expected |
| RealGrid TP (84,274 triples) | fastrdf (maplib) | 205.2 ms | 40.4 ms | 2.6 ms | 162.4 ms | 236.1 | none expected |
| RealGrid TP (84,274 triples) | TopBraid SHACL | 361.3 ms | 95.0 ms | 2.0 ms | 264.6 ms | 398.1 | none expected |
| RealGrid TP (84,274 triples) | GraphDB | 590.7 ms | 412.6 ms | 10.8 ms | 167.4 ms | 901.5 | none expected |
| RealGrid TP (84,274 triples) | rudof | 1.06 s | 208.8 ms | 7.0 ms | 839.4 ms | 596.5 | none expected |
| RealGrid TP (84,274 triples) | pySHACL | 11.50 s | 773.4 ms | 9.0 ms | 10.72 s | 118.7 | none expected |
| RealGrid TP (84,274 triples) | cimoxide | – | – | – | – | – | no shapes for CGMES 2.4.15 |
| Espheim, whole model (83,931 triples) | cimoxide | 436.7 ms | – | – | 436.8 ms | 105.0 | 2,085 missing |
| Espheim, whole model (83,931 triples) | CimPal | 718.5 ms | 120.8 ms | 410.8 ms | 186.6 ms | 920.4 | all 2,106 |
| Espheim, whole model (83,931 triples) | TopBraid SHACL | 913.0 ms | 113.2 ms | 29.0 ms | 771.2 ms | 754.0 | all 2,106 |
| Espheim, whole model (83,931 triples) | Apache Jena SHACL | 1.18 s | 115.6 ms | 360.0 ms | 701.4 ms | 770.9 | all 2,106 |
| Espheim, whole model (83,931 triples) | Eclipse RDF4J | 1.36 s | 131.0 ms | 57.8 ms | 1.17 s | 977.7 | 1 missing |
| Espheim, whole model (83,931 triples) | GraphDB | 2.28 s | 379.4 ms | 133.2 ms | 1.77 s | 1172.1 | 1 missing |
| Espheim, whole model (83,931 triples) | triplets | 2.41 s | 23.0 ms | 915.0 ms | 1.47 s | 457.9 | all 2,106, skips 6 rules |
| Espheim, whole model (83,931 triples) | fastrdf (maplib) | 2.97 s | 97.8 ms | 10.2 ms | 2.86 s | 535.3 | all 2,106 |
| Espheim, whole model (83,931 triples) | rudof | 13.33 s | 188.4 ms | 426.6 ms | 12.72 s | 390.9 | 7 missing |
| Espheim, whole model (83,931 triples) | pySHACL | – | – | – | – | – | more than 15 minutes |
| RealGrid SV (69,209 triples) | CimPal | 120.8 ms | 100.4 ms | 3.0 ms | 17.5 ms | 349.0 | all 1 |
| RealGrid SV (69,209 triples) | Apache Jena SHACL | 150.3 ms | 98.0 ms | 3.0 ms | 49.7 ms | 327.6 | all 1 |
| RealGrid SV (69,209 triples) | triplets | 152.5 ms | 17.3 ms | 50.0 ms | 85.4 ms | 221.2 | all 1, skips 3 rules |
| RealGrid SV (69,209 triples) | Eclipse RDF4J | 171.6 ms | 123.7 ms | 4.7 ms | 43.2 ms | 412.4 | all 1 |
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
| triplets | 0.3.1 | 5 of 5 | 57 of 59 |

Per-tool details: see the `*_benchmark_report.md` files in this directory.
