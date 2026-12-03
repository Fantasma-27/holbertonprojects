"""Public tests for python-classes-and-objects/get-it-set-it.

Student contract: `battery` is a validated property; `__init__` goes through its setter.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    my_robot = student_module(SCRIPT).Robot("R2", 80)
    assert my_robot.battery == 80
    my_robot.battery = 35
    assert my_robot.report() == "R2: 35%"
    with pytest.raises(TypeError) as type_info:
        my_robot.battery = "full"
    assert str(type_info.value) == "battery must be an integer"
    with pytest.raises(ValueError) as value_info:
        my_robot.battery = 120
    assert str(value_info.value) == "battery must be between 0 and 100"
    assert my_robot.battery == 35
    assert my_robot.__dict__["_Robot__battery"] == 35
