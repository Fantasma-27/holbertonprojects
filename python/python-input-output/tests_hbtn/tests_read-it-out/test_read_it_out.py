import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "storage.py"
DELIVERY = 'Delivery note 4471, dock 2\n12 cordless drills\n40 steel rulers\n3 aluminium ladders\nSigned: Inès Moreau\n'


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule, tmp_path, capsys: pytest.CaptureFixture[str]) -> None:
    path = tmp_path / "delivery.txt"
    path.write_text(DELIVERY, encoding="utf-8")
    student_module(SCRIPT).print_file(str(path))
    assert capsys.readouterr().out == DELIVERY
