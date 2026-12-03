import shutil
import subprocess
import sys

from pytest_hbtn import RunPython, StudentFile

SCRIPT = "infinite_add.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_no_arguments(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "0\n"
    assert r.stderr == ""


def test_two_arguments(run_python: RunPython) -> None:
    r = run_python(SCRIPT, argv=["79", "10"])
    assert r.returncode == 0
    assert r.stdout == "89\n"
    assert r.stderr == ""


def test_negative_arguments(run_python: RunPython) -> None:
    r = run_python(SCRIPT, argv=["79", "10", "-40", "-300", "89"])
    assert r.returncode == 0
    assert r.stdout == "-162\n"
    assert r.stderr == ""


def test_large_numbers(run_python: RunPython) -> None:
    r = run_python(SCRIPT, argv=["123456789012345678901234567890", "987654321098765432109876543210"])
    assert r.returncode == 0
    assert r.stdout == "1111111110111111111011111111100\n"
    assert r.stderr == ""


def test_prints_nothing_when_imported(student_file: StudentFile, tmp_path) -> None:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    r = subprocess.run(
        [sys.executable, "-B", "-c", "import infinite_add"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=5.0,
    )
    assert r.returncode == 0
    assert r.stdout == ""
