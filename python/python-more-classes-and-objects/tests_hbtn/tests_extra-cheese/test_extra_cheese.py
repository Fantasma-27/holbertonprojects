import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    my_pizza = Pizza.margherita()
    with_parmesan = my_pizza + "parmesan"
    assert repr(with_parmesan) == "Pizza(30, ['tomato', 'mozzarella', 'parmesan'])"
    assert repr(my_pizza) == "Pizza(30, ['tomato', 'mozzarella'])"
    with pytest.raises(ValueError) as value_info:
        my_pizza + "tomato"
    assert str(value_info.value) == "tomato is already on the pizza"
    with pytest.raises(TypeError) as type_info:
        my_pizza + 42
    assert str(type_info.value) == "topping must be a string"
