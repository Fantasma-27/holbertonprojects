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


def test_example(student_module: StudentModule) -> None:
    house = student_module("house.py")
    room = house.Room("hallway", "A long hallway with a creaky floor.")
    assert room.describe() == "HALLWAY\nA long hallway with a creaky floor.\nExits: none\nItems: none"
    room.exits["south"] = house.Door("bedroom")
    room.exits["east"] = house.Door("kitchen")
    room.exits["east"].locked = True
    room.items["umbrella"] = "Black, and dripping."
    room.items["lamp"] = "An old oil lamp."
    assert room.describe() == "HALLWAY\nA long hallway with a creaky floor.\nExits: east (locked), south\nItems: lamp, umbrella"
