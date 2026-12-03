from pytest_hbtn import StudentModule

SCRIPT = "storage.py"


def test_example(student_module: StudentModule, tmp_path) -> None:
    storage = student_module(SCRIPT)
    path = tmp_path / "dock.log"
    path.write_text("09:14 truck 1 unloaded\n", encoding="utf-8")
    assert storage.read_since(str(path)) == ("09:14 truck 1 unloaded\n", 23)
    with open(path, "a", encoding="utf-8") as file:
        file.write("09:52 café beans delivered\n")
    assert storage.read_since(str(path), 23) == ("09:52 café beans delivered\n", 51)
    assert storage.read_since(str(path), 51) == ("", 51)
