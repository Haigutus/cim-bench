"""cimoxide, CGMES classes and validation rules in Rust.

Repository: https://github.com/m-mirz/cimoxide
Reads CIM XML itself. Most rules are its own, written in Rust from ENTSO-E's
shapes for CGMES 3.0; only the SPARQL rules come from the shape files. So a change
in the shapes does not change every rule. Other differences with the engines:
- One call loads and validates, and returns only the violations. check_loaded()
  therefore reads the files again, with the same reader, and counts the objects.
- It decides itself which rules apply. Results of rules that are not in the entry
  are left out here, but the time to find them is included.
- It writes "global" as the object of a rule about the whole model, such as "only
  one Substation". The shapes name an object (sh:targetNode), which is used here.
"""

import os
import re

from shacl_validator import ShaclValidator
from validation import ROOT

PROFILES = ROOT / "data" / "shapes" / "cgmes-3.0" / "CGMES"
os.environ["CIMOXIDE_PROFILES"] = str(PROFILES)

import cimoxide
from cimoxide_adapter import CimoxideAdapter

RDF_TYPE = " <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> "
SH = "http://www.w3.org/ns/shacl#"


class Validator(ShaclValidator):
    INPUT = "CIM XML"
    NOTE = ("runs its own version of most rules, and only the SPARQL rules of the shapes. On whole models it leaves out, "
            "by choice, a rule with a known error that gives almost all results here")
    CGMES_VERSIONS = ("3.0",)
    NOT_REPORTED = ("resultPath", "value", "sourceConstraintComponent")

    @classmethod
    def get_version(cls):
        return CimoxideAdapter.get_version()

    @classmethod
    def get_display_name(cls):
        return CimoxideAdapter.get_display_name()

    @classmethod
    def get_color(cls):
        return CimoxideAdapter.get_color()

    @classmethod
    def get_tags(cls):
        return ["parser", "typed-model", "validator", "python", "rust"]

    def load(self, entry):
        self.files = [str(path) for path in entry["files"]]

    def compile(self, entry):
        self.rules, self.shapes = entry["rules"], entry["shapes"]

    def validate(self):
        self.violations = cimoxide.validate_files(self.files, sparql=True, common=True)

    def check_loaded(self, entry):
        with entry["data"].open(encoding="utf-8") as data:
            expected = len({line.split(" ", 1)[0] for line in data if RDF_TYPE in line})
        if (objects := len(cimoxide.CimDataset.decode_files(self.files))) != expected:
            raise ValueError(f"{objects} objects loaded, expected {expected}")

    def target_nodes(self):
        """The sh:targetNode of every rule that has one."""
        triples = [line.removesuffix(" .").split(" ", 2) for line in self.shapes.read_text(encoding="utf-8").splitlines()]
        nodes = {shape: node.strip("<>") for shape, predicate, node in triples if predicate == f"<{SH}targetNode>"}
        return {rule.strip("<>"): nodes[shape] for shape, predicate, rule in triples
                if predicate == f"<{SH}property>" and shape in nodes}

    def results(self):
        targets = self.target_nodes()
        # cimoxide writes a rule as prefix:name, so find the rules of the entry that can have this name
        names = {}
        for path in (PROFILES / "SHACL").glob("*.ttl"):
            for prefix, iri in re.findall(r"@prefix\s+([\w-]+):\s*<([^>]+)>", path.read_text(encoding="utf-8")):
                for rule in self.rules:
                    if rule.startswith(iri):
                        names.setdefault(f"{prefix}:{rule.removeprefix(iri)}", set()).add(rule)
        if ambiguous := {name for name, found in names.items() if len(found) > 1}:
            raise ValueError(f"more than one rule for {ambiguous}")
        return [(targets.get(rule) if violation.object_id == "global" else violation.object_id.removeprefix("_"),
                 "", "", rule, "", violation.severity.split(":")[-1])
                for violation in self.violations for rule in names.get(violation.rule_id, ())]
