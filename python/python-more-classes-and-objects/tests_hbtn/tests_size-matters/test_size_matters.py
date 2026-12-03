import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    small = Pizza(25)
    big = Pizza(40)
    assert Pizza.bigger(small, big) is big
    assert Pizza.bigger(big, Pizza(40)) is big
    with pytest.raises(TypeError) as info:
        Pizza.bigger(small, 40)
    assert str(info.value) == "second must be a Pizza"
