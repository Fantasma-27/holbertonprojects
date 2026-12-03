import sys

import pytest
from pytest_hbtn import StudentFile, StudentModule

SCRIPT = "order.py"


@pytest.fixture(autouse=True)
def _pizza_is_importable(submission_dir, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.syspath_prepend(str(submission_dir))
    monkeypatch.delitem(sys.modules, "pizza", raising=False)


def test_file_exists(student_file: StudentFile) -> None:
    student_file(SCRIPT)


def test_example(student_module: StudentModule) -> None:
    module = student_module(SCRIPT)
    order = module.Order()
    assert len(order) == 0
    assert order.total() == 0
    order.add(module.Pizza.margherita())
    order.add(module.Pizza(40, ["ham", "olives", "mushrooms"]))
    assert len(order) == 2
    assert order.total() == 26
    with pytest.raises(TypeError) as info:
        order.add("diavola")
    assert str(info.value) == "pizza must be a Pizza"
