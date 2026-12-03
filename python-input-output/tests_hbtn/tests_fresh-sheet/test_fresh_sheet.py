from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    path = tmp_path / "label.txt"
    assert storage.write_file(str(path), "Crème fraîche, 2 tubs\n") == 22
    assert path.read_text(encoding="utf-8") == "Crème fraîche, 2 tubs\n"
    assert storage.write_file(str(path), "Eggs, 6 boxes\n") == 14
    assert path.read_text(encoding="utf-8") == "Eggs, 6 boxes\n"
