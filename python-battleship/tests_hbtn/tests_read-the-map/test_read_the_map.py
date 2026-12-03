import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))


def test_file_exists(student_file: StudentFile) -> None:
    student_file("grid.py")


def test_example(student_module: StudentModule) -> None:
    grid = student_module("grid.py")
    assert grid.parse_square("B4") == (3, 1)
    assert grid.parse_square(" b4 ") == (3, 1)
    assert grid.parse_square("E5") == (4, 4)
    assert grid.parse_square("C10", 10) == (9, 2)
    for text, message in (("C10", "no such square: C10"), ("f2", "no such square: f2"), ("4B", "no such square: 4B")):
        with pytest.raises(ValueError) as info:
            grid.parse_square(text)
        assert str(info.value) == message
    assert grid.square_name(*grid.parse_square("d3")) == "D3"
