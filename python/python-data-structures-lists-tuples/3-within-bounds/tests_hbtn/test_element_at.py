from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "element_at.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    element_at = student_module(SCRIPT).element_at
    assert element_at([1, 2, 3, 4, 5], 3) == 4
    assert element_at([1, 2, 3, 4, 5], 0) == 1
    assert element_at([1, 2, 3, 4, 5], 5) is None
    assert element_at([1, 2, 3, 4, 5], -1) is None
