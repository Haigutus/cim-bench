"""The validation entries, and how the results of two SHACL engines are compared.

tools/prepare_validation.py reads the manifests (validation/*.ttl) and writes
everything an engine needs to validation/build. Tool images only read that, so
they need neither triplets nor an RDF library for the manifests.
"""

import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent
BUILD = ROOT / "validation" / "build"

# One result as a tuple of N-Triples terms, or "" where an engine has none
FIELDS = ("focusNode", "resultPath", "value", "sourceShape", "sourceConstraintComponent", "resultSeverity")


def load_entries(manifest):
    """
    Returns:
        dict: entry name -> {"label", "cgmes_version", "files" (CIM XML), "data"
        (N-Quads), "shapes" (N-Triples), "rules" (IRIs of the shapes), "triples", "expected"}
    """
    entries = json.loads((BUILD / f"{manifest}.json").read_text())
    for entry in entries.values():
        entry["files"] = [ROOT / path for path in entry["files"]]
        entry["data"], entry["shapes"] = ROOT / entry["data"], ROOT / entry["shapes"]
    return entries


def short(term):
    """A term without what tools write differently: datatype, namespace, uuid prefix."""
    if not term:
        return ""
    if term.startswith("_:"):
        return "_:"
    if literal := re.fullmatch(r'"(.*)"(\^\^<.*>|@[\w-]+)?', term, re.DOTALL):
        return literal[1]
    return re.split(r"[#/]|urn:uuid:", term.strip("<>"))[-1]


def number(text):
    """Numbers by their value, because some engines store "30" as 30.0."""
    try:
        return f"{float(text):.6g}"
    except ValueError:
        return text


def comparable(row):
    """The row in the form that is compared. Rules with the same name exist in
    several shape files, so the shape keeps its full IRI."""
    focus, path, value, shape, component, severity = row
    shape = "_:" if shape.startswith("_:") else shape.strip("<>")
    return (short(focus), short(path), number(short(value)), shape, short(component), short(severity))


def compare(rows, expected, ignore=()):
    """
    Compare two lists of results. The same result twice counts twice.

    Args:
        ignore: names of FIELDS that the engine does not report

    Returns:
        (missing, extra): Counters of comparable rows
    """
    def reduce(rows):
        return Counter(tuple("" if name in ignore else term for name, term in zip(FIELDS, comparable(row)))
                       for row in rows)
    found, wanted = reduce(rows), reduce(expected)
    return wanted - found, found - wanted
