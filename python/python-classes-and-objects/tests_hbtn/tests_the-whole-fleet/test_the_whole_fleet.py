"""Public tests for python-classes-and-objects/the-whole-fleet.

Student contract: `fleet.py` imports `Robot` and defines `Fleet`: `add()` (Robot only), `names()` (insertion order, new list), `most_charged()` (first on ties, None when empty).
"""

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "fleet.py"


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


@pytest.fixture(autouse=True)
def _robot_is_importable(submission_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(submission_dir))


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    fleet = module.Fleet()
    assert fleet.most_charged() is None
    fleet.add(module.Robot("R2", 50))
    fleet.add(module.Robot("Wall-E", 90))
    fleet.add(module.Robot("Eve", 70))
    assert fleet.names() == ["R2", "Wall-E", "Eve"]
    assert fleet.most_charged().name == "Wall-E"
    with pytest.raises(TypeError) as info:
        fleet.add("Bender")
    assert str(info.value) == "robot must be a Robot"
