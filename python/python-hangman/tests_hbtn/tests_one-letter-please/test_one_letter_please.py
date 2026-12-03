from pytest_hbtn import StudentModule

SCRIPT = "drill.py"


def test_example(student_module: StudentModule) -> None:
    drill = student_module(SCRIPT).Drill("kiwi", 'a small fruit, brown outside and green inside')
    assert drill.guess("K") is True
    assert drill.tried == ["k"]
    for letter, message in [("k", "already tried: k"), ("kw", "one letter, please"), ("4", "one letter, please"), ("", "one letter, please")]:
        try:
            drill.guess(letter)
        except ValueError as error:
            assert str(error) == message
        else:
            assert False, f"guess({letter!r}) raises a ValueError"
    assert (drill.tried, drill.misses) == (["k"], 0)
