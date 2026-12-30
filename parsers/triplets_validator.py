"""triplets, CIM XML as a table of ID, KEY and VALUE, with a SHACL validator on polars.

Repository: https://github.com/Haigutus/triplets
Reads CIM XML itself.
"""

import logging
import os
from importlib.metadata import version

import triplets
from triplets.export import export_to_nquads
from triplets.validation import shacl

from cgmes_schema import cgmes_schema
from shacl_validator import ShaclValidator

logging.disable(logging.WARNING)


class Validator(ShaclValidator):
    # The report has one property also for a path of several. The shape implies the path.
    INPUT = "CIM XML"
    NOT_REPORTED = ("resultPath",)
    KEEPS_RULES = True

    def __init__(self):
        # Else only the first round reads the schema and compiles the shapes
        triplets.clear_caches()
        cgmes_schema.cache_clear()

    @classmethod
    def get_version(cls):
        return version("triplets")

    @classmethod
    def get_display_name(cls):
        return "triplets"

    @classmethod
    def get_color(cls):
        return "#3498db"

    @classmethod
    def get_tags(cls):
        return ["parser", "validator", "python"]

    def load(self, entry):
        self.schema = cgmes_schema(entry["cgmes_version"])
        self.data = triplets.parse([str(path) for path in entry["files"]], return_type="polars")

    @staticmethod
    def convert(entry, target):
        data = triplets.parse([str(path) for path in entry["files"]], return_type="polars")
        export_to_nquads(data, target, rdf_map=cgmes_schema(entry["cgmes_version"]))

    def compile(self, entry):
        self.shapes = shacl.compile(str(entry["shapes"]))

    def validate(self):
        with triplets.cache_scope():  # else the SPARQL store of every model stays in memory. The shapes stay
            # lexical: warnings of triplets' own, about "1" for a float
            self.report = shacl.validate(self.data, self.shapes, rdf_map=self.schema, rdf_map_scope="*",
                                         engine="polars", lexical=False,
                                         # more than 4 are not faster
                                         max_workers=min(4, len(os.sched_getaffinity(0))))

    def count_triples(self):
        # The table has more rows than the XML has triples: triplets adds objects that
        # describe the file, and an object that is in two files has its class twice
        added = self.data.filter((self.data["KEY"] == "Type") & self.data["VALUE"].is_in(["Distribution", "NamespaceMap"]))
        rows = self.data.filter(~self.data["ID"].is_in(added["ID"].to_list()))
        return rows.select("ID", "KEY", "VALUE").unique().height

    def skipped_rules(self):
        # "shape: reason", so a shape with two reasons is in the list twice
        return len({entry.split(": ")[0] for entry in self.report.attrs["validation"]["skipped_shapes"]})

    def results(self):
        def component(constraint):  # sh:minCount -> MinCountConstraintComponent
            name = constraint.removeprefix("sh:")
            return ("SPARQL" if name == "sparql" else name[0].upper() + name[1:]) + "ConstraintComponent"

        columns = ("ID", "VALUE", "SOURCE_SHAPE", "VIOLATION_TYPE", "SEVERITY")
        report = self.report[list(columns)].astype(object)
        return [(focus, "", value, shape, component(constraint), severity)
                for focus, value, shape, constraint, severity
                in report.where(report.notna(), "").itertuples(index=False)]
