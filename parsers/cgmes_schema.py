"""The CGMES schemas of triplets, which give every value its datatype."""

import json
from functools import cache

from triplets.export_schema import schemas

FILES = {"2.4.15": schemas.ENTSOE_CGMES_2_4_15_552_ED1, "3.0": schemas.ENTSOE_CGMES_3_0_0_552_ED1}


@cache
def cgmes_schema(version):
    """
    The schema as a dict, with one correction: triplets 0.3.0rc2 has the header
    value Model.version as a string, ENTSO-E's RDFS and shapes have an integer.
    Every other datatype is equal to the official shapes.
    """
    with open(FILES[version]) as file:
        schema = json.load(file)
    for profile in schema.values():
        if isinstance(profile, dict) and "Model.version" in profile:
            profile["Model.version"]["xsd:type"] = "xsd:integer"
    return schema
