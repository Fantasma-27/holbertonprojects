"""Public tests for python-more-data-structures-set-dictionary/no-loops-allowed.

Student contract: the body's examples for `square_matrix_map`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "square_matrix_map.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    square_matrix_map = student_module(SCRIPT).square_matrix_map
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert square_matrix_map(matrix) == [[1, 4, 9], [16, 25, 36], [49, 64, 81]]
    assert matrix == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert square_matrix_map([]) == []
