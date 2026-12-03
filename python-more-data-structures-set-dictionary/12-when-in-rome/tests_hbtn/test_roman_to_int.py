"""Public tests for python-more-data-structures-set-dictionary/when-in-rome.

Student contract: the body's examples for `roman_to_int`.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "roman_to_int.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    roman_to_int = student_module(SCRIPT).roman_to_int
    assert roman_to_int("X") == 10
    assert roman_to_int("IX") == 9
    assert roman_to_int("LXXXVII") == 87
    assert roman_to_int("DCCVII") == 707
    assert roman_to_int("MCMXCIV") == 1994
    assert roman_to_int(None) == 0
