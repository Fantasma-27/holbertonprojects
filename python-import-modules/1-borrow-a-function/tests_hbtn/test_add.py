import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

SCRIPT = "add.py"
MODULE = "adder.py"
ADDER = '''def add(a, b):
    """Return the sum of a and b."""
    return a + b
'''


def _run(student_file: StudentFile, tmp_path, command: list[str]) -> subprocess.CompletedProcess[str]:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    (tmp_path / MODULE).write_text(ADDER)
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


def test_prints_the_addition(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, [SCRIPT])
    assert r.returncode == 0
    assert r.stdout == "1 + 2 = 3\n"
    assert r.stderr == ""


def test_prints_nothing_when_imported(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, ["-c", "import add"])
    assert r.returncode == 0
    assert r.stdout == ""
