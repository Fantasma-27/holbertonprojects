from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "vocab.py"
FRUIT = 'Kiwi: a small fruit, brown outside and green inside\nfig :  sweet, purple, full of tiny seeds\n\nno hint on this line\nlemon:\nplum: a small fruit: red, purple or yellow\n'


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, tmp_path) -> None:
    path = tmp_path / "fruit.txt"
    path.write_text(FRUIT, encoding="utf-8")
    entries = student_module(SCRIPT).load_entries(str(path))
    assert entries == [('kiwi', 'a small fruit, brown outside and green inside'), ('fig', 'sweet, purple, full of tiny seeds'), ('plum', 'a small fruit: red, purple or yellow')]
    assert type(entries[0]) is tuple
