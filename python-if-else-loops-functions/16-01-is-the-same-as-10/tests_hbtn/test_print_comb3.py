from pytest_hbtn import RunPython, StudentFile

SCRIPT = "print_comb3.py"
EXPECTED = ", ".join(f"{i}{j}" for i in range(10) for j in range(i + 1, 10)) + "\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_every_combination(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == EXPECTED
    assert r.stderr == ""
