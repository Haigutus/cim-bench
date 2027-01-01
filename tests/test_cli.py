"""Checks of the runs of a CLI operation."""

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path[:0] = [str(ROOT / "parsers"), str(ROOT / "benchmarks")]

from cimgo_adapter import check_validation
from cli_benchmark_template import checked_run, run_command


def command(code, output=""):
    return [sys.executable, "-c", f"print({output!r}); exit({code})"]


def test_a_failed_command_is_an_error():
    assert checked_run(command(0))[1] == 0
    run_command(command(0))
    for run in (checked_run, run_command):
        with pytest.raises(subprocess.CalledProcessError):
            run(command(1))


def test_timed_run_ends_like_the_checked_run():
    """cimgo validate ends with 1 when it finds violations."""
    run_command(command(1), expected_code=1)
    with pytest.raises(subprocess.CalledProcessError):
        run_command(command(0), expected_code=1)


@pytest.mark.parametrize("report, code", [("null", 0), ('[{"Severity":"sh:Warning"}]', 0), ('[{"Severity":"sh:Violation"}]', 1)])
def test_cimgo_validation(report, code):
    assert checked_run(command(code, report), check_validation)[1] == code


@pytest.mark.parametrize("report, code", [("", 1), ("[]", 1), ("{}", 0), ('[{"Severity":"sh:Violation"}]', 0)])
def test_cimgo_report_that_does_not_fit_the_exit_code(report, code):
    with pytest.raises(ValueError):
        checked_run(command(code, report), check_validation)


def test_cimgo_crash():
    with pytest.raises(subprocess.CalledProcessError):
        checked_run(command(2, '[{"Severity":"sh:Violation"}]'), check_validation)
