import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))


def test_example(student_module: StudentModule) -> None:
    mod = student_module("plot.py")
    plot = mod.Plot()
    main = mod.Line("water main", 4)
    pipe = mod.Line("gas pipe", 3)
    plot.place(main, 1, 1, True)
    plot.place(pipe, 2, 0, False)
    assert plot.scans == 0
    assert plot.scan("C2") == "beep"
    assert plot.scan("a1") == "clear"
    assert main.hits == [(1, 2)]
    assert plot.scans == 2
    assert str(plot) == "  A B C D E\n1 - . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . ."
    with pytest.raises(ValueError) as info:
        plot.scan("F1")
    assert str(info.value) == "no such square: F1"
    assert plot.scans == 2
