"""Public tests for python-classes-and-objects/report-for-duty.

Student contract: `Robot(name, battery=100)` and `report()` returning `name: battery%`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Robot = student_module(SCRIPT).Robot
    my_robot = Robot("R2")
    assert my_robot.report() == "R2: 100%"
    assert Robot("Wall-E", 40).report() == "Wall-E: 40%"
    my_robot.name = "R2-D2"
    assert my_robot.report() == "R2-D2: 100%"
