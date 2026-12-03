import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))


def _straight(line, size):
    rows = {r for r, c in line.squares}
    cols = {c for r, c in line.squares}
    assert len(line.squares) == line.length
    assert all(0 <= r < size and 0 <= c < size for r, c in line.squares)
    if len(rows) == 1:
        assert sorted(cols) == list(range(min(cols), min(cols) + line.length))
    else:
        assert len(cols) == 1 and sorted(rows) == list(range(min(rows), min(rows) + line.length))


def test_example(student_module: StudentModule) -> None:
    mod = student_module("plot.py")
    for _ in range(50):
        plot = mod.Plot()
        lines = [mod.Line("water main", 4), mod.Line("gas pipe", 3), mod.Line("power cable", 2)]
        for line in lines:
            assert plot.place_randomly(line) is None
            _straight(line, 5)
        assert plot.lines == lines
        squares = [s for line in lines for s in line.squares]
        assert len(squares) == len(set(squares))
    spots = set()
    for _ in range(1000):
        cable = mod.Line("power cable", 2)
        mod.Plot().place_randomly(cable)
        spots.add(tuple(cable.squares))
    assert len(spots) == 40
    plot = mod.Plot(2)
    with pytest.raises(ValueError) as info:
        plot.place_randomly(mod.Line("water main", 4))
    assert str(info.value) == "no room for water main"
    assert plot.lines == []
