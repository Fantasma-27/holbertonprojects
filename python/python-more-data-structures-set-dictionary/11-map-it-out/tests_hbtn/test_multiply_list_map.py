"""Public tests for python-more-data-structures-set-dictionary/map-it-out.

Student contract: the body's examples for `multiply_list_map`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "multiply_list_map.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    multiply_list_map = student_module(SCRIPT).multiply_list_map
    my_list = [1, 2, 3, 4, 6]
    assert multiply_list_map(my_list, 4) == [4, 8, 12, 16, 24]
    assert my_list == [1, 2, 3, 4, 6]
    assert multiply_list_map([], 4) == []
