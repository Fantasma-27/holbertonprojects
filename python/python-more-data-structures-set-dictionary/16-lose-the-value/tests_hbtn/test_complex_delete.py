"""Public tests for python-more-data-structures-set-dictionary/lose-the-value.

Student contract: the body's examples for `complex_delete`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "complex_delete.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    complex_delete = student_module(SCRIPT).complex_delete
    a_dictionary = {"lang": "C", "track": "Low", "pref": "C", "ids": [1, 2, 3]}
    assert complex_delete(a_dictionary, "C") == {"track": "Low", "ids": [1, 2, 3]}
    assert a_dictionary == {"track": "Low", "ids": [1, 2, 3]}
    assert complex_delete(a_dictionary, "c_is_fun") == {"track": "Low", "ids": [1, 2, 3]}
