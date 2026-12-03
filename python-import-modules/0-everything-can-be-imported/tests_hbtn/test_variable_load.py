import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

SCRIPT = "variable_load.py"
MODULE = "constants.py"


def _run(student_file: StudentFile, tmp_path, module_source: str) -> subprocess.CompletedProcess[str]:
    shutil.copy(student_file(SCRIPT), tmp_path / SCRIPT)
    (tmp_path / MODULE).write_text(module_source)
    return subprocess.run(
        [sys.executable, "-B", SCRIPT],
        cwd=tmp_path,
        env={"PATH": os.environ.get("PATH", "")},
        capture_output=True,
        text=True,
        timeout=5.0,
    )


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_the_value_of_a(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, "a = 98\n")
    assert r.returncode == 0
    assert r.stdout == "98\n"
    assert r.stderr == ""
