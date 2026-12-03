from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "print_matrix_integer.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule, capsys) -> None:
    fn = student_module(SCRIPT).print_matrix_integer
    fn([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    assert capsys.readouterr().out == "1 2 3\n4 5 6\n7 8 9\n"
    fn([[]])
    assert capsys.readouterr().out == "\n"
    fn()
    assert capsys.readouterr().out == "\n"
