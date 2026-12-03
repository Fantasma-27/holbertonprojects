import os
import shutil
import subprocess
import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))

LOG = '2026-10-19 surveyor 14 scans\n2026-10-19 robot 23 scans\n2026-10-20 tracker 9 scans\n2026-10-21 surveyor 12 scans\n'


def test_example(student_module: StudentModule, tmp_path) -> None:
    best_surveys = student_module("survey.py").best_surveys
    path = tmp_path / "survey_log.txt"
    path.write_text(LOG, encoding="utf-8")
    assert best_surveys(str(path), 2) == ["2026-10-20 tracker 9 scans", "2026-10-21 surveyor 12 scans"]
    assert best_surveys(str(path), 10) == ["2026-10-20 tracker 9 scans", "2026-10-21 surveyor 12 scans", "2026-10-19 surveyor 14 scans", "2026-10-19 robot 23 scans"]
    assert best_surveys(str(path), 0) == []
    assert best_surveys(str(tmp_path / "nothing.txt"), 3) == []
