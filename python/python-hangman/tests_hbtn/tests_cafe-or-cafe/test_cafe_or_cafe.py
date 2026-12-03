from pytest_hbtn import StudentModule


def test_example(student_module: StudentModule) -> None:
    Drill = student_module("drill.py").Drill
    drill = Drill("café", "a place to drink a coffee")
    assert drill.guess("e") is True
    assert drill.masked() == "___é"
    try:
        drill.guess("É")
    except ValueError as error:
        assert str(error) == "already tried: e"
    else:
        assert False, "guess('É') after guess('e') raises a ValueError"
    assert drill.tried == ["e"]
    dessert = Drill("crème brûlée", "a cream with a burnt sugar top")
    assert (dessert.guess("e"), dessert.guess("u")) == (True, True)
    assert dessert.masked() == "__è_e __û_ée"
    assert dessert.tried == ["e", "u"]
