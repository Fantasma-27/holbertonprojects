import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

VOCAB = 'kiwi: a small fruit, brown outside and green inside\n'
EXPECTED = 'Word: ____\nHint: a small fruit, brown outside and green inside\nTried: -\nMisses left: 6\nLetter: \nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k\nMisses left: 6\nLetter: one letter, please\n\nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k\nMisses left: 6\nLetter: already tried: k\n\nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k\nMisses left: 6\nLetter: \nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k, x\nMisses left: 5\nLetter: \nWord: ki_i\nHint: a small fruit, brown outside and green inside\nTried: i, k, x\nMisses left: 5\nLetter: \nWell done, the word was kiwi\n'


def test_file_exists(student_file: StudentFile) -> None:
    student_file("trainer.py")


def test_example(student_file: StudentFile, tmp_path) -> None:
    for name in ("trainer.py", "vocab.py", "drill.py"):
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "vocab.txt").write_text(VOCAB, encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "trainer.py"], cwd=tmp_path, input='k\nkw\nK\nx\nI\nw\n', capture_output=True, text=True,
                       encoding="utf-8", timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})
    assert r.stderr == ""
    assert r.returncode == 0
    assert r.stdout.startswith(EXPECTED)
