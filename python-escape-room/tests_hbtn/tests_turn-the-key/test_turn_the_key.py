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

FILES = ("house.py", "player.py", "escape.py")
PLAY = 'import escape\nfrom house import House\n\nreturned = escape.play(House("house.json"))\nwith open("returned.txt", "w", encoding="utf-8") as file:\n    file.write(repr(returned))\n'


def _env() -> dict:
    return {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1", "PYTHONUNBUFFERED": "1"}


def _run(student_file, tmp_path, args, stdin: str = "", files: dict | None = None) -> subprocess.CompletedProcess:
    for name in FILES:
        shutil.copy(student_file(name), tmp_path / name)
    for name, text in (files or {}).items():
        (tmp_path / name).write_text(text, encoding="utf-8")
    try:
        return subprocess.run([sys.executable, "-B", *args], cwd=tmp_path, input=stdin, capture_output=True, text=True,
                              encoding="utf-8", timeout=20, env=_env())
    except subprocess.TimeoutExpired:
        pytest.fail("the game did not stop: it still waits for a command, or loops for ever", pytrace=False)


def _returned(tmp_path):
    path = tmp_path / "returned.txt"
    return path.read_text(encoding="utf-8") if path.exists() else None

KEYED = {'start': 'bedroom', 'way_out': 'garden', 'rooms': {'bedroom': {'description': 'You wake up on a creaky bed in a house you have never seen. Rain taps on the window.', 'exits': {'north': {'to': 'hallway'}}, 'items': {'pillow': 'Soft, and no help at all.', 'note': "In shaky handwriting: 'Keep the brass key away from the biscuits, Edgar.'"}}, 'hallway': {'description': "Portraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'", 'exits': {'south': {'to': 'bedroom'}, 'east': {'to': 'kitchen'}, 'west': {'to': 'study', 'key': 'brass key'}, 'north': {'to': 'garden'}}, 'items': {'umbrella': 'Black, and dripping. Someone came in recently.'}}, 'kitchen': {'description': 'A cold kitchen. Something ticks inside the oven.', 'exits': {'west': {'to': 'hallway'}}, 'items': {'biscuit tin': 'Empty. Someone ate them all.', 'brass key': 'A heavy brass key, sticky with crumbs.'}}, 'study': {'description': 'Books from floor to ceiling, and a desk buried in papers.', 'exits': {'east': {'to': 'hallway'}}, 'items': {'portrait': 'A grumpy grey cat. The brass plate under it reads: Whiskers, our first.'}}, 'garden': {'description': 'Wet grass and fresh air. The gate is open.'}}}


def test_example(student_module: StudentModule, tmp_path, monkeypatch) -> None:
    (tmp_path / "house.json").write_text(json.dumps(KEYED), encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    house = student_module("house.py").House("house.json")
    player = student_module("player.py").Player(house.rooms["kitchen"])
    with pytest.raises(ValueError) as info:
        player.use("brass key")
    assert str(info.value) == "you have no brass key"
    assert player.take("brass key") == "taken: brass key"
    assert player.use("brass key") == "nothing happens"
    assert player.go("west") == "HALLWAY\nPortraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'\nExits: east, north, south, west (locked)\nItems: umbrella"
    assert player.use("brass key") == "unlocked: west"
    assert player.room.exits["west"].locked is False
    assert player.use("brass key") == "nothing happens"


def test_game(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, ["run.py"], "n\nw\ne\ntake brass key\nw\nuse brass key\nuse biscuit tin\nw\nquit\n", {"house.json": json.dumps(KEYED), "run.py": PLAY})
    assert r.stderr == ""
    assert r.stdout == "BEDROOM\nYou wake up on a creaky bed in a house you have never seen. Rain taps on the window.\nExits: north\nItems: note, pillow\n\n> HALLWAY\nPortraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'\nExits: east, north, south, west (locked)\nItems: umbrella\n\n> the door is locked\n\n> KITCHEN\nA cold kitchen. Something ticks inside the oven.\nExits: west\nItems: biscuit tin, brass key\n\n> taken: brass key\n\n> HALLWAY\nPortraits line the walls, and their eyes follow you. The front door has a brass mouth instead of a lock. It whispers: 'Say the name of my first cat.'\nExits: east, north, south, west (locked)\nItems: umbrella\n\n> unlocked: west\n\n> you have no biscuit tin\n\n> STUDY\nBooks from floor to ceiling, and a desk buried in papers.\nExits: east\nItems: portrait\n\n> Bye\n"
