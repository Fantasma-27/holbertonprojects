"""Public tests for python-classes-and-objects/where-are-you.

Student contract: `position` is a property holding a tuple of 2 integers, default `(0, 0)`, one `TypeError` message for every wrong shape.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Robot = student_module(SCRIPT).Robot
    my_robot = Robot("R2", 80, (2, 3))
    assert my_robot.position == (2, 3)
    assert Robot("R2").position == (0, 0)
    my_robot.position = (0, -1)
    assert my_robot.position == (0, -1)
    for value in ([1, 2], (1, 2, 3), (1, "2")):
        with pytest.raises(TypeError) as info:
            my_robot.position = value
        assert str(info.value) == "position must be a tuple of 2 integers"
    assert my_robot.__dict__["_Robot__position"] == (0, -1)
