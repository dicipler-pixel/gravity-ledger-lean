.ultramath/smxx9eo4p/m8/REPORT.md

# REPORT — D8, the neutrino cut and non-derivation appendix

**Assembly date:** 21 December 2026  
**Manuscript deliverable:** `.ultramath/smxx9eo4p/m8/paper_part.md`

## What is finished

The manuscript part is a dependency-ordered, self-contained section with Definitions 8.1–8.12, Lemmas 8.1–8.6, Theorems 8.3, 8.9, and 8.13, corollaries, equality and saturation propositions, and four exact counterexamples. Appendix A states the paper-wide physical and observational limitations.

It proves internally:

1. **All cut-weight forms.** With $B=QHP$ lower-left and $PHQ=B^\dagger$ upper-right,
   $$
   E_B=\|PHQ\|_F^2=\|QHu\|^2=\tfrac12\|[H,P]\|_F^2
   =\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).
   $$
   The block orientation, the signs, the rank-one trace identities, and the finite arbitrary-rank subidentity are all derived.
2. **The angular data.** Direct integration in $L^2([-1,1],dx/2)$ proves orthonormality, the two exact recurrences, $c_0^2=1/3$, and $c_1^2=4/15$. Hence $E_B=k^2/3=c_s^2k^2$ and $\sqrt{E_B}=|k|/\sqrt3$; the positive-$k$ convention is separated.
3. **The link sum and both evaluations.** The entrywise proof gives
   $$
   \tfrac18\|[L,L^\dagger]\|_F^2=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2
   $$
   as an extended nonnegative identity. The one-rate value is $\kappa^2k^2/3$, and the two-rate value is $k^2\kappa_1^2/3+4k^2(\kappa_2-\kappa_1)^2/15$.
4. **The kept-population bound.** For $\dot v=-(iH+\Gamma(t)Q)v$ with a real scalar $\Gamma\geq0$ and $\|v(0)\|=1$, the proof first obtains
   $$
   \dot A^2\leq4E_BA(N-A)\leq4E_BA(1-A).
   $$
   It derives $N=1-2\int_0^t\Gamma\|Qv\|^2ds$, the sign $\dot A=2\operatorname{Im}z_{\rm cross}$, all nondegenerate equality conditions, and an exact two-level family saturating the final bound at every time.
5. **Hypothesis boundaries.** Exact examples show failure under an arbitrary positive-operator reading of the damping, without self-adjointness of $H$, with negative damping, or without initial normalization. A correct block-operator alternative for the damping is stated separately.

## Premises list

**Proved here:** the needed rank-one adjoint/trace formulas; the inner-product inequality with equality; every displayed cut identity; the angular coefficients and recurrences; the extended link sum; both damping-profile substitutions; norm loss, both speed bounds, equality conditions, saturation, and all counterexample arithmetic.

**Assumed as explicit theorem or model hypotheses:** bounded self-adjoint $H$; unit $u$ and rank-one orthogonal $P$; bounded anti-Hermitian tridiagonal $\mathcal A$ and bounded real diagonal $D$; the chain identification $a_\ell=kc_\ell$ on contributing links; the stipulated one- and two-rate profiles; a differentiable forward-time solution; a sufficiently regular real scalar $\Gamma(t)\geq0$; and initial unit norm. The optional convention $k\geq0$ is used only to remove an absolute value. No existence, uniqueness, long-time, or continuum-limit theorem is silently assumed.

**Not supplied by this section:** any physical identification of $k$, $c_s$, or the damping rates, and any experimental or gravitational interpretation of the operator quantities.

## What is not proved

Section 8.8 states plainly that the section does not derive the physical neutrino collision or transport law, its parameter dictionary, a continuum limit, flavor evolution, numerical collapse claims, a gravitational field equation, a gravitational coupling, a horizon or area law, a metric wall, or a cosmological constant.

Appendix A gives the paper-wide ledger. It states that the manuscript does not derive physical units or the values of $G$, $\ell_P$, $c$, $\hbar$, $k_B$, $\Lambda$, $a_0$, $a_D$, cutoff and neutrino parameters; full covariant or matter dynamics; stress-energy conservation; constraints, stability, causality, or tensor propagation; an inverse-square force from a source Hessian; the screen and thermal premises; an exact general $v^4=GMa_0$ law; universal entropy/count/area laws; photon propagation or any lensing observable; or an observational test, likelihood, uncertainty model, parameter constraint, or detection claim. It distinguishes exact conditional algebra from asymptotic physical modeling and from data analysis.

## Verification

Ran `python3 checks.py | tee checks.out` in the member directory. The final exit status was zero. It tested 100 random complex self-adjoint $6\times6$ cut examples and 140 random finite link examples, together with exact symbolic angular, rate, saturation, and counterexample calculations. Final output:

- maximum cut-identity discrepancy: $1.421\times10^{-14}$;
- maximum link-sum discrepancy: $1.421\times10^{-14}$;
- angular coefficients, both rates, saturation, and counterexample arithmetic: exact;
- citation, placeholder, URL, and display-delimiter scan: passed;
- final line: `ALL CHECKS PASSED`.

The check script is `.ultramath/smxx9eo4p/m8/checks.py`; its output is `.ultramath/smxx9eo4p/m8/checks.out`. These computations are checks, not substitutes for the written proofs. Lean was not used, and no formal-verification or axiom report is claimed. No web resource or literature citation was used.
