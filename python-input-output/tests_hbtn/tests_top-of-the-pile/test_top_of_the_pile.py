import pytest
from pytest_hbtn import StudentModule

SCRIPT = "storage.py"
DELIVERY = 'Delivery note 4471, dock 2\n12 cordless drills\n40 steel rulers\n3 aluminium ladders\nSigned: Inès Moreau\n'


@pytest.mark.parametrize("n, lines", [(2, 2), (4, 4), (0, 5), (99, 5)])
def test_example(student_module: StudentModule, tmp_path, capsys: pytest.CaptureFixture[str], n, lines) -> None:
    path = tmp_path / "delivery.txt"
    path.write_text(DELIVERY, encoding="utf-8")
    student_module(SCRIPT).print_head(str(path), n)
    assert capsys.readouterr().out == "".join(DELIVERY.splitlines(keepends=True)[:lines])


def test_default_prints_everything(student_module: StudentModule, tmp_path, capsys: pytest.CaptureFixture[str]) -> None:
    path = tmp_path / "delivery.txt"
    path.write_text(DELIVERY, encoding="utf-8")
    student_module(SCRIPT).print_head(str(path))
    assert capsys.readouterr().out == DELIVERY
