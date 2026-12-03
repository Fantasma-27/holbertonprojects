import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    my_toppings = ["ham", "olives"]
    my_pizza = Pizza(40, my_toppings)
    assert my_pizza.toppings == ("ham", "olives")
    my_toppings.append("pineapple")
    assert my_pizza.toppings == ("ham", "olives")
    assert Pizza(30, ("tomato",)).toppings == ("tomato",)
    before = Pizza.made
    with pytest.raises(ValueError) as info:
        Pizza(30, ["ham", "ham"])
    assert str(info.value) == "ham is already on the pizza"
    assert Pizza.made == before
