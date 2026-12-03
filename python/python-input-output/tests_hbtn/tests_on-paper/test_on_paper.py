import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "item.py"


@pytest.fixture(autouse=True)
def _storage_importable(submission_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(submission_dir))
    monkeypatch.delitem(sys.modules, "storage", raising=False)


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Item = student_module(SCRIPT).Item
    drill = Item("Cordless drill", 12, 89.9)
    assert drill.name == "Cordless drill"
    assert drill.to_dict() == {"name": "Cordless drill", "quantity": 12, "price": 89.9}
    drill.location = "A3"
    assert drill.to_dict() == {"name": "Cordless drill", "quantity": 12, "price": 89.9, "location": "A3"}
    record = drill.to_dict()
    record["quantity"] = 0
    assert drill.quantity == 12
