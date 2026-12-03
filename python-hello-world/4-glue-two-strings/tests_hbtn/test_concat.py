from pytest_hbtn import RunPython, StudentFile

EXPECTED = "Welcome to Holberton School!\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("concat.py")


def test_prints_expected_output(run_python: RunPython) -> None:
    r = run_python("concat.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED

