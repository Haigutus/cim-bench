"""cimoxide, CGMES classes and validation in Rust, with the rules of ENTSO-E's shape files.

Repository: https://github.com/m-mirz/cimoxide
Reads CIM XML itself. All rules come from the shape files, the SPARQL rules run as they are
written, with Oxigraph. Differences with the engines:
- It decides itself which rules apply, from the headers of the files. Results of rules that are
  not in the entry are left out here, but the time to find them is included.
- It reads the shape files and not the one file of the entry, and only when it validates.
- It writes "global" as the object of a rule about the whole model, such as "only
  one Substation". The shapes name an object (sh:targetNode), which is used here.

It reads the rules once in a process, with the first model, and has no call to forget them. So
only the first validator of a process runs in it. Every later one has a process of its own,
whose start is not timed: each round reads the files again, and CGMES 2.4.15 and 3.0 do not mix.
"""

import os
import pickle
import re
import subprocess
import sys
import weakref

import cimoxide

from cimoxide_adapter import CimoxideAdapter
from shacl_validator import ShaclValidator
from validation import ROOT

SHAPES = ROOT / "data" / "shapes"
RDF_TYPE = " <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> "
SH = "http://www.w3.org/ns/shacl#"


class Model:
    """The files of an entry in cimoxide."""

    def load(self, files, profiles=None):
        """profiles: folder with the shape files, for the whole process. Without it the built-in rules."""
        if profiles:
            os.environ["CIMOXIDE_PROFILES"] = profiles
        self.files = cimoxide.ModelSet(files)

    def validate(self):
        self.violations = self.files.validate(common=True, strict=True)

    def found(self):
        """Every result: object, rule as prefix:name, severity."""
        return [(violation.object_id, violation.rule_id, violation.severity) for violation in self.violations]

    def count_objects(self):
        return len(self.files.dataset())


def stop(process):
    """The process ends when its input does. Wait, so that the next round does not run beside it."""
    process.stdin.close()
    process.wait()
    process.stdout.close()


class OtherProcess:
    """A Model in a new process, with the same methods."""

    def __init__(self):
        self.process = subprocess.Popen([sys.executable, __file__], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
        weakref.finalize(self, stop, self.process)
        self.answer()  # it has started

    def answer(self):
        result = pickle.load(self.process.stdout)
        if isinstance(result, Exception):
            raise result
        return result

    def call(self, method, *arguments):
        pickle.dump((method, arguments), self.process.stdin)
        self.process.stdin.flush()
        return self.answer()

    def load(self, files, profiles):
        self.call("load", files, profiles)

    def validate(self):
        self.call("validate")

    def found(self):
        return self.call("found")

    def count_objects(self):
        return self.call("count_objects")


def serve():
    """Answer the calls of an OtherProcess."""
    model, calls, answers = Model(), sys.stdin.buffer, sys.stdout.buffer
    result = None
    while True:
        pickle.dump(result, answers)
        answers.flush()
        try:
            method, arguments = pickle.load(calls)
        except EOFError:
            return
        try:
            result = getattr(model, method)(*arguments)
        except Exception as error:
            result = error


class Validator(ShaclValidator):
    INPUT = "CIM XML"
    NOTE = "reads the shapes while it validates"
    KEEPS_RULES = True
    NOT_REPORTED = ("resultPath", "value", "sourceConstraintComponent")
    used = False  # whether this process has read rules

    def __init__(self):
        self.model = OtherProcess() if Validator.used else Model()
        Validator.used = True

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
        self.entry = entry
        profiles = SHAPES / f"cgmes-{entry['cgmes_version']}" / "CGMES"
        self.model.load([str(path) for path in entry["files"]], str(profiles))

    def compile(self, entry):
        """Nothing to do, see NOTE."""

    def validate(self):
        self.model.validate()

    def check_loaded(self, entry):
        with entry["data"].open(encoding="utf-8") as data:
            expected = len({line.split(" ", 1)[0] for line in data if RDF_TYPE in line})
        if (objects := self.model.count_objects()) != expected:
            raise ValueError(f"{objects} objects loaded, expected {expected}")

    def target_nodes(self):
        """The sh:targetNode of every rule that has one."""
        shapes = self.entry["shapes"].read_text(encoding="utf-8").splitlines()
        triples = [line.removesuffix(" .").split(" ", 2) for line in shapes]
        nodes = {shape: node.strip("<>") for shape, predicate, node in triples if predicate == f"<{SH}targetNode>"}
        return {rule.strip("<>"): nodes[shape] for shape, predicate, rule in triples
                if predicate == f"<{SH}property>" and shape in nodes}

    def results(self):
        targets = self.target_nodes()
        # cimoxide writes a rule as prefix:name, so find the rules of the entry that can have this name
        names = {}
        for path in (SHAPES / f"cgmes-{self.entry['cgmes_version']}" / "CGMES").rglob("*.ttl"):
            for prefix, iri in re.findall(r"@prefix\s+([\w-]+):\s*<([^>]+)>", path.read_text(encoding="utf-8")):
                for rule in self.entry["rules"]:
                    if rule.startswith(iri):
                        names.setdefault(f"{prefix}:{rule.removeprefix(iri)}", set()).add(rule)
        if ambiguous := {name for name, rules in names.items() if len(rules) > 1}:
            raise ValueError(f"more than one rule for {ambiguous}")
        return [(targets.get(rule) if focus == "global" else focus.removeprefix("_"), "", "", rule, "",
                 severity.split(":")[-1])
                for focus, name, severity in self.model.found() for rule in names.get(name, ())]


if __name__ == "__main__":
    serve()
