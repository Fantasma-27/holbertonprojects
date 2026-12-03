import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, capsys: pytest.CaptureFixture) -> None:
    module = student_module(SCRIPT)
    team = module.Team()
    assert team.payroll() == 0
    ada = module.Engineer("Ada", 60000)
    linus = module.TechLead("Linus", 72000)
    grace = module.SeniorEngineer("Grace", 84000)
    team.append(ada)
    team.append(linus)
    team.append(grace)
    assert len(team) == 3
    assert team.payroll() == 19000
    capsys.readouterr()
    team.print_by_pay()
    assert capsys.readouterr().out == "[SeniorEngineer] Grace\n[TechLead] Linus (10 hours)\n[Engineer] Ada\n"
    assert team[0] is ada
    assert isinstance(team, list)
