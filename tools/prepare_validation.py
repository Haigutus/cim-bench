"""Prepare the inputs of the SHACL benchmark, from the manifests in validation/.

Runs in the triplets image, before anything is timed. Per manifest entry it
writes to validation/build:
- the data graph as N-Quads. triplets adds the datatypes of the CGMES schema,
  which CIM XML does not have and most shapes need.
- the shapes graph: the rules of all shape files that are for one file, or for a
  whole model (see rule_scope.py)
- <manifest>.json with the paths, the number of triples and the expected results

Usage: python tools/prepare_validation.py
"""

import json
import logging
import sys
import zipfile
from multiprocessing import Pool
from pathlib import Path
from urllib.parse import urldefrag

import rdflib
import triplets
from rdflib import RDF, RDFS, SH
from rdflib.collection import Collection
from triplets.export import export_to_nquads

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "parsers"))

from cgmes_schema import cgmes_schema
from cim_xml import count_triples
from rule_scope import keep_scope
from validation import BUILD, FIELDS

MF = rdflib.Namespace("http://www.w3.org/2001/sw/DataAccess/tests/test-manifest#")
SHT = rdflib.Namespace("http://www.w3.org/ns/shacl-test#")
DCTERMS = rdflib.DCTERMS

# Rules check the exact text of a value, and by default rdflib writes "30" as "30.0"
rdflib.NORMALIZE_LITERALS = False
logging.disable(logging.WARNING)

# Objects that triplets adds to a table to describe the file. They are not in the XML.
TRIPLETS_OBJECTS = ["Distribution", "NamespaceMap"]


def local_path(iri):
    """The file of an IRI. A member of a ZIP file (archive.zip#member) is unpacked to build/."""
    url, member = urldefrag(str(iri))
    path = Path(url.removeprefix("file://"))
    if not member:
        return path
    target = BUILD / "xml" / member
    if not target.exists():
        with zipfile.ZipFile(path) as archive:
            archive.extract(member, target.parent)
    return target


def write_data(files, schema, target):
    """
    Write the merge of the files as N-Quads. Returns the number of triples.

    triplets puts every file in a named graph. SHACL validates one graph, and
    the engines read only the default graph of an N-Quads file: with the names
    left in, all of them get an empty graph and report no violation.
    """
    data = triplets.parse([str(path) for path in files], return_type="polars")
    added = data.filter((data["KEY"] == "Type") & data["VALUE"].is_in(TRIPLETS_OBJECTS))["ID"]
    data = data.filter(~data["ID"].is_in(added.to_list()))
    graphs = {f"<urn:uuid:{name}>" for name in data["INSTANCE_ID"].unique()}

    triples = {}
    for line in export_to_nquads(data, rdf_map=schema, export_to_memory=True).getvalue().decode().splitlines():
        triple, graph = line.removesuffix(" .").rsplit(" ", 1)
        assert graph in graphs, line
        triples[triple] = None  # the same triple in two files is one triple
    target.write_text("".join(f"{triple} .\n" for triple in triples))

    # triplets takes part in the benchmark, so count what it should write without it
    if len(triples) != (wanted := count_triples(files)):
        raise ValueError(f"{target.name} has {len(triples)} triples, the CIM XML has {wanted}")
    return len(triples)


def write_shapes(files, scope, target):
    """Write the rules with this scope as one N-Triples file. Returns the IRIs of their shapes."""
    merged, rules = rdflib.Graph(), set()
    for path in files:
        graph = rdflib.Graph().parse(path, format="turtle")
        rules |= keep_scope(graph, scope, simple="AP-Con-Complex-" not in path.name)
        merged += graph
    merged.serialize(target, format="nt", encoding="utf-8")
    return sorted(rules)


def read_expected(path):
    """The results of a sh:ValidationReport, one tuple of FIELDS each. None without a report."""
    if not path.exists():
        return None
    report = rdflib.Graph().parse(path, format="turtle")
    return [[term.n3() if (term := report.value(result, SH[name])) is not None else "" for name in FIELDS]
            for result in report.objects(None, SH.result)]


def prepare(manifest_path):
    graph = rdflib.Graph().parse(manifest_path, format="turtle", publicID=manifest_path.as_uri())
    manifest = graph.value(predicate=RDF.type, object=MF.Manifest)
    entries, rules = {}, {}
    for entry in Collection(graph, graph.value(manifest, MF.entries)):
        name = urldefrag(str(entry)).fragment
        action = graph.value(entry, MF.action)
        data, shapes = graph.value(action, SHT.dataGraph), graph.value(action, SHT.shapesGraph)
        files = sorted(local_path(part) for part in graph.objects(data, DCTERMS.hasPart))
        shape_files = sorted(local_path(part) for part in graph.objects(shapes, DCTERMS.hasPart))
        version = str(graph.value(data, DCTERMS.conformsTo)).removeprefix("CGMES ")
        triples = write_data(files, cgmes_schema(version), local_path(data))
        if shapes not in rules:
            rules[shapes] = write_shapes(shape_files, str(graph.value(shapes, DCTERMS.type)), local_path(shapes))
        entries[name] = {
            "label": str(graph.value(entry, RDFS.label)),
            "cgmes_version": version,
            "files": [str(path.relative_to(ROOT)) for path in files],
            "data": str(local_path(data).relative_to(ROOT)),
            "shapes": str(local_path(shapes).relative_to(ROOT)),
            "rules": rules[shapes],
            "triples": triples,
            "expected": read_expected(local_path(graph.value(entry, MF.result))),
        }
        expected = entries[name]["expected"]
        print(f"{manifest_path.stem} {name}: {triples} triples, "
              f"{'no expected results yet' if expected is None else f'{len(expected)} expected results'}", flush=True)
    (BUILD / f"{manifest_path.stem}.json").write_text(json.dumps(entries))


if __name__ == "__main__":
    BUILD.mkdir(exist_ok=True)
    with Pool() as pool:
        pool.map(prepare, sorted((ROOT / "validation").glob("*.ttl")))
