import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Pizza = student_module(SCRIPT).Pizza
    assert repr(Pizza.from_order("40: ham, olives")) == "Pizza(40, ['ham', 'olives'])"
    assert repr(Pizza.from_order("25")) == "Pizza(25, [])"
    assert repr(Pizza.from_order("30:tomato,basil")) == "Pizza(30, ['tomato', 'basil'])"
    with pytest.raises(ValueError) as bad_info:
        Pizza.from_order("big: ham")
    assert str(bad_info.value) == "bad order: big: ham"
    with pytest.raises(ValueError) as size_info:
        Pizza.from_order("60: ham")
    assert str(size_info.value) == "size must be between 20 and 50"
