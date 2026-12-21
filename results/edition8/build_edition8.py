# -*- coding: utf-8 -*-
"""Assemble Edition 8 from the Edition 7 markdown export (pandoc of the Edition 7 HTML)."""
import re, sys

src = sys.argv[1] if len(sys.argv) > 1 else '.scratch/e8/e7_figs.md'
out = sys.argv[2] if len(sys.argv) > 2 else 'results/edition8/e8.md'
s = open(src, encoding='utf-8').read()

# ---------------------------------------------------------------- front matter
i = s.find('\n# Abstract')
assert i > 0
body = s[i+1:]
front = '''---
title: "The Ledger Outlives the Metric"
subtitle: "Finite projector walls, source response, and the assumptions behind gravitational recovery"
author: "Jeromie Beasley"
date: "Research Edition 8 · 17 December 2026 · working manuscript"
---

'''
s = front + body

# ---------------------------------------------------------------- theorem 13 hypothesis
old13 = r"""**Theorem 13 (finite contour continuation) \[T\].** Suppose $t$ lies in a compact interval, $H(t)$ is continuous, and a fixed finite-length contour $\Gamma$ remains in its resolvent set. Then $P(t)$ and $L_f(H(t))$ are continuous for analytic $f$ on the enclosed domain."""
new13 = r"""**Theorem 13 (finite contour continuation) \[T\].** Let $H(t)\in M_n(\mathbb C)$ (finite-dimensional; in infinite dimension assume in addition that the enclosed spectral projection has finite rank, so that the trace in $L_f$ exists). Suppose $t$ lies in a compact interval, $H(t)$ is continuous, and a fixed finite-length contour $\Gamma$ remains in its resolvent set. Then $P(t)$ and $L_f(H(t))$ are continuous for analytic $f$ on the enclosed domain."""
assert old13 in s
s = s.replace(old13, new13)

# ---------------------------------------------------------------- abstract addition
abs_tail = "The resulting paper is a finite operator theory with conditional gravitational applications; a unified covariant gravitational model remains a separate construction."
assert abs_tail in s
abs_add = abs_tail + (" Edition 8 adds one physical instance of the coupling weight. The linearised neutrino collision operator of the companion paper is a cut whose weight $E_B=\\|PH(1-P)\\|_F^2$ equals $k^2/3=c_s^2k^2$, the square of the radiation sound speed, and the kept population obeys $\\dot A^2\\le4E_B A(1-A)$ (Propositions 34–36). It also restores a repaired exponent measurement: the integrated line element scales as $d^{1+n/2}$ with $n$ read from the soft eigenvalue, matching the prediction to $0.11\\%$ and $0.40\\%$ at a stated $1\\%$ tolerance.")
s = s.replace(abs_tail, abs_add)

# ---------------------------------------------------------------- 8.1 insertion before section 9
anchor9 = "\n# 9. Stress, scalar baselines, and logarithmic records"
assert anchor9 in s
sec81 = r'''
## 8.1 The repaired exponent measurement

Appendix M of the 62-page deposit (22088625) fitted two log–log slopes to one eigenvalue: it formed `lam = abs(w[0])` and `ds = sqrt(abs(w[0]))` from the same number, so the second slope is exactly half the first and the printed comparison with $(2,1)$ was a literal, not a test. The exact halves are $1.9868/2=0.99340$ against a printed $0.9934$, and $1.0308/2=0.51540$ against $0.5154$.

The repair measures a different functional: the integrated arc length from a point at distance $d$ to the nearest null point of the metric,
$$
L(d)=\int_{t_*-d}^{t_*}\sqrt{\lambda_{\min}(g)}\,dt\sim d^{1+n/2},
$$
where $n$ is the order of the zero of the soft eigenvalue $\lambda_{\min}$. That prediction is the one Result 16 of the 62-page deposit states. At a stated $1\%$ tolerance:

| case | $n$ | $L(d)$ exponent | predicted $1+n/2$ | deviation | verdict |
|---|---:|---:|---:|---:|---|
| Hermitian (touching) | 1.9868 | 1.9956 | 1.9934 | 0.110% | PASS |
| non-Hermitian (crossing) | 1.0308 | 1.5093 | 1.5154 | 0.401% | PASS |

The script states the tolerance, prints the deviation and exits non-zero on failure (`results/clock-repair/independent_exponent.py`). Two limits are printed by the script itself. First, $n$ is still read from the same metric's degeneracy: this gates the line element given the eigenvalue order, and is not a second, independent determination of $n$. Second, the along-path component $u^{\mathsf T}gu$ has exponent $-0.0153$ in the touching case and $+0.0111$ in the crossing case, so the kernel at the wall is not along the approach direction — the configuration of the 62-page deposit's open problem 5 occurring in the gate's own model. [N]
'''
s = s.replace(anchor9, sec81 + anchor9, 1)

# ---------------------------------------------------------------- new section 23 and renumber conclusions
concl = "\n# 23. Conclusions"
assert concl in s
new23 = r'''
# 23. The neutrino cut: the coupling weight in a physical model

Section 22.3 left the two tangent signs $q([H,P])=-\operatorname{Tr}(BB^\dagger)$ and $q(-i[H,P])=+\operatorname{Tr}(BB^\dagger)$ as a finite identity. The companion neutrino paper [27] supplies a model in which the same number is a physical rate: its linearised collision operator is a cut between a kept isotropic moment and a streaming chain, and the weight across that cut is $E_B=k^2/3=c_s^2k^2$. This section states the dictionary exactly, proves the identities it rests on, and says what it does not give.

## 23.1 The cut

For one Fourier mode, the linearised neutrino intensity obeys $\partial_t f=Lf$, $L=A+D$, with $A=-ik\mu$ anti-Hermitian ($\mu$ the cosine of the angle to the wave vector) and $D=-\kappa(I-P)$ Hermitian, where $P$ projects onto the isotropic moment $|0\rangle$. In the normalised Legendre basis $\mu$ couples only neighbours, $\langle \ell+1|\mu|\ell\rangle=c_\ell=(\ell+1)/\sqrt{(2\ell+1)(2\ell+3)}$, with $c_0^2=1/3$ and $c_1^2=4/15$; the operator lives on the chain $\ell=0,1,2,\ldots$.

**Proposition 34 (the weight across a cut) \[T\].** Let $H=H^\dagger$, let $P=|u\rangle\langle u|$ be a rank-one orthogonal projector with $Q=I-P$, and put $B=QHP$. Then
$$E_B:=\|PHQ\|_F^2=\|QHu\|^2=\tfrac12\|[H,P]\|_F^2=\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H),$$
where $q(X)=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2)$ and $\operatorname{Var}_u(H)=\langle u|H^2|u\rangle-\langle u|Hu\rangle^2$.

*Proof.* In the block decomposition $\operatorname{Ran}P\oplus\ker P$ (with $B=QHP$ the lower-left block), $[H,P]=\left(\begin{smallmatrix}0&-B^\dagger\\B&0\end{smallmatrix}\right)$ and $[H,P]^2=\operatorname{diag}(-B^\dagger B,-BB^\dagger)$, whose two traces agree. Hence $q([H,P])=\tfrac12\operatorname{Re}\operatorname{Tr}([H,P]^2)=-\operatorname{Tr}(BB^\dagger)$ and $q(-i[H,P])=+\operatorname{Tr}(BB^\dagger)$. Also $\|[H,P]\|_F^2=2\operatorname{Tr}(BB^\dagger)$ and $\|PHQ\|_F^2=\|B\|_F^2=\operatorname{Tr}(BB^\dagger)$. Finally $\operatorname{Var}_u(H)=\langle u|H^2|u\rangle-\langle u|Hu\rangle^2=\|QHu\|^2=\|QHPu\|^2=\operatorname{Tr}(BB^\dagger)$. $\square$

For $H=k\mu$ and $P=|0\rangle\langle0|$ this gives $E_B=k^2c_0^2=k^2/3$, so $\sqrt{E_B}=k/\sqrt3=c_sk$ with $c_s=1/\sqrt3$ the radiation sound speed. The same number is a variance: the variance of the streaming generator $H$ in the kept state.

## 23.2 Non-normality is link energy

**Proposition 35 (the link sum) \[T\].** Let $L=A+D$ with $A$ anti-Hermitian and tridiagonal in an orthonormal basis, $A_{\ell,\ell+1}=-ia_\ell$ with $a_\ell$ real, and $D$ Hermitian diagonal with entries $D_\ell$. Then
$$\tfrac18\|[L,L^*]\|_F^2=\sum_\ell a_\ell^2\,(D_{\ell+1}-D_\ell)^2 .$$
For the neutrino chain, $a_\ell=kc_\ell$: a single rate $D=-\kappa(1-P)$ gives $\tfrac18\|[L,L^*]\|_F^2=\kappa^2k^2/3$, and two rates $D=\operatorname{diag}(0,-\kappa_1,-\kappa_2,-\kappa_2,\ldots)$ give
$$\tfrac18\|[L,L^*]\|_F^2=\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2 .$$

*Proof.* $[L,L^*]=[A+D,-A+D]=2[A,D]$ because $A^*=-A$ and $D^*=D$. For diagonal $D$, $[A,D]_{\ell,\ell+1}=A_{\ell,\ell+1}(D_{\ell+1}-D_\ell)$, so $\|[A,D]\|_F^2=2\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2$ and $\tfrac18\|[L,L^*]\|_F^2=\tfrac12\|[A,D]\|_F^2=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2$. With one rate only the first link carries a jump; with two, $D_1-D_0=-\kappa_1$ and $D_2-D_1=\kappa_1-\kappa_2$, giving $k^2\kappa_1^2c_0^2+k^2(\kappa_2-\kappa_1)^2c_1^2$. $\square$

The two closed forms are the statements of Appendix C of [27] (`twoMomentConnectionEnergy`, `splitRateEnergy`) for the two- and three-moment truncations, where they are checked in Lean (the repository is [28]); the general chain identity is the written proof above, not a Lean theorem. The reading is the claim of that paper: *all* of the non-normality of the single-rate collision operator lies on the density–flux link, and its energy is the link's.

## 23.3 The kept-population speed limit

**Proposition 36 (speed limit of the kept population) \[T\].** Let $H=H^\dagger$ on $\mathbb C^n$, let $P=|u\rangle\langle u|$ be rank one, $Q=I-P$, and let $v(t)$ solve
$$\dot v=-(iH+\Gamma(t)Q)v,\qquad \Gamma(t)\ge0,\qquad \|v(0)\|=1 .$$
Put $A(t)=|\langle u|v(t)\rangle|^2=\langle v|P|v\rangle$ and $E_B=\|PHQ\|_F^2$. Then at every $t$
$$\dot A^2\le 4E_B\,A(1-A).$$

*Proof.* $\dot A=2\operatorname{Re}\langle Pv|\dot v\rangle=2\operatorname{Re}(-i\langle Pv|H|v\rangle)=2\operatorname{Im}\langle Pv|H|Qv\rangle$, because $\langle Pv|H|Pv\rangle$ is real, $PQ=0$, and $\operatorname{Re}(-iz)=\operatorname{Im}z$. Now $\langle Pv|H|Qv\rangle=\overline{\langle u|v\rangle}\,\langle QHu|Qv\rangle$. With $N=\|v\|^2$ one has $\dot N=-2\Gamma\|Qv\|^2\le0$, hence $N\le1$ and $\|Qv\|^2=N-A\le1-A$. So
$$|\dot A|\le2|\langle u|v\rangle|\,\|QHu\|\,\|Qv\|\le 2\sqrt{E_B\,A}\,\sqrt{1-A},$$
using $|\langle u|v\rangle|^2=A$ and $\|QHu\|^2=E_B$. Squaring gives the claim. $\square$

The bound is tight: at early times the whole norm sits in the kept state and the ratio $\dot A^2/(4E_BA(1-A))$ reaches $1.0000$ on the chain; on the neutrino trajectories computed in [27] the largest value is $0.87$ (quoted from [27]; the script below does not recompute those trajectories). `results/edition8/check_bridge.py` reproduces the chain algebra and the bound: exact chain values $E_B=k^2/3$, $\tfrac12\|[H,P]\|_F^2=k^2/3$, $\operatorname{Var}_{|0\rangle}(H)=k^2/3$ and $\tfrac18\|[L,L^*]\|_F^2=\kappa^2k^2/3$ to machine precision, the two-rate formula, the ratio on integrated trajectories (maximum 1.000000) and on 200 random Hermitian generators (maximum 0.638720). [T, N]

## 23.4 What the model gives this paper, and what it does not

Three things transfer, and they transfer as instances, not as derivations.

- **A physical value of the coupling weight.** $E_B=k^2/3=c_s^2k^2$: the coupling weight of §22.3 is the square of the radiation sound speed times $k^2$. The two tangent signs $q([H,P])=-E_B$ and $q(-i[H,P])=+E_B$ are in the same number.
- **A record a fluid closure cannot see.** In the general-relativistic collapse of [27], two neutrino states identical in density, flux, stress, lapse, constraints and every fluid and metric array, differing only in hidden angular structure planted at decoupling, have black-hole thresholds $3.7\times10^{-3}$ apart for $\ell=3$, $2.1\times10^{-3}$ with the opposite sign for $\ell=4$, and $5.5\times10^{-3}$ along the Gramian's leading direction; planted in the coupled era they are $2\times10^{-5}$ apart. This is the structure §12 states for the ledger, met in a model with a metric: the threshold reads a record that no closure on the visible variables carries. [N]
- **A rate law in a link rapidity.** With the shear and every higher moment relaxing at $r$ times the flux rate ($\kappa_2=r\kappa_1$), and inside the window where the split operator is a Markov generator, $\ln[(1-G)/G]$ moves close to a straight line in the link rapidity $\tfrac12\ln r$ at a rate $1.10\pm0.01$ — an error budget, not a statistical interval; a third grid level gives $1.101$ against $1.102$ at the second. [N]

What the model does not give: no field equation, no $G$, no $a_0$, no $\Lambda$, no horizon. Its only wall is the onset of the kept-sector pole at $\kappa_c=2k/\pi$, where the pole reaches and merges into the branch cut of the kept propagator; that is not a zero of $\det g$. The coupling weight $E_B$ is not a gravitational coupling; it is the same algebraic object that §22.3 exhibits for any Hermitian $H$ and rank-one $P$.

| this paper | the neutrino instance [27] |
|---|---|
| $H=H^\dagger$ on $\mathbb C^n$ | $H=k\mu$ on the Legendre chain |
| a kept spectral projector $P$ | $P=\lvert 0\rangle\langle 0\rvert$, the isotropic moment |
| $B=QHP$, the off-diagonal block | the density–flux link, weight $kc_0$ |
| $E_B=\operatorname{Tr}BB^\dagger=\tfrac12\|[H,P]\|_F^2$ | $k^2/3=c_s^2k^2$ |
| $q([H,P])=-E_B$, $q(-i[H,P])=+E_B$ | the two tangent signs of §22.3 |
| $\tfrac18\|[L,L^*]\|_F^2$, the connection energy | $\kappa^2k^2/3$ (one link); $\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2$ (two) |
| the ledger $Z_\Gamma$ | the hidden angular moments; no closure on density, flux, stress carries them |
| the wall $\det g=0$ | absent: at the onset $\kappa_c=2k/\pi$ the kept-sector pole reaches the branch cut |
'''
s = s.replace(concl, new23 + "\n# 24. Conclusions", 1)

# ---------------------------------------------------------------- Appendix B: Edition 8 paragraph
anchorB = "Prepared with AI assistance. Written proofs, retrieved formal evidence and fresh computations have the distinct scopes stated in §§11 and 21. The current manuscript has not been deposited or submitted by this work."
assert anchorB in s
addB = ("\n\n**Edition 8 (17 December 2026).** Built on Edition 7 without rewriting it: Theorem 13 receives the finite-dimensional (or finite-rank) hypothesis under which its trace exists; §8.1 restores the repaired exponent measurement with a stated tolerance; §23 adds the neutrino cut (Propositions 34–36) and the dictionary to the companion paper [27]; Appendix C lists every change; Appendix D records the nine results that lived only in the 62-page deposit 22088625. A live query of the Zenodo record chain on 17 December 2026 confirms that 22959910 (Edition 6) is still the last deposit of this paper and 24210039 (v10) the last deposit of the neutrino paper; Edition 7 and Edition 8 exist only as working manuscripts. Prepared with AI assistance; the checks in `results/edition8/check_bridge.py` and `results/clock-repair/independent_exponent.py` were run for this edition.")
s = s.replace(anchorB, anchorB + addB, 1)

# ---------------------------------------------------------------- Appendices C and D before References
anchorR = "\n# References"
assert anchorR in s
appCD = r'''
# Appendix C. Edition 8: what changed

| § | what Edition 8 does | why |
|---|---|---|
| §6, Theorem 13 | adds the finite-dimensional hypothesis (or finite-rank projection), and says that the trace in $L_f$ is an assumption in infinite dimension | the theorem as printed in Edition 7 has no hypothesis under which its trace exists; a bare gap does not furnish one |
| §8.1 | restores the repaired clock-exponent measurement with a stated $1\%$ tolerance | the 62-page deposit's two "exponents" were one number and its square root; the integrated $L(d)$ is a different functional and passes at $1\%$ |
| §23 | adds the neutrino cut: Propositions 34–36 and the dictionary to the companion paper | the coupling weight of §22.3 finds a physical instance: $E_B=k^2/3=c_s^2k^2$ and $\dot A^2\le4E_B A(1-A)$ |
| Appendix D | records the nine results that lived only in the 62-page deposit | they were dropped by the Edition 6/7 rewrite; they are the deposit's empirical content |
| Appendix B | revision identity | — |

**Errata applied before deposit (21 December 2026).** Four defects recorded in the pre-deposit audit are corrected without changing any result: Appendix D now reads the Hermitised inertia at $a=0.40$ as $(54,0,6)$ — six zero directions, zero negatives, with pairing inertia $(28,32,0)$ — instead of "six negatives"; §20 identifies Edition 7 as the earlier working manuscript and Edition 8 as the present one; the Edition 6 cluster caveat citing [25] and [26] is restored in §19 with its sample and assumption qualifications; and §§11 and 21 record the 18 October 2026 Lean-only review of the same source.

**Withdrawn wording.** The Zenodo description of record 22959910 (and of 22088625) still carries the sentence "We identify the operator-side object that licenses two recent programmes deriving gravity from relative entropy". No deposited PDF contains that sentence, and it is not a theorem: the full-contour identity $Z_{\Gamma_{\rm all}}(A)=\operatorname{Tr}\log A$ is exact, but a proper contour selects a subset and, on the constant-curvature spectrum used in §13, retains only $|S|/3$ of the linear Einstein term. The word "licenses" is withdrawn.

**What Edition 8 still does not claim.** No gravitational field equation, value of $G$, $a_0$ or $\Lambda$, and no horizon identification; and the neutrino model is not a metric wall model — at its onset $\kappa_c=2k/\pi$ the kept-sector pole reaches and merges into the branch cut of the kept propagator; that is not a zero of $\det g$.

# Appendix D. Results that lived only in the 62-page deposit (22088625)

The 62-page August deposit contains nine results that the September Edition 6 and the October Edition 7 do not repeat. They are recorded here so that a reader of Edition 8 sees the empirical content the rewrite dropped. None is re-run in this edition; the grades are the deposit's, with one caveat from the appendix audit entered where it belongs.

1. **The falsifiable test (§9.3).** Hermitian ⇒ exponents 2 and 1 with no sign change; gain–loss ⇒ 1 and ½ with a crossing; a Hermitian dataset showing a crossing would falsify the ordering. This is the deposit's only externally testable prediction that is not a conditional construction.
2. **The two horizon lapses (§9.2)** and the fine-tuning parallel.
3. **Newton from the ledger kernel (§10.1).** On the three-dimensional lattice Laplacian at zero regulator the ledger kernel has $4\pi rG(r)=1.001$ at $r=8$ in the $1/L$-extrapolated sequence from three boxes ($1.081, 1.077, 1.037, 1.018, 1.009, 1.005, 1.002, 1.001$ at $r=1,\dots,8$); the continuum statement is $4\pi rG(r)\to1$. Gapped at $\eta=0.05$ and $0.5$ it is Yukawa with fitted masses $0.238$ and $0.716$ against $\sqrt\eta=0.224$ and $0.707$. In two dimensions at $\eta=0$ the coefficient is $-0.1600$ against $-1/(2\pi)=-0.1592$. [N]
4. **Count is volume, trace-log is area (§10.2).** Count slopes $2.000$ and $3.019$; gapped trace-log volume term $-0.000$ ($d=2$) and $+0.001$ ($d=3$); gapless $S_A/\ell^{d-1}$ linear in $\log\ell$ to $0.71\%$ ($d=2$, slope $0.557$) and $0.20\%$ ($d=3$, slope $0.512$). The appendix's pass condition tests only the volume fraction and the count slope: the printed $F$ and $S$ slopes $2.129$ and $2.199$ against the area value $2$ are not part of the test. [N]
5. **Lemma 11.** No functional of the non-normality commutator can carry $\Lambda$.
6. **Lemma 18 / Corollary 19.** No non-extremal lapse from a Gram-form geometry.
7. **Proposition 20's inertia measurement.** $(48,0,49)$ for the self-adjoint control; $(29,31,0)$ out of sixty directions on the horizon generator; $(58,0,2)$ after replacing $Y$ by $X^\dagger$ — zero negatives. Every negative direction is attributable to the failure of the projector to be self-adjoint.
8. **The rotation experiment.** The antisymmetry statistic rises with a fitted slope $1.000$ against a pre-registered $1.00\pm0.15$; the predicted codimension-one metric wall does not appear in the tested planes. [N]
9. **The instrumentation numbers.** $W\le1.14\times10^{-7}$ against a biorthonormality floor of $1.37\times10^{-7}$, over twenty-eight operating points; $|\det g|\le8.88\times10^{-16}$.

Two cautions carried from the appendix audit. The rotation gate's own verdict string contradicts its computed counts (31/31/32), and the inertia sentence "unchanged at every rotation" is approximately, not exactly, true: at $a=0.40$ the Hermitised inertia is $(54,0,6)$ — six zero directions and zero negatives — while the pairing inertia becomes $(28,32,0)$. Both are in the 62-page deposit only, and neither is used in Edition 8.
'''
s = s.replace(anchorR, appCD + anchorR, 1)

# ---------------------------------------------------------------- references
anchor_cc = "**Companion context.** *Light Keeps the Ledger*"
assert anchor_cc in s
newrefs = ("27.  J. N. Beasley, *What the Neutrino State Must Keep: Hidden Angular Structure, the Flux–Shear Link and the Threshold for Primordial Black Hole Formation*, v10 (13 November 2026), Zenodo record 24210039. [Record](https://zenodo.org/records/24210039)\n"
           "28.  J. N. Beasley, *neutrinos-leave-lean* (Lean 4 development, 87 theorems, commit 9cd71fa, 13 November 2026), github.com/dicipler-pixel/neutrinos-leave-lean.\n\n")
s = s.replace(anchor_cc, newrefs + anchor_cc, 1)

# ---------------------------------------------------------------- errata pass (21 December 2026)
old20 = "The present **Research Edition 7 is a new working manuscript**, not a published Zenodo version."
new20 = "The present **Research Edition 8 is a new working manuscript**, not a published Zenodo version; Edition 7 (4 October 2026) is the working manuscript from which it was built."
assert old20 in s
s = s.replace(old20, new20, 1)

old19 = "likewise depend on a consistent relativistic completion. No new galaxy, cluster, lensing, or cosmological data fit was performed for this revision."
new19 = ("likewise depend on a consistent relativistic completion. A 2026 cluster mass study estimates a large baryonic "
         "share under its stellar-remnant assumptions [25], while a separate cluster-lensing analysis retains a "
         "discrepancy [26]; they are different samples and assumptions, not a solved universal cluster test. "
         "No new galaxy, cluster, lensing, or cosmological data fit was performed for this revision.")
assert old19 in s
s = s.replace(old19, new19, 1)

old11 = "For this revision, existing workflow evidence was retrieved and checked against the source; no new local Lean build is claimed."
new11 = (old11 + " A later Lean-only review dated 18 October 2026 (`Gravity_Lean_Codex_Review_20261018.zip`) reports "
         "warning-as-error source checks and a build, an independent `leanchecker` replay, an exact 30-name inventory, "
         "an axiom union restricted to `Classical.choice`, `Quot.sound` and `propext`, four mathematical false-control "
         "rejections and eight verifier regression tests. It uses the same `GravityOverlap.lean` hash and a "
         "`Gravity.lean` that removes five warning causes with all theorem statements and hypotheses unchanged. Its "
         "included logs were read for this edition; it was not independently rebuilt here and it did not rerun the "
         "numerical gates.")
assert old11 in s
s = s.replace(old11, new11, 1)

old21 = "The source hashes, toolchain, resolved dependencies, axiom reports and independent kernel-check outcome were inspected, but no new local Lean compiler run was performed."
new21 = (old21 + " A Lean-only review dated 18 October 2026 reports a local Lean 4.33.0 run on the same "
         "`GravityOverlap.lean` hash and on a `Gravity.lean` whose theorem statements and hypotheses are unchanged; "
         "its included logs were read but not rebuilt here.")
assert old21 in s
s = s.replace(old21, new21, 1)

s = s.replace('\u21d2', r'$\Rightarrow$')
s = s.replace(r'\Gamma_{\rm all}', r'\Gamma_{\mathrm{all}}')
open(out, 'w', encoding='utf-8').write(s)
print("wrote", out, len(s), "chars")
