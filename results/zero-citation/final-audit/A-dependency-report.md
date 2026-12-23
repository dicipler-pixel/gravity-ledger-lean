.ultramath/smxxaustm/m1/REPORT.md
# Direction A — forward/backward dependency audit

## Verdict

**ACCEPT AFTER THE REQUIRED EDIT in `edits.md`.** I found no FATAL mathematical error and no false statement in the audited dependency chain. There is one REQUIRED proof-coverage gap in Theorem 5 of the offset section: its proof invokes differentiability that its statement does not repeat. The theorem is true, and the displayed identity supplies the missing case split. The two other edits are OPTIONAL clarifications, not conditions for acceptance.

## Demonstrated defect

At manuscript lines 2567--2580, Theorem 5 says “With $f$ as in Theorem 4” and then differentiates $\Delta Z=cf$ and uses $f'(0)=0$. But Theorem 4 makes stationarity conditional on $f$ being differentiable; a full-rank density-matrix *path* alone does not supply that hypothesis.

An exact counterexample to that implicit regularity inference is, for $|y|<4$,
$$
\rho(y)=\operatorname{diag}\left(\frac12+\frac{\sqrt{|y|}}4,\frac12-\frac{\sqrt{|y|}}4\right),\qquad \rho_0=\operatorname{diag}\left(\frac12,\frac12\right).
$$
This is a continuous full-rank density-matrix path. With $\delta=\sqrt{|y|}/4$,
$$
f(y)=D(\rho(y)\Vert\rho_0)
=\left(\frac12+\delta\right)\log(1+2\delta)
+\left(\frac12-\delta\right)\log(1-2\delta)
=2\delta^2+O(\delta^4)=\frac{|y|}8+O(y^2).
$$
Thus the right and left difference quotients at zero tend to $+1/8$ and $-1/8$. The existing differentiation step therefore does not cover the statement as written. This does **not** falsify Theorem 5: if $c=0$, the identity fails at every nonzero $y$; if $c\ne0$, it gives $f=\Delta Z/c$, hence differentiability and the desired contradiction. `audit_checks.py` verifies the expansion symbolically; `audit_checks.out` records its exit-zero output.

## What I checked, with no further defect found

* **Riesz spectra and count (lines 195--321):** rechecked the resolvent identity and outer/inner contour calculation of $P^2=P$; commutation and the range/kernel decomposition; the $B_z$ identity $(zI-H)B_z=P-\nu_\Gamma(z)I$; exclusion of exterior points from the selected spectrum and interior points from the complementary spectrum; and $N_\Gamma=\operatorname{Tr}P=\operatorname{rank}P$, including Jordan/nondiagonalizable cases. The direct-sum union of spectra makes the displayed spectral equalities follow. Fixed-contour continuation, differentiation, analyticity, and constancy of the integer count use only their stated hypotheses.
* **Actual tangent converse (lines 325--373 and 452--470):** differentiation gives $PD+DP=D$ and the off-diagonal block form. Conversely, the explicitly convergent path $P(t)=Se^{tC}P_0e^{-tC}S^{-1}$ is idempotent of fixed rank and has every prescribed off-diagonal tangent. The orthogonal-slice converse likewise uses an explicit unitary exponential. No algebraic tangent is merely asserted to be an actual curve tangent.
* **Lemma R.27 to response and entropy (lines 1343--1439 and 2500--2542):** the maximizing-vector argument, vanishing real and imaginary first variations, invariance of $u^\perp$, and induction give an orthonormal eigenbasis and orthogonal spectral projectors. R.28 legitimately integrates the resulting resolvent resolution; R.29 then uses positive selected eigenvalues. In the relative-entropy proof, the two eigenbases produce doubly stochastic overlaps $w_{ia}$, and the scalar inequality yields exactly $w_{ia}p_i\log(p_i/s_a)\ge w_{ia}(p_i-s_a)$. No commutativity of $\rho$ and $\sigma$ is used. The regional spectral sums at lines 1960--1990 also come after R.27 and need no external spectral theorem.
* **Forward/backward order and numbering:** scanned all statement headings and named/tagged dependencies in proofs, including Part 0, source first/second response, regional records, offset/entropy, cut, G0, and G1. Part 0 explicitly functions as a roadmap and proves its own preliminary lemmas; it does not rely on a later result. Cross-part use of R.27 is backward. Local repeated numbers are section-scoped as announced at lines 130--134 and caused no ambiguous dependency in the audited references.
* **Generator:** read `build_single_paper.py`. Lines 84--89 make the sole entropy integration edit by inserting the backward reference to the internally proved R.27 before assembly; the resulting sentence occurs at manuscript line 2514. No generator step moves a proof after its first use.
* **Residue scan:** no proof-omitted, TODO/FIXME, external spectral-theorem, or unresolved assembly marker was found by the textual scan. I made no citation, notation, coefficient, or reproducibility verdict outside Direction A.

No Lean check was needed or run. No manuscript or accepted source file was modified.
