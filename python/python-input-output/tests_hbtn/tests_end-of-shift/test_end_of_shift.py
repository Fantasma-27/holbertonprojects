from pytest_hbtn import RunPython

SCRIPT = "shift_report.py"
SHIFT_LOG = '06:02:11 dock-1 IN 40\n06:05:43 dock-2 OUT 12\n06:11:09 dock-1 IN 25\n06:12:30 dock-3 RETURN 2\n06:20:02 dock-2 OUT 8\n06:21:47 dock-1 IN lots\n06:30:15 dock-3 OUT 30\n06:31:00 dock-2 IN 12\nscanner 4 offline\n06:44:58 dock-1 OUT 5\n06:50:21 dock-3 IN 18\n06:58:39 dock-2 RETURN 1\n'


def test_example(run_python: RunPython) -> None:
    r = run_python(SCRIPT, stdin=SHIFT_LOG)
    assert r.stdout == 'Scans: 8\nIN: 77\nOUT: 55\nRETURN: 2\nScans: 10\nIN: 95\nOUT: 55\nRETURN: 3\n'
    assert r.stderr == ""


def test_empty_input(run_python: RunPython) -> None:
    r = run_python(SCRIPT, stdin="")
    assert r.stdout == "Scans: 0\n"
    assert r.stderr == ""
