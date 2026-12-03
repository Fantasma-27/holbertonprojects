import subprocess
import sys
from pathlib import Path

import pytest
from pytest_hbtn import StudentFile

SCRIPT = "positive_or_negative.py"
CALL = "random.randint(-10, 10)"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


@pytest.mark.parametrize(
    ("number", "expected"),
    [(-4, "-4 is negative\n"), (0, "0 is zero\n"), (7, "7 is positive\n")],
)
def test_prints_the_sign(student_file: StudentFile, tmp_path: Path, number: int, expected: str) -> None:
    src = student_file(SCRIPT).read_text()
    assert CALL in src, f"keep the starter line: number = {CALL}"
    script = tmp_path / SCRIPT
    script.write_text(src.replace(CALL, str(number), 1))
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=5.0)
    assert r.returncode == 0
    assert r.stdout == expected
    assert r.stderr == ""
