from pytest_hbtn import RunPython, StudentFile

EXPECTED = '"Programming is like building a multilingual puzzle\n'


def test_file_exists(student_file: StudentFile) -> None:
    student_file("print.py")



def test_prints_exact_output(run_python: RunPython) -> None:
    r = run_python("print.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED


def test_no_stderr(run_python: RunPython) -> None:
    r = run_python("print.py")
    assert r.stderr == ""
