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

MENU = '1. New survey\n2. Survey log\n3. Quit\n'
CODE = "import runpy\n\nsys.argv = [\"survey.py\"]\nrunpy.run_path(\"survey.py\", run_name=\"__main__\")\n"


def test_ctrl_d_at_the_menu(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, CODE, "")
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout == MENU + "Choice: \nBye\n"


def test_ctrl_d_in_a_survey(student_file: StudentFile, tmp_path) -> None:
    r = _run(student_file, tmp_path, CODE, "1\nc2\n")
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout.endswith("Square: beep\n\n  A B C D E\n1 . . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: \nBye\n")
    assert not (tmp_path / "survey_log.txt").exists()
