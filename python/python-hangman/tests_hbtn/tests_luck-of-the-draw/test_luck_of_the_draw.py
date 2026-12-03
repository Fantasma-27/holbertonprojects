from pytest_hbtn import StudentModule

SCRIPT = "vocab.py"
ENTRIES = [('kiwi', 'a small fruit, brown outside and green inside'), ('fig', 'sweet, purple, full of tiny seeds'), ('plum', 'a small fruit: red, purple or yellow')]


def test_example(student_module: StudentModule) -> None:
    pick_entry = student_module(SCRIPT).pick_entry
    entries = list(ENTRIES)
    assert pick_entry(entries) in entries
    assert sorted({pick_entry(entries)[0] for _ in range(100)}) == ["fig", "kiwi", "plum"]
    assert pick_entry([]) is None
    assert entries == ENTRIES
