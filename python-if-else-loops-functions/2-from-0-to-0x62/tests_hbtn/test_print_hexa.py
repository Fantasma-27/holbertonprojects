from pytest_hbtn import RunPython, StudentFile

SCRIPT = "print_hexa.py"
EXPECTED = "".join(f"{i} = {hex(i)}\n" for i in range(99))


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_prints_decimal_and_hexadecimal(run_python: RunPython) -> None:
    r = run_python(SCRIPT)
    assert r.returncode == 0
    assert r.stdout == EXPECTED
    assert r.stderr == ""
