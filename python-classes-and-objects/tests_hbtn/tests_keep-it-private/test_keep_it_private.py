"""Public tests for python-classes-and-objects/keep-it-private.

Student contract: the battery level lives in a private attribute; `report()` still reads it.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    my_robot = student_module(SCRIPT).Robot("R2", 80)
    assert my_robot.__dict__["name"] == "R2"
    assert my_robot.__dict__["_Robot__battery"] == 80
    assert my_robot.report() == "R2: 80%"
    with pytest.raises(AttributeError):
        my_robot.__battery
