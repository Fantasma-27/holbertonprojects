import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    my_pizza = student_module(SCRIPT).Pizza()
    assert my_pizza.toppings == ()
    my_pizza.add("ham")
    my_pizza.add("olives")
    assert my_pizza.toppings == ("ham", "olives")
    with pytest.raises(ValueError) as value_info:
        my_pizza.add("ham")
    assert str(value_info.value) == "ham is already on the pizza"
    with pytest.raises(TypeError) as type_info:
        my_pizza.add(42)
    assert str(type_info.value) == "topping must be a string"
    assert my_pizza.toppings == ("ham", "olives")
    assert my_pizza.__dict__["_Pizza__toppings"] == ["ham", "olives"]
