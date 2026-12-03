"""Public tests for python-classes-and-objects/hello-robot.

Student contract: `robot.py` holds a class `Robot`, with a docstring on the module and on the class.
"""

from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "robot.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    assert isinstance(module.Robot, type), "Robot is a class"
    assert module.Robot.__name__ == "Robot"
    assert module.__doc__ and len(module.__doc__.split()) > 1, "robot.py starts with a docstring: a sentence, not a single word"
    assert module.Robot.__doc__ and len(module.Robot.__doc__.split()) > 1, "class Robot starts with a docstring: a sentence, not a single word"
