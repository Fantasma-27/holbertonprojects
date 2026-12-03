import json
import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

SCRIPT = "receive.py"


def _run(tmp_path, *argv: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-B", SCRIPT, *argv], cwd=tmp_path, capture_output=True, text=True,
                          timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")})


def test_example(student_file: StudentFile, tmp_path) -> None:
    for name in (SCRIPT, "storage.py"):
        shutil.copy(student_file(name), tmp_path / name)
    stock = tmp_path / "stock.json"
    steps = [((), {}), (("bolts", "hinges", "bolts"), {"bolts": 2, "hinges": 1}),
             (("hinges", "ladders"), {"bolts": 2, "hinges": 2, "ladders": 1})]
    for argv, expected in steps:
        r = _run(tmp_path, *argv)
        assert r.returncode == 0, r.stderr
        assert r.stdout == ""
        assert r.stderr == ""
        assert list(json.loads(stock.read_text(encoding="utf-8")).items()) == list(expected.items())
