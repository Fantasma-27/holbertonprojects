from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "delete_at.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    delete_at = student_module(SCRIPT).delete_at
    my_list = [1, 2, 3, 4, 5]
    assert delete_at(my_list, 3) == [1, 2, 3, 5]
    assert my_list == [1, 2, 3, 5]
    assert delete_at(my_list, 10) == [1, 2, 3, 5]
