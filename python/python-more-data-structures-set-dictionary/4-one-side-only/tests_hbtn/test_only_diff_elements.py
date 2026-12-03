"""Public tests for python-more-data-structures-set-dictionary/one-side-only.

Student contract: the body's examples for `only_diff_elements`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "only_diff_elements.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    only_diff_elements = student_module(SCRIPT).only_diff_elements
    assert only_diff_elements({"Python", "C", "Javascript"}, {"Bash", "C", "Ruby", "Perl"}) == {"Python", "Javascript", "Bash", "Ruby", "Perl"}
    assert only_diff_elements({1, 2}, {1, 2}) == set()
