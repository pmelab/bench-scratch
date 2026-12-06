import os
import subprocess
import sys
from pathlib import Path

import pytest

from scratch.numbers import main


def run(capsys, *argv):
    code = main(list(argv))
    out, err = capsys.readouterr()
    return code, out, err


@pytest.mark.parametrize(
    "argv, expected",
    [
        (["mean", "1", "2", "3", "4"], "2.5"),
        (["median", "1", "3", "5"], "3.0"),
        (["median", "1", "2", "3", "4"], "2.5"),
        (["percentile", "--p", "25", "1", "2", "3", "4", "5"], "2.0"),
        (["percentile", "1", "2", "3", "4", "5", "--p", "25"], "2.0"),
        (["percentile", "1", "2", "--p", "25", "3", "4", "5"], "2.0"),
        (["mean", "-3", "3"], "0.0"),
        (["mean", "--", "-1e5", "2"], "-49999.0"),
    ],
)
def test_prints_result_and_returns_0(capsys, argv, expected):
    code, out, err = run(capsys, *argv)
    assert (code, out, err) == (0, expected + "\n", "")


@pytest.mark.parametrize(
    "argv",
    [
        [],
        ["sum", "1", "2"],
        ["mean"],
        ["mean", "1", "x"],
        ["mean", "nan"],
        ["median", "1", "inf"],
        ["mean", "1", "-inf"],
        ["percentile", "nan", "--p", "50"],
        ["percentile", "1", "2"],
        ["percentile", "--p", "x", "1", "2"],
        ["percentile", "--p", "101", "1", "2"],
        ["percentile", "--p", "-1", "1", "2"],
        ["percentile", "--p", "nan", "1", "2"],
        ["mean", "--p", "50", "1", "2"],
        ["median", "1", "2", "--p", "50"],
    ],
)
def test_bad_input_prints_one_error_line_and_returns_2(capsys, argv):
    code, out, err = run(capsys, *argv)
    assert code == 2
    assert out == ""
    assert err.endswith("\n")
    assert err.count("\n") == 1
    assert err.startswith("scratch.numbers: error: ")


def test_help_returns_0(capsys):
    code, out, _ = run(capsys, "--help")
    assert code == 0
    assert "usage:" in out


def test_python_dash_m_entry_point():
    root = Path(__file__).resolve().parents[1]
    env = {**os.environ, "PYTHONPATH": str(root / "src")}
    ok = subprocess.run(
        [sys.executable, "-m", "scratch.numbers", "mean", "1", "2", "3", "4"],
        capture_output=True, text=True, env=env, cwd=root,
    )
    assert (ok.returncode, ok.stdout, ok.stderr) == (0, "2.5\n", "")
    bad = subprocess.run(
        [sys.executable, "-m", "scratch.numbers", "sum", "1"],
        capture_output=True, text=True, env=env, cwd=root,
    )
    assert bad.returncode == 2
    assert bad.stdout == ""
    assert bad.stderr.count("\n") == 1


def test_import_has_no_side_effects():
    root = Path(__file__).resolve().parents[1]
    env = {**os.environ, "PYTHONPATH": str(root / "src")}
    r = subprocess.run(
        [sys.executable, "-c", "import scratch.numbers"],
        capture_output=True, text=True, env=env, cwd=root,
    )
    assert (r.returncode, r.stdout, r.stderr) == (0, "", "")
