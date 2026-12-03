from pytest_hbtn import RunPython, StudentFile

SCRIPT = "print_comb2.py"
EXPECTED = ", ".join(f"{i:02d}" for i in range(100)) + "\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_00_to_99(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == EXPECTED
    assert r.stderr == ""
