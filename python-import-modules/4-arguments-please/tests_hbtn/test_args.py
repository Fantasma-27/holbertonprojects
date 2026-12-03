import shutil
import subprocess
import sys

from pytest_hbtn import RunPython, StudentFile

SCRIPT = "args.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_no_arguments(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "0 arguments.\n"
    assert r.stderr == ""


def test_one_argument(run_python: RunPython) -> None:
    r = run_python(SCRIPT, argv=["Hello"])
    assert r.returncode == 0
    assert r.stdout == "1 argument:\n1: Hello\n"
    assert r.stderr == ""


def test_six_arguments(run_python: RunPython) -> None:
    r = run_python(SCRIPT, argv=["Hello", "Welcome", "To", "The", "Best", "School"])
    assert r.returncode == 0
    assert r.stdout == "6 arguments:\n1: Hello\n2: Welcome\n3: To\n4: The\n5: Best\n6: School\n"
    assert r.stderr == ""


def test_prints_nothing_when_imported(student_file: StudentFile, tmp_path) -> None:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    r = subprocess.run(
        [sys.executable, "-B", "-c", "import args"],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        timeout=5.0,
    )
    assert r.returncode == 0
    assert r.stdout == ""
