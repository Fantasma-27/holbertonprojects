"""Public tests for python-classes-and-objects/charge-and-drain.

Student contract: `charge(amount)` (capped at 100) and `drain(amount)` (refuses with `not enough battery`), both validating amount and returning the new level.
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
    my_robot = student_module(SCRIPT).Robot("R2", 80)
    assert my_robot.charge(15) == 95
    assert my_robot.charge(15) == 100
    assert my_robot.drain(30) == 70
    _raises(ValueError, "not enough battery", my_robot.drain, 90)
    assert my_robot.battery == 70
    _raises(ValueError, "amount must be >= 0", my_robot.drain, -5)
    _raises(TypeError, "amount must be an integer", my_robot.charge, "5")
