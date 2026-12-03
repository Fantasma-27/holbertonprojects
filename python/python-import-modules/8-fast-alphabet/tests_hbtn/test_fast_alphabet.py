from pytest_hbtn import RunPython, StudentFile

SCRIPT = "fast_alphabet.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_the_uppercase_alphabet(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == "ABCDEFGHIJKLMNOPQRSTUVWXYZ\n"
    assert r.stderr == ""
