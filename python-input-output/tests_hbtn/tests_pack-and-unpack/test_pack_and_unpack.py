import json

import pytest
from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule) -> None:
    storage = student_module(SCRIPT)
    stock = {"drills": 12, "on_order": ["ladders"], "audited": True, "manager": None}
    text = storage.to_json(stock)
    assert text == '{"drills": 12, "on_order": ["ladders"], "audited": true, "manager": null}'
    assert type(text) is str
    assert storage.from_json(text) == stock
    assert storage.to_json({7: ("bolts", "nuts")}) == '{"7": ["bolts", "nuts"]}'
    assert storage.from_json(storage.to_json({7: ("bolts", "nuts")})) == {"7": ["bolts", "nuts"]}
    with pytest.raises(TypeError):
        storage.to_json({"bolts", "nuts"})
    with pytest.raises(json.JSONDecodeError):
        storage.from_json("{'drills': 12}")
