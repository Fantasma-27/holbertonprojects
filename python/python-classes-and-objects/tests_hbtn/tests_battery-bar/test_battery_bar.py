"""Public tests for python-classes-and-objects/battery-bar.

Student contract: `print_bar()` prints `[` + one `#` per full ten points + `.` for the rest + `]`.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    Robot = student_module(SCRIPT).Robot
    my_robot = Robot("R2", 80)
    my_robot.print_bar()
    assert capsys.readouterr().out == "[########..]\n"
    assert my_robot.drain(45) == 35
    my_robot.print_bar()
    assert capsys.readouterr().out == "[###.......]\n"
    my_robot.battery = 0
    my_robot.print_bar()
    assert capsys.readouterr().out == "[..........]\n"
    Robot("R2").print_bar()
    assert capsys.readouterr().out == "[##########]\n"
