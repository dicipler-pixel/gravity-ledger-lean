.ultramath/smxx9fwyz/m2/REPORT.md

# REPORT — S2 minimal premise set

Deliverable: `.ultramath/smxx9fwyz/m2/simplify.md`.

## Outcome

Audited the five assigned premise families against A1, A3, A6, B2, B3, B12 and the available parallel ASSEMBLY sections. The memo gives exact replacement text, deletions, dependency order and rigour warnings.

* Equal local real trace is redundant **on a differentiable idempotent path**: idempotents have integer trace, and continuity at the base makes it locally constant. It is not redundant for two unrelated idempotents unless the general identity replaces $k$ by half the sum of their real traces.
* Differentiability at the base is the minimal hypothesis for the stated quadratic limit; no $C^1$ neighborhood or second derivative is needed. An explicit continuous orthogonal-projector path with no base derivative shows why it cannot simply be deleted.
* A1's fixed-contour regularity for $L_f$ needs only $f\in C(\Gamma)$, not holomorphy. Holomorphic functional-calculus claims and the logarithm branch remain necessary. Connectedness is needed only for constancy of $N$. ASSEMBLY m4's arbitrary commutator-only $f$ correctly needs no regularity.
* A1 AC and A6 BC should become one internally proved scalar-contour lemma. The memo supplies a compressed Goursat-bisection, local-primitive/homotopy, winding-number and rational-integral proof. Renaming the existing sketches “proved” without these details would be unsound.
* A1's algebraic count needs no primary decomposition: characteristic polynomials multiply on the invariant decomposition $\operatorname{Ran}P\oplus\ker P$. Replacement text is included. Generalized-eigenspace interpretation is separated as an optional corollary requiring its own proof.

## Verification and limits

The arguments were checked by direct forward/backward proof inspection; no literature or web source was used and no Lean formalization was run. The memo explicitly lists edits that would break rigour and introduces only internal cross-references. ASSEMBLY was still producing files during the audit, so later-arriving sections need the same targeted ledger check; no unseen file is claimed audited.
