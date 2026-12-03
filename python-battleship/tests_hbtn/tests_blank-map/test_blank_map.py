import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))

MAP5 = '  A B C D E\n1 . . . . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .'


def test_file_exists(student_file: StudentFile) -> None:
    student_file("plot.py")


def test_example(student_module: StudentModule) -> None:
    Plot = student_module("plot.py").Plot
    plot = Plot()
    assert str(plot) == MAP5
    assert plot.size == 5
    assert plot.lines == []
    assert plot.grid[0] == [".", ".", ".", ".", "."]
    plot.grid[1][2] = "#"
    assert str(plot) == "  A B C D E\n1 . . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . ."
    assert str(Plot(3)) == "  A B C\n1 . . .\n2 . . .\n3 . . ."
