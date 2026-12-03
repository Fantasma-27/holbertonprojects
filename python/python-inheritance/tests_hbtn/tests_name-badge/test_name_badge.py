import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    assert str(module.Employee("Grace")) == "[Employee] Grace"
    assert str(module.Engineer("Ada", 60000)) == "[Engineer] Ada"

    class Intern(module.Employee):
        """An employee in training."""

    assert str(Intern("Alan")) == "[Intern] Alan"
