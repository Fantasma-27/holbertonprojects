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
    student_file("escape.py")


def test_example(student_module: StudentModule) -> None:
    parse_command = student_module("escape.py").parse_command
    assert parse_command("take brass key") == ("take", "brass key")
    assert parse_command("  Take   BRASS   key ") == ("take", "brass key")
    assert parse_command("go west") == ("go", "west")
    assert parse_command("west") == ("go", "west")
    assert parse_command("n") == ("go", "north")
    assert parse_command("get note") == ("take", "note")
    assert parse_command("x portrait") == ("examine", "portrait")
    assert parse_command("i") == ("inventory", "")
    assert parse_command("   ") == ("", "")
