"""The CGMES schemas of triplets, which give every value its datatype."""

import json
from functools import cache

from triplets.export_schema import schemas

FILES = {"2.4.15": schemas.ENTSOE_CGMES_2_4_15_552_ED1, "3.0": schemas.ENTSOE_CGMES_3_0_0_552_ED1}


@cache
def cgmes_schema(version):
    with open(FILES[version]) as file:
        return json.load(file)
