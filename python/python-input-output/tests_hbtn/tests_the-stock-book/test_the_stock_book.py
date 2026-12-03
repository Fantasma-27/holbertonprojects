import json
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
    ladder = item.Item("Aluminium ladder", 3, 120.0)
    ladder.location = "B1"
    path = tmp_path / "stock_book.json"
    item.save_items([drill, ladder], str(path))
    assert json.loads(path.read_text(encoding="utf-8")) == [
        {"name": "Cordless drill", "quantity": 12, "price": 89.9},
        {"name": "Aluminium ladder", "quantity": 3, "price": 120.0, "location": "B1"},
    ]
    book = item.load_items(str(path))
    assert len(book) == 2
    assert type(book[1]) is item.Item
    assert book[1].location == "B1"
    assert book[1] is not ladder
    item.save_items([], str(tmp_path / "empty.json"))
    assert item.load_items(str(tmp_path / "empty.json")) == []
