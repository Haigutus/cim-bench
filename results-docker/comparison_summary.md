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

Per-tool details: see the `*_benchmark_report.md` files in this directory.
