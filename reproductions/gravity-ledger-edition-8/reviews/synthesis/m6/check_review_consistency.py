#!/usr/bin/env python3
"""Check current-vs-historical Lean-status wording in the unified E8 review."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DEFAULT = ROOT / "reproductions/gravity-ledger-edition-8/REPORT.md"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("file", nargs="?", type=Path, default=DEFAULT)
    args = ap.parse_args()
    text = args.file.read_text(encoding="utf-8")
    lines = text.splitlines()
    total = passed = 0

    def check(ok: bool, label: str, detail: str = "") -> None:
        nonlocal total, passed
        total += 1
        passed += int(ok)
        print(("PASS " if ok else "FAIL ") + label + (" :: " + detail if detail else ""))

    proved = [line.split("|")[1].strip() for line in lines if line.startswith("| R") and "| **Proved**," in line]
    check(proved == ["R4", "R8", "R9", "R21", "R37"], "statement-table proved rows", repr(proved))
    check("38 results inventoried, 5 statement-level Lean proofs (R4, R8, R9, R21, R37)" in text,
          "top summary names five statement-level results")
    check("**33 of 38 results have no statement-level Lean formalization:**" in text,
          "33/38 unformalized boundary retained")
    check("R13 / Theorem 13 | **Partial only.**" in text,
          "R13 final status remains partial")
    check("Local Lean/Mathlib 4.35.0 was used, not a local reproduction of pin 4.33.0." in text,
          "local 4.35.0 versus pin 4.33.0 distinction retained")

    replacements = [
        (
            "The three credited statement-level results are R8, R9 and R21.",
            "The five credited statement-level results are R4, R8, R9, R21 and R37.",
            "line 115 current Lean narrative",
        ),
        (
            "No external Lean axiom is declared** for the three credited results,",
            "No external Lean axiom is declared** for the five credited results,",
            "line 162 external-axiom narrative",
        ),
        (
            "the three formal results use no E axiom,",
            "the five formal results use no E axiom,",
            "line 208 external-dependency narrative",
        ),
    ]
    for old, new, label in replacements:
        old_count = text.count(old)
        new_count = text.count(new)
        check(old_count == 0 and new_count == 1, label,
              f"old_count={old_count} replacement_count={new_count}; old={old!r}")

    print(f"REVIEW_CONSISTENCY_SUMMARY file={args.file} checks={total} passed={passed} failed={total-passed}")
    if passed != total:
        print("REVIEW_CONSISTENCY_STATUS FAIL (editorial narrative inconsistency; not a change to 5/38 coverage)")
        return 1
    print("REVIEW_CONSISTENCY_STATUS PASS (targeted narrative checks only)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
