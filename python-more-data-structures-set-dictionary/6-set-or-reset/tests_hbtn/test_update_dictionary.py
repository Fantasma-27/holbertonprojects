"""Public tests for python-more-data-structures-set-dictionary/set-or-reset.

Student contract: the body's examples for `update_dictionary`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "update_dictionary.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    update_dictionary = student_module(SCRIPT).update_dictionary
    a_dictionary = {"language": "C", "number": 89}
    assert update_dictionary(a_dictionary, "language", "Python") == {"language": "Python", "number": 89}
    assert a_dictionary == {"language": "Python", "number": 89}
    assert update_dictionary(a_dictionary, "city", "San Francisco") == {"language": "Python", "number": 89, "city": "San Francisco"}
