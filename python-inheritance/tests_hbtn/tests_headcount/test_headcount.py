import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    team = module.Team()
    team.append(module.Engineer("Ada", 60000))
    for value in ("Grace", module.Mentor()):
        with pytest.raises(TypeError) as type_info:
            team.append(value)
        assert str(type_info.value) == "only employees join a team"
    team.append(module.SeniorEngineer("Grace", 84000))
    team.append(module.Engineer("Alan", 50000))
    team.append(module.TechLead("Linus", 72000))
    with pytest.raises(ValueError) as full_info:
        team.append(module.Engineer("Margaret", 90000))
    assert str(full_info.value) == "the team is full"
    assert len(team) == 4
