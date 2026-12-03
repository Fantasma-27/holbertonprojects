import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, monkeypatch: pytest.MonkeyPatch) -> None:
    Pizza = student_module(SCRIPT).Pizza
    my_pizza = Pizza()
    assert my_pizza.price() == 8
    my_pizza.add("ham")
    my_pizza.add("olives")
    assert my_pizza.price() == 12
    monkeypatch.setattr(Pizza, "topping_price", 3)
    assert my_pizza.price() == 14
    lunch = Pizza()
    lunch.base_price = 5
    assert lunch.price() == 5
    assert Pizza().price() == 8
    assert "base_price" in lunch.__dict__
