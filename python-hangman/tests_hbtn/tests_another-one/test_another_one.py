import os
import shutil
import subprocess
import sys

from pytest_hbtn import StudentFile

VOCAB = 'kiwi: a small fruit, brown outside and green inside\nfig: sweet, purple, full of tiny seeds\nplum: a small fruit, red, purple or yellow\n'
FIRST_VOCAB = '"""A vocab module that notes every call in calls.log and always draws the first entry."""\n\n\ndef _note(text):\n    """Note a call in calls.log."""\n    with open("calls.log", "a", encoding="utf-8") as log:\n        log.write(f"{text}\\n")\n\n\ndef load_entries(filename):\n    """Note the call, then read the entries."""\n    _note(f"load {filename}")\n    entries = []\n    with open(filename, encoding="utf-8") as file:\n        for line in file:\n            word, colon, hint = line.partition(":")\n            if colon and word.strip() and hint.strip():\n                entries.append((word.strip().lower(), hint.strip()))\n    return entries\n\n\ndef pick_entry(entries):\n    """Note the call, then draw the first entry."""\n    _note(f"pick {len(entries)}")\n    return entries[0] if entries else None\n\n\ndef hardest(progress, n):\n    """Not used by the trainer."""\n    return []\n'
EXPECTED = 'Word: ____\nHint: a small fruit, brown outside and green inside\nTried: -\nMisses left: 6\nLetter: \nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k\nMisses left: 6\nLetter: \nWord: k___\nHint: a small fruit, brown outside and green inside\nTried: k, o\nMisses left: 5\nLetter: \nWord: ki_i\nHint: a small fruit, brown outside and green inside\nTried: i, k, o\nMisses left: 5\nLetter: \nWell done, the word was kiwi\nAnother one? (y/n) \nWord: ___\nHint: sweet, purple, full of tiny seeds\nTried: -\nMisses left: 6\nLetter: \nWord: f__\nHint: sweet, purple, full of tiny seeds\nTried: f\nMisses left: 6\nLetter: \nWord: fi_\nHint: sweet, purple, full of tiny seeds\nTried: f, i\nMisses left: 6\nLetter: \nWell done, the word was fig\nAnother one? (y/n) Solved 2 of 2\n'


def test_example(student_file: StudentFile, tmp_path) -> None:
    for name in ("trainer.py", "drill.py"):
        shutil.copy(student_file(name), tmp_path / name)
    (tmp_path / "vocab.py").write_text(FIRST_VOCAB, encoding="utf-8")
    (tmp_path / "vocab.txt").write_text(VOCAB, encoding="utf-8")
    r = subprocess.run([sys.executable, "-B", "trainer.py"], cwd=tmp_path, input='k\no\ni\nw\ny\nf\ni\ng\nn\n', capture_output=True, text=True,
                       encoding="utf-8", timeout=10, env={"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "PYTHONUTF8": "1"})
    assert r.stderr == ""
    assert r.stdout == EXPECTED
