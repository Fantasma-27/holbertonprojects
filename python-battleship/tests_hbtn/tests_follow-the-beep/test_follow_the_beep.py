import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))


def test_example(student_module: StudentModule, capsys) -> None:
    crew = student_module("crew.py")
    Plot = student_module("plot.py").Plot
    tracker = crew.Tracker()
    assert isinstance(tracker, crew.Robot)
    assert crew.Tracker.name == "tracker"
    plot = Plot()
    plot.grid[2][2] = "#"
    plot.grid[1][2] = "-"
    drawn = {tracker.choose(plot) for _ in range(100)}
    assert drawn == {"B3", "D3", "C4"}
    assert set(capsys.readouterr().out.splitlines()) == {"Square: B3", "Square: D3", "Square: C4"}
    assert type(student_module("survey.py").pick_surveyor(["tracker"])).__name__ == "Tracker"
