from pytest_hbtn import StudentModule

SCRIPT = "drill.py"


def test_example(student_module: StudentModule) -> None:
    Drill = student_module(SCRIPT).Drill
    fig = Drill("fig", "sweet, purple, full of tiny seeds", 2)
    assert fig.guess("f") is True
    assert (fig.solved(), fig.failed()) == (False, False)
    assert fig.guess("a") is False
    assert fig.guess("e") is False
    assert (fig.solved(), fig.failed()) == (False, True)
    try:
        fig.guess("g")
    except ValueError as error:
        assert str(error) == "the drill is over"
    else:
        assert False, "a guess after the end raises a ValueError"
    kiwi = Drill("kiwi", 'a small fruit, brown outside and green inside')
    assert (kiwi.guess("k"), kiwi.guess("i"), kiwi.guess("w")) == (True, True, True)
    assert (kiwi.solved(), kiwi.failed()) == (True, False)
