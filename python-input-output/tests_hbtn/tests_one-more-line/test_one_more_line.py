from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    path = tmp_path / "dock.log"
    assert storage.append_file(str(path), "09:14 truck 1 unloaded\n") == 23
    assert storage.append_file(str(path), "09:52 truck 2 unloaded\n") == 23
    assert path.read_text(encoding="utf-8") == "09:14 truck 1 unloaded\n09:52 truck 2 unloaded\n"
