import os
import shutil
import subprocess
import sys
from datetime import date

import pytest
from pytest_hbtn import StudentFile, StudentModule


@pytest.fixture(autouse=True)
def _project_on_path(submission_dir, monkeypatch):
    monkeypatch.syspath_prepend(str(submission_dir))


FILES = ("grid.py", "plot.py", "crew.py", "survey.py")
RUN = '''import random
import sys

import plot

SPOTS = {"water main": (1, 1, True), "gas pipe": (2, 0, False), "power cable": (3, 3, False)}
plot.Plot.place_randomly = lambda self, line: self.place(line, *SPOTS[line.name])
'''


def _run(student_file, tmp_path, code: str, stdin: str = "") -> subprocess.CompletedProcess:
    for name in FILES:
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "run.py").write_text(RUN + code, encoding="utf-8")
    return subprocess.run([sys.executable, "-B", "run.py"], cwd=tmp_path, input=stdin, capture_output=True, text=True,
                          encoding="utf-8", timeout=20, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})


def test_names(student_module: StudentModule) -> None:
    crew = student_module("crew.py")
    assert crew.Surveyor.name == "surveyor"
    assert crew.Robot.name == "robot"


def test_log(student_file: StudentFile, tmp_path) -> None:
    before = date.today()
    r = _run(student_file, tmp_path, 'import crew\nimport survey\n\nsurvey.survey(crew.Surveyor())\nrandom.choice = lambda seq: seq[0]\nsurvey.survey(crew.Robot())\n', 'c2\nb9\na1\nC2\nb2\nd2\ne2\na3\na4\na5\nd4\nd5\n')
    assert r.stderr == ""
    assert r.returncode == 0
    log = (tmp_path / "survey_log.txt").read_text(encoding="utf-8")
    assert log in [f"{day} surveyor 10 scans\n{day} robot 24 scans\n" for day in {before, date.today()}]
