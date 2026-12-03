"""Public tests for python-classes-and-objects/battery-battle.

Student contract: robots compare by battery with the six comparison operators.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Robot = student_module(SCRIPT).Robot
    r2 = Robot("R2", 50)
    wall_e = Robot("Wall-E", 60)
    assert (r2 < wall_e) is True
    assert (r2 <= wall_e) is True
    assert (r2 == wall_e) is False
    assert (r2 != wall_e) is True
    assert (r2 > wall_e) is False
    assert (r2 >= wall_e) is False
    assert r2.charge(10) == 60
    assert (r2 == wall_e) is True
