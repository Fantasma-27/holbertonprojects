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
    square_name = student_module("grid.py").square_name
    assert square_name(3, 1) == "B4"
    assert square_name(0, 0) == "A1"
    assert square_name(4, 4) == "E5"
    assert square_name(9, 2) == "C10"
