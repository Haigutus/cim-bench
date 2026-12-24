"""Tests of the PowSyBl queries on a small network.

They run on rdflib's own SPARQL engine.
"""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "parsers"))

rdflib = pytest.importorskip("rdflib")

from powsybl_queries import LINES, LOADS, SUBSTATIONS, generator_queries

CIM100 = "http://iec.ch/TC57/CIM100#"
CIM16 = "http://iec.ch/TC57/2013/CIM-schema-cim16#"

NETWORK = """
:region a cim:GeographicalRegion ; cim:IdentifiedObject.name "region" .
:sub_region a cim:SubGeographicalRegion ; cim:IdentifiedObject.name "sub" ; cim:SubGeographicalRegion.Region :region .
:substation a cim:Substation ; cim:IdentifiedObject.name "S1" ; cim:Substation.Region :sub_region .

:line a cim:ACLineSegment ; cim:IdentifiedObject.name "L1" ;
    cim:ACLineSegment.r "1" ; cim:ACLineSegment.x "2" ; cim:ACLineSegment.bch "3" .
:t1 a cim:Terminal ; cim:Terminal.ConductingEquipment :line ; cim:ACDCTerminal.sequenceNumber ONE .
:t2 a cim:Terminal ; cim:Terminal.ConductingEquipment :line ; cim:ACDCTerminal.sequenceNumber TWO .

:load a cim:ConformLoad ; cim:IdentifiedObject.name "load" .
:t3 a cim:Terminal ; cim:Terminal.ConductingEquipment :load .

:unit a cim:ThermalGeneratingUnit ; cim:IdentifiedObject.name "unit" ; cim:GeneratingUnit.initialP "5" ;
    cim:GeneratingUnit.minOperatingP "0" ; cim:GeneratingUnit.maxOperatingP "9" .
:generator a cim:SynchronousMachine ; cim:IdentifiedObject.name "generator" ;
    cim:SynchronousMachine.type cim:SynchronousMachineKind.generator ; cim:RotatingMachine.GeneratingUnit :unit .
:t4 a cim:Terminal ; cim:Terminal.ConductingEquipment :generator .
:condenser a cim:SynchronousMachine ; cim:IdentifiedObject.name "condenser" ;
    cim:SynchronousMachine.type cim:SynchronousMachineKind.condenser .
:t5 a cim:Terminal ; cim:Terminal.ConductingEquipment :condenser .
"""


def count_rows(namespace, *queries, one='"1"', two='"2"'):
    graph = rdflib.Graph()
    graph.parse(data=f"@prefix : <urn:> . @prefix cim: <{namespace}> .\n"
                     + NETWORK.replace("ONE", one).replace("TWO", two), format="turtle")
    return sum(len(graph.query(f"PREFIX cim: <{namespace}>\n{query}")) for query in queries)


@pytest.mark.parametrize("namespace", [CIM16, CIM100])
def test_one_row_per_object(namespace):
    assert count_rows(namespace, LINES) == 1
    assert count_rows(namespace, LOADS) == 1
    assert count_rows(namespace, SUBSTATIONS) == 1
    assert count_rows(namespace, *generator_queries(namespace)) == 2  # the generator and the condenser


def test_lines_with_typed_sequence_numbers():
    """A tool that knows the CIM schema has the integer 1, not the text "1"."""
    assert count_rows(CIM100, LINES, one="1", two="2") == 1
