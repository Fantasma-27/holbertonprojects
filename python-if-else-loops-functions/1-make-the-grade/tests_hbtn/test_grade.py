import subprocess
import sys
from pathlib import Path

import pytest
from pytest_hbtn import StudentFile

SCRIPT = "grade.py"
CALL = "random.randint(0, 100)"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


@pytest.mark.parametrize(
    ("score", "expected"),
    [(87, "Score 87: B\n"), (100, "Score 100: A\n"), (59, "Score 59: F\n")],
)
def test_prints_the_grade(student_file: StudentFile, tmp_path: Path, score: int, expected: str) -> None:
    src = student_file(SCRIPT).read_text()
    assert CALL in src, f"keep the starter line: score = {CALL}"
    script = tmp_path / SCRIPT
    script.write_text(src.replace(CALL, str(score), 1))
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=5.0)
    assert r.returncode == 0
    assert r.stdout == expected
    assert r.stderr == ""
