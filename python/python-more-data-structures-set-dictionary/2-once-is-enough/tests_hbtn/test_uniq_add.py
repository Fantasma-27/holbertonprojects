"""Public tests for python-more-data-structures-set-dictionary/once-is-enough.

Student contract: the body's examples for `uniq_add`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "uniq_add.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    uniq_add = student_module(SCRIPT).uniq_add
    assert uniq_add([1, 2, 3, 1, 4, 2, 5]) == 15
    assert uniq_add([7, 7, 7]) == 7
    assert uniq_add([]) == 0
