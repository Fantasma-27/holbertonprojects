"""Public tests for python-more-data-structures-set-dictionary/how-many-keys.

Student contract: the body's examples for `number_keys`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "number_keys.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    number_keys = student_module(SCRIPT).number_keys
    assert number_keys({"language": "C", "number": 13, "track": "Low level"}) == 3
    assert number_keys({}) == 0
