# Research Edition 8 — full review package

Start with **[REPORT.md](REPORT.md)**.

## Verified summary

- **38 results** inventoried, including Counterexample 29.
- **5 statement-level Lean proofs** (R4, R8, R9, R21 and R37), all using only `propext`, `Classical.choice` and `Quot.sound`.
- **All five previously modified written scopes repaired.** R13 has a six-module partial package; R22 and R31 have written repairs without statement-level Lean proofs.
- **Baseline issues:** 0 fatal, 3 major, 21 minor confirmed, 4 suspected. **All 24 confirmed issues repaired and all four suspected issues resolved.** N4 is narrowed but not closed.
- **Numerical reproduction:** 152/153 comparisons agree; the remaining item is the documented alternative-method finite-difference spread mismatch, while the manuscript's contour protocol is independently reproduced.
- **Lean audit:** 32/32 exact axiom records in `lean/audit.txt`; no sorry/native_decide/custom axioms.

## Contents

- `source/`: frozen pre-repair Edition 8 Markdown/PDF and source identity record; final repaired live-artifact identities are in `REPORT.md` §10.
- `claims.md`: complete 38-result statement/proof/dependency inventory.
- `issues.md`: confirmed and suspected issue ledgers.
- `reviews/`: all 16 original accepted reports, `major-fixes/` with seven accepted directions and the transparent m5 no-report record, and `open-parts/` with 15 accepted directions, their scripts, failed controls and independent checks.
- `repro/`: coordinator rerun outputs, final Lean build log and report-validation script/output.
- `lean/`: exact existing module copies, new Proposition 19 proof and unified `audit.txt`.
- `COORDINATOR.md`: accepted-review log.

The report distinguishes finite mathematics from conditional physical models, statement fidelity from compilation success, and obtained from un-obtained external evidence. The live manuscript and generator were repaired and rebuilt; the frozen baseline, existing Lean theorem sources, PR #1, Git history and read-only sibling project were not altered. Local Lean/Mathlib 4.35.0 was used; the project’s pinned 4.33.0 workflow was not rerun. Sections 9–10 preserve the major-fix stage and final open-parts closeout, with final hashes, exact checks, remaining limitations and narrowly scoped local PG-F/PG-W/PG-M assessment—no blanket institutional grade.
