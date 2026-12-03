import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, monkeypatch: pytest.MonkeyPatch) -> None:
    Pizza = student_module(SCRIPT).Pizza
    assert repr(Pizza.from_menu("diavola")) == "Pizza(30, ['tomato', 'mozzarella', 'salami'])"
    assert repr(Pizza.from_menu("marinara", 40)) == "Pizza(40, ['tomato', 'garlic', 'oregano'])"
    with pytest.raises(ValueError) as info:
        Pizza.from_menu("hawaii")
    assert str(info.value) == "hawaii is not on the menu"
    monkeypatch.setitem(Pizza.menu, "hawaii", ("tomato", "ham", "pineapple"))
    assert repr(Pizza.from_menu("hawaii")) == "Pizza(30, ['tomato', 'ham', 'pineapple'])"
