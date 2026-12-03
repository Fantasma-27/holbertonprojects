from pytest_hbtn import RunPython, StudentFile

EXPECTED = "First 3 letters: Hol\nLast 2 letters: on\nMiddle word: olberto\n"


def test_file_exists(student_file: StudentFile) -> None:
    student_file("edges.py")



def test_prints_expected_output(run_python: RunPython) -> None:
    r = run_python("edges.py")
    assert r.returncode == 0
    assert r.stdout == EXPECTED

