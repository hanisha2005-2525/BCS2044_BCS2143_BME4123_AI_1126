"""Check a tutorial submission the same way GitHub does when you open a pull request.

Usage (run from the repository folder, with .venv active):

    python tools/check_submission.py                          # tutorials changed since main
    python tools/check_submission.py T01_intelligent_agents   # one tutorial by name

For each tutorial folder your branch changes, this script:
  1. runs every check_*.py in that folder,
  2. checks that you ticked a box in the AI use declaration in ANSWERS.md,
and for every file your branch changes, it checks that no virtual environment,
.env file, cache folder or very large file is included.

It exits with an error if anything fails, which is what turns the pull request check red.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAX_FILE_MB = 5
FORBIDDEN_DIRS = {".venv", "venv", "__pycache__", ".ipynb_checkpoints"}

results: list[tuple[str, str, bool, str]] = []  # (tutorial, check, passed, note)


def git(*args: str) -> str:
    out = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"git {' '.join(args)} failed:\n{(out.stderr or out.stdout).strip()}")
    return out.stdout


def record(tutorial: str, check: str, passed: bool, note: str = "") -> None:
    results.append((tutorial, check, passed, note))
    print(f"{'PASS' if passed else 'FAIL'}  {check}" + (f"  ({note})" if note else ""))


def changed_files() -> list[str]:
    """Files added or changed on this branch since it left the base branch (main)."""
    base = os.environ.get("BASE_REF") or "main"
    merge_base = git("merge-base", base, "HEAD").strip()
    out = git("diff", "--name-only", "--diff-filter=d", merge_base)
    return [line for line in out.splitlines() if line.strip()]


def run_checkers(name: str) -> None:
    checkers = sorted((ROOT / "tutorials" / name).glob("check_*.py"))
    if not checkers:
        print("(this tutorial has no check_*.py files)")
    for checker in checkers:
        print(f"\n--- python {checker.relative_to(ROOT).as_posix()}")
        try:
            out = subprocess.run(
                [sys.executable, str(checker)], cwd=ROOT, capture_output=True, text=True, timeout=120
            )
        except subprocess.TimeoutExpired:
            record(name, checker.name, False, "took longer than 2 minutes")
            continue
        print((out.stdout + out.stderr).rstrip())
        note = "" if out.returncode == 0 else "see the output above"
        record(name, checker.name, out.returncode == 0, note)


def check_ai_declaration(name: str) -> None:
    answers = ROOT / "tutorials" / name / "ANSWERS.md"
    if not answers.exists():
        record(name, "ANSWERS.md exists", False, f"tutorials/{name}/ANSWERS.md is missing")
        return
    text = answers.read_text(encoding="utf-8")
    match = re.search(r"^#+\s*AI use declaration(.*?)(?=^#+\s|\Z)", text, re.S | re.M | re.I)
    if not match:
        record(name, "AI use declaration", False, "the 'AI use declaration' heading is missing")
        return
    ticked = re.search(r"^\s*[-*]\s*\[[xX]\]", match.group(1), re.M)
    record(name, "AI use declaration ticked", bool(ticked), "" if ticked else "tick one box: [x]")


def check_files(files: list[str]) -> None:
    problems = []
    for f in files:
        path = Path(f)
        if FORBIDDEN_DIRS.intersection(path.parts[:-1]):
            problems.append(f"{f} (folder that should not be committed)")
        elif path.name == ".env" or (path.name.startswith(".env.") and path.name != ".env.example"):
            problems.append(f"{f} (secrets file)")
        elif (ROOT / f).is_file() and (ROOT / f).stat().st_size > MAX_FILE_MB * 1024 * 1024:
            problems.append(f"{f} (larger than {MAX_FILE_MB} MB)")
    for p in problems:
        print(f"  remove from Git: {p}")
    note = "" if not problems else f"{len(problems)} file(s), see above. Use: git rm --cached <file>"
    record("all files", "No .venv, .env, cache or large files", not problems, note)


def write_summary() -> None:
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary:
        return
    lines = ["## Submission checks", "", "| Tutorial | Check | Result | Note |", "|---|---|---|---|"]
    for tutorial, check, passed, note in results:
        lines.append(f"| {tutorial} | {check} | {'✅ pass' if passed else '❌ fail'} | {note} |")
    if not any(r[0] != "all files" for r in results):
        lines += ["", "No tutorial folder was changed, so no tutorial checks ran."]
    with open(summary, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def main() -> None:
    if len(sys.argv) > 1:
        names = [a.strip("/\\").removeprefix("tutorials/").removeprefix("tutorials\\") for a in sys.argv[1:]]
        files = []
    else:
        files = changed_files()
        names = sorted({Path(f).parts[1] for f in files if f.startswith("tutorials/") and len(Path(f).parts) > 2})

    for name in names:
        if not (ROOT / "tutorials" / name).is_dir():
            print(f"No tutorial folder named '{name}', skipped.")
            continue
        print(f"\n===== {name} =====")
        run_checkers(name)
        check_ai_declaration(name)

    if files:
        print("\n===== Files in this branch =====")
        check_files(files)
    if not names:
        print("\nNo tutorial folder was changed, so no tutorial checks ran.")

    write_summary()
    failed = [r for r in results if not r[2]]
    print(f"\n{len(results) - len(failed)} of {len(results)} checks passed.")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
