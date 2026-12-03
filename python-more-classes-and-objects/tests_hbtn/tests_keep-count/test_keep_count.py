import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    before = Pizza.made
    first = Pizza()
    Pizza(40)
    assert Pizza.made == before + 2
    with pytest.raises(ValueError):
        Pizza(60)
    assert Pizza.made == before + 2
    assert "made" not in first.__dict__
