from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "multiple_returns.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule) -> None:
    multiple_returns = student_module(SCRIPT).multiple_returns
    assert multiple_returns("At school, I learnt C!") == (22, "A")
    assert multiple_returns("") == (0, None)
