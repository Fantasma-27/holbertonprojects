import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "relations.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    is_a = student_module(SCRIPT).is_a

    class Employee:
        pass

    class Engineer(Employee):
        pass

    class SeniorEngineer(Engineer):
        pass

    assert is_a(SeniorEngineer(), SeniorEngineer) is True
    assert is_a(SeniorEngineer(), Engineer) is True
    assert is_a(SeniorEngineer(), Employee) is True
    assert is_a(Engineer(), SeniorEngineer) is False
    assert is_a(True, int) is True
    assert is_a(1, float) is False
