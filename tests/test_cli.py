"""Exit status checks for both invocations of a CLI operation."""

import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "benchmarks"))

from cli_benchmark_template import run_command
from cimgo_adapter import check_validation


@pytest.mark.parametrize("memory", [False, True])
def test_exit_status(memory):
    with pytest.raises(subprocess.CalledProcessError):
        run_command([sys.executable, "-c", "exit(1)"], memory=memory)


@pytest.mark.parametrize("memory", [False, True])
def test_cimgo_validation(memory):
    def validate(report, code):
        cmd = [sys.executable, "-c", f"print({report!r}); exit({code})"]
        run_command(cmd, check_validation, memory=memory)

    validate("null", 0)
    validate('[{"Severity":"sh:Warning"}]', 0)
    validate('[{"Severity":"sh:Violation"}]', 1)
    for report, code in [("", 1), ("[]", 1), ("{}", 0), ('[{"Severity":"sh:Violation"}]', 0)]:
        with pytest.raises(ValueError):
            validate(report, code)
    with pytest.raises(subprocess.CalledProcessError):
        validate('[{"Severity":"sh:Violation"}]', 2)
