"""Tests of the SHACL validation: the comparison of results, and the manifests."""

import sys
from pathlib import Path
from urllib.parse import urldefrag

import pytest

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT / "parsers"), str(ROOT / "tools")]

from cim_xml import count_triples
from validation import compare

ROW = ('<urn:uuid:1b65>', '<http://iec.ch/TC57/CIM100#Equipment.inService>', '"30"^^<http://www.w3.org/2001/XMLSchema#integer>',
       '<http://a/shapes#Rule>', '<http://www.w3.org/ns/shacl#MinCountConstraintComponent>', '<http://www.w3.org/ns/shacl#Violation>')


def changed(field, term):
    return ROW[:field] + (term,) + ROW[field + 1:]


@pytest.mark.parametrize("row", [
    changed(0, "<file:///x#1b65>"),  # base IRI of the file instead of urn:uuid
    changed(2, '"30"'),  # no datatype
    changed(2, "30.0"),  # a number instead of a literal
    changed(3, "http://a/shapes#Rule"),  # no brackets
])
def test_same_result_in_other_notation(row):
    assert compare([row], [ROW]) == ({}, {})


@pytest.mark.parametrize("row", [
    changed(0, "<urn:uuid:1b66>"),
    changed(2, '"31"^^<http://www.w3.org/2001/XMLSchema#integer>'),
    changed(3, "<http://b/shapes#Rule>"),  # rules with one name are in several shape files
    changed(2, '"a/30"'),  # a text, not an IRI
])
def test_other_result(row):
    missing, extra = compare([row], [ROW])
    assert (missing.total(), extra.total()) == (1, 1)


def test_result_reported_once_instead_of_twice():
    missing, extra = compare([ROW], [ROW, ROW])
    assert (missing.total(), extra.total()) == (1, 0)


def test_field_that_the_engine_does_not_report():
    assert compare([changed(2, "")], [ROW], ignore=("value",)) == ({}, {})

SHAPES = """
@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> . @prefix : <http://a#> .
:Line sh:targetClass :L ; sh:property :count , :reference .
:count sh:path :name ; sh:minCount 1 .
:reference sh:path (:region rdf:type) ; sh:in (:Region) .
:Allowed sh:targetSubjectsOf rdf:type ; sh:property :class .
:class sh:path rdf:type ; sh:in (:L) .
:Closed sh:targetClass :L ; sh:closed true ; sh:ignoredProperties (rdf:type) ; sh:property :count , :reference .
:Regions sh:targetNode :Region ; sh:property :GeographicalRegion-EQ__4 .
:GeographicalRegion-EQ__4 sh:path [ sh:inversePath rdf:type ] ; sh:maxCount 1 .
"""


@pytest.mark.parametrize("scope, simple, active", [
    ("FILE", True, {"count", "class", "Closed", "GeographicalRegion-EQ__4"}),
    ("MODEL", True, {"reference"}),
    ("FILE", False, {"GeographicalRegion-EQ__4"}),  # a Complex file: only the number of objects
    ("MODEL", False, {"count", "class", "Closed", "reference"}),
])
def test_rules_for_one_file_or_the_whole_model(scope, simple, active):
    rdflib = pytest.importorskip("rdflib")
    import rule_scope
    graph = rdflib.Graph().parse(data=SHAPES)
    found = rule_scope.keep_scope(graph, getattr(rule_scope, scope), simple)
    assert {iri.split("#")[1] for iri in found} == active

    # A closed shape lists the allowed properties, also those without a rule in this scope
    listed = {str(shape).split("#")[1] for shape in graph.objects(rdflib.URIRef("http://a#Closed"), rdflib.SH.property)}
    assert listed == ({"count", "reference"} if "Closed" in active else active & {"count", "reference"})


def test_count_triples(tmp_path):
    """A repeated triple counts once, over all files."""
    xml = ('<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:cim="http://c#">'
           '<cim:Line {}="{}"><cim:Line.r>1</cim:Line.r><cim:Line.Region rdf:resource="#_2"/>{}</cim:Line></rdf:RDF>')
    (tmp_path / "a.xml").write_text(xml.format("rdf:ID", "_1", ""))
    (tmp_path / "b.xml").write_text(xml.format("rdf:about", "#_1", "<cim:Line.x>1</cim:Line.x>"))
    assert count_triples([tmp_path / "a.xml"]) == 3
    assert count_triples([tmp_path / "a.xml", tmp_path / "b.xml"]) == 4


@pytest.mark.parametrize("name", ["realgrid", "relicapgrid"])
def test_manifest_is_current_and_complete(name, monkeypatch):
    """The committed manifest is what the generator writes, and its files exist."""
    rdflib = pytest.importorskip("rdflib")
    import generate_manifests
    if not any(generate_manifests.SHAPES_3_0.glob("*")):
        pytest.skip("submodules are not checked out")
    committed = ROOT / "validation" / f"{name}.ttl"
    text = committed.read_text()
    monkeypatch.setattr(Path, "write_text", lambda path, new: written.append(new))
    written = []
    getattr(generate_manifests, name)()
    assert written == [text]

    graph = rdflib.Graph().parse(committed, format="turtle", publicID=committed.as_uri())
    parts = {Path(urldefrag(str(part)).url.removeprefix("file://")) for part in graph.objects(None, rdflib.DCTERMS.hasPart)}
    results = {Path(str(result).removeprefix("file://"))
               for result in graph.objects(None, rdflib.URIRef(f"{generate_manifests.MF}result"))}
    assert [path for path in parts | results if not path.is_file()] == []
