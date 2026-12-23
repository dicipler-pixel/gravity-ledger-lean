.ultramath/smxx9fwyz/m7/REPORT.md
# S6 counterexample placement — outcome

The named examples are correct and do not contradict the theorems when their printed scopes are retained. The main global edit is to prevent three local statements from being read as universal: tangent positivity requires a self-adjoint **tangent** (or an orthogonal-projector path), not merely an orthogonal base; $\det g\le0$ belongs only to the reciprocal single-partner two-probe form; and the population bound uses scalar nonnegative damping, or the explicitly corrected block-operator hypotheses.

`simplify.md` gives exact keep/drop/placement edits and three compressed replacement fragments. One canonical $2\times2$ family simultaneously proves the negative-tangent and two-sided oblique-cap examples, eliminating four repeated displays. The reciprocal model with $u=(1,i)$ should remain beside the determinant theorem, and the positive-operator $\Gamma$ matrix should remain beside the speed theorem. Less central strengthenings are collected in an appendix table rather than reproved.

No example was found to refute the full neutral-signature theorem, the orthogonal cap, the reciprocal single-partner determinant inequality, the moving-wall calculation, or the scalar-damping speed theorem as stated. Two wording hazards are flagged: an unrestricted $\det g\le0$ would be false (the wall has $\det g>0$ for $y<0$, and partner sums can give $g=I$); and “non-self-adjointness of the base is not sufficient for negativity” is too broad without specifying a proper restricted probe, since the full tangent form is neutral at every idempotent.

## Verification performed

A fresh SymPy calculation exited zero and wrote `verification.txt`. It checked exact idempotency, trace, tangent and overlap for the canonical family; full and restricted Gram matrices; every algebraic premise of the reciprocal determinant model; the moving-wall metric and its three determinant signs; positivity and initial derivatives for the $\Gamma$ example; oblique non-nesting and source response; the non-Hermitian cut values; and the negative-damping exponential identity. No Lean was needed and no formal-verification claim is made.

At inspection time the eight parallel ASSEMBLY member directories were empty. The memo therefore keys its edits to B12's dependency skeleton and the accepted fragments; assembly text that arrives later needs the same scope checks.

## Files

- `simplify.md`: exact placement and deletion memo, unified counterexample table, compressed proofs, and rigour warnings.
- `verification.txt`: exact checks completed by the fresh run.
