"""Public tests for python-classes-and-objects/on-the-move.

Student contract: `move(dx, dy)` shifts the position at one battery point per step, refuses with `not enough battery` and changes nothing then, validates dx and dy.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def _raises(exc: type, message: str, fn, *args):
    with pytest.raises(exc) as info:
        fn(*args)
    assert str(info.value) == message, f"expected the message {message!r}"


def test_example(student_module: StudentModule) -> None:
    my_robot = student_module(SCRIPT).Robot("R2", 5)
    assert my_robot.move(2, 1) == (2, 1)
    assert my_robot.battery == 2
    _raises(ValueError, "not enough battery", my_robot.move, -3, 0)
    assert my_robot.position == (2, 1)
    assert my_robot.move(0, -2) == (2, -1)
    assert my_robot.battery == 0
    _raises(TypeError, "dx and dy must be integers", my_robot.move, 1.5, 0)
