"""Public tests for python-classes-and-objects/no-strings-attached.

Student contract: `Robot(name, battery=100)` validates name (str) and battery (int, 0 to 100) with exact messages.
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
    Robot = student_module(SCRIPT).Robot
    assert Robot("R2", 80).report() == "R2: 80%"
    assert Robot("R2").report() == "R2: 100%"
    _raises(TypeError, "battery must be an integer", Robot, "R2", "80")
    _raises(ValueError, "battery must be between 0 and 100", Robot, "R2", 120)
    _raises(TypeError, "name must be a string", Robot, 42)
