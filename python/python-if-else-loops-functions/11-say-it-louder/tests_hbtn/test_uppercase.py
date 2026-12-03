import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "uppercase.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    uppercase = student_module(SCRIPT).uppercase
    uppercase("best")
    assert capsys.readouterr().out == "BEST\n"
    uppercase("Best School 98 Battery street")
    assert capsys.readouterr().out == "BEST SCHOOL 98 BATTERY STREET\n"
