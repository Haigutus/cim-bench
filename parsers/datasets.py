"""Dataset definitions for CIM-bench."""

import atexit
import shutil
import tempfile
import zipfile
from functools import cache
from pathlib import Path

# Base IRI for RDF tools. With the same base for every file, an object that is
# rdf:ID="_x" in one file and rdf:about="#_x" in the next is one object.
BASE_IRI = "http://cim-bench/"

_ROOT = Path(__file__).parent.parent
_RELICAPGRID = _ROOT / "data" / "relicapgrid" / "Instance" / "Grid"

# "expected" is the ground truth that every load is verified against, counted
# from the XML itself (tools/dataset_truth.py). A name with a dot counts the
# objects that have that property and occurs in one source file only, so a
# file that was not loaded shows as 0. A name without a dot counts the distinct
# objects of a class; SynchronousMachine is in EQ and in SSH, so a load that
# does not merge the files shows as twice the number.
# "totals" are the sums of all values of a property, with three decimals. The
# results of the queries are checked against them.
DATASETS = {
    "svedala_igm_cgmes_3": {
        "EQ": _RELICAPGRID / "IGM_Svedala" / "20220615T2230Z__Svedala_EQ_1.xml",
        "SSH": _RELICAPGRID / "IGM_Svedala" / "20220615T2230Z_2D_Svedala_SSH_1.xml",
        "SV": _RELICAPGRID / "IGM_Svedala" / "20220615T2230Z_2D_Svedala_SV_1.xml",
        "TP": _RELICAPGRID / "IGM_Svedala" / "20220615T2230Z_2D_Svedala_TP_1.xml",
        "COMMON": _RELICAPGRID / "CommonAndBoundaryData" / "CommonData_and_Boundary_merged.xml",
        "_metadata": {
            "cgmes_version": "3.0",
            "cim_namespace": "http://iec.ch/TC57/CIM100#",
            "enumeration_values": 399,  # in this namespace, to check an export
            "size_mb": 7.3,
            "description": "Svedala IGM - Small Swedish test network",
            "expected": {
                "ACLineSegment.r": 97,             # EQ
                "EnergyConsumer.p": 73,            # SSH
                "SvVoltage.v": 118,                # SV
                "Terminal.TopologicalNode": 3536,  # TP
                "BaseVoltage.nominalVoltage": 20,  # COMMON
                "SynchronousMachine": 39,          # EQ + SSH
                "Substation": 57,                  # EQ + COMMON
            },
            "totals": {"ACLineSegment.r": 296.098, "RotatingMachine.ratedS": 18468},
        },
    },
    "realgrid_cgmes_2_4": {
        "ZIP": _ROOT / "data/triplets/test_data/TestConfigurations_packageCASv2.0/RealGrid/CGMES_v2.4.15_RealGridTestConfiguration_v2.zip",
        "_metadata": {
            "cgmes_version": "2.4.15",
            "cim_namespace": "http://iec.ch/TC57/2013/CIM-schema-cim16#",
            "enumeration_values": 41423,
            "size_mb": 86.5,  # uncompressed
            "size_mb_compressed": 3.7,
            "description": "RealGrid - Large pan-European test configuration",
            "expected": {
                "ACLineSegment.r": 7561,            # EQ
                "EnergyConsumer.p": 6687,           # SSH
                "SvVoltage.v": 6258,                # SV
                "Terminal.TopologicalNode": 26488,  # TP
                "SynchronousMachine": 1347,         # EQ + SSH
                "Substation": 4875,                 # EQ
            },
            "totals": {"ACLineSegment.r": 10431.004, "RotatingMachine.ratedS": 148892.265},
        },
    },
}


@cache
def dataset_files(dataset_key):
    """Every XML file of the dataset, as plain files in one temporary directory.

    The harness calls this before anything is timed. All tools then load the
    same files from disk, and unpacking or repacking is in nobody's load time.
    """
    dataset = DATASETS[dataset_key]
    temp_dir = tempfile.TemporaryDirectory(prefix="cim-bench-")
    atexit.register(temp_dir.cleanup)
    target = Path(temp_dir.name)
    if "ZIP" in dataset:
        with zipfile.ZipFile(dataset["ZIP"]) as archive:
            archive.extractall(target)
    else:
        for path in (path for role, path in dataset.items() if role != "_metadata"):
            shutil.copy(path, target)
    return sorted(target.glob("*.xml"))


def dataset_dir(dataset_key):
    """The directory of dataset_files, for tools that load a directory."""
    return dataset_files(dataset_key)[0].parent


def cim_namespace(dataset_key):
    return DATASETS[dataset_key]["_metadata"]["cim_namespace"]
