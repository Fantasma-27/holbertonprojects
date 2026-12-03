import sys

import pytest
from pytest_hbtn import StudentModule

SCRIPT = "item.py"


@pytest.fixture(autouse=True)
def _storage_importable(submission_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(submission_dir))
    monkeypatch.delitem(sys.modules, "storage", raising=False)


def test_example(student_module: StudentModule) -> None:
    Item = student_module(SCRIPT).Item
    record = {"name": "Aluminium ladder", "quantity": 3, "price": 120.0, "location": "B1"}
    ladder = Item.from_dict(record)
    assert ladder.name == "Aluminium ladder"
    assert ladder.location == "B1"
    assert type(ladder) is Item
    assert ladder.to_dict() == record
    assert ladder.to_dict() is not record
    drill = Item("Cordless drill", 12, 89.9)
    assert Item.from_dict(drill.to_dict()).to_dict() == {"name": "Cordless drill", "quantity": 12, "price": 89.9}
