import subprocess
import sys

from pytest_hbtn import FileText, RunPython, StudentFile


def test_file_exists(student_file: StudentFile) -> None:
    student_file("easter_egg.py")



def test_prints_the_zen_of_python(run_python: RunPython) -> None:
    zen = subprocess.run([sys.executable, "-c", "import this"], capture_output=True, text=True).stdout
    r = run_python("easter_egg.py")
    assert r.returncode == 0
    assert r.stdout == zen


def test_at_most_98_characters(file_text: FileText) -> None:
    assert len(file_text("easter_egg.py")) <= 98
