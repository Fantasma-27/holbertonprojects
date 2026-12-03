from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "remove_char_at.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    remove_char_at = student_module(SCRIPT).remove_char_at
    assert remove_char_at("Best School", 3) == "Bes School"
    assert remove_char_at("School", 10) == "School"
    assert remove_char_at("Python", -2) == "Python"
