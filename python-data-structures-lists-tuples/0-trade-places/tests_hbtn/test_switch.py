from pytest_hbtn import RunPython, StudentFile

SCRIPT = "switch.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_output(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "a=10 - b=89\n"
    assert r.stderr == ""
