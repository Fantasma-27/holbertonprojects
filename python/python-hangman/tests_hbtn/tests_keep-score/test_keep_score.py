import json
import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile


def _run(tmp_path, stdin: str, *argv: str) -> None:
    r = subprocess.run([sys.executable, "-B", "trainer.py", *argv], cwd=tmp_path, input=stdin, capture_output=True, text=True,
                       encoding="utf-8", timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})
    assert r.stderr == ""


def test_example(student_file: StudentFile, tmp_path) -> None:
    for name in ("trainer.py", "vocab.py", "drill.py"):
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "vocab.txt").write_text('kiwi: a small fruit, brown outside and green inside\n', encoding="utf-8")
    progress = tmp_path / "progress.json"
    _run(tmp_path, "k\ni\nw\n")
    assert json.loads(progress.read_text(encoding="utf-8")) == {"kiwi": {"seen": 1, "solved": 1}}
    _run(tmp_path, "a\nb\nc\n", "exam")
    assert json.loads(progress.read_text(encoding="utf-8")) == {"kiwi": {"seen": 2, "solved": 1}}
    _run(tmp_path, "k\n")
    assert json.loads(progress.read_text(encoding="utf-8")) == {"kiwi": {"seen": 2, "solved": 1}}
