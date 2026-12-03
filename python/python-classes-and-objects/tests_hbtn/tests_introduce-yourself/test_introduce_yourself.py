"""Public tests for python-classes-and-objects/introduce-yourself.

Student contract: `str(robot)` and `print(robot)` give `name (battery%) at (x, y)`.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    my_robot = student_module(SCRIPT).Robot("R2", 80, (2, 3))
    assert str(my_robot) == "R2 (80%) at (2, 3)"
    print(my_robot)
    assert capsys.readouterr().out == "R2 (80%) at (2, 3)\n"
    assert my_robot.move(1, 1) == (3, 4)
    print(my_robot)
    assert capsys.readouterr().out == "R2 (78%) at (3, 4)\n"
