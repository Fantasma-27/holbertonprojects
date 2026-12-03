from pytest_hbtn import RunPython, StudentFile

EXPECTED = "Hello, World!\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("hello.py")


def test_prints_hello_world(run_python: RunPython) -> None:
    r = run_python("hello.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED


def test_no_stderr(run_python: RunPython) -> None:
    r = run_python("hello.py")
    assert r.stderr == ""
