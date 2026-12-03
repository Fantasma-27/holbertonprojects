import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import RunPython, StudentFile, StudentModule

SCRIPT = "rectangle.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_area(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    module = student_module(SCRIPT)
    assert module.area(3, 4) == 12
    assert module.area(10, 0) == 0
    assert capsys.readouterr().out == ""


def test_perimeter(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    module = student_module(SCRIPT)
    assert module.perimeter(3, 4) == 14
    assert module.perimeter(10, 1) == 22
    assert capsys.readouterr().out == ""


def test_runs_as_a_script(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "3 x 4: area 12, perimeter 14\n"
    assert r.stderr == ""


def test_prints_nothing_when_imported(student_file: StudentFile, tmp_path) -> None:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    r = subprocess.run(
        [sys.executable, "-B", "-c", "import rectangle"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=5.0,
    )
    assert r.returncode == 0
    assert r.stdout == ""
