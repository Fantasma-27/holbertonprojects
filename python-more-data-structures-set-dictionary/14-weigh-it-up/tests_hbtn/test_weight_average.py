"""Public tests for python-more-data-structures-set-dictionary/weigh-it-up.

Student contract: the body's examples for `weight_average`.
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "weight_average.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    weight_average = student_module(SCRIPT).weight_average
    assert weight_average([(1, 2), (2, 1), (3, 10), (4, 2)]) == pytest.approx(2.8)
    assert weight_average([(10, 1), (20, 1)]) == pytest.approx(15.0)
    assert weight_average([]) == 0
