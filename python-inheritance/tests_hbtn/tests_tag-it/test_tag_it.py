import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "extras.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    tag = student_module(SCRIPT).tag

    class Engineer:
        pass

    ada = Engineer()
    assert tag(ada, "office", "Building B") is None
    assert ada.office == "Building B"
    for value, message in (("Ada", "str can't be tagged"), (42, "int can't be tagged")):
        with pytest.raises(TypeError) as info:
            tag(value, "office", "Building B")
        assert str(info.value) == message
