from pytest_hbtn import RunPython, StudentFile

EXPECTED = "Holberton SchoolHolberton SchoolHolberton School\nHolberton\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("print_string.py")



def test_prints_expected_output(run_python: RunPython) -> None:
    r = run_python("print_string.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED


def test_no_stderr(run_python: RunPython) -> None:
    r = run_python("print_string.py")
    assert r.stderr == ""
