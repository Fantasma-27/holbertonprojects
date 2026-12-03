"""Public tests for python-more-data-structures-set-dictionary/keys-in-order.

Student contract: the body's examples for `print_sorted_dictionary`.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "print_sorted_dictionary.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule, capsys: pytest.CaptureFixture[str]) -> None:
    print_sorted_dictionary = student_module(SCRIPT).print_sorted_dictionary
    print_sorted_dictionary({"language": "C", "Number": 89, "track": "Low level", "ids": [1, 2, 3]})
    assert capsys.readouterr().out == "Number: 89\nids: [1, 2, 3]\nlanguage: C\ntrack: Low level\n"
    print_sorted_dictionary({})
    assert capsys.readouterr().out == ""
