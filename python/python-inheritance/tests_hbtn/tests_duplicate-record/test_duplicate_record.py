import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    Engineer, SeniorEngineer, TechLead = module.Engineer, module.SeniorEngineer, module.TechLead
    assert (Engineer("Ada", 60000) == Engineer("Ada", 60000)) is True
    assert (Engineer("Ada", 60000) == Engineer("Ada", 65000)) is False
    assert (Engineer("Ada", 60000) == SeniorEngineer("Ada", 60000)) is False
    assert (SeniorEngineer("Ada", 60000) == Engineer("Ada", 60000)) is False
    assert (Engineer("Ada", 60000) != Engineer("Ada", 60000)) is False
    assert (Engineer("Ada", 60000) == "Ada") is False
    assert (TechLead("Linus", 72000) == TechLead("Linus", 72000)) is True
    assert (TechLead("Linus", 72000) == TechLead("Linus", 72000, 4)) is False
    assert (TechLead("Linus", 72000) == SeniorEngineer("Linus", 72000)) is False
