from pytest_hbtn import StudentModule

SCRIPT = "storage.py"
DELIVERY = 'Delivery note 4471, dock 2\n12 cordless drills\n40 steel rulers\n3 aluminium ladders\nSigned: Inès Moreau\n'


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    (tmp_path / "delivery.txt").write_text(DELIVERY, encoding="utf-8")
    (tmp_path / "short.txt").write_text("no newline at the end", encoding="utf-8")
    (tmp_path / "empty.txt").write_text("", encoding="utf-8")
    assert storage.count_lines(str(tmp_path / "delivery.txt")) == 5
    assert storage.count_lines(str(tmp_path / "short.txt")) == 1
    assert storage.count_lines(str(tmp_path / "empty.txt")) == 0
