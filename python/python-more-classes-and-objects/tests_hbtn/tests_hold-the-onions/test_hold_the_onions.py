import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    my_pizza = student_module(SCRIPT).Pizza()
    my_pizza.add("ham")
    my_pizza.add("onions")
    my_pizza.add("olives")
    my_pizza.remove("onions")
    assert my_pizza.toppings == ("ham", "olives")
    with pytest.raises(ValueError) as info:
        my_pizza.remove("onions")
    assert str(info.value) == "no onions on this pizza"
    assert my_pizza.toppings == ("ham", "olives")
