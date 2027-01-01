"""Tests of the SHACL validation: the comparison of results, and the manifests."""

import json
import sys
from pathlib import Path
from urllib.parse import urldefrag

import pytest

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT / "parsers"), str(ROOT / "tools"), str(ROOT / "benchmarks")]

from benchmark_data import load_scenarios, load_validation, scaling_charts
from cim_xml import count_triples
from generate_comparison import scenarios_section, validation_section
from validation import compare
from validation_scenarios import middle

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


def test_report_shows_wrong_results_and_engines_without_a_time(tmp_path):
    def labels(entry, expected=7):
        return {"display_name": "Engine", "color": "#000", "tags": [], "library_version": "1", "dataset": "grid",
                "entry": entry, "label": f"Grid {entry}", "triples": 60_000, "large": entry != "small",
                "expected_results": expected, "input": "CIM XML", "note": "own rules"}

    def record(entry, missing=0, skipped=0, expected=7):
        return {"stats": {"mean": 2.0}, "extra_info": {
            **labels(entry, expected), "missing_results": missing, "extra_results": 0, "skipped_rules": skipped,
            "peak_memory_mb": 5, "steps": {"load": 1.5, "compile": 0, "validate": 0.5}}}

    records = {"benchmarks": [record("eq", skipped=2), record("tp", missing=3), record("sv", expected=0), record("small")],
               "not_timed": [{**labels("model"), "reason": "more than 15 minutes"}]}
    (tmp_path / "engine_validation_benchmark.json").write_text(json.dumps(records))
    report = "\n".join(validation_section(load_validation(tmp_path)))
    assert "| Grid eq (60,000 triples) | Engine | 2.00 s | 1.50 s | – | 500.0 ms | 5 | all 7, skips 2 rules |" in report
    assert "| 5 | 3 missing |" in report
    assert " Engine: own rules." in report
    assert "| 5 | none expected |" in report
    assert "| Grid model (60,000 triples) | Engine | – | – | – | – | – | more than 15 minutes |" in report
    assert "Grid small" not in report
    assert "| Engine | 1 | 3 of 5, 1 × more than 15 minutes |" in report


def test_overview_with_and_without_loading(tmp_path):
    def record(entry, triples, load, missing=0):
        return {"stats": {"mean": 2.0}, "extra_info": {
            "display_name": "Engine", "color": "#000", "tags": [], "library_version": "1", "dataset": "grid",
            "entry": entry, "label": entry, "triples": triples, "large": True, "expected_results": 7, "input": "CIM XML",
            "note": "", "missing_results": missing, "extra_results": 0, "skipped_rules": 0, "peak_memory_mb": 5,
            "steps": {"load": load, "compile": 0, "validate": 2.0 - load}}}

    records = {"benchmarks": [record("EQ", 600_000, 1.5), record("SSH", 90_000, 1.5),
                              record("Grid, whole model", 80_000, 0, missing=1)]}
    (tmp_path / "engine_validation_benchmark.json").write_text(json.dumps(records))
    report = "\n".join(validation_section(load_validation(tmp_path)))
    assert "| Engine | EQ | Grid, whole model | Entries with the expected results |" in report
    assert "| Engine | 2.00 s | 2.00 s * | 2 of 3 |" in report
    assert "| Engine | 0.50 s | – | 2 of 3 |" in report


def test_time_of_a_scenario_is_from_one_run():
    runs = [{"load": 1, "validate": 9}, {"load": 3, "validate": 1}, {"load": 2, "validate": 3}]
    assert middle(runs) == {"steps": {"load": 2, "validate": 3}, "time": 5, "totals": [4, 5, 10]}


def test_scenario_tables(tmp_path):
    def record(scenario, cores, label, seconds, missing=0, **more):
        return {"scenario": scenario, "cores": cores, "label": label, "time": seconds, "expected_results": 7, "triples": 1000,
                "totals": [seconds], "steps": {"load": 0.5, "compile": 0, "validate": seconds - 0.5}, "peak_memory_mb": 1234,
                "missing_results": missing, "extra_results": 0, "skipped_rules": 0, **more}

    def tool(name, factor, missing=0, records=(), note=""):
        content = {"display_name": name, "color": "#000", "tags": [], "library_version": "1", "input": "CIM XML", "note": note,
                   "datetime": "2026", "cpu_ghz": 3.3, "records": [
                       record("one-off", 2, "Grid", 8 * factor, missing), record("service", 2, "Grid", 2 * factor),
                       record("scaling", 4, "Grid", factor), *records]}
        (tmp_path / f"{name}_validation_scenarios.json").write_text(json.dumps(content))

    tool("Slow", 2, missing=1, note="slow, uses one CPU core", records=[{"scenario": "conversion", "time": 0.5, "label": "Grid", "cores": 2}])
    tool("Fast", 1, records=[{**record("one-off", 2, "Large", 1), "time": None, "reason": "more than 5 minutes"}])
    lines = scenarios_section(load_scenarios(tmp_path))
    assert lines.index("| Fast | 8.00 s | – |") < lines.index("| Slow | 16.00 s (1 missing) | – |")
    assert "| Slow | 4.00 s |" in lines
    assert "| Fast | 2.00 s | 1.00 s | 2.0 × |" in lines  # the service is the start of the scaling
    assert "![More cores: Grid](graphs/validation_scaling_grid.svg)\n" in lines
    chart, = scaling_charts(load_scenarios(tmp_path))
    assert chart["rows"] == [("Fast", [], [2, 1]), ("Slow", ["uses one CPU core"], [4, 2])]
    assert "| one-off, 2 cores | Grid | Slow | – | 0.50 s | – | 15.50 s | 16.00 s | 16.00 to 16.00 s | 1,234 | 1 missing |" in lines
    assert sum(line.startswith("| scaling, 4 cores | Grid |") for line in lines) == 2  # the range also for more cores
    assert any(line.endswith("| more than 5 minutes |") for line in lines)
    assert "0.5 s for Grid" in lines[1]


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
