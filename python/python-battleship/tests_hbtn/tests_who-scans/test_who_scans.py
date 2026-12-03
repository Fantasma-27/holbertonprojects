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
    student_file("crew.py")


def test_example(student_module: StudentModule, monkeypatch, capsys) -> None:
    crew = student_module("crew.py")
    Plot = student_module("plot.py").Plot
    plot = Plot()
    prompts = []
    monkeypatch.setattr("builtins.input", lambda prompt="": prompts.append(prompt) or "c2")
    assert crew.Surveyor().choose(plot) == "c2"
    assert prompts == ["Square: "]
    robot = crew.Robot()
    assert isinstance(robot, crew.Surveyor)
    plot = Plot(2)
    plot.grid[0] = ["-", "-"]
    plot.grid[1][0] = "#"
    capsys.readouterr()
    assert robot.choose(plot) == "B2"
    assert capsys.readouterr().out == "Square: B2\n"
    assert plot.grid == [["-", "-"], ["#", "."]]
