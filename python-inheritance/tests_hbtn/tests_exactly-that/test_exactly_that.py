import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "relations.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    is_exactly = student_module(SCRIPT).is_exactly

    class Engineer:
        pass

    class SeniorEngineer(Engineer):
        pass

    assert is_exactly(SeniorEngineer(), SeniorEngineer) is True
    assert is_exactly(SeniorEngineer(), Engineer) is False
    assert is_exactly(1, int) is True
    assert is_exactly(True, int) is False
    assert is_exactly(1, object) is False
