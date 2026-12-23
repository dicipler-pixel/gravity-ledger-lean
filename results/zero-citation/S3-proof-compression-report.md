.ultramath/smxx9fwyz/m8/simplify.md

# S3 proof compression — report

Completed a proof-level compression audit of the longest accepted fragments (A1, A7, A9, A10, A11) against the B12 assembly skeleton.

The concrete memo gives line/section-specific edits and drop-in replacements for:

- A11 Lemmas 1–3, Theorem 2, and all subsequent screen proofs, including a shorter rigorous cutoff-tail estimate and finite-mode argument;
- a merge of A10's three sector-trace lemmas and its quadratic corollary;
- A1's finite-contour continuation proof;
- A7's Gaussian elimination proof, retaining the internal spectral-theorem induction;
- A9's exponential-locality area-bound proof.

It also supplies the unified core notation table, the exact $B=QHP$ block orientation and the corresponding memory-kernel conversion, and ten explicit places where further shortening would break rigour. No assumption is promoted to a theorem and no independent counterexample is proposed for deletion.

Checks run: symbolic verification of A7's selected Hessian and A10's constant-curvature coefficients; a citation-marker scan over accepted Markdown, which returned no matches. At inspection time the parallel ASSEMBLY member directories contained no manuscript files, so only accepted fragments and their future insertion points were audited. Full deliverable: [simplify.md](.ultramath/smxx9fwyz/m8/simplify.md).
