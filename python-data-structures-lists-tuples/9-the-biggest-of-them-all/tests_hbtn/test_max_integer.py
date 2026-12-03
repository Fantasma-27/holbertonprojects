from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "max_integer.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    max_integer = student_module(SCRIPT).max_integer
    assert max_integer([1, 90, 2, 13, 34, 5, -13, 3]) == 90
    assert max_integer([-3, -7, -1]) == -1
    assert max_integer([]) is None
