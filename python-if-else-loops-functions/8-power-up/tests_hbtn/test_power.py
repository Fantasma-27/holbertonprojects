import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "power.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    power = student_module(SCRIPT).power
    assert power(2, 2) == 4
    assert power(98, 0) == 1
    assert power(100, -2) == pytest.approx(0.0001)
    assert power(-4, 5) == -1024
