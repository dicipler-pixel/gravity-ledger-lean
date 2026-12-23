# What is not proved here

Lean proves exactly the statements written, under exactly the hypotheses written.

* The modules cover finite projector algebra: tangent blocks, signed-square coordinates,
  reciprocal determinant constraints, a bounded-remainder cap step, complex projector chart
  identities, metric signs, the overlap Taylor bridge, and exact counterexamples.
* They do not formalize the tangent manifold dimension, the full Riesz/contour continuation
  theorem, or any gravitational field equation. No gravitational field equation follows from
  the finite trace form alone. The R13 component package proves finite idempotent rank/trace
  continuation and other components, but not the candidate's closed-contour Cauchy
  idempotence, full `C^r`/analytic inheritance, finite full-trace equivalence or
  infinite-dimensional selected-trace continuation.
* The overlap Taylor bridge (`GravityOverlap`) assumes entrywise differentiability at `t = 0`,
  that `P(0)` and `P(t)` for `t` near `0` are idempotent, and that their real trace is a constant
  `k` near `t = 0`. Constant trace follows from local rank constancy, a written argument that is
  not formalized; here it is a hypothesis.
* `second_jet_trace` takes the twice-differentiated trace identity and the constant-rank
  condition as real-number hypotheses; the differentiation itself is not formalized.
* `mixing_quadratic` assumes that the Hermitian/anti-Hermitian cross term vanishes; that
  vanishing is not proved here.
* The `Gravity.lean` header was corrected on 22 December 2026: the overlap limit is formalized
  under the hypotheses above, and `GravityOverlap.c2_overlap_limit` gives the C² form. This
  L-01 repair changed only the module docstring, not any declaration or proof.
* The closeout supplements prove repaired Proposition 4 with `m ≠ n` and the forward
  kept-population speed limit with exact Frobenius energy and sharpness. R22 is not
  formalized by these supplements. The R13 package is partial and does not change that
  Theorem 13 remains unformalized as a whole.
* The fifteen reproducible numerical gates and the Edition 6 probe checks that accompany the
  paper are numerical programs, not Lean proofs.

Formalization is evidence for the mathematics, not for the physical interpretation.
