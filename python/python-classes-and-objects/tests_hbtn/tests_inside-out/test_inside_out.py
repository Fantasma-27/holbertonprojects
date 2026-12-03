"""Public tests for python-classes-and-objects/inside-out.

Student contract: `describe()` prints every attribute of the instance as `key: value`, keys in sorted() order.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def _expected(robot) -> str:
    return "".join(f"{key}: {robot.__dict__[key]}\n" for key in sorted(robot.__dict__))


def test_example(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    my_robot = student_module(SCRIPT).Robot("R2", 80)
    my_robot.describe()
    out = capsys.readouterr().out
    assert out == _expected(my_robot)
    assert out.endswith("name: R2\n")
    my_robot.color = "white"
    my_robot.describe()
    out = capsys.readouterr().out
    assert out == _expected(my_robot)
    assert "color: white\n" in out
