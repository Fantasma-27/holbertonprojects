from pytest_hbtn import StudentModule

PROGRESS = {'kiwi': {'seen': 4, 'solved': 4}, 'receipt': {'seen': 3, 'solved': 1}, 'ladder': {'seen': 2, 'solved': 1}, 'dentist': {'seen': 4, 'solved': 2}, 'library': {'seen': 1, 'solved': 0}}


def test_example(student_module: StudentModule) -> None:
    hardest = student_module("vocab.py").hardest
    assert hardest(PROGRESS, 3) == ["library", "receipt", "dentist"]
    assert hardest(PROGRESS, 10) == ["library", "receipt", "dentist", "ladder", "kiwi"]
    assert hardest(PROGRESS, 0) == []
    assert hardest({}, 3) == []
