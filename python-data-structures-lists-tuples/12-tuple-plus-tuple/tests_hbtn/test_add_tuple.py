from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "add_tuple.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    add_tuple = student_module(SCRIPT).add_tuple
    assert add_tuple((1, 89), (88, 11)) == (89, 100)
    assert add_tuple((1, 89), (1,)) == (2, 89)
    assert add_tuple((1, 89), ()) == (1, 89)
    assert add_tuple((1, 2, 3), (4, 5, 6)) == (5, 7)
