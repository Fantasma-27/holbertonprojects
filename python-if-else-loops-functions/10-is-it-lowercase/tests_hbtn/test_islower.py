from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "islower.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    islower = student_module(SCRIPT).islower
    assert islower("a") is True
    assert islower("H") is False
    assert islower("3") is False
