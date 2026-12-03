"""Public tests for python-more-data-structures-set-dictionary/common-ground.

Student contract: the body's examples for `common_elements`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "common_elements.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    common_elements = student_module(SCRIPT).common_elements
    assert common_elements({"Python", "C", "Javascript"}, {"Bash", "C", "Ruby", "Perl"}) == {"C"}
    assert common_elements({1, 2, 3}, {4, 5}) == set()
