from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "replace_in_list.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    replace_in_list = student_module(SCRIPT).replace_in_list
    my_list = [1, 2, 3, 4, 5]
    assert replace_in_list(my_list, 3, 9) == [1, 2, 3, 9, 5]
    assert my_list == [1, 2, 3, 9, 5]
    assert replace_in_list(my_list, 10, 0) == [1, 2, 3, 9, 5]
