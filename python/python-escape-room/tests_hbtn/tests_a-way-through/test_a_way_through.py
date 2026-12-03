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


def test_file_exists(student_file: StudentFile) -> None:
    student_file("house.py")


def test_example(student_module: StudentModule) -> None:
    Door = student_module("house.py").Door
    door = Door("kitchen")
    assert door.to == "kitchen"
    assert door.locked is False
    assert door.through() == "kitchen"
    door.locked = True
    with pytest.raises(ValueError) as info:
        door.through()
    assert str(info.value) == "the door is locked"
