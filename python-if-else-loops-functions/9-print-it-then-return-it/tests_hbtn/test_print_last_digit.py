import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "print_last_digit.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


@pytest.mark.parametrize(("number", "digit"), [(98, 8), (0, 0), (-1024, 4)])
def test_prints_and_returns(
    student_module: StudentModule, capsys: pytest.CaptureFixture[str], number: int, digit: int
) -> None:
    result = student_module(SCRIPT).print_last_digit(number)
    assert capsys.readouterr().out == str(digit)
    assert result == digit
