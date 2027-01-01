"""Tests of the benchmark harness, with a fake tool (tests/fake_tool).

Run: uv run pytest tests/
"""

import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
FAKE_TOOL = Path(__file__).parent / "fake_tool"
sys.path[:0] = [str(ROOT / "parsers"), str(ROOT / "benchmarks")]

from benchmark_template import find_mismatches
from cim_xml import count_objects


def run_fake_tool(tmp_path, **environment):
    """
    Returns:
        (exit code, dict: test name -> extra_info of every recorded timing)
    """
    output = tmp_path / "out.json"
    paths = os.pathsep.join(str(path) for path in (ROOT / "parsers", ROOT / "benchmarks", FAKE_TOOL))
    result = subprocess.run(
        [sys.executable, "-m", "pytest", str(FAKE_TOOL / "fake_benchmark.py"), "-q", "-p", "no:cacheprovider",
         "--benchmark-min-rounds=1", "--benchmark-max-time=0.001", f"--benchmark-json={output}"],
        env={**os.environ, "PYTHONPATH": paths, **environment}, stdout=subprocess.PIPE, text=True)
    records = json.loads(output.read_text() or '{"benchmarks": []}')["benchmarks"]
    return result.returncode, {record["name"]: record["extra_info"] for record in records}


def test_complete_load_is_recorded(tmp_path):
    code, records = run_fake_tool(tmp_path)
    assert code == 0
    load = records["test_fake_load_tiny"]
    assert load["loaded_counts"] == {
        "ACLineSegment.r": 1, "EnergyConsumer.p": 1, "SynchronousMachine": 1, "Substation": 1}
    assert load["memory_mb"] >= 0
    assert records["test_fake_export_tiny"]["exported_counts"] == {
        "ACLineSegment.r": 1, "EnergyConsumer.p": 1, "enumeration values": 1}
    assert records["test_fake_export_tiny"]["export_differences"] == {}
    assert records["test_fake_get_lines"]["checked"] == {"ACLineSegment.r": 1, "sum of ACLineSegment.r": 1}
    assert len(records) == 6


def test_missing_file_leaves_no_time_at_all(tmp_path):
    """Also not for the lines query, which does not need the missing file."""
    code, records = run_fake_tool(tmp_path, FAKE_SKIP="SSH")
    assert code == 1
    assert records == {}


def test_failed_memory_measurement_leaves_no_load_time(tmp_path):
    code, records = run_fake_tool(tmp_path, FAKE_MEMORY_ERROR="1")
    assert code == 1
    assert "test_fake_load_tiny" not in records  # and not a load with 0 MB


@pytest.mark.parametrize("wrong", [{"FAKE_EXTRA_TABLES": "8"}, {"FAKE_TOTAL": "2"}])
def test_wrong_rows_or_total_leave_no_query_time(tmp_path, wrong):
    code, records = run_fake_tool(tmp_path, **wrong)
    assert code == 1
    assert "test_fake_get_lines" not in records
    assert "test_fake_load_tiny" in records


def test_incomplete_export_is_named(tmp_path):
    _, records = run_fake_tool(tmp_path, FAKE_EXPORT_SKIP="SSH")
    assert records["test_fake_export_tiny"]["export_differences"] == {"EnergyConsumer.p": "0 of 1"}


def test_export_with_values_of_another_cim_version_is_named(tmp_path):
    _, records = run_fake_tool(tmp_path, FAKE_EXPORT_NAMESPACE="http://iec.ch/TC57/2013/CIM-schema-cim16#")
    assert records["test_fake_export_tiny"]["export_differences"] == {"enumeration values": "0 of 1"}


def test_find_mismatches():
    expected = {"Substation": 57, "SvVoltage.v": 118, "Terminal.TopologicalNode": 3536}
    assert find_mismatches(expected, expected, {}) == {}
    assert list(find_mismatches({"Substation": 56}, expected, {})) == ["Substation"]
    # Counted by another rule: any number will do, but not 0
    rules = {"SvVoltage.v": "one per bus", "Terminal.TopologicalNode": "not kept"}
    assert find_mismatches({"SvVoltage.v": 100, "Terminal.TopologicalNode": None}, expected, rules) == {}
    assert list(find_mismatches({"SvVoltage.v": 0}, expected, rules)) == ["SvVoltage.v"]
    # None is only allowed for a name that the tool declared
    assert list(find_mismatches({"Substation": None}, expected, rules)) == ["Substation"]


def test_count_objects_merges_files_and_reads_zip(tmp_path):
    names = ["SynchronousMachine", "EnergyConsumer", "EnergyConsumer.p", "Substation"]
    truth = dict(zip(names, [1, 1, 1, 1]))
    files = [FAKE_TOOL / "EQ.xml", FAKE_TOOL / "SSH.xml"]
    assert count_objects(files, names) == truth
    with zipfile.ZipFile(tmp_path / "export.xml", "w") as archive:  # some tools write a ZIP named .xml
        for path in files:
            archive.write(path, path.name)
    assert count_objects([tmp_path / "export.xml"], names) == truth


def test_count_objects_reads_nested_objects(tmp_path):
    """Jena writes an object inside the property that points to it."""
    path = tmp_path / "nested.xml"
    path.write_text("""<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:cim="cim#">
      <cim:Terminal rdf:about="cim#_1"><cim:Terminal.ConductingEquipment>
        <cim:ACLineSegment rdf:about="cim#_2"><cim:ACLineSegment.r>1</cim:ACLineSegment.r></cim:ACLineSegment>
      </cim:Terminal.ConductingEquipment></cim:Terminal>
      <cim:ACLineSegment rdf:about="cim#_3"><cim:ACLineSegment.r>2</cim:ACLineSegment.r></cim:ACLineSegment>
    </rdf:RDF>""")
    assert count_objects([path], ["Terminal", "ACLineSegment", "ACLineSegment.r"]) == {
        "Terminal": 1, "ACLineSegment": 2, "ACLineSegment.r": 2}
