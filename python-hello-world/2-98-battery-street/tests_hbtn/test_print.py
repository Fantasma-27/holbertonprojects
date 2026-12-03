from pytest_hbtn import RunPython, StudentFile

EXPECTED = "98 Battery street\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("print_number.py")



def test_prints_expected_output(run_python: RunPython) -> None:
    r = run_python("print_number.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED


def test_no_stderr(run_python: RunPython) -> None:
    r = run_python("print_number.py")
    assert r.stderr == ""
