from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "no_c.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    no_c = student_module(SCRIPT).no_c
    assert no_c("Best School") == "Best Shool"
    assert no_c("Chicago") == "hiago"
    assert no_c("C is fun!") == " is fun!"
