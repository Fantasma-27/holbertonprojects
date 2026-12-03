from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "divisible_by_2.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    divisible_by_2 = student_module(SCRIPT).divisible_by_2
    assert divisible_by_2([0, 1, 2, 3, 4, 5, 6]) == [True, False, True, False, True, False, True]
    assert divisible_by_2([-4, -3]) == [True, False]
    assert divisible_by_2([]) == []
