from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "print_reversed_list_integer.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_examples(student_module: StudentModule, capsys) -> None:
    fn = student_module(SCRIPT).print_reversed_list_integer
    fn([1, 2, 3, 4, 5])
    assert capsys.readouterr().out == "5\n4\n3\n2\n1\n"
    fn([])
    assert capsys.readouterr().out == ""
