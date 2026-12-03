import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    assert repr(Pizza.margherita()) == "Pizza(30, ['tomato', 'mozzarella'])"
    assert repr(Pizza.margherita(40)) == "Pizza(40, ['tomato', 'mozzarella'])"
    assert str(Pizza.margherita()) == "30 cm pizza with tomato, mozzarella"
