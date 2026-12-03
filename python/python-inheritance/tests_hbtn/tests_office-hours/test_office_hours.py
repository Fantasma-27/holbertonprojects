import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "staff.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    Mentor = student_module(SCRIPT).Mentor
    mentor = Mentor()
    assert mentor.hours == 10
    assert mentor.book_session() is None
    assert mentor.hours == 8
    with pytest.raises(ValueError) as empty_info:
        Mentor(1).book_session()
    assert str(empty_info.value) == "no mentoring hours left"
    mentor.hours = 3
    mentor.book_session()
    with pytest.raises(ValueError):
        mentor.book_session()
    assert mentor.hours == 1
    with pytest.raises(ValueError) as negative_info:
        mentor.hours = -1
    assert str(negative_info.value) == "hours must not be negative"
    with pytest.raises(TypeError) as type_info:
        mentor.hours = "many"
    assert str(type_info.value) == "hours must be an integer"
    assert mentor.hours == 1
    assert mentor.__dict__ == {"_Mentor__hours": 1}
    assert Mentor.__bases__ == (object,)
