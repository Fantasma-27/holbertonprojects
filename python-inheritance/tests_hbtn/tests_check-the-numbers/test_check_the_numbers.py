import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    new_hire = student_module(SCRIPT).Employee("Ada")
    assert new_hire.check_amount("salary", 60000) is None
    for value, exc, message in [
        ("60000", TypeError, "salary must be an integer"),
        (0, ValueError, "salary must be greater than 0"),
        (True, TypeError, "salary must be an integer"),
        (2.5, TypeError, "salary must be an integer"),
    ]:
        with pytest.raises(exc) as info:
            new_hire.check_amount("salary", value)
        assert str(info.value) == message
    with pytest.raises(ValueError) as bonus_info:
        new_hire.check_amount("bonus", -500)
    assert str(bonus_info.value) == "bonus must be greater than 0"
