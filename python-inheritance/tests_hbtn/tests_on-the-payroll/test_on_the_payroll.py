import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    ada = module.Engineer("Ada", 60000)
    assert ada.name == "Ada"
    assert ada.salary == 60000
    assert ada.title == "engineer"
    assert module.Employee.title == "employee"
    assert ada.__dict__ == {"_Employee__name": "Ada", "_Engineer__salary": 60000}
    for args, exc, message in [
        (("Ada", "60000"), TypeError, "salary must be an integer"),
        (("Ada", 0), ValueError, "salary must be greater than 0"),
        (("Ada", True), TypeError, "salary must be an integer"),
        ((42, 60000), TypeError, "name must be a string"),
    ]:
        with pytest.raises(exc) as info:
            module.Engineer(*args)
        assert str(info.value) == message
    assert isinstance(ada, module.Employee)
