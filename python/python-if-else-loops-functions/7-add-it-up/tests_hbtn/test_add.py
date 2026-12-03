from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "add.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    add = student_module(SCRIPT).add
    assert add(1, 2) == 3
    assert add(98, 0) == 98
    assert add(100, -2) == 98
