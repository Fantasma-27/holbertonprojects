from pytest_hbtn import StudentModule

SCRIPT = "drill.py"


def test_example(student_module: StudentModule) -> None:
    Drill = student_module(SCRIPT).Drill
    treat = Drill("ice-cream", "a cold dessert, often in a cone")
    assert treat.masked() == "___-_____"
    assert (treat.guess("c"), treat.guess("e"), treat.guess("i")) == (True, True, True)
    assert treat.masked() == "ice-c_e__"
    assert (treat.guess("r"), treat.guess("a"), treat.guess("m")) == (True, True, True)
    assert treat.solved() is True
    assert Drill("post office", "where you send a parcel").masked() == "____ ______"
