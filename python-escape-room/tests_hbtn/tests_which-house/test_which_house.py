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

TINY = {'start': 'cell', 'way_out': 'yard', 'rooms': {'cell': {'description': 'Four grey walls.', 'exits': {'up': {'to': 'yard', 'key': 'spoon'}}, 'items': {'spoon': 'Bent from digging.'}}, 'yard': {'description': 'Sunlight!'}}}
BROKEN = {'start': 'attic', 'way_out': 'garden', 'rooms': {'garden': {'description': 'Wet grass.'}}}


def test_tiny(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, ["escape.py", "tiny.json"], "take spoon\nuse spoon\nu\n", {"tiny.json": json.dumps(TINY)})
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout == 'CELL\nFour grey walls.\nExits: up (locked)\nItems: spoon\n\n> taken: spoon\n\n> unlocked: up\n\n> YARD\nSunlight!\nExits: none\nItems: none\n\nYou escaped in 1 move!\n'


def test_errors(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, ["escape.py", "nothing.json"])
    assert (r.stdout, r.returncode) == ("no such house: nothing.json\n", 1)
    r = _run(student_file, tmp_path, ["escape.py", "broken.json"], files={"broken.json": json.dumps(BROKEN)})
    assert (r.stdout, r.returncode) == ("no such room: attic\n", 1)
