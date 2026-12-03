import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Employee = student_module(SCRIPT).Employee
    new_hire = Employee("Ada")
    assert new_hire.name == "Ada"
    assert new_hire.title == "employee"
    with pytest.raises(NotImplementedError) as pay_info:
        new_hire.monthly_pay()
    assert str(pay_info.value) == "monthly_pay() is not implemented"
    with pytest.raises(AttributeError):
        new_hire.name = "Grace"
    with pytest.raises(TypeError) as name_info:
        Employee(42)
    assert str(name_info.value) == "name must be a string"
    assert Employee.__bases__ == (object,)
    assert new_hire.__dict__ == {"_Employee__name": "Ada"}
