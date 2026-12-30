"""Thin wrapper around the cimgo CLI for subprocess-based benchmarking.

cimgo is a Go binary with no Python bindings, so we call it via subprocess
(see benchmarks/cli_benchmark_template.py). This module provides the binary
resolution and command builders shared by both benchmark files.
"""

import json
import os
import shutil

DISPLAY_NAME = "cimgo"
COLOR = "#2ecc71"
BINARY_NAME = "cimcli-linux-amd64"


def get_cimgo_bin():
    """Find the cimgo binary via env var or PATH."""
    return os.environ.get("CIMGO_BIN") or shutil.which(BINARY_NAME)


def validate_cmd(binary, files, tmp_dir):
    """Build `cimgo validate -json` command (exits 1 on violations - expected)."""
    return [binary, "validate", "-json"] + [str(f) for f in files]


def check_validation(result):
    """cimgo v0.0.5 exits 1 both on read errors and on sh:Violation."""
    if result.returncode not in (0, 1):
        result.check_returncode()
    entries = json.loads(result.stdout)
    if entries is None:  # Go marshals a nil slice as null
        entries = []
    if not isinstance(entries, list) or not all(
        isinstance(item, dict) and isinstance(item.get("Severity"), str) for item in entries
    ):
        raise ValueError("Invalid cimgo validation report")
    violations = any(item["Severity"] == "sh:Violation" for item in entries)
    if result.returncode != int(violations):
        raise ValueError(f"cimgo exit {result.returncode} disagrees with validation report")


def convert_cmd(binary, files, tmp_dir):
    """Build `cimgo convert -to json` command."""
    return [binary, "convert", "-to", "json", "-out", str(tmp_dir / "output.json")] + [
        str(f) for f in files
    ]
