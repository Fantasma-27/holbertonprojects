"""Public tests for python-more-data-structures-set-dictionary/double-up.

Student contract: the body's examples for `multiply_by_2`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "multiply_by_2.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    multiply_by_2 = student_module(SCRIPT).multiply_by_2
    a_dictionary = {"John": 12, "Alex": 8, "Bob": 14}
    assert multiply_by_2(a_dictionary) == {"John": 24, "Alex": 16, "Bob": 28}
    assert a_dictionary == {"John": 12, "Alex": 8, "Bob": 14}
    assert multiply_by_2({}) == {}
