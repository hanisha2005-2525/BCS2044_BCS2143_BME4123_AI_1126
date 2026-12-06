"""Checks for T02 Question 1. Run:  python tutorials/T02_notebook_to_src/check_cleaning.py"""

import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

if not (ROOT / "src" / "cleaning.py").exists():
    print("src/cleaning.py does not exist yet. Copy cleaning_starter.py to src/cleaning.py first (Question 1).")
    sys.exit(1)

import pandas as pd  # noqa: E402

# Importing must not print or run anything.
captured = io.StringIO()
with contextlib.redirect_stdout(captured):
    from src.cleaning import RULES, clean_students  # noqa: E402

raw = pd.read_csv(ROOT / "data" / "students_messy.csv")
original = raw.copy()

try:
    cleaned = clean_students(raw)
except NotImplementedError:
    print("clean_students is not complete yet. Finish the TODO parts in src/cleaning.py.")
    sys.exit(1)

results = []


def check(name: str, ok: bool) -> None:
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


check("Importing src.cleaning prints nothing", captured.getvalue() == "")
check("Returns a pandas DataFrame", isinstance(cleaned, pd.DataFrame))
if not isinstance(cleaned, pd.DataFrame):
    print("\nclean_students must return a DataFrame. Stopping here.")
    sys.exit(1)
check("The original DataFrame is unchanged", raw.equals(original))
check("Same rows and columns as the input", cleaned.shape == raw.shape and list(cleaned.columns) == list(raw.columns))

for col, (lo, hi) in RULES.items():
    valid = raw[col].between(lo, hi)
    replaced = ~valid
    check(f"{col}: no missing values left", cleaned[col].notna().all())
    check(f"{col}: every value is between {lo} and {hi}", cleaned[col].between(lo, hi).all())
    check(f"{col}: valid values are kept", (cleaned.loc[valid, col] == raw.loc[valid, col]).all())
    expected = raw.loc[valid, col].median()
    check(f"{col}: invalid or missing values become the median ({expected})",
          (cleaned.loc[replaced, col] == expected).all())

lang_missing = raw["preferred_language"].isna()
check("preferred_language: missing values become 'Not stated'",
      (cleaned.loc[lang_missing, "preferred_language"] == "Not stated").all()
      and cleaned["preferred_language"].notna().all())

passed = sum(results)
print(f"\n{passed} of {len(results)} checks passed.")
sys.exit(0 if passed == len(results) else 1)
