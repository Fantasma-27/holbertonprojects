import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "relations.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    descends_from = student_module(SCRIPT).descends_from

    class Employee:
        pass

    class Engineer(Employee):
        pass

    class SeniorEngineer(Engineer):
        pass

    assert descends_from(SeniorEngineer(), Engineer) is True
    assert descends_from(SeniorEngineer(), Employee) is True
    assert descends_from(SeniorEngineer(), SeniorEngineer) is False
    assert descends_from(Engineer(), SeniorEngineer) is False
    assert descends_from(True, int) is True
    assert descends_from(1, int) is False
    assert descends_from(1, object) is True
