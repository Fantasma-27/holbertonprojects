from pytest_hbtn import StudentModule

SCRIPT = "storage.py"
PALLETS = "P-101 drills OK\nP-102 rulers DAMAGED\nP-103 ladders OK\nP-104 hinges DAMAGED\n"


def test_example(student_module: StudentModule, tmp_path) -> None:
    path = tmp_path / "pallets.txt"
    path.write_text(PALLETS, encoding="utf-8")
    student_module(SCRIPT).insert_after(str(path), "DAMAGED", "  -> call the supplier")
    assert path.read_text(encoding="utf-8") == (
        "P-101 drills OK\nP-102 rulers DAMAGED\n  -> call the supplier\n"
        "P-103 ladders OK\nP-104 hinges DAMAGED\n  -> call the supplier\n"
    )
