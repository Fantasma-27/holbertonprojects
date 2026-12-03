from pytest_hbtn import StudentModule

SCRIPT = "drill.py"


def test_example(student_module: StudentModule) -> None:
    drill = student_module(SCRIPT).Drill("kiwi", 'a small fruit, brown outside and green inside')
    assert drill.guess("i") is True
    assert drill.guess("x") is False
    assert drill.tried == ["i", "x"]
    assert drill.misses == 1
    assert drill.masked() == "_i_i"
