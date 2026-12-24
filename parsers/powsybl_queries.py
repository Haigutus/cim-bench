"""PowSyBl's CGMES queries, run by every SPARQL tool (issue #12).

The text is from powsybl-core 7.5.1 (cgmes/cgmes-model/src/main/resources,
CIM16.sparql and CIM100.sparql):

    Copyright (c) 2017-2018, 2021, RTE (http://www.rte-france.com)
    This Source Code Form is subject to the terms of the Mozilla Public
    License, v. 2.0. If a copy of the MPL was not distributed with this
    file, You can obtain one at http://mozilla.org/MPL/2.0/.

These are the queries PowSyBl runs to build a network, so they measure a real
retrieval. CIM100.sparql replaces only the query for generators.

Three adaptations:

1. The outer `{ GRAPH ?graph { ... } }` wrapper is removed. PowSyBl loads each
   file into a named graph, the benchmark queries all files as one graph. A
   line whose container is in the boundary file then also has a container.

2. The sequenceNumber comparisons are wrapped in `str()`. PowSyBl compares with
   the plain literal "1". A tool that takes literal types from the CIM schema
   has the integer 1, which is not equal: the query then returns no rows (found
   with cimoxide). `str()` gives the same result for both.

3. In the substations query two results are renamed, from `(MIN(?regionName) AS
   ?regionName)` to `AS ?region_name`. SPARQL 1.1 does not allow a result with
   the name of a variable that is already in use. Most engines accept it,
   dotNetRDF (GMSS) reports an error.
"""

LINES = """
SELECT *
WHERE {
    ?ACLineSegment
        a cim:ACLineSegment ;
        cim:ACLineSegment.r ?r ;
        cim:ACLineSegment.x ?x ;
        cim:ACLineSegment.bch ?bch ;
        cim:IdentifiedObject.name ?name .
    OPTIONAL {
        ?ACLineSegment cim:ACLineSegment.gch ?gch
    }
    ?Terminal1
        a cim:Terminal ;
        cim:Terminal.ConductingEquipment ?ACLineSegment .
    OPTIONAL { ?Terminal1 cim:ACDCTerminal.sequenceNumber ?seq1 }
    ?Terminal2
        a cim:Terminal ;
        cim:Terminal.ConductingEquipment ?ACLineSegment .
    OPTIONAL { ?Terminal2 cim:ACDCTerminal.sequenceNumber ?seq2 }
    FILTER ( bound(?seq1) && str(?seq1) = "1" && bound(?seq2) && str(?seq2) = "2"
        || !bound(?seq1) && !bound(?seq2) && str(?Terminal1) < str(?Terminal2) )
    OPTIONAL {
        ?ACLineSegment cim:Equipment.EquipmentContainer ?Line .
        ?Line
            a cim:Line ;
            cim:IdentifiedObject.name ?lineName
    }
}
"""

LOADS = """
SELECT *
WHERE {
    ?EnergyConsumer
        a ?type ;
        cim:IdentifiedObject.name ?name .
    OPTIONAL {
        ?EnergyConsumer cim:EnergyConsumer.LoadResponse ?LoadResponseCharacteristic .
        ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.exponentModel ?exponentModel .
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.pConstantCurrent ?pConstantCurrent }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.pConstantImpedance ?pConstantImpedance }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.pConstantPower ?pConstantPower }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.qConstantCurrent ?qConstantCurrent }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.qConstantImpedance ?qConstantImpedance }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.qConstantPower ?qConstantPower }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.pVoltageExponent ?pVoltageExponent }
        OPTIONAL { ?LoadResponseCharacteristic cim:LoadResponseCharacteristic.qVoltageExponent ?qVoltageExponent }
    }
    VALUES ?type { cim:EnergyConsumer cim:ConformLoad cim:NonConformLoad cim:StationSupply }
    ?Terminal cim:Terminal.ConductingEquipment ?EnergyConsumer .
    OPTIONAL { ?EnergyConsumer cim:EnergyConsumer.pfixed ?pfixed }
    OPTIONAL { ?EnergyConsumer cim:EnergyConsumer.qfixed ?qfixed }
}
"""

SUBSTATIONS = """
SELECT ?Substation ?name
        ?SubRegion (MIN(?subRegionName) AS ?subRegion_name)
        ?Region (MIN(?regionName) AS ?region_name)
WHERE {
    ?Substation a cim:Substation ;
        cim:IdentifiedObject.name ?name .
    {
        SELECT ?Substation (MIN(?sr) AS ?SubRegion)
        WHERE {
            ?Substation cim:Substation.Region ?sr .
            ?sr a cim:SubGeographicalRegion .
        }
        GROUP BY ?Substation
    }
    ?SubRegion cim:IdentifiedObject.name ?subRegionName .
    {
        SELECT ?SubRegion (MIN(?r) AS ?Region)
        WHERE {
            ?SubRegion cim:SubGeographicalRegion.Region ?r .
            ?r a cim:GeographicalRegion .
        }
        GROUP BY ?SubRegion
    }
    ?Region cim:IdentifiedObject.name ?regionName .
}
GROUP BY ?Substation ?name ?SubRegion ?Region
ORDER BY ?Substation
"""

CONDENSERS = """
SELECT *
WHERE {
    ?SynchronousMachine
        a cim:SynchronousMachine ;
        cim:IdentifiedObject.name ?name ;
        cim:SynchronousMachine.type ?type .
    VALUES ?type {
        cim:SynchronousMachineKind.condenser
    }
    OPTIONAL {
        ?SynchronousMachine cim:RotatingMachine.ratedS ?ratedS
    }
    ?Terminal cim:Terminal.ConductingEquipment ?SynchronousMachine .
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.minQ ?minQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.maxQ ?maxQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.InitialReactiveCapabilityCurve ?ReactiveCapabilityCurve }
    OPTIONAL { ?SynchronousMachine cim:RegulatingCondEq.RegulatingControl ?RegulatingControl }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.qPercent ?qPercent }
}
"""

GENERATORS_CIM100 = """
SELECT *
WHERE {
    ?SynchronousMachine
        a cim:SynchronousMachine ;
        cim:IdentifiedObject.name ?name ;
        cim:SynchronousMachine.type ?type ;
        cim:RotatingMachine.GeneratingUnit ?GeneratingUnit .
    VALUES ?type {
        cim:SynchronousMachineKind.generator
        cim:SynchronousMachineKind.generatorOrCondenser
        cim:SynchronousMachineKind.motor
        cim:SynchronousMachineKind.generatorOrMotor
        cim:SynchronousMachineKind.motorOrCondenser
        cim:SynchronousMachineKind.generatorOrCondenserOrMotor
    }
    OPTIONAL {
        ?SynchronousMachine cim:RotatingMachine.ratedS ?ratedS
       }
    ?GeneratingUnit
        a ?generatingUnitType ;
        cim:GeneratingUnit.minOperatingP ?minP ;
        cim:GeneratingUnit.maxOperatingP ?maxP ;
        cim:IdentifiedObject.name ?nameGeneratingUnit .
    OPTIONAL { ?GeneratingUnit cim:HydroGeneratingUnit.HydroPowerPlant ?HydroPowerPlant
        OPTIONAL {
            ?HydroPowerPlant cim:HydroPowerPlant.hydroPlantStorageType ?hydroPlantStorageType
        }
    }
    OPTIONAL {
        ?GeneratingUnit cim:WindGeneratingUnit.windGenUnitType ?windGenUnitType
    }
    OPTIONAL {
            SELECT ?GeneratingUnit (group_concat(?fossilFuelType;separator=";") as ?fossilFuelTypeList)
            WHERE {
                    ?FossilFuel a cim:FossilFuel;
                    cim:FossilFuel.fossilFuelType ?fossilFuelType;
                    cim:FossilFuel.ThermalGeneratingUnit ?GeneratingUnit .
            } GROUP BY ?GeneratingUnit
    }
    ?Terminal cim:Terminal.ConductingEquipment ?SynchronousMachine .
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.minQ ?minQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.maxQ ?maxQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.InitialReactiveCapabilityCurve ?ReactiveCapabilityCurve }
    OPTIONAL { ?SynchronousMachine cim:RegulatingCondEq.RegulatingControl ?RegulatingControl }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.qPercent ?qPercent }
}
"""

# CGMES 2.4 requires GeneratingUnit.initialP, which CGMES 3.0 does not have
GENERATORS_CIM16 = """
SELECT *
WHERE {
    ?SynchronousMachine
        a cim:SynchronousMachine ;
        cim:IdentifiedObject.name ?name ;
        cim:SynchronousMachine.type ?type ;
        cim:RotatingMachine.GeneratingUnit ?GeneratingUnit .
    VALUES ?type {
        cim:SynchronousMachineKind.generator
        cim:SynchronousMachineKind.generatorOrCondenser
        cim:SynchronousMachineKind.motor
        cim:SynchronousMachineKind.generatorOrMotor
        cim:SynchronousMachineKind.motorOrCondenser
        cim:SynchronousMachineKind.generatorOrCondenserOrMotor
    }
    OPTIONAL {
        ?SynchronousMachine cim:RotatingMachine.ratedS ?ratedS
    }
    ?GeneratingUnit
        a ?generatingUnitType ;
        cim:GeneratingUnit.minOperatingP ?minP ;
        cim:GeneratingUnit.maxOperatingP ?maxP ;
        cim:GeneratingUnit.initialP ?initialP ;
        cim:IdentifiedObject.name ?nameGeneratingUnit .
    OPTIONAL { ?GeneratingUnit cim:IdentifiedObject.description ?generatingUnitDescription }
    OPTIONAL { ?GeneratingUnit cim:HydroGeneratingUnit.HydroPowerPlant ?HydroPowerPlant
        OPTIONAL {
            ?HydroPowerPlant cim:HydroPowerPlant.hydroPlantStorageType ?hydroPlantStorageType
        }
    }
    OPTIONAL {
        ?GeneratingUnit cim:WindGeneratingUnit.windGenUnitType ?windGenUnitType
    }
    OPTIONAL {
        SELECT ?GeneratingUnit (group_concat(?fossilFuelType;separator=";") as ?fossilFuelTypeList)
        WHERE {
                ?FossilFuel a cim:FossilFuel;
                cim:FossilFuel.fossilFuelType ?fossilFuelType;
                cim:FossilFuel.ThermalGeneratingUnit ?GeneratingUnit .
        } GROUP BY ?GeneratingUnit
    }
    ?Terminal cim:Terminal.ConductingEquipment ?SynchronousMachine .
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.minQ ?minQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.maxQ ?maxQ }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.InitialReactiveCapabilityCurve ?ReactiveCapabilityCurve }
    OPTIONAL { ?SynchronousMachine cim:RegulatingCondEq.RegulatingControl ?RegulatingControl }
    OPTIONAL { ?SynchronousMachine cim:SynchronousMachine.qPercent ?qPercent }
}
"""


def generator_queries(cim_namespace):
    """
    The two queries for synchronous machines. PowSyBl also reads machines with a
    generating unit and condensers separately, and makes a generator of both.
    """
    return [GENERATORS_CIM16 if "cim16" in cim_namespace else GENERATORS_CIM100, CONDENSERS]
