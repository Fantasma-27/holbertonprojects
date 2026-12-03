import json
import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))
    for name in ("house", "player", "escape"):
        monkeypatch.delitem(sys.modules, name, raising=False)

KEYED = {'start': 'bedroom', 'way_out': 'garden', 'rooms': {'bedroom': {'description': 'You wake up on a creaky bed in a house you have never seen. Rain taps on the window.', 'exits': {'north': {'to': 'hallway'}}, 'items': {'pillow': 'Soft, and no help at all.', 'note': "In shaky handwriting: 'Keep the brass key away from the biscuits, Edgar.'"}}, 'hallway': {'description': "Portraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'", 'exits': {'south': {'to': 'bedroom'}, 'east': {'to': 'kitchen'}, 'west': {'to': 'study', 'key': 'brass key'}, 'north': {'to': 'garden'}}, 'items': {'umbrella': 'Black, and dripping. Someone came in recently.'}}, 'kitchen': {'description': 'A cold kitchen. Something ticks inside the oven.', 'exits': {'west': {'to': 'hallway'}}, 'items': {'biscuit tin': 'Empty. Someone ate them all.', 'brass key': 'A heavy brass key, sticky with crumbs.'}}, 'study': {'description': 'Books from floor to ceiling, and a desk buried in papers.', 'exits': {'east': {'to': 'hallway'}}, 'items': {'portrait': 'A grumpy grey cat. The brass plate under it reads: Whiskers, our first.'}}, 'garden': {'description': 'Wet grass and fresh air. The gate is open.'}}}


def test_example(student_module: StudentModule, tmp_path, monkeypatch) -> None:
    house = student_module("house.py")
    door = house.KeyDoor("study", "brass key")
    assert isinstance(door, house.Door)
    assert door.locked is True
    with pytest.raises(ValueError) as info:
        door.through()
    assert str(info.value) == "the door is locked"
    assert door.unlock("umbrella") is False
    assert door.unlock("brass key") is True
    assert door.through() == "study"
    assert door.unlock("brass key") is False
    assert house.Door("kitchen").unlock("brass key") is False
    (tmp_path / "house.json").write_text(json.dumps(KEYED), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    built = house.House("house.json")
    assert type(built.rooms["hallway"].exits["west"]).__name__ == "KeyDoor"
    assert built.rooms["hallway"].exits["west"].key == "brass key"
    assert built.rooms["hallway"].describe() == "HALLWAY\nPortraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'\nExits: east, north, south, west (locked)\nItems: umbrella"
