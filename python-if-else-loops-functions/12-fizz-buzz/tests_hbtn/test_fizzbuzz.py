import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "fizzbuzz.py"
EXPECTED = "".join(
    ("FizzBuzz" if i % 15 == 0 else "Fizz" if i % 3 == 0 else "Buzz" if i % 5 == 0 else str(i)) + " "
    for i in range(1, 101)
)


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_fizzbuzz(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    student_module(SCRIPT).fizzbuzz()
    assert capsys.readouterr().out == EXPECTED
