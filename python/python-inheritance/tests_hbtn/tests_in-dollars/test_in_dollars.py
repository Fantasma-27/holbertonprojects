import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "extras.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Money = student_module(SCRIPT).Money
    salary = Money(84000)
    assert str(salary) == "$84,000"
    assert repr(salary) == "Money(84000)"
    assert str(Money(-1200)) == "-$1,200"
    assert str(Money(7)) == "$7"
    new_salary = salary + 6000
    assert type(new_salary) is Money and new_salary == 90000
    result = 1000 + Money(500)
    assert type(result) is Money and result == 1500
    total = sum([Money(5000), Money(7500), Money(6500)])
    assert type(total) is Money and total == 19000
    assert type(salary * 2) is int and salary * 2 == 168000
    assert isinstance(salary, int)
    with pytest.raises(TypeError):
        salary + "1"
