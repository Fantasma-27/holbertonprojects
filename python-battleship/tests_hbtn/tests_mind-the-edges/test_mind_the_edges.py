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
    assert plot.fits(pipe, 0, 3, True) is False
    assert plot.fits(pipe, 3, 0, False) is False
    assert plot.fits(pipe, 0, 2, False) is False
    assert plot.fits(pipe, 2, 0, False) is True
    with pytest.raises(ValueError) as info:
        plot.place(pipe, 0, 2, False)
    assert str(info.value) == "gas pipe does not fit there"
    assert pipe.squares == []
    assert [line.name for line in plot.lines] == ["water main"]
