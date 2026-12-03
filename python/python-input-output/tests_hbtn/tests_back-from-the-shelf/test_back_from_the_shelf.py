import json

import pytest
from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    path = tmp_path / "stock.json"
    path.write_text('{"drills": 12, "on_order": ["ladders"]}', encoding="utf-8")
    stock = storage.load_json(str(path))
    assert stock == {"drills": 12, "on_order": ["ladders"]}
    assert type(stock) is dict
    with pytest.raises(FileNotFoundError):
        storage.load_json(str(tmp_path / "missing.json"))
    (tmp_path / "broken.json").write_text('{"drills": 12,}', encoding="utf-8")
    with pytest.raises(json.JSONDecodeError):
        storage.load_json(str(tmp_path / "broken.json"))
