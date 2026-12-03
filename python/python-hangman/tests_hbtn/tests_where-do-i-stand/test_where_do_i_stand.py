from pytest_hbtn import StudentModule

SCRIPT = "drill.py"
HINT = 'a small fruit, brown outside and green inside'


def test_example(student_module: StudentModule) -> None:
    drill = student_module(SCRIPT).Drill("kiwi", HINT)
    assert str(drill) == f"Word: ____\nHint: {HINT}\nTried: -\nMisses left: 6"
    assert (drill.guess("w"), drill.guess("o"), drill.guess("k")) == (True, False, True)
    assert str(drill) == f"Word: k_w_\nHint: {HINT}\nTried: k, o, w\nMisses left: 5"
