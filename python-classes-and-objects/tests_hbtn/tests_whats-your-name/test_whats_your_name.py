"""Public tests for python-classes-and-objects/whats-your-name.

Student contract: `Robot(name)` stores `name` as a public attribute.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Robot = student_module(SCRIPT).Robot
    my_robot = Robot("R2")
    assert my_robot.name == "R2"
    assert "name" in my_robot.__dict__
    assert Robot("Wall-E").name == "Wall-E"
