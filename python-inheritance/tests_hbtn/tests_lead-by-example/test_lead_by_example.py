import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    linus = module.TechLead("Linus", 72000)
    assert str(linus) == "[TechLead] Linus (10 hours)"
    assert linus.monthly_pay() == 6500
    linus.book_session()
    assert str(linus) == "[TechLead] Linus (8 hours)"
    assert linus.title == "tech lead"
    assert str(module.TechLead("Margaret", 96000, 4)) == "[TechLead] Margaret (4 hours)"
    assert linus.__dict__ == {"_Employee__name": "Linus", "_Engineer__salary": 72000, "_Mentor__hours": 8}
    assert isinstance(linus, module.Mentor)
    assert isinstance(linus, module.Engineer)
    assert module.TechLead.__mro__ == (module.TechLead, module.Mentor, module.SeniorEngineer, module.Engineer, module.Employee, object)
    with pytest.raises(ValueError) as salary_info:
        module.TechLead("Linus", 0)
    assert str(salary_info.value) == "salary must be greater than 0"
    with pytest.raises(TypeError) as hours_info:
        module.TechLead("Linus", 72000, "many")
    assert str(hours_info.value) == "hours must be an integer"
