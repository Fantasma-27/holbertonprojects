from pytest_hbtn import RunPython, StudentFile

EXPECTED = "object-oriented programming with Python\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("concat_edges.py")



def test_prints_expected_output(run_python: RunPython) -> None:
    r = run_python("concat_edges.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED

