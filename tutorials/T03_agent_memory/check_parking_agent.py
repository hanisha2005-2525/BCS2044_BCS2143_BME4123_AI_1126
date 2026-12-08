"""Checks for T03 Question 1. Run:  python tutorials/T03_agent_memory/check_parking_agent.py"""

import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))

from parking_agent import diff, load_memory, save_memory  # noqa: E402

READINGS = HERE / "readings"
results = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"\n      {detail}" if detail and not ok else ""))


def attempt(func, *args):
    """Call func, stopping with a clear message if it is still a TODO."""
    try:
        return func(*args)
    except NotImplementedError:
        print(f"{func.__name__} is not complete yet. Finish its TODO parts in parking_agent.py.")
        sys.exit(1)


def snap(time: str, **bays: str) -> dict:
    return {"observed_at": time, "bays": bays}


with tempfile.TemporaryDirectory() as tmp:
    tmp = Path(tmp)

    # load_memory and save_memory
    missing = attempt(load_memory, tmp / "nothing_here.json")
    check("load_memory returns None when there is no memory file", missing is None, f"got {missing!r}")

    first = snap("08:00", B1="taken", B2="free")
    attempt(save_memory, tmp / "memory.json", first)
    check("save_memory creates the file", (tmp / "memory.json").exists())
    try:
        on_disk = json.loads((tmp / "memory.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        on_disk = None
    check("save_memory writes valid JSON", on_disk == first, f"file contains {on_disk!r}")
    check("load_memory reads back what save_memory saved", attempt(load_memory, tmp / "memory.json") == first)

    second = snap("09:00", B1="free", B2="free")
    attempt(save_memory, tmp / "memory.json", second)
    check("save_memory replaces the earlier memory", attempt(load_memory, tmp / "memory.json") == second)

    # diff
    old = snap("08:00", B1="taken", B2="free", B3="free", B4="taken")
    cases = [
        ("diff returns [] on the first run (old is None)", None, old, []),
        ("diff returns [] when nothing changed", old, copy.deepcopy(old), []),
        ("diff finds one change", old,
         snap("09:00", B1="taken", B2="taken", B3="free", B4="taken"),
         [("B2", "free", "taken")]),
        ("diff finds changes in both directions, sorted by bay", old,
         snap("09:00", B4="free", B3="taken", B2="free", B1="taken"),
         [("B3", "free", "taken"), ("B4", "taken", "free")]),
        ("diff reports a new bay with old status None", old,
         snap("09:00", B1="taken", B2="free", B3="free", B4="taken", B5="free"),
         [("B5", None, "free")]),
    ]
    for name, before, after, expected in cases:
        before_copy, after_copy = copy.deepcopy(before), copy.deepcopy(after)
        got = attempt(diff, before, after)
        got = [tuple(c) for c in got] if isinstance(got, list) else got
        check(name, got == expected, f"expected {expected!r}, got {got!r}")
        if before is not None:
            check(f"  ...and does not change its inputs", before == before_copy and after == after_copy)

    # Memory must survive between separate runs of the program.
    memory_file = tmp / "parking_memory.json"
    outputs = []
    for reading in ["run1.json", "run2.json"]:
        proc = subprocess.run(
            [sys.executable, str(HERE / "parking_agent.py"), str(READINGS / reading), "--memory", str(memory_file)],
            capture_output=True, text=True, timeout=60,
        )
        outputs.append(proc.stdout + proc.stderr)
    check("Run 1 starts with no memory", "No memory yet" in outputs[0], outputs[0].strip())
    check("Run 2 remembers run 1 after the program stopped",
          "Last run was at 2026-12-09T08:00:00+08:00" in outputs[1], outputs[1].strip())
    check("Run 2 reports B2 and B5 as changed",
          "B2: free -> taken" in outputs[1] and "B5: free -> taken" in outputs[1], outputs[1].strip())

print(f"\n{sum(results)} of {len(results)} checks passed.")
sys.exit(0 if all(results) else 1)
