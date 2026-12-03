"""Public tests for python-more-data-structures-set-dictionary/top-of-the-class.

Student contract: the body's examples for `best_score`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "best_score.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    best_score = student_module(SCRIPT).best_score
    assert best_score({"John": 12, "Bob": 14, "Mike": 14, "Molly": 16, "Adam": 10}) == "Molly"
    assert best_score({}) is None
    assert best_score(None) is None
