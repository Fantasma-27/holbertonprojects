import subprocess
import sys
from pathlib import Path

import pytest
from pytest_hbtn import StudentFile

SCRIPT = "last_digit.py"
CALL = "random.randint(-10000, 10000)"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


@pytest.mark.parametrize(
    ("number", "expected"),
    [
        (4205, "Last digit of 4205 is 5 and is less than 6 and not 0\n"),
        (-626, "Last digit of -626 is -6 and is less than 6 and not 0\n"),
        (-9200, "Last digit of -9200 is 0 and is 0\n"),
        (5247, "Last digit of 5247 is 7 and is greater than 5\n"),
    ],
)
def test_prints_the_last_digit(student_file: StudentFile, tmp_path: Path, number: int, expected: str) -> None:
    src = student_file(SCRIPT).read_text()
    assert CALL in src, f"keep the starter line: number = {CALL}"
    script = tmp_path / SCRIPT
    script.write_text(src.replace(CALL, str(number), 1))
    r = subprocess.run([sys.executable, str(script)], capture_output=True, text=True, timeout=5.0)
    assert r.returncode == 0
    assert r.stdout == expected
    assert r.stderr == ""
