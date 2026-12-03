from pytest_hbtn import RunPython, StudentFile

SCRIPT = "easy_print.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_pythoniscool(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "#pythoniscool\n"
    assert r.stderr == ""
