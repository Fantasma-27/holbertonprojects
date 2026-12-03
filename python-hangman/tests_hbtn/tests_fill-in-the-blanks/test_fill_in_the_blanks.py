from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "drill.py"
HINT = 'a small fruit, brown outside and green inside'


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Drill = student_module(SCRIPT).Drill
    drill = Drill("kiwi", HINT)
    assert drill.word == "kiwi"
    assert drill.__dict__ == {"word": "kiwi", "hint": HINT, "max_misses": 6, "misses": 0, "tried": []}
    assert drill.masked() == "____"
    drill.tried.append("i")
    assert drill.masked() == "_i_i"
    assert Drill("fig", "sweet, purple, full of tiny seeds", 3).max_misses == 3
