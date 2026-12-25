"""The JSON of a run: never that of an older run, and with the validations that have no time.

pytest-benchmark writes no JSON if no test reaches its timed part. Then an older file
would stay, and an engine that fails everywhere would keep its old times.
"""

import json
import sys

import pytest


def not_timed():
    return getattr(sys.modules.get("shacl_validation"), "NOT_TIMED", [])


def pytest_configure(config):
    if path := config.getoption("benchmark_json", None):
        path.unlink(missing_ok=True)


def pytest_benchmark_update_json(output_json):
    if not_timed():
        output_json["not_timed"] = not_timed()


@pytest.hookimpl(trylast=True)  # after pytest-benchmark
def pytest_sessionfinish(session):
    path = session.config.getoption("benchmark_json", None)
    if path and not_timed() and not path.exists():
        path.write_text(json.dumps({"benchmarks": [], "not_timed": not_timed()}))
