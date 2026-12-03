import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile


def test_ctrl_d(student_file: StudentFile, tmp_path) -> None:
    for name in ("trainer.py", "vocab.py", "drill.py"):
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "vocab.txt").write_text('kiwi: a small fruit, brown outside and green inside\n', encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "trainer.py"], cwd=tmp_path, input="i\n", capture_output=True, text=True,
                       encoding="utf-8", timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout.endswith("Misses left: 6\nLetter: \nSolved 0 of 1\n")
