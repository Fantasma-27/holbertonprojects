import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    my_pizza = Pizza()
    assert my_pizza.size == 30
    assert Pizza(40).size == 40
    my_pizza.size = 35
    assert my_pizza.size == 35
    with pytest.raises(TypeError) as type_info:
        my_pizza.size = "big"
    assert str(type_info.value) == "size must be an integer"
    with pytest.raises(ValueError) as value_info:
        my_pizza.size = 60
    assert str(value_info.value) == "size must be between 20 and 50"
    assert my_pizza.size == 35
    assert my_pizza.__dict__["_Pizza__size"] == 35
    with pytest.raises(ValueError):
        Pizza(12)
