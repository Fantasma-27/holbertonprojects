import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    grace = module.SeniorEngineer("Grace", 84000)
    assert grace.monthly_pay() == 7500
    assert module.Engineer("Grace", 84000).monthly_pay() == 7000
    assert str(grace) == "[SeniorEngineer] Grace"
    assert grace.title == "senior engineer"
    assert grace.salary == 84000
    assert grace.__dict__ == {"_Employee__name": "Grace", "_Engineer__salary": 84000}
    assert issubclass(module.SeniorEngineer, module.Employee)
    with pytest.raises(ValueError) as info:
        module.SeniorEngineer("Grace", 0)
    assert str(info.value) == "salary must be greater than 0"
