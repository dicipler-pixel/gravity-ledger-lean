.ultramath/smxx6xie6/m6/REPORT.md
# REPORT — A5 explicit moving wall

## Outcome

Proved the complete two-parameter rank-one idempotent example in `proof.md`: chart regularity and rank, the exact real trace form on `x=0`, the determinant sign change, the nonzero nilpotent null tangent, simple spectrum and diagonalizability throughout the whole parameter box, and the exact fixed-contour projector, count, and trace-log on both sides and at the wall.

The main formulas are
`g(0,y)=(1-y^3)^(-2) diag(1,-2y)`, `det g=-2y/(1-y^3)^4`, `P_y(0,0)=i E_21 != 0`, `N=1`, and `Z=log(2+y/10)`. The fixed contour is `|zeta-2|=1/2`; the complementary eigenvalue is always outside it. The proof evaluates all needed scalar contour integrals directly, without citing a residue theorem.

## Important qualification

The moving family is a family of rank-one **complex idempotents**, not orthogonal projectors away from `y=0`. This is proved in the fragment. The signature change therefore cannot be transferred to an orthogonal-projector tangent slice.

## Verification

`verify.py` independently uses symbolic matrix multiplication and differentiation to check idempotency, trace, the tangent traces, the three metric components on `x=0`, and the wall derivative. Its output is in `verification.txt`. The written proof itself is algebraic/analytic and does not depend on that script. No Lean file was used.

## Files

- `proof.md` — numbered definitions D1–D5 and premise P1; Lemmas 1–3; Theorems 1–3; complete premises list; failed directions and scope.
- `verify.py` — independent symbolic checks.
- `verification.txt` — actual check output.

## Not proved

No classification of determinant zeros away from `x=0`; no signature-change theorem for orthogonal projectors; no physical horizon/entropy interpretation; and no gravitational action or field equation. No unproved mathematical premise remains in the finite theorem.
