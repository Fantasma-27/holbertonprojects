"""Public tests for python-more-data-structures-set-dictionary/lose-the-key.

Student contract: the body's examples for `simple_delete`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "simple_delete.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    simple_delete = student_module(SCRIPT).simple_delete
    a_dictionary = {"language": "C", "number": 89, "track": "Low", "ids": [1, 2, 3]}
    assert simple_delete(a_dictionary, "track") == {"language": "C", "number": 89, "ids": [1, 2, 3]}
    assert a_dictionary == {"language": "C", "number": 89, "ids": [1, 2, 3]}
    assert simple_delete(a_dictionary, "c_is_fun") == {"language": "C", "number": 89, "ids": [1, 2, 3]}
