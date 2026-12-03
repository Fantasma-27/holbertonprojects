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


def test_example(student_module: StudentModule) -> None:
    mod = student_module("plot.py")
    plot = mod.Plot()
    main = mod.Line("water main", 4)
    pipe = mod.Line("gas pipe", 3)
    assert plot.place(main, 1, 1, True) is None
    assert main.squares == [(1, 1), (1, 2), (1, 3), (1, 4)]
    plot.place(pipe, 2, 0, False)
    assert pipe.squares == [(2, 0), (3, 0), (4, 0)]
    assert [line.name for line in plot.lines] == ["water main", "gas pipe"]
    assert str(plot) == MAP5
