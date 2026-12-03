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

EXPECTED = '1. New survey\n2. Survey log\n3. Quit\nChoice: No surveys yet\n\n1. New survey\n2. Survey log\n3. Quit\nChoice: Pick 1, 2 or 3\n\n1. New survey\n2. Survey log\n3. Quit\nChoice:   A B C D E\n1 . . . . .\n2 . . . . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: beep\n\n  A B C D E\n1 . . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: no such square: b9\n\n  A B C D E\n1 . . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: clear\n\n  A B C D E\n1 - . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: already scanned: C2\n\n  A B C D E\n1 - . . . .\n2 . . # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: beep\n\n  A B C D E\n1 - . . . .\n2 . # # . .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: beep\n\n  A B C D E\n1 - . . . .\n2 . # # # .\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: water main mapped\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 . . . . .\n4 . . . . .\n5 . . . . .\nSquare: beep\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 # . . . .\n4 . . . . .\n5 . . . . .\nSquare: beep\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 # . . . .\n4 # . . . .\n5 . . . . .\nSquare: gas pipe mapped\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 # . . . .\n4 # . . . .\n5 # . . . .\nSquare: beep\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 # . . . .\n4 # . . # .\n5 # . . . .\nSquare: power cable mapped\n\n  A B C D E\n1 - . . . .\n2 . # # # #\n3 # . . . .\n4 # . . # .\n5 # . . # .\nPlot mapped in 10 scans\n\n1. New survey\n2. Survey log\n3. Quit\nChoice: @TODAY@ surveyor 10 scans\n\n1. New survey\n2. Survey log\n3. Quit\nChoice: Bye\n'


def test_example(student_file: StudentFile, tmp_path) -> None:
    code = "import runpy\n\nsys.argv = [\"survey.py\"]\nrunpy.run_path(\"survey.py\", run_name=\"__main__\")\n"
    before = date.today()
    r = _run(student_file, tmp_path, code, '2\n9\n1\nc2\nb9\na1\nC2\nb2\nd2\ne2\na3\na4\na5\nd4\nd5\n2\n3\n')
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout in [EXPECTED.replace("@TODAY@", str(day)) for day in {before, date.today()}]
