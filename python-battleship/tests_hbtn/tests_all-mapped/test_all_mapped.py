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
    assert plot.scan("A3") == "beep"
    assert plot.scan("a4") == "beep"
    assert plot.scan("A5") == "gas pipe mapped"
    assert plot.all_mapped() is False
    for text, message in (("a5", "already scanned: A5"),):
        with pytest.raises(ValueError) as info:
            plot.scan(text)
        assert str(info.value) == message
    assert plot.scan("e1") == "clear"
    with pytest.raises(ValueError) as info:
        plot.scan(" E1")
    assert str(info.value) == "already scanned: E1"
    assert plot.scans == 4
    assert [plot.scan(text) for text in ("B2", "C2", "D2", "E2")] == ["beep", "beep", "beep", "water main mapped"]
    assert plot.all_mapped() is True
