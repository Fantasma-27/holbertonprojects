import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    my_pizza = Pizza(40, ["ham", "olives"])
    assert repr(my_pizza) == "Pizza(40, ['ham', 'olives'])"
    assert str(my_pizza) == "40 cm pizza with ham, olives"
    twin = eval(repr(my_pizza), {"Pizza": Pizza})
    assert repr(twin) == "Pizza(40, ['ham', 'olives'])"
    assert twin is not my_pizza
    assert repr(Pizza()) == "Pizza(30, [])"
