.ultramath/smxx9eo4p/m6/REPORT.md

# D2 assembly report: Operators and tangent geometry

## Deliverable

The finished section is `paper_part.md` in this directory. It is dependency-ordered and contains numbered definitions, lemmas, theorems, propositions, examples, counterexamples, proofs, a premises list, and an explicit scope statement. It uses no literature citation or numbered citation marker.

## What is proved internally

- Finite trace, norm, resolvent, scalar-contour, and matrix-exponential prerequisites.
- The finite Riesz integral is an idempotent commuting with the generator, separates the inside and outside spectra, and has trace equal to its rank. Fixed-contour continuation includes explicit estimates, the derivative formula, inherited smoothness and analyticity, and constancy of the enclosed count. No diagonalizability or Jordan form is used.
- Every formal off-diagonal tangent is realized by an actual exponential idempotent curve. The full real tangent space has dimension $4k(n-k)$ and neutral nondegenerate inertia $(2k(n-k),2k(n-k),0)$.
- Real inertia diagonalization and basis invariance are proved internally. Restricted probes have their own inertia, with all rank/nullity bounds and exact definite, mixed, and nonzero-null examples.
- Hermitian tangents give $g(v,v)=\tfrac12\|D(v)\|_F^2$, with nullspace exactly the derivative kernel. The complete orthogonal-projector slice is realized by unitary paths and has positive signature on its derivative rank.
- The orthogonal cap, the exact equal-real-trace two-idempotent overlap identity, and the expansion $\operatorname{Re}\operatorname{Tr}(P(0)P(t))=k-q(D)t^2+o(t^2)$ are proved. Local equal trace is derived from continuity and integer rank, so it is not an independent premise. Only one-point differentiability is needed.

## Corrections and counterexamples retained

The section places the negative tangent at an orthogonal base immediately after the positive orthogonal-slice theorem, making clear that self-adjointness of the base alone is insufficient. It separately refutes restricted exact-half inertia, automatic negativity or nullity off the Hermitian slice, an oblique orthogonal cap, a cap conclusion in the null quadratic case, global control from positive local behavior, and cap nesting.

## Premises and limitations

ASSUMED only as explicit theorem hypotheses: finite matrices; fixed rank and idempotency; admissible common contours; holomorphic $f$ and a specified logarithm where used; the stated continuity, Lipschitz, smooth, or analytic regularity; specified probe maps; Hermitian or orthogonal hypotheses only where stated; and local idempotency plus base-point differentiability for overlap.

PROVED HERE: every operator-theoretic and geometric conclusion listed above, including the planar contour lemma and real inertia lemma. No external operator theorem, numerical inertia value, or physical premise is used.

The section does NOT prove an infinite-dimensional extension, positivity on the unrestricted tangent space, exact-half restricted inertia, an ansatz-specific numerical triple without its Gram data, any global or null-case cap theorem, a probability interpretation of oblique overlap, a spacetime interpretation of $g$, physical meanings of $N$ or $Z$, dynamics, or a gravitational field equation.

## Checks actually run

A fresh SymPy script checked exact idempotency, derivatives, $q$ values, and overlap functions for all five polynomial path families; exact idempotency and overlap for the non-nesting family; and the probe Gram matrix $\operatorname{diag}(1,1,-1,-1)$. It exited successfully with `ALL EXACT MATRIX CHECKS PASSED`. A text lint found no numeric/literature citation markers, URLs, citation commands, or proof placeholders. The deliverable is 25,549 bytes in 409 lines. No Lean development was produced and no formal-verification claim is made.
