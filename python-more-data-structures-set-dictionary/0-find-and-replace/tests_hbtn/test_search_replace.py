"""Public tests for python-more-data-structures-set-dictionary/find-and-replace.

Student contract: the body's examples for `search_replace`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "search_replace.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    search_replace = student_module(SCRIPT).search_replace
    my_list = [1, 2, 3, 4, 5, 4, 2, 1, 1, 4, 89]
    assert search_replace(my_list, 2, 89) == [1, 89, 3, 4, 5, 4, 89, 1, 1, 4, 89]
    assert my_list == [1, 2, 3, 4, 5, 4, 2, 1, 1, 4, 89]
    assert search_replace(my_list, 7, 0) == [1, 2, 3, 4, 5, 4, 2, 1, 1, 4, 89]
