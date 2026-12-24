# Plan: SHACL validation benchmark

Status: the manifests, the expected results and the correctness check exist, see
[validation/](validation/README.md). The timing does not. It extends [#11](https://github.com/Haigutus/cim-bench/issues/11).

**Goal:** compare how fast tools validate CGMES data against the *same* official
shapes, and show for each tool whether it finds the *same* violations.

The feasibility of every engine below was tested in December 2026. Times are
single runs on a busy laptop. They show the order of magnitude and are not
results.

## Decisions needed

1. **RDF4J and GraphDB reject the ENTSO-E shapes as published.** Recommendation: run
   them on shapes without annotations, and say so next to the result.
2. **cimoxide reads the official CGMES 3.0 shapes, but not those of CGMES 2.4.15.**
   Recommendation: compare it on ReliCapGrid, and show its RealGrid time in a separate
   table for tools with their own rules, as #11 proposes.

## Two datasets

| | RealGrid (CGMES 2.4.15) | ReliCapGrid (CGMES 3.0) |
|---|---|---|
| Purpose | Speed on a large model | Correctness on many rules |
| Shapes | [entsoe/application-profiles-library](https://github.com/entsoe/application-profiles-library), `b9503f7`, `CGMES/Enhanced/SHACL` | [entsoe/CGMES-AP](https://github.com/entsoe/CGMES-AP), `e96dd4e`, `CGMES/SHACL` |
| Unit of work | Every file with the rules for one file, and the whole model with the rules that follow references | The same |
| Expected results | See [validation/](validation/README.md) | See [validation/](validation/README.md) |

- In the first tests, below, RealGrid was validated per file with all rules. That reports each reference
  to another file as a violation, more than 27,000 in TP and SV.
- Both have a manifest in the format of the W3C SHACL test suite, with expected results on
  which two independent engines agree.

## Engines

| Engine | Integration | RealGrid |
|---|---|---|
| triplets 0.3.0rc1 | Python | Same results |
| TopBraid SHACL 1.5.0 | Java, JPype | Same results |
| fastrdf (maplib) 0.37.6 | Python | Same results |
| Apache Jena 6.4.0 | Java, JPype | Same results |
| pySHACL 0.40.2 | Python | Same counts. SSH, TP and SV take 26 to 50 s each, EQ 642 s |
| RDF4J 6.1.0 | Java 25, JPype | Rejects the shapes. Without annotations: same counts, except EQ with 26 of 31, because it merges equal results |
| GraphDB 10.8 | Java, JPype | The RDF4J 4.3.15 it ships behaves the same. Not tested through a GraphDB repository |
| CimPal 2026.10.30 | Java 25. Tested as CLI; `CimPal-Core` would be the in-process way | Same counts. Uses Jena 6.2 and checks shapes in parallel |
| cimoxide 0.8.1 | Python | Not comparable: own rules, 20,255 findings |

"Same results" means that focus node, path, value and source shape are identical for every
violation in all four files. "Same counts" means that only the totals were compared.

Not included: cimgo, pocket-rdf and cimd (CLI-only, disabled), and dotNetRDF SHACL
(in the GMSS image, not assessed).

## What is measured

| Measure | Starts with | Ends with |
|---|---|---|
| Load | XML or N-Quads file | Data graph in memory |
| Compile | Shapes file | Shapes ready. Zero if the engine has no such step |
| Validate | Data and shapes in memory | All results available |
| End to end | Files | All results available |
| Peak memory | One full run in its own process | |

Tools that read CIM XML get the XML. Generic RDF engines get typed N-Quads that
triplets writes before the benchmark, because the shapes need datatypes that CIM XML
does not carry. That export is not part of their time, and the report must say so.

## Fairness rules

1. **A time counts only with its result.** Every row shows the number of missing and
   extra results against the reference. A run with differences is marked, not hidden.
2. **Compare results, not totals.** The key is focus node, path, source shape and
   constraint type, per severity.
3. **Do not change literals.** Loading and saving the data with rdflib turned `Z` into
   `+00:00` and created 11 false violations in one entry. Several rules check the exact text.
4. **Turn off result limits.** RDF4J and GraphDB stop at 1,000 results per constraint
   by default ([RDF4J documentation](https://rdf4j.org/documentation/programming/shacl/)).
5. **Report skipped shapes.** triplets lists shapes that its fast engines cannot evaluate.
6. **A time limit gives "did not finish"**, not a missing row. On the RealGrid EQ file
   triplets, TopBraid, fastrdf and Jena need 5 to 10 s and pySHACL more than 10 minutes, so
   pySHACL gets one round.
7. **One engine at a time, with a memory limit**, as for the other benchmarks.

## Steps

1. **RealGrid with triplets, TopBraid, fastrdf, Jena and pySHACL.** No open decision
   blocks this. Add `validate` as an optional adapter operation next to `export`,
   pin the shapes, and store the expected results.
2. **RDF4J, GraphDB and CimPal** on RealGrid (decision 1).
3. **ReliCapGrid**, now also with cimoxide (decision 2). Seven CGMES 3.0 shape files break
   SHACL syntax ([CGMES-AP#66](https://github.com/entsoe/CGMES-AP/issues/66)).
4. **Tools with their own rules** on RealGrid, in a separate table with the size of the rule set.
