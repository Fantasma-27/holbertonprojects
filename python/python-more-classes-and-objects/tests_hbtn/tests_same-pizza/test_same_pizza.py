import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    assert Pizza(30, ["ham", "olives"]) == Pizza(30, ["olives", "ham"])
    assert not Pizza(30, ["ham"]) == Pizza(40, ["ham"])
    my_pizza = Pizza.margherita()
    assert eval(repr(my_pizza), {"Pizza": Pizza}) == my_pizza
    assert my_pizza != Pizza()
    assert not my_pizza == "margherita"
