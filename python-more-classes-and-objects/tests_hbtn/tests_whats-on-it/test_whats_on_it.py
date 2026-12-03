import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "pizza.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    my_pizza = student_module(SCRIPT).Pizza(40)
    print(my_pizza)
    my_pizza.add("ham")
    my_pizza.add("olives")
    print(my_pizza)
    assert capsys.readouterr().out == "40 cm plain pizza\n40 cm pizza with ham, olives\n"
    assert str(my_pizza) == "40 cm pizza with ham, olives"
