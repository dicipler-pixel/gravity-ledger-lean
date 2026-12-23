.ultramath/smxx9fwyz/m3/REPORT.md
# S8 reader verification and simplification report

## Deliverables

- `simplify.md`: concrete merge/delete edits, canonical numerical tables, proof-versus-corroboration classifications, full script/output SHA-256 ledger, referee commands, and rigour warnings.
- `verify-all.sh`: non-destructive runner for every accepted Python artifact.

## Main findings

All 14 accepted Python scripts reran with exit status 0. Thirteen outputs were byte-identical to the stored outputs; A4 passed but had no stored output, so the memo supplies its canonical output and hash. The combined runner verified every script and output hash successfully.

The paper should use one computational appendix. Delete report-only or input-deficient claims: historical restricted inertia triples, fixed-probe $\kappa_*$, A1/A2/A10/A12 ungenerated numerical summaries, A9 output-only residuals, and unsupplied legacy scans/slopes/floors/thresholds. Random speed-bound maxima are sample-dependent and should not appear as results.

B10's `audit.py` does regenerate the repaired exponent rows. Its full-precision deviations are $0.110250\%$ and $0.400751\%$; B11's $0.110364202\%$ and $0.402533984\%$ recompute from rounded displays. Keep one table with “percentages computed before rounding,” and remove the alleged irreproducibility/correction duplication.

Exact rational counterexamples and algebraic coefficients remain mathematical content. Quadrature, finite differences, numerical eigensystems, random tests, regressions, and screen roots are corroboration only. Screen constants and $a_0$ remain physical inputs.

## Verification actually run

```bash
bash verify-all.sh /workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo "$PWD/referee-rerun"
```

Result: `ALL 14 SCRIPTS EXITED 0; ALL SCRIPT/OUTPUT HASHES MATCHED.` Environment: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1, mpmath 1.3.0. No Lean was needed or run.

The ASSEMBLY directories were empty at both the initial and final inspections; later assembly text could therefore not be audited. No accepted fragment, Edition 8 file, Lean source, or sibling file was modified.
