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

OPEN = {'start': 'bedroom', 'way_out': 'garden', 'rooms': {'bedroom': {'description': 'You wake up on a creaky bed in a house you have never seen. Rain taps on the window.', 'exits': {'north': {'to': 'hallway'}}, 'items': {'pillow': 'Soft, and no help at all.', 'note': "In shaky handwriting: 'Keep the brass key away from the biscuits, Edgar.'"}}, 'hallway': {'description': "Portraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'", 'exits': {'south': {'to': 'bedroom'}, 'east': {'to': 'kitchen'}, 'west': {'to': 'study'}, 'north': {'to': 'garden'}}, 'items': {'umbrella': 'Black, and dripping. Someone came in recently.'}}, 'kitchen': {'description': 'A cold kitchen. Something ticks inside the oven.', 'exits': {'west': {'to': 'hallway'}}, 'items': {'biscuit tin': 'Empty. Someone ate them all.', 'brass key': 'A heavy brass key, sticky with crumbs.'}}, 'study': {'description': 'Books from floor to ceiling, and a desk buried in papers.', 'exits': {'east': {'to': 'hallway'}}, 'items': {'portrait': 'A grumpy grey cat. The brass plate under it reads: Whiskers, our first.'}}, 'garden': {'description': 'Wet grass and fresh air. The gate is open.'}}}


def test_file_exists(student_file: StudentFile) -> None:
    student_file("player.py")


def test_example(student_module: StudentModule, tmp_path, monkeypatch) -> None:
    (tmp_path / "house.json").write_text(json.dumps(OPEN), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    house = student_module("house.py").House("house.json")
    player = student_module("player.py").Player(house.start)
    assert player.room is house.start
    assert player.inventory == {}
    assert player.moves == 0
    assert player.take("note") == "taken: note"
    assert list(player.inventory) == ["note"]
    assert list(player.room.items) == ["pillow"]
    with pytest.raises(ValueError) as info:
        player.take("note")
    assert str(info.value) == "no note here"
    assert player.drop("note") == "dropped: note"
    with pytest.raises(ValueError) as info:
        player.drop("lamp")
    assert str(info.value) == "you have no lamp"
    assert list(player.room.items) == ["pillow", "note"]
