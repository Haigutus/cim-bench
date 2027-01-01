# SHACL validation

The goal of each test, next to the other tests of this benchmark, is in the
[main README](../README.md#what-each-test-measures). Here are the details.

How fast do SHACL engines validate CGMES data against ENTSO-E's official shapes, and do they
find the same violations? The manifests here say which data is validated against which shapes,
and what an engine must find. Their format is based on the
[W3C SHACL test suite](https://w3c.github.io/data-shapes/data-shapes-test-suite/), with these differences:
- `mf:result` points to a file with the report. In W3C's tests the report is in the manifest itself.
- The data and shapes graphs in `build/` are not in git. `./docker/validation.sh prepare` writes them.
- A result does not name the SPARQL constraint (`sh:sourceConstraint`), and `[]` stands for every path that is
  not one property.

| Manifest | Data | Entries |
|---|---|---|
| [`realgrid.ttl`](realgrid.ttl) | RealGrid, CGMES 2.4.15 | 5: every file, and all files together as one model |
| [`relicapgrid.ttl`](relicapgrid.ttl) | ReliCapGrid, CGMES 3.0 | 59: every file, and as models the boundary data, every area and the common grid model |

The shapes are ENTSO-E's own, pinned as submodules in [`data/shapes`](../data/shapes).

```bash
./docker/setup.sh triplets topbraid fastrdf jena cimpal rdf4j graphdb rudof cimoxide cimhare pyshacl
./docker/validation.sh benchmark                      # time all engines, refresh reports and site
./docker/validation.sh scenarios                      # time the ways an engine is used, see below
./docker/validation.sh scenarios --quick topbraid     # does it work? The times are not usable

./docker/validation.sh prepare                        # inputs of the engines, to validation/build
./docker/validation.sh check pyshacl relicapgrid cgm  # validate one entry, compare the results
```

## Which rules run on one file, and which on the whole model

The split is the one that ReliCapGrid uses to validate with triplets
([`validate_instances.py`](https://github.com/entsoe/relicapgrid/blob/cgmes-3.0_ncp-2.5_tc-2.1/buildScripts/validate_instances.py)):

| On | Rules | Why |
|---|---|---|
| **One file** | Number of values (`sh:minCount`, `sh:maxCount`), allowed properties (`sh:closed`) and allowed classes (`sh:in` on `rdf:type`) of the "Simple" shape files. Rules that count all objects of a class | They are about the content of the file. On the whole model they would add up the content of all files |
| **The whole model**: the files of one grid and the boundary data | All other rules | They follow references. On one file they report correct references to other files as violations |

[`tools/rule_scope.py`](../tools/rule_scope.py) makes this split. For the files of a grid, every constraint runs in
exactly one of the two. The boundary data runs without the two rules about the objects of one modelling authority
set (see below), and its header rules run with every model that contains it. The common grid model runs without the
EQ rules, because every EQ file is validated with its own grid. Checked with triplets on the shape files as
published: ReliCapGrid's method and these
manifests give the same results for all areas and the common grid model. This covers the rules that
both use and that triplets can run. There are two exceptions.
`GeographicalRegion-EQ__4` and `Substation-count` count objects of one modelling authority set. ReliCapGrid
runs them on the whole model, where they also count the boundary and common data
([CGMES-AP#60](https://github.com/entsoe/CGMES-AP/issues/60)). Here they run on the EQ file.

Not in ReliCapGrid's validation, but in the whole-model rules here: ENTSO-E's shapes for solved models,
for references between profiles and for inverse associations, and the rules for the file header. ReliCapGrid
reports only the results for files of the area itself. Here a model also has those for the boundary data.

## Scenarios: how an engine is used

A benchmark usually times the same model again and again, but nobody validates like that. So
`./docker/validation.sh scenarios` measures what a user waits for:

| Scenario | Question | How | Models |
|---|---|---|---|
| **One-off** | I have a model, when do I have the results? | A new process, from its start to the results. The files are in memory already, and the engine has run once in its container. 5 processes, or as many as start in 3 minutes | Svedala, common grid model, RealGrid |
| **Service** | A system validates models all day. How long does the next one take? | A process first validates the other ReliCapGrid grids, which have the same rules, for 40 seconds. Then it gets a model that it has not seen. 3 processes | Svedala, Espheim |
| **More cores** | Do more cores help? | The service with 2, 4 and 8 cores. Also a large file with simple rules: no other grid here has its rules, so the process gets the same file again, and 5 rounds are timed | Svedala, RealGrid EQ |

- **Loading is part of the time**, because a new model is never in the engine already. The reports show every step.
  The steps are not the same work in every engine: triplets gives the values their datatypes while it validates,
  TopBraid, RDF4J and fastrdf process the rules while they validate.
- **Every engine reads the best format it can.** triplets, cimoxide, cimhare and fastrdf read CIM XML. The others need N-Quads with
  datatypes. Writing them is not in the time of any engine, the reports show how long it takes with triplets. That is
  a lower limit: `tools/prepare_validation.py` also merges the graphs of the files. Compare it with the time of the
  fastest engines in the service: there it is not small.
- **2 cores** for the comparison. With one core, Java uses another garbage collector and its compiler competes
  with the validation. All cores of a run have the same speed: a processor with fast and slow cores uses its
  largest group of equal ones. So the times are longer than on the fast cores of the same machine.
- **40 seconds are enough for Java to warm up:** after 80 seconds, RDF4J and CimPal are not faster.
- **The service keeps the rules** if the engine can use them for the next model. GraphDB keeps its store with the
  rules, and only replaces the data. This saves 0.2 to 0.5 seconds per model. RDF4J gets a new store for every model:
  to remove the old data takes as long as to load the rules again, about 0.1 seconds. For the large file GraphDB gets
  a new store too, because the old one already knows the values of a repeated file. fastrdf has no way to keep what it
  makes of the rules: it does that again in every validation, about 1 of its 2.4 seconds for Svedala.
- **The time is from the run with the median total**, so its steps add up. The reports also show the fastest and slowest.
  The JSON files say how many CPUs other programs used meanwhile (`other_cpus`, not exact, so it can be just below 0).
- **RealGrid EQ is timed in one process per number of cores**, so small differences between them can be chance: rudof
  needs 12.5 seconds with 8 cores, and 11.8 with 4.
- **More cores help an engine that checks several rules at the same time.** Jena and TopBraid check one shape after the
  other. CimPal gives every shape to a pool of threads, and each thread runs Jena's engine. For Svedala, without
  loading, Jena takes 0.93, 0.92 and 0.90 seconds with 2, 4 and 8 cores, and CimPal 0.50, 0.32 and 0.24. With one
  thread CimPal is as fast as Jena. Loading takes 0.16 seconds with any number of cores, so the whole gain is 1.6 times.
- **An engine that needs more than 2 minutes** for a one-off validation of a grid has no other scenarios with it. The limit for one
  process is 5 minutes.

### Settings

Every engine has its fastest documented setting that needs no preparation. It is the same for all models of a scenario, and
does not change the results: checked on all 64 entries. Java runs with its default options: with only the fast compiler
(`-XX:TieredStopAtLevel=1`), a one-off validation of Svedala was up to 30 % faster with Jena and RDF4J, but one of RealGrid 30 to 60 % slower.
Not used, because it needs a training run first: Java 25 can save a start-up cache (`-XX:AOTCacheOutput`), which makes
the one-off about 1 to 1.5 seconds faster.

| Engine | Setting |
|---|---|
| RDF4J | `ParallelValidation` and `CacheEnabled` ([documentation](https://rdf4j.org/documentation/programming/shacl/#performance)). `Bulk` alone switches both off |
| Jena, CimPal | `GraphMemFactory.createGraphMemIndexedSet()` as the store of the data, instead of the default one |
| CimPal | As many workers as cores. Its default is one less, so on 2 cores it does nothing in parallel |
| triplets | `max_workers`: the number of cores, but not more than 4 |
| TopBraid, fastrdf, rudof, GraphDB, pySHACL, cimoxide, cimhare | The defaults, no faster setting found |

## What the benchmark of all entries measures

One round is: load the data, load the shapes, validate. The reports show the
total, each of the three steps, and the peak memory of one round in a process of its own.
Two tables give an overview: the total, and the time without loading the data, for data that is already in the
engine. The second is the fairer comparison of the engines, because they do not all load the same format.
The shapes are in both, because TopBraid and fastrdf only read them in that step and process them while they
validate.

- **Every engine runs all 64 entries.** Times are shown for the 8 with more than 50,000 triples.
  The small ones show only if an engine is correct.
- **Wrong results are shown next to the time**, as "4 missing" or "1 extra". Do not compare that time
  with the time of an engine that found everything.
- **No time, but the reason,** if an engine failed, did not load every triple, or needs more than 15 minutes
  for one round.
  cimoxide does not count triples, so its objects are counted. The limit works between the calls of
  Python code: an engine in Java or Rust is stopped only when its call returns.
- **triplets, cimoxide, cimhare and fastrdf read CIM XML, the others read N-Quads** that triplets wrote before. Writing
  them is not part of any time.
- **Not timed:** a first round as warm-up, the start of Python, the JVM and the engine's libraries.
- **Threads:** all 24 of the machine. RDF4J, CimPal, fastrdf and triplets use several, GraphDB's free license only one core.
- **Same [settings](#settings) as in the scenarios.** The published times of CimPal, RDF4J and Jena are from
  30 December 2026, those of triplets and rudof from 1 January 2027. The others are from 28 December 2026, their
  settings did not change.

The whole benchmark takes about 3 hours, 2 of them for pySHACL, and the scenarios about 2.5 hours. To leave pySHACL
out, name the other engines: `./docker/validation.sh benchmark triplets topbraid fastrdf jena cimpal rdf4j graphdb rudof cimoxide cimhare`.

## Engines

| Engine | Same as expected: RealGrid, ReliCapGrid | What is different |
|---|---|---|
| TopBraid SHACL 1.5.0 | 5 of 5, 59 of 59 | The expected results are its results |
| pySHACL 0.40.2 | 5 of 5, 57 of 57 that finished | The whole models of Espheim and Svedala need more than 15 minutes each. Three corrections in `pyshacl_validator.py` |
| fastrdf 0.37.6 | 5 of 5, 58 of 59 | Reads CIM XML with the datatypes of the CGMES schema. Stores `30` as `30.0`, and one rule checks the text |
| Apache Jena 6.4.0 | 5 of 5, 53 of 59 | Runs a SPARQL rule of a property once for every value of that property, so not at all if there is none. It misses "the model has no angle reference" |
| CimPal 2026.10.30.3 | 5 of 5, 53 of 59 | Has the engine of Apache Jena 6.2.0, so the same results as Jena, but checks the shapes in parallel. With one thread it takes as long as Jena. It contains TopBraid too, but does not validate with it. Timed is `validateJenaTargetShapes()`, the part of its library that does this. Needs Java 25 |
| Eclipse RDF4J 6.1.0 | 4 of 5, 58 of 59 | Finds every violation, but reports two equal results once. Rejects the shapes as published. It gets them without name, description, group and order of node shapes, which do not influence a validation; removing them is in its time. Needs Java 25 |
| GraphDB 10.8.14 | 4 of 5, 52 of 59 | Has the engine of RDF4J 4.3, with the same two differences. Also does not run a SPARQL rule of a property without a value |
| rudof 0.3.57 | 5 of 5, 50 of 59 | The 9 others are whole models. There it misses the results of two rules, `PROF10-EQ` and `All-DanglingReferences`: 3 to 7 results per area, 23 of 4,496 in the common grid model |
| triplets 0.3.2 | 5 of 5, 57 of 59 | The 2 others contain a URI that starts with a space ([relicapgrid#429](https://github.com/entsoe/relicapgrid/issues/429)). triplets reports it, the reference does not. It does not run up to 6 rules per entry, for difference models and `Statements`, and lists them itself; the reports show how many. None of them has results here |
| cimhare 0.3.0 | 5 of 5, 59 of 59 | Reads CIM XML with the datatypes and the class hierarchy of the CGMES profiles (RDFS). Reading them takes about 0.1 seconds, which is in the time. Its cache of them on disk is switched off. Differs from the standard if a class and its subclass have shapes in the same file: the shapes of the class do not apply to the subclass. No results here depend on that. It does not run one rule with `sh:length`, which is not in SHACL, and lists it itself |
| cimoxide 0.8.1 | not possible, 35 of 59 | Runs its own version of most rules, written in Rust, and only the SPARQL rules from ENTSO-E's files. So its time is not for the same work. 5 of the 35 have results. Has no rules for CGMES 2.4.15. [By choice](https://github.com/m-mirz/cimoxide#upstream-shacl-ttl-defects) it runs the faulty `SvStatus` rule on one file only: all 2,195 results that it misses in Svedala are of this rule. It also does not run the mRID rule on every object of an SSH file. Reports an object once per rule, also when two shape files have the same rule. Names the object with a broken reference, the others name the missing object |

Not included:
- **dotNetRDF** 3.5.2: works on single files, but fails on whole models. Its SPARQL parser rejects `<=0` in one of ENTSO-E's rules.
- **Corese** 4.6.5: runs, but misses results, also on single files (`galia-eq`: 0 of 1). Only tried on five entries.
- **RDFUnit**: the last release is from 2018.
- **cimgo, cimd and pocket-rdf**: command line only, see the main README.

## How it works

1. `tools/generate_manifests.py` writes the manifests. ENTSO-E's PROF files say which shapes
   belong to a profile, and the file headers say which files make a model. The
   exceptions are listed in `shape_files()`, with their reasons.
2. `tools/prepare_validation.py` makes the input for engines that read only standard RDF files:
   - **triplets writes the data as N-Quads**, with the datatypes of the CGMES schema. CIM XML
     has no datatypes, and most shapes need them.
   - All quads are in the default graph. In named graphs the engines find no triples at all,
     and then report no violations.
   - The number of triples is compared with a separate count of the CIM XML. fastrdf reads the CIM XML
     itself, and gets exactly the same triples and datatypes for every file. So the N-Quads do not
     depend on triplets being right.
3. `benchmarks/run_validation.py` runs an engine and compares the number of triples and every
   result: focus node, path, value, shape, constraint type and severity. Numbers are equal if
   their first 6 digits are, and of an IRI only the last part counts, because engines write them
   differently. triplets does not report the path, cimoxide not the path, value and constraint type.
   cimoxide decides itself which rules it runs, and results of rules that are not in the entry are left out.
   `benchmarks/shacl_validation.py` does the same with a clock, `benchmarks/validation_scenarios.py` runs the scenarios.

**To add an engine:** write `parsers/{tool}_validator.py` with a `Validator` class (see
`parsers/shacl_validator.py`), and add a `{tool}-validation` service to `docker/docker-compose.yml`.

## Expected results

[`expected/`](expected) has a `sh:ValidationReport` per entry. It contains the results of
TopBraid SHACL, and only if fastrdf or pySHACL, which are independent engines, found exactly the
same ones. The first lines of a report name the engines that agree. triplets is not one of them,
because it prepares the data. `./docker/validation.sh expected` writes the reports again after a
change of data or shapes.

To write the manifests again: `uv run python tools/generate_manifests.py`. An existing clone needs
`git submodule update --init` first. The shapes are ENTSO-E's under Apache-2.0. ReliCapGrid is from ENTSO-E under
CC BY-SA 4.0, and the reports in `expected/` contain IDs and values from it.

The status of all entries is `sht:proposed`: neither ENTSO-E nor the authors of the data have
confirmed the results.

- **RealGrid has one violation:** the header of the SV file does not name a modelling authority set. The other
  31 results are information, the number of objects per class in the EQ file. It shows how fast an engine is,
  but hardly that an engine finds violations.
- **ReliCapGrid shows if an engine is correct.** Most of its results are from one rule,
  `SvStatus.ConductingEquipment-valueType`. ENTSO-E's list of allowed classes is too short there
  ([CGMES-AP#11](https://github.com/entsoe/CGMES-AP/issues/11)), so the data is not wrong.
- **An entry without results** shows only that an engine adds nothing. Most TP and SV files are like this.
- **8 results of the common grid model are not errors in the data:** its SSH files name the files that they replace
  (`md:Model.Supersedes`), which cannot be in the model.
- **Not in the reports:** the message, and the structure of a path that is not one property (`[]`).
