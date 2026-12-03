import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentModule, StudentFile


def test_exam_drill(student_module: StudentModule) -> None:
    module = student_module("drill.py")
    exam = module.ExamDrill("fig", "sweet, purple, full of tiny seeds")
    assert isinstance(exam, module.Drill)
    assert exam.max_misses == 3
    assert str(exam) == "Word: ___\nTried: -\nMisses left: 3"


def test_example(student_file: StudentFile, tmp_path) -> None:
    for name in ("trainer.py", "vocab.py", "drill.py"):
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "vocab.txt").write_text('fig: sweet, purple, full of tiny seeds\n', encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "trainer.py", "exam"], cwd=tmp_path, input="a\ng\ne\no\n", capture_output=True,
                       text=True, encoding="utf-8", timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})
    assert r.stderr == ""
    assert r.stdout == 'Word: ___\nTried: -\nMisses left: 3\nLetter: \nWord: ___\nTried: a\nMisses left: 2\nLetter: \nWord: __g\nTried: a, g\nMisses left: 2\nLetter: \nWord: __g\nTried: a, e, g\nMisses left: 1\nLetter: \nOut of misses, the word was fig\nSolved 0 of 1\n'
