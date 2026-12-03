from pytest_hbtn import RunPython, StudentFile

SCRIPT = "print_tebahpla.py"
EXPECTED = "zYxWvUtSrQpOnMlKjIhGfEdCbA"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_the_mirrored_alphabet(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == EXPECTED
    assert r.stderr == ""
