import sys

import pytest
from pytest_hbtn import StudentModule

SCRIPT = "item.py"


@pytest.fixture(autouse=True)
def _storage_importable(submission_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(submission_dir))
    monkeypatch.delitem(sys.modules, "storage", raising=False)


def test_example(student_module: StudentModule, tmp_path) -> None:
    item = student_module(SCRIPT)
    drill = item.Item("Cordless drill", 12, 89.9)
    ruler = item.Item('Steel ruler, 12"', 40, 4.5)
    ruler.location = "C7"
    item.export_csv([drill, ruler], str(tmp_path / "stock.csv"))
    assert (tmp_path / "stock.csv").read_bytes() == b'name,quantity,price\r\nCordless drill,12,89.9\r\n"Steel ruler, 12""",40,4.5\r\n'
    item.export_csv([], str(tmp_path / "nothing.csv"))
    assert (tmp_path / "nothing.csv").read_bytes() == b"name,quantity,price\r\n"
