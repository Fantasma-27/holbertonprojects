import os
import shutil
import subprocess
import sys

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

EXPECTED = '  A B C D E\n1 . . . . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: A1\nclear\n\n  A B C D E\n1 - . . . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: B1\nclear\n\n  A B C D E\n1 - - . . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: C1\nclear\n\n  A B C D E\n1 - - - . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: D1\nclear\n\n  A B C D E\n1 - - - - .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: E1\nclear\n\n  A B C D E\n1 - - - - -\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: A2\nclear\n\n  A B C D E\n1 - - - - -\n2 - . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: B2\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: C2\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: D2\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # # # .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: E2\nwater main mapped\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: A3\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # . . . .\n4 . . . . .\n5 . . . . .\nSquare: B3\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - . . .\n4 . . . . .\n5 . . . . .\nSquare: C3\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - . .\n4 . . . . .\n5 . . . . .\nSquare: D3\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - .\n4 . . . . .\n5 . . . . .\nSquare: E3\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 . . . . .\n5 . . . . .\nSquare: A4\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # . . . .\n5 . . . . .\nSquare: B4\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - . . .\n5 . . . . .\nSquare: C4\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - . .\n5 . . . . .\nSquare: D4\nbeep\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # .\n5 . . . . .\nSquare: E4\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # -\n5 . . . . .\nSquare: A5\ngas pipe mapped\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # -\n5 # . . . .\nSquare: B5\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # -\n5 # - . . .\nSquare: C5\nclear\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # -\n5 # - - . .\nSquare: D5\npower cable mapped\n\n  A B C D E\n1 - - - - -\n2 - # # # #\n3 # - - - -\n4 # - - # -\n5 # - - # .\nPlot mapped in 24 scans\n'


def test_pick_surveyor(student_module: StudentModule) -> None:
    survey = student_module("survey.py")
    assert type(survey.pick_surveyor([])).__name__ == "Surveyor"
    assert type(survey.pick_surveyor(["robot"])).__name__ == "Robot"
    assert type(survey.pick_surveyor(["Robot"])).__name__ == "Surveyor"


def test_robot_survey(student_file: StudentFile, tmp_path) -> None:
    code = "random.choice = lambda seq: seq[0]\nimport crew\nimport survey\n\nsurvey.survey(crew.Robot())\n"
    r = _run(student_file, tmp_path, code)
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout == EXPECTED
