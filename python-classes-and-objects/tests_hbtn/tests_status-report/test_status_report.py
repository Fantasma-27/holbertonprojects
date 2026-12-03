"""Public tests for python-classes-and-objects/status-report.

Student contract: `status()` returns full (100), low (under 20) or ok.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Robot = student_module(SCRIPT).Robot
    assert Robot("R2").status() == "full"
    assert Robot("R2", 80).status() == "ok"
    assert Robot("R2", 12).status() == "low"
    assert Robot("R2", 0).status() == "low"
