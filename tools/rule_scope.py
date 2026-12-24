"""Which SHACL rules are for one file, and which are for the whole model.

The split is the one that ReliCapGrid uses to validate with triplets
(buildScripts/validate_instances.py in github.com/entsoe/relicapgrid):

- FILE: how many values a property has, which properties and classes a file may
  have. These are about the file. On a whole model they would count the
  statements of all files together, and reject the classes of other profiles.
- MODEL: everything else. A rule that follows a reference needs the file with
  the other object, for example the boundary data. On one file it reports
  correct references as violations, and cannot check the others.

ENTSO-E's shapes for CGMES 3.0 have the FILE rules in the "Simple" files. The
"Complex" files are MODEL rules, also when they count: they count the objects
at the end of a path. The shapes for CGMES 2.4.15 have one file per profile.
"""

from rdflib import RDF, SH

FILE, MODEL = "rules for one file", "rules for the whole model"

COUNTS = {SH.minCount, SH.maxCount, SH.closed, SH.ignoredProperties}

# Rules that count all objects of a class in the data. They are meant for one file:
# on a whole model they also count the objects of the boundary and common data
# (https://github.com/entsoe/CGMES-AP/issues/60)
OBJECT_COUNTS = ("#GeographicalRegion-EQ__4", "#Substation-count", "/ClassCount-property")

TARGETS = (SH.targetClass, SH.targetNode, SH.targetSubjectsOf, SH.targetObjectsOf, SH.target)
NOT_RULES = {*TARGETS, SH.path, SH.property, SH.deactivated, SH.severity, SH.message,
             SH.name, SH.description, SH.order, SH.group}


def rules(graph, shape):
    """The predicates of a shape that are constraints."""
    return {predicate for predicate in graph.predicates(shape)
            if predicate.startswith(str(SH)) and predicate not in NOT_RULES}


def file_rules(graph, shape, simple):
    """The part of rules() that is for one file."""
    found = rules(graph, shape)
    if str(shape).endswith(OBJECT_COUNTS):
        return found
    if not simple:
        return set()
    class_allowed = {SH["in"]} if graph.value(shape, SH.path) == RDF.type else set()
    return found & (COUNTS | class_allowed)


def keep_scope(graph, scope, simple):
    """
    Remove the rules of the other scope from the shapes graph of one file.

    Args:
        scope: FILE or MODEL
        simple: False for a Complex file of CGMES 3.0

    Returns:
        IRIs of the shapes that still have a rule
    """
    shapes = {shape for target in TARGETS for shape in graph.subjects(target, None)}
    todo = list(shapes)
    while todo:
        todo += (found := set(graph.objects(todo.pop(), SH.property)) - shapes)
        shapes |= found

    for shape in shapes:
        of_file = file_rules(graph, shape, simple)
        for predicate in (rules(graph, shape) - of_file if scope == FILE else of_file):
            graph.remove((shape, predicate, None))

    active = {shape for shape in shapes if rules(graph, shape)}
    for shape in shapes - active:
        for parent in list(graph.subjects(SH.property, shape)):
            # The properties of a closed shape are also its list of allowed properties
            if (parent, SH.closed, None) not in graph:
                graph.remove((parent, SH.property, shape))
    return {str(shape) for shape in active}
