"""Count what is in CIM XML files, using only the standard library.

The ground truth for the load checks comes from here, so it does not depend
on any of the benchmarked tools.
"""

import zipfile
from collections import defaultdict
from pathlib import Path
from xml.etree.ElementTree import iterparse

RDF = "{http://www.w3.org/1999/02/22-rdf-syntax-ns#}"


def object_id(element):
    """The object's ID: rdf:ID="_x" and rdf:about="#_x" name the same object."""
    raw = element.get(RDF + "ID") or element.get(RDF + "about") or ""
    return raw.split("#")[-1].removeprefix("urn:uuid:").removeprefix("_")


def _xml_streams(path):
    """Yield (name, open stream) of an XML file, or of every file in a ZIP."""
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            for name in archive.namelist():
                with archive.open(name) as stream:
                    yield name, stream
    else:
        with open(path, "rb") as stream:
            yield Path(path).name, stream


def count_names(paths):
    """
    Returns:
        dict: name -> {file name: set of object IDs}, for every class
        ("Substation") and every property ("SvVoltage.v"). For the namespace of
        a reference ("http://iec.ch/TC57/CIM100#") the set has an ID and property
        per reference: with the namespace of the CIM schema, these are the
        enumeration values, such as UnitMultiplier.k
    """
    seen = defaultdict(lambda: defaultdict(set))
    for path in paths:
        for file_name, stream in _xml_streams(path):
            # RDF/XML alternates: an object at even depth, its properties one
            # level deeper, and in some writers the next object inside those
            objects = []
            depth = 0
            for event, element in iterparse(stream, events=("start", "end")):
                is_object = (depth + (event == "start")) % 2 == 0
                if event == "start":
                    depth += 1
                    if is_object:
                        objects.append(object_id(element))
                    if objects:
                        name = element.tag.split("}")[-1]
                        seen[name][file_name].add(objects[-1])
                        namespace, hash_sign, _ = element.get(RDF + "resource", "").partition("#")
                        if namespace and hash_sign and name != "type":  # rdf:type names a class
                            seen[namespace + "#"][file_name].add((objects[-1], name))
                else:
                    depth -= 1
                    if is_object:
                        objects.pop()
                    if depth == 1:
                        element.clear()
    return seen


def count_objects(paths, names):
    """Returns: dict name -> number of distinct objects (or enumeration values), over all files."""
    seen = count_names(paths)
    return {name: len(set().union(*seen[name].values())) for name in names}
