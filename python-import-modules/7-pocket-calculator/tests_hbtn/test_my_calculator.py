import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

SCRIPT = "my_calculator.py"
MODULE = "calculator.py"
USAGE = "Usage: python3 my_calculator.py <a> <operator> <b>\n"
UNKNOWN = "Unknown operator. Available operators: +, -, * and /\n"
CALCULATOR = '''def add(a, b):
    """Return a + b."""
    return a + b


def sub(a, b):
    """Return a - b."""
    return a - b


def mul(a, b):
    """Return a * b."""
    return a * b


def div(a, b):
    """Return a / b, as an integer."""
    return int(a / b)
'''


def _run(student_file: StudentFile, tmp_path, command: list[str]) -> subprocess.CompletedProcess[str]:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    (tmp_path / MODULE).write_text(CALCULATOR)
    return subprocess.run(
        [sys.executable, "-B", *command],
        cwd=tmp_path,
        env={"PATH": os.environ.get("PATH", "")},
        capture_output=True,
        text=True,
        timeout=5.0,
    )


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_usage_without_arguments(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, [SCRIPT])
    assert r.returncode == 1
    assert r.stdout == USAGE


def test_addition(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, [SCRIPT, "3", "+", "5"])
    assert r.returncode == 0
    assert r.stdout == "3 + 5 = 8\n"
    assert r.stderr == ""


def test_multiplication(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, [SCRIPT, "3", "*", "5"])
    assert r.returncode == 0
    assert r.stdout == "3 * 5 = 15\n"
    assert r.stderr == ""


def test_unknown_operator(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, [SCRIPT, "3", "H", "5"])
    assert r.returncode == 1
    assert r.stdout == UNKNOWN


def test_prints_nothing_when_imported(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, ["-c", "import my_calculator"])
    assert r.returncode == 0
    assert r.stdout == ""
