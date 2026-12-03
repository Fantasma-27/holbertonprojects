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
    Line = student_module("plot.py").Line
    pipe = Line("gas pipe", 3)
    assert list(pipe.__dict__.items())[:4] == [("name", "gas pipe"), ("length", 3), ("squares", []), ("hits", [])]
    assert pipe.mapped() is False
    pipe.squares = [(2, 0), (3, 0), (4, 0)]
    pipe.hits.append((3, 0))
    assert pipe.mapped() is False
    pipe.hits.append((4, 0))
    pipe.hits.append((2, 0))
    assert pipe.mapped() is True
