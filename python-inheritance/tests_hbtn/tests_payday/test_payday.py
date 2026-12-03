import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    assert module.Engineer("Ada", 60000).monthly_pay() == 5000
    assert module.Engineer("Alan", 50000).monthly_pay() == 4166
    with pytest.raises(NotImplementedError):
        module.Employee("Grace").monthly_pay()
