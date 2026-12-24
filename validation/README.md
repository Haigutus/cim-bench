# SHACL validation

Which data is validated against which shapes, and what an engine must find. The files are
manifests, and their format is based on the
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
./docker/setup.sh triplets topbraid fastrdf pyshacl
./docker/validation.sh prepare                        # inputs of the engines, to validation/build
./docker/validation.sh check topbraid                 # validate, compare with the expected results
./docker/validation.sh check pyshacl relicapgrid cgm  # one entry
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

## How it works

1. `tools/generate_manifests.py` writes the manifests. ENTSO-E's PROF files say which shapes
   belong to a profile, and the file headers say which files make a model. The
   exceptions are listed in `shape_files()`, with their reasons.
2. `tools/prepare_validation.py` makes the input for engines that read only standard RDF files:
   - **triplets writes the data as N-Quads**, with the datatypes of the CGMES schema. CIM XML
     has no datatypes, and most shapes need them.
   - All quads are in the default graph. In named graphs the engines find no triples at all,
     and then report no violations.
   - The number of triples is compared with a separate count of the CIM XML.
3. `benchmarks/run_validation.py` runs an engine and fails if it loaded another number of
   triples, or if one result is missing or extra. It compares focus node, path, value,
   shape, constraint type and severity.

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
