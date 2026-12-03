import pytest
from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    path = tmp_path / "stock.json"
    storage.save_json({"drills": 12, "rulers": 40}, str(path))
    assert path.read_text(encoding="utf-8") == '{"drills": 12, "rulers": 40}'
    with pytest.raises(TypeError):
        storage.save_json({"drills": 12, "bins": {"red", "blue"}}, str(path))
    assert path.read_text(encoding="utf-8") == '{"drills": 12, "rulers": 40}'
    with pytest.raises(TypeError):
        storage.save_json({"red", "blue"}, str(tmp_path / "bins.json"))
    assert not (tmp_path / "bins.json").exists()
