#!/usr/bin/env python3
"""Compare the versions pinned in tool-configs/ with the latest stable releases.

Reads every tool-configs/*/pyproject.toml (PyPI) and pom.xml (Maven Central).
Not covered: gmss.csproj (NuGet), what the dockerfiles name (libcimpp, pybind11, uv,
base images) and GraphDB, which stays on 10.8.x (11.x needs a licence file).

Usage: uv run python tools/check_versions.py
"""

import json
import re
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

from packaging.requirements import Requirement
from packaging.version import InvalidVersion, Version

CONFIGS = Path(__file__).parent.parent / "tool-configs"


def pypi_latest(package):
    with urlopen(f"https://pypi.org/pypi/{package}/json", timeout=10) as response:
        return json.load(response)["info"]["version"]


def maven_latest(group, artifact):
    """Newest version without a pre-release qualifier (<release> can be an alpha)."""
    url = f"https://repo1.maven.org/maven2/{group.replace('.', '/')}/{artifact}/maven-metadata.xml"
    with urlopen(url, timeout=10) as response:
        versions = re.findall(r"<version>([\d.]+)</version>", response.read().decode())
    return str(max(versions, key=Version))


def pins():
    """Yield (tool, package, pinned version, function that finds the latest)."""
    for path in sorted(CONFIGS.glob("*/pyproject.toml")):
        for dependency in tomllib.loads(path.read_text())["project"]["dependencies"]:
            requirement = Requirement(dependency)
            pinned = next(iter(requirement.specifier)).version
            yield path.parent.name, requirement.name, pinned, lambda name=requirement.name: pypi_latest(name)

    for path in sorted(CONFIGS.glob("*/pom.xml")):
        text = path.read_text()
        for group, artifact, version in re.findall(
                r"<dependency>\s*<groupId>(.*?)</groupId>\s*<artifactId>(.*?)</artifactId>\s*<version>(.*?)</version>", text):
            if group.startswith("com.ontotext"):
                continue
            if name := re.fullmatch(r"\$\{(.*)\}", version):
                version = re.search(f"<{re.escape(name[1])}>(.*?)<", text)[1]
            yield path.parent.name, artifact, version, lambda g=group, a=artifact: maven_latest(g, a)


def main():
    rows = list(pins())
    with ThreadPoolExecutor(8) as pool:
        latest = list(pool.map(lambda row: row[3](), rows))
    for (tool, package, pinned, _), newest in zip(rows, latest):
        try:
            note = "" if Version(pinned) >= Version(newest) else f"-> {newest}"
        except InvalidVersion:
            note = f"latest: {newest}"
        print(f"{tool:15} {package:20} {pinned:12} {note}")


if __name__ == "__main__":
    main()
