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
date: "Research Edition 8 · 22 December 2026 · working manuscript"
---

'''
s = front + body

# --------------------------------------------- L-01 header-only Lean provenance repair
old_gravity_scope = 'There are two relevant Lean modules. The inherited `Gravity.lean` contains 23 named finite algebra declarations at source SHA-256 `02fce3de1620be2b72d08bc11aeb7a399fa5713708887fea83c126c261837342`.'
new_gravity_scope = 'There are two inherited Lean modules. The inherited `Gravity.lean` contains 23 named finite algebra declarations at original source SHA-256 `02fce3de1620be2b72d08bc11aeb7a399fa5713708887fea83c126c261837342`. The current local copy corrects only its stale C² header (L-01), has source SHA-256 `f2dee1c38c20ac01024bf3580409acc5659c2ce871620b51dd905f6ee7911765`, and leaves every declaration and proof byte-identical.'
assert old_gravity_scope in s
s = s.replace(old_gravity_scope, new_gravity_scope, 1)

# ------------------------------------------------ fresh Lean provenance (22 December 2026)
old4 = 'The source and successful archived workflow were inspected for this edition; local compilation was not repeated.'
new4 = 'The source and successful archived workflow were inspected for this edition. On 22 December 2026 the exact source hashes listed in §11 were also compiled afresh with installed Lean 4.35.0; this supplements, and does not reproduce, the pinned Lean 4.33.0 workflow.'
assert old4 in s
s = s.replace(old4, new4, 1)

# ---------------------------------------- scalar versus entrywise zero-order repair
old_gram_zero = "Under two-sided smoothness and finite order, the Gram form has even-order zeros; it still need not have exactly order two."
new_gram_zero = r"""For a smooth two-sided Gram family, the scalar $q_v(t)=v^T\Sigma(t)v$ is nonnegative for every fixed real $v$; if it has a finite-order zero with nonzero leading coefficient, that order is even. The same scalar rule applies to diagonal entries and to any separately smooth nonnegative soft-eigenvalue branch, but not to arbitrary matrix entries. For example, $\Sigma(t)=\left(\begin{smallmatrix}t^2&t^3\\t^3&2t^4\end{smallmatrix}\right)$ has nonnegative diagonal entries and $\det\Sigma=t^6$, hence is positive semidefinite; nevertheless $\Sigma_{12}=t^3$ has odd order, while its eigenvalue zeros at $t=0$ have even orders $2$ and $4$. None of these scalar zeros is forced to have exactly order two."""
assert old_gram_zero in s
s = s.replace(old_gram_zero, new_gram_zero, 1)

# --------------------------------------------- selected trace / theorem 13 repair
old_record = r"""For an analytic function $f$ on a neighborhood of the enclosed spectrum and contour interior, the scalar record is

$$
L_f(H)=\frac{1}{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}(zI-H)^{-1}\,dz.
\qquad N=L_1(H),\quad Z=L_{\log}(H).
$$

The logarithm requires an explicitly chosen analytic branch. These are ordinary finite matrix traces; no infinite-dimensional regularization is assumed. The record depends on the operator, cluster, and branch, although it does not require a positive tangent pairing.

"""
new_record = r"""For $f$ holomorphic on a neighborhood of $\Gamma$ together with its interior, the scalar record for a finite matrix is

$$
L_f(H)=\frac{1}{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}(zI-H)^{-1}\,dz.
\qquad N=L_1(H),\quad Z=L_{\log}(H).
$$

For a bounded operator $H$ on an infinite-dimensional Hilbert space, suppose that the Riesz projector $P$ selected by $\Gamma$ has finite rank, and define $L_f$ instead by the **selected trace**
$$
L_f(H)=\frac{1}{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}(PR(z))\,dz,
\qquad R(z)=(zI-H)^{-1}.
$$
Here $P$ commutes with $R(z)$, so $PR(z)$ has rank at most $\operatorname{rank}P$ and its trace is the trace of $R(z)$ restricted to $\operatorname{ran}P$. Equivalently, $L_f(H)=\operatorname{Tr}(Pf_\Gamma(H))$, where $f_\Gamma(H)=(2\pi i)^{-1}\oint_\Gamma f(z)R(z)\,dz$. On finite matrices this selected record agrees with the full-trace display above: the resolvent block on $\operatorname{ran}(I-P)$ is holomorphic inside $\Gamma$ and integrates to zero. The full resolvent itself is not assumed trace class. If $P$ is not finite rank, no infinite-dimensional $L_f$ is defined here.

The logarithm requires an explicitly chosen branch holomorphic on the same neighborhood of the contour and its interior. These are ordinary finite matrix or finite-rank operator traces; no infinite-dimensional regularization is assumed. The record depends on the operator, cluster, and branch, although it does not require a positive tangent pairing.

"""
assert old_record in s
s = s.replace(old_record, new_record, 1)

old13 = r"""**Theorem 13 (finite contour continuation) \[T\].** Suppose $t$ lies in a compact interval, $H(t)$ is continuous, and a fixed finite-length contour $\Gamma$ remains in its resolvent set. Then $P(t)$ and $L_f(H(t))$ are continuous for analytic $f$ on the enclosed domain. If $H$ is Lipschitz, so are these objects. If $H$ is $C^r$ or analytic, they inherit that regularity. The count $N=k$ is constant."""
new13 = r"""**Theorem 13 (finite contour continuation) \[T\].** Let $H(t)$ be bounded operators on a Hilbert space $\mathcal X$ (in particular, matrices in $M_n(\mathbb C)$), with $t$ in a compact interval and $t\mapsto H(t)$ continuous in operator norm. Let $\Gamma$ be a fixed finite-length contour lying in the resolvent set of every $H(t)$, and let $f$ be holomorphic on a neighborhood of $\Gamma$ together with its interior. Suppose $P(t_0)$ has finite rank for some $t_0$ (automatically true in finite dimension). Then $\operatorname{rank}P(t)=k$ is constant, $P(t)$ and the selected record $L_f(H(t))$ defined in §1 are continuous, and $N=L_1(H(t))=k$. If $H$ is Lipschitz, so are these objects. If $H$ is $C^r$ or analytic, they inherit that regularity. In finite dimension, $L_f$ is equivalently the original full-resolvent trace formula."""
assert old13 in s
s = s.replace(old13, new13, 1)

old13_proof = r"""*Proof.* Compactness gives a uniform resolvent bound $M$. The resolvent identity gives

$$
R_t(z)-R_s(z)=R_t(z)(H(t)-H(s))R_s(z).
$$

Consequently

$$
\|P(t)-P(s)\|\le\frac{\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|,
$$

and the scalar trace bound gains at most the factor $n\sup_\Gamma|f|$. Differentiation under the finite contour integral proves the stronger regularity statements. The projector rank is integer-valued and continuous. $\square$"""
new13_proof = r"""*Proof.* Put $\ell=\operatorname{length}\Gamma$ and $R_t=R_t(z)$. Compactness gives $M=\sup_{t,z}\|R_t(z)\|<\infty$. The resolvent identity
$$
R_t-R_s=R_t(H(t)-H(s))R_s
$$
implies $\|R_t-R_s\|\le M^2\|H(t)-H(s)\|$ and
$$
\|P(t)-P(s)\|\le C_P\|H(t)-H(s)\|,
\qquad C_P=\frac{\ell M^2}{2\pi}.
$$
Thus $P$ is continuous. Its finite rank is locally constant: for idempotents $P,Q$, the operator $V=PQ+(I-P)(I-Q)$ satisfies $PV=VQ$ and $\|V-I\|\le(\|P\|+\|I-P\|)\|P-Q\|$, so $V$ is invertible and $P=VQV^{-1}$ when $P$ and $Q$ are sufficiently close. Connectedness gives $\operatorname{rank}P(t)=k$ throughout.

The trace used below is the finite-rank selected trace, not a trace of $R_t$ itself. Since $R_t$ commutes with $P_t$, $A_t=P_tR_t$ has rank at most $k$. For a finite-rank operator $B$ on a Hilbert space, $|\operatorname{Tr}B|\le\|B\|_1\le(\operatorname{rank}B)\|B\|$. Hence, with $P_*=\sup_t\|P(t)\|$,
$$
|\operatorname{Tr}A_t|\le kP_*M.
$$
Moreover, $\operatorname{rank}(A_t-A_s)\le2k$ and
$$
\|A_t-A_s\|
\le\bigl(P_*M^2+MC_P\bigr)\|H(t)-H(s)\|.
$$
Writing $F=\sup_\Gamma|f|$ and integrating therefore gives the selected-rank estimate
$$
|L_f(H(t))-L_f(H(s))|
\le\frac{\ell Fk}{\pi}\bigl(P_*M^2+MC_P\bigr)\|H(t)-H(s)\|.
$$
This proves continuity and the Lipschitz statement without an ambient matrix-size factor. For stronger regularity, $\partial R=R(\partial H)R$ and differentiation under the contour integral give the corresponding regularity of $R$ and $P$. Near any base point, let $P_0$ be the projector there and let $V_t$ be the local similarity above. Trace cyclicity gives $\operatorname{Tr}A_t=\operatorname{Tr}(P_0V_t^{-1}R_tV_tP_0)$, which is a trace on the fixed $k$-dimensional range of $P_0$. Thus $C^r$ or analytic dependence transfers to the scalar integrand, uniformly for $z\in\Gamma$, and then to $L_f$. Finally, linearity of the finite-rank trace yields
$$
L_1(H(t))=\operatorname{Tr}\left(P(t)\frac1{2\pi i}\oint_\Gamma R_t(z)\,dz\right)
=\operatorname{Tr}P(t)=k.
$$
The finite-dimensional full-trace equivalence was proved in §1. $\square$"""
assert old13_proof in s
s = s.replace(old13_proof, new13_proof, 1)

# --------------------------------------------- explicit full-trace counterexample
log_anchor = 'For $f=\\log$, an analytic branch is required in addition to a separated contour.'
assert log_anchor in s
counterexample = 'The word "selected" is essential. On $\\ell^2$, take $H=\\operatorname{diag}(0,2,2,\\ldots)$ and the unit circle $\\Gamma$. The selected projector onto the first coordinate has rank one, and all the bounded-operator, contour and analyticity hypotheses hold. Yet $R(z)=\\operatorname{diag}(z^{-1},(z-2)^{-1},(z-2)^{-1},\\ldots)$ is not trace class for any $z\\in\\Gamma$: the nonzero value $(z-2)^{-1}$ occurs infinitely often. Thus the full-resolvent $L_1$ is undefined. The selected record exists and has $\\operatorname{Tr}(PR(z))=z^{-1}$, hence $L_1(H)=1$. Finite rank of $P$ therefore repairs the selected trace, not the full-resolvent trace.\n\n'
s = s.replace(log_anchor, counterexample + log_anchor, 1)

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

The repair measures a different functional: the integrated arc length from a point at distance $d$ to the nearest null point of the metric. If the soft branch has a one-sided finite-order expansion with nonzero leading coefficient on the approach, then
$$
L(d)=\int_{t_*-d}^{t_*}\sqrt{|\lambda_{\min}(g)|}\,dt
=\frac{\sqrt{|c_-|}}{1+n/2}\,d^{1+n/2}(1+o(1)),
$$
where $n$ is the order of the zero of the soft eigenvalue $\lambda_{\min}$ and $c_-=\lim_{s\downarrow0}\lambda_{\min}(g(t_*-s))/s^n\ne0$ is its one-sided leading coefficient. That exponent prediction is the one Result 16 of the 62-page deposit states. At a stated $1\%$ tolerance:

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
Put $A(t)=|\langle u|v(t)\rangle|^2=\langle v|P|v\rangle$ and $E_B=\|PHQ\|_F^2$. Then at every $t\ge0$ for which the solution exists
$$\dot A^2\le 4E_B\,A(1-A).$$

*Proof.* $\dot A=2\operatorname{Re}\langle Pv|\dot v\rangle=2\operatorname{Re}(-i\langle Pv|H|v\rangle)=2\operatorname{Im}\langle Pv|H|Qv\rangle$, because $\langle Pv|H|Pv\rangle$ is real, $PQ=0$, and $\operatorname{Re}(-iz)=\operatorname{Im}z$. Now $\langle Pv|H|Qv\rangle=\overline{\langle u|v\rangle}\,\langle QHu|Qv\rangle$. With $N=\|v\|^2$ one has $\dot N=-2\Gamma\|Qv\|^2\le0$, hence $N(t)\le1$ for $t\ge0$ and $\|Qv\|^2=N-A\le1-A$. So
$$|\dot A|\le2|\langle u|v\rangle|\,\|QHu\|\,\|Qv\|\le 2\sqrt{E_B\,A}\,\sqrt{1-A},$$
using $|\langle u|v\rangle|^2=A$ and $\|QHu\|^2=E_B$. Squaring gives the claim. $\square$

The bound is tight: at early times the whole norm sits in the kept state and the ratio $\dot A^2/(4E_BA(1-A))$ reaches $1.0000$ on the chain; on the neutrino trajectories computed in [27] the largest value is $0.87$ (quoted from [27]; the script below does not recompute those trajectories). `results/edition8/check_bridge.py` reproduces the chain algebra and the bound: exact chain values $E_B=k^2/3$, $\tfrac12\|[H,P]\|_F^2=k^2/3$, $\operatorname{Var}_{|0\rangle}(H)=k^2/3$ and $\tfrac18\|[L,L^*]\|_F^2=\kappa^2k^2/3$ to machine precision, the two-rate formula, the ratio on integrated trajectories (maximum 1.000000) and on 200 random Hermitian generators (maximum 0.638720). [T, N]

## 23.4 What the model gives this paper, and what it does not

Three things transfer, and they transfer as instances, not as derivations.

- **A physical value of the coupling weight.** $E_B=k^2/3=c_s^2k^2$: the coupling weight of §22.3 is the square of the radiation sound speed times $k^2$. The two tangent signs $q([H,P])=-E_B$ and $q(-i[H,P])=+E_B$ are in the same number.
- **A record a fluid closure cannot see.** In the general-relativistic collapse of [27], two neutrino states identical in density, flux, stress, lapse, constraints and every fluid and metric array, differing only in hidden angular structure planted at decoupling, have black-hole thresholds $3.7\times10^{-3}$ apart for $\ell=3$, $2.1\times10^{-3}$ with the opposite sign for $\ell=4$, and $5.5\times10^{-3}$ along the Gramian's leading direction; planted in the coupled era they are $2\times10^{-5}$ apart. This is the structure §12 states for the ledger, met in a model with a metric: the threshold reads a record that no closure on the visible variables carries. [N]
- **A rate law in a link rapidity.** With the shear and every higher moment relaxing at $r$ times the flux rate ($\kappa_2=r\kappa_1$), and inside the window where the split operator is a Markov generator, $\ln[(1-G)/G]$ moves close to a straight line in the link rapidity $\tfrac12\ln r$ at a rate $1.10\pm0.01$ — an error budget, not a statistical interval; a third grid level gives $1.101$ against $1.102$ at the second. [N]

**Scope of the fresh check (22 December 2026).** Without running the programs of [27], independent arithmetic from its printed stored brackets agrees with the stage-correct rates $1.11021$, $1.10198$, and $1.10132$ to within $5\times10^{-6}$ of each printed target and gives the third-level four-corner interval $[1.0938179594,1.1088251011]$. The decoupling collapse pairs give differences $0.0037438$, $-0.0020977$, and $0.0055052$, and all eight paired bracket verdicts agree after applying the stated drift allowance. These are checks of downstream arithmetic on quoted inputs, not fresh general-relativistic trajectories. The quoted $0.87$ maximum and the underlying trajectory, rate-law, and collapse simulations remain unrerun; no fresh build of [28] is claimed. [N, C]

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
addB = '\n\n**Edition 8 (17 December 2026).** Built on Edition 7 without rewriting it: Theorem 13 received an initial finite-dimensional/finite-rank trace hypothesis; §8.1 restored the repaired exponent measurement with a stated tolerance; §23 added the neutrino cut (Propositions 34–36) and the dictionary to the companion paper [27]; Appendix C listed the changes; Appendix D initially recorded nine headline results from the 62-page deposit 22088625. A live query of the Zenodo record chain on 17 December 2026 confirmed that 22959910 (Edition 6) was still the last deposit of this paper and 24210039 (v10) the last deposit of the neutrino paper; Edition 7 and Edition 8 existed only as working manuscripts.\n\n**Major-fix revision (22 December 2026).** The initial Theorem 13 trace repair is corrected: finite rank makes the selected trace, not the full resolvent trace, exist. The theorem now includes the contour-boundary and selected-rank estimates and an explicit infinite-dimensional counterexample. Appendix D item 1 is historical/model-specific, and the appendix is a curated eleven-item list including D3 Propositions 9 and 17; it is not exhaustive. The 22 December independent numerical and Lean checks are reported in §§11 and 21 and in `E8-ERRATA.md`; they do not certify a gravitational field equation or the pinned Lean 4.33.0 workflow.'
s = s.replace(anchorB, anchorB + addB, 1)

# ---------------------------------------------------------------- Appendices C and D before References
anchorR = "\n# References"
assert anchorR in s
appCD = r'''
# Appendix C. Edition 8: what changed

| § | what Edition 8 does | why |
|---|---|---|
| §1, §6, Theorem 13 | defines the infinite-dimensional record by the finite-rank selected trace of $P(zI-H)^{-1}$, requires $f$ holomorphic on a neighborhood of the contour and its interior, and uses a selected-rank trace-norm estimate | finite rank of $P$ alone does not make the full resolvent trace class; the finite-matrix full-trace theorem is unchanged |
| §8.1 | restores the repaired clock-exponent measurement with a stated $1\%$ tolerance | the 62-page deposit's two "exponents" were one number and its square root; the integrated $L(d)$ is a different functional and passes at $1\%$ |
| §23 | adds the neutrino cut: Propositions 34–36 and the dictionary to the companion paper | the coupling weight of §22.3 finds a physical instance: $E_B=k^2/3=c_s^2k^2$ and $\dot A^2\le4E_B A(1-A)$ |
| Appendix D | gives a curated list of eleven results omitted by the Edition 6/7 rewrite, including D3 Propositions 9 and 17 | the list is a recovery index, not an exhaustive D3 census; historical numerical grades are not fresh reruns |
| Appendix B | revision identity | — |

**Errata applied before deposit (21 December 2026).** Four defects recorded in the pre-deposit audit are corrected without changing any result: Appendix D now reads the Hermitised inertia at $a=0.40$ as $(54,0,6)$ — six zero directions, zero negatives, with pairing inertia $(28,32,0)$ — instead of "six negatives"; §20 identifies Edition 7 as the earlier working manuscript and Edition 8 as the present one; the Edition 6 cluster caveat citing [25] and [26] is restored in §19 with its sample and assumption qualifications; and §§11 and 21 record the 18 October 2026 Lean-only review of the same source.

**Major fixes applied (22 December 2026).** Theorem 13 now defines the infinite-dimensional record by a selected finite-rank trace, states holomorphicity through the contour boundary, and proves a rank-$k$ trace-norm estimate; the finite-matrix full-trace theorem is unchanged (M5-01, M5-02 and I-05). Appendix D item 1 withdraws the universal Hermitian/gain–loss exponent rule and the “only externally testable prediction” overclaim while retaining model-specific historical evidence (I-03). Appendix D is now explicitly a curated eleven-item recovery index and restores D3 Propositions 9 and 17 with their hypotheses, citations and unrerun scopes (I2). The original D3 references [24]–[26] are remapped to Edition 8 references [29]–[31]. These changes do not assert that unrelated minor or suspected review issues are resolved.

**Withdrawn wording.** The Zenodo description of record 22959910 (and of 22088625) still carries the sentence "We identify the operator-side object that licenses two recent programmes deriving gravity from relative entropy". No deposited PDF contains that sentence, and it is not a theorem: the full-contour identity $Z_{\Gamma_{\rm all}}(A)=\operatorname{Tr}\log A$ is exact, but a proper contour selects a subset and, on the constant-sectional-curvature spectrum used in §13, retains only $|S|/3$ of the linear Einstein term. The word "licenses" is withdrawn.

**What Edition 8 still does not claim.** No gravitational field equation, value of $G$, $a_0$ or $\Lambda$, and no horizon identification; and the neutrino model is not a metric wall model — at its onset $\kappa_c=2k/\pi$ the kept-sector pole reaches and merges into the branch cut of the kept propagator; that is not a zero of $\det g$.

# Appendix D. Results that lived only in the 62-page deposit (22088625)

The 62-page August deposit contains results that the September Edition 6 and the October Edition 7 do not repeat. This is a curated list of eleven such results, not an exhaustive D3 census; items 10 and 11 restore two numbered omissions identified by the source comparison. The historical numerical grades remain the deposit's. On 22 December 2026, independent implementations of the protocols printed in D3—not executions of the supplied scripts—reproduced the clock grids and exponents, Newton and area tables, restricted-inertia tables, rotation slope and no-wall result, the biorthogonality/$W$ gates at $10^{-6}$, the determinant gate at $10^{-12}$, and G5 suppression. These are fresh corpus-assisted [N] checks; they do not make the raw protocols derivable from Edition 8 alone. Exact eigenvector-conditioning floors are implementation-sensitive and are identified below, and the failed rotation-wall prediction is retained. Fresh written counterexamples and finite algebraic checks remain separately marked; the prior appendix-audit caveats are preserved.

1. **The historical clock-exponent test (D3 §§9.1, 9.3), with its universal wording withdrawn.** The deposit's historical fits on its sampled two-band paths reported approximately $(m,m/2)=(2,1)$ at the Hermitian operating point, with no determinant sign change, and $(1,1/2)$ at the sampled gain–loss operating point, with a crossing; here $m$ is the soft-eigenvalue order and $m/2$ the line-element order. These are model- and path-specific numerical observations [N], not implications of Hermiticity or gain–loss. Proposition 17 above gives the general statement: if an isolated real soft branch satisfies $\lambda(t)=ct^m+o(|t|^m)$ with $c\ne0$ and finite integer $m\ge1$, then $\sqrt{|\lambda(t)|}$ has order $m/2$. Under the nullity-one and separated-remainder hypotheses used in D3 §9.1 to follow that branch, two-sided positive semidefiniteness forces $m$ to be even; a minimal nonnegative touch has $m=2$, while a transverse sign crossing has $m=1$. Non-Hermiticity or gain–loss permits indefiniteness but forces neither a crossing nor $m=1$. Higher orders and flat zeros remain possible. In particular, $g(t,u)=\operatorname{diag}(t^4,1)$ is Hermitian positive semidefinite and has $(m,m/2)=(4,2)$; an indefinite soft branch $\lambda(t)=t^3$ has $(m,m/2)=(3,3/2)$ and crosses without transversality; and $\lambda(t)=e^{-1/t^2}$ for $t\ne0$, extended by $\lambda(0)=0$, is a smooth nonnegative flat zero outside the finite-order formula. Within this regular finite-order model, a sign crossing or line-element exponent $1/2$ on a Hermitian positive-semidefinite branch would contradict the model's ordering hypotheses, not Hermitian projector geometry universally. D3 §9.3 also proposed checking that the soft eigenvalue vanishes while the metric trace remains finite to distinguish its sampled wall from exceptional-point divergence; that diagnostic remains conditional on the specified nonexceptional path. The original paired line-element slopes were circular, as §8.1 explains; its integrated-length check concerns the distinct exponent $1+m/2$ and is not independent evidence for a universal two-value rule. Finally, the assertion that this was the deposit's only externally testable prediction is withdrawn: this test itself requires an experimentally reconstructed metric, a specified parametrization and an isolated soft branch, and the deposit contains other quantitative empirical proposals.
2. **The two horizon lapses (§9.2)** and the fine-tuning parallel.
3. **Newton from the ledger kernel (§10.1).** On the three-dimensional lattice Laplacian at zero regulator the ledger kernel has $4\pi rG(r)=1.001$ at $r=8$ in the $1/L$-extrapolated sequence from three boxes ($1.081, 1.077, 1.037, 1.018, 1.009, 1.005, 1.002, 1.001$ at $r=1,\dots,8$); the continuum statement is $4\pi rG(r)\to1$. Gapped at $\eta=0.05$ and $0.5$ it is Yukawa with fitted masses $0.238$ and $0.716$ against $\sqrt\eta=0.224$ and $0.707$. In two dimensions at $\eta=0$ the coefficient is $-0.1600$ against $-1/(2\pi)=-0.1592$. [N]
4. **Count is volume, trace-log is area (§10.2).** Count slopes $2.000$ and $3.019$; gapped trace-log volume term $-0.000$ ($d=2$) and $+0.001$ ($d=3$); gapless $S_A/\ell^{d-1}$ linear in $\log\ell$ to $0.71\%$ ($d=2$, slope $0.557$) and $0.20\%$ ($d=3$, slope $0.512$). The appendix's pass condition tests only the volume fraction and the count slope: the printed $F$ and $S$ slopes $2.129$ and $2.199$ against the area value $2$ are not part of the test. [N]
5. **Lemma 11.** No functional of the non-normality commutator can carry $\Lambda$.
6. **Lemma 18 / Corollary 19.** No non-extremal lapse from a Gram-form geometry.
7. **D3 Proposition 20's inertia measurement.** The historical outputs are $(48,0,49)$ for the self-adjoint control; $(29,31,0)$ out of sixty directions on the horizon generator; and $(58,0,2)$ after replacing $Y$ by $X^\dagger$ — zero negatives. [N] The deposit's sole-cause attribution of every negative direction to failure of projector self-adjointness is withdrawn. Replacing $Y$ by $X^\dagger$ changes the restricted form. At the self-adjoint base $P_0=\operatorname{diag}(1,0)$, the actual tangent $D=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ has $q(D)=-1$; hence negative directions do not require a non-self-adjoint base. [T] Section 3 gives the precise tangent-sector decomposition.
8. **The rotation experiment, including the failed wall prediction.** The antisymmetry statistic rises with a fitted slope $1.000$ against a pre-registered $1.00\pm0.15$; the predicted codimension-one metric wall does not appear in the tested planes. A fresh dense-eigensystem reimplementation on 22 December 2026 finds slope $0.999878$, within the pre-registered band, and a negative determinant at every point of the printed twenty-point $(V_0,a)$ sign grid. D3's separately mentioned roughly-120-point extended search is not fully specified by that printed grid and is not claimed rerun. [N]
9. **The instrumentation numbers and their conditioning scope.** D3's historical scan prints $W\le1.14\times10^{-7}$ against a biorthonormality floor of $1.37\times10^{-7}$, over twenty-eight operating points, and $|\det g|\le8.88\times10^{-16}$. An independent separate-left/right dense-eigensystem implementation of the same continuation on 22 December 2026 finds worst biorthonormality residual approximately $2.024\times10^{-7}$, worst $W\simeq1.413\times10^{-7}$, and worst $|\det g|\simeq3.681\times10^{-15}$. The exact floor decimals are therefore not portable bounds. In the fresh run the biorthogonality residual and $W$ are below $10^{-6}$, $W<10\,\mathrm{bio}$, and $|\det g|<10^{-12}$. D3's commented pre-stated biorthogonality bar of $10^{-8}$ is met neither by its printed floor nor by the fresh floor; its executable print gate used $10^{-6}$. [N]

10. **D3 Proposition 9 (probe/parity degeneracy; D3 §5.1, Appendices A–B, `GEOWALL-RECIP-01`, gate G5).** A precise finite-dimensional form of the selection rule is: let $U=U^\dagger=U^{-1}$ commute with the generator and satisfy $UV_aU=V_a$; let $R_j$ and $L_j$ be biorthogonally normalized right and adjoint-left eigenvectors for distinct simple $\lambda_j$, and suppose $UR_j=p_jR_j$ and $UL_j=p_jL_j$ with $p_j\in\{\pm1\}$ and $p_0p_1=-1$. Then $M_a=\langle L_0|V_a|R_1\rangle$ and $N_a=\langle L_1|V_a|R_0\rangle$ vanish, because each equals $p_0p_1$ times itself. For a second probe $V_b$ and $\Delta=\lambda_0-\lambda_1\ne0$, define D3's coefficients by $a=M_aN_a/\Delta^2$, $b=(M_aN_b+M_bN_a)/(2\Delta^2)$, and $c=M_bN_b/\Delta^2$; parity therefore gives $a=b=0$. Thus the coefficient matrix is $Q=\left(\begin{smallmatrix}0&0\\0&c\end{smallmatrix}\right)$, so $g=\operatorname{Re}Q=\operatorname{diag}(0,\operatorname{Re}c)$, $\det g=0$, and $\operatorname{rank}g\le1$. Positive-semidefinite rank one additionally requires $\operatorname{Re}c>0$; parity alone supplies neither that sign nor a nondegenerate two-probe metric. This mechanism needs no common $B$-symmetry, so a rank-one measurement alone cannot identify D3 Theorem 7's reciprocity mechanism (Edition 8 Theorem 10). [T]

   D3's procedural rank pre-check is to compute its Eq. (2) rank measure before reporting a signature and reject a rank-deficient plane. Its historical G5 output prints $|\langle L_0|V_{\mathrm{even}}|R_1\rangle|=2.927\times10^{-9}$ for a Gaussian bump centred at the origin, $9.183\times10^{-2}$ for the off-centre comparison, and suppression $3.14\times10^7$. These are historical numerical records [N]. An independent dense-eigensystem reimplementation on 22 December 2026 finds respectively $2.776\times10^{-9}$, $9.183\times10^{-2}$, and $3.308\times10^7$: the suppression gate $>10^5$ is reproduced, while the exact parity-floor amplitude and factor are implementation-sensitive. The main-text phrase “same width” is withdrawn: the printed G5 code uses widths $0.4$ and $0.3$, respectively, and G5 does not print a definiteness verdict for that plane.

11. **D3 Proposition 17 (§6): spectral asymmetry, spectral cuts, and determinant phase.** This is a cited literature junction, not another wall-continuation theorem. Capoferri–Vassiliev prove, **for the operator curl on a connected closed oriented Riemannian 3-manifold**, that appropriately regularised local and global traces of their asymmetry operator, constructed from the difference $P_+-P_-$ of positive and negative spectral projections, agree with the local and global eta invariants (Theorem 2.1) [29]. Their parameter-dependent construction is trace class for $s>0$; Remark 2.6 explicitly warns that the unregularised asymmetry operator $A^{(0)}$ need not be trace class. Thus this result supplies neither an ordinary trace at $s=0$ nor a general non-self-adjoint contour theorem.

    For non-self-adjoint operators, the separate Braverman–Kappeler/Gilkey framework is required [30]. In its compact-manifold setting, let $D$ be a bijective elliptic differential operator with self-adjoint leading symbol. Put $R_\theta=\{\rho e^{i\theta}:\rho\ge0\}$ and $L_I=\{\rho e^{i\phi}:\rho>0,\ \phi\in I\}$. An **Agmon angle** is a principal angle—so the leading-symbol spectrum avoids $R_\theta$ for every nonzero cotangent vector—for which $\sigma(D)\cap L_{[\theta-\varepsilon,\theta+\varepsilon]}=\varnothing$ for some $\varepsilon>0$. With algebraic multiplicities $m_k$, Braverman–Kappeler define (Definition 4.2)
    $$
    \eta_\theta(s,D)=
    \sum_{\operatorname{Re}\lambda_k>0}m_k(\lambda_k)_\theta^{-s}
    -\sum_{\operatorname{Re}\lambda_k<0}m_k(-\lambda_k)_\theta^{-s},
    $$
    with purely imaginary eigenvalues omitted. Gilkey's results used there give a meromorphic extension regular at $s=0$, with $\eta_\theta(0,D)$ independent of the Agmon angle. If $m_\pm$ counts eigenvalues on the positive/negative imaginary axis with algebraic multiplicity, their refined invariant (Definition 4.3) is
    $$
    \eta(D)=\frac{\eta_\theta(0,D)+m_+-m_-}{2}.
    $$
    At fixed $D$, both $\eta_\theta(0,D)$ and the refined $\eta(D)$ are angle-independent. This is not invariance under spectral motion: the invariant can jump by integers when eigenvalues cross the imaginary axis. The symbol $\eta(D)$ below is Braverman–Kappeler's refined invariant; it is not asserted to have the same normalization as the Capoferri–Vassiliev eta invariant above.

    The determinant formula also has a restricted angle hypothesis. Choose $\theta\in(-\pi/2,0)$ Agmon for $D$ so that there are no eigenvalues in $L_{(-\pi/2,\theta]}$ or $L_{(\pi/2,\theta+\pi]}$. Theorem 4.6 of [30] then gives, with $\operatorname{Det}_\theta(D)=\exp[-\zeta_\theta'(0,D)]$,
    $$
    \operatorname{Det}_\theta(D)=
    \exp\!\left[-\frac12\zeta'_{2\theta}(0,D^2)\right]
    \exp\!\left[-i\pi\left(\eta(D)-\frac12\zeta_{2\theta}(0,D^2)\right)\right].
    $$
    For self-adjoint $D$ this yields $\operatorname{Ph}(\operatorname{Det}_\theta D)\equiv-\pi(\eta(D)-\tfrac12\zeta_{2\theta}(0,D^2))\pmod{2\pi}$ [30, §4.8]. Without that reality hypothesis, the factorisation remains but $\eta(D)$ and the other zeta quantities need not be real, so “phase” must not be read as an ordinary real-phase statement or as an arbitrary-angle formula.

    Finally, Abanov–Braverman consider an injective elliptic differential operator with self-adjoint leading symbol on a **closed odd-dimensional manifold**, with spectrum symmetric about the imaginary axis: $\rho e^{i\alpha}$ and $\rho e^{-i(\pi+\alpha)}$ occur with the same multiplicity. For $\theta\in(\pi/2,\pi)$ with no eigenvalues in $L_{(\pi/2,\theta]}$ or $L_{(-\pi/2,\theta-\pi]}$, Theorem 3.2 of [31] gives $\operatorname{Im}\zeta_\theta'(0,D)=-\pi m_+$; hence $\operatorname{Det}_\theta D$ is real with sign $(-1)^{m_+}$. Their stability and topological-invariance conclusions require the corresponding preserved spectral symmetry and deformation hypotheses. This does not make an arbitrary finite or non-self-adjoint determinant real, and it does not identify the eta invariant with E8's finite selected trace-log; the relationship to Proposition 20 is the integer-wrap analogy only.

    **Evidence scope:** the three literature statements are `[C]`, not new `[T]` or `[N]` results. No numerical reproduction of the infinite-dimensional results or Lean declaration is claimed; a finite branch-algebra check does not reproduce the elliptic theorems. Theorem 13's finite-rank selected trace does not construct the elliptic eta regularisation and does not make $P_+-P_-$, a full resolvent, or an unregularised asymmetry operator trace class.

Two cautions carried from the appendix audit. The rotation gate's own verdict string contradicts its computed counts (31/31/32), and the inertia sentence "unchanged at every rotation" is approximately, not exactly, true: at $a=0.40$ the Hermitised inertia is $(54,0,6)$ — six zero directions and zero negatives — while the pairing inertia becomes $(28,32,0)$. Both are in the 62-page deposit only, and neither is used in Edition 8.
'''
s = s.replace(anchorR, appCD + anchorR, 1)

# ---------------------------------------------------------------- references
anchor_cc = "**Companion context.** *Light Keeps the Ledger*"
assert anchor_cc in s
newrefs = ("27.  J. N. Beasley, *What the Neutrino State Must Keep: Hidden Angular Structure, the Flux–Shear Link and the Threshold for Primordial Black Hole Formation*, v10 (13 November 2026), Zenodo record 24210039. [Record](https://zenodo.org/records/24210039)\n"
           "28.  J. N. Beasley, *neutrinos-leave-lean* (Lean 4 development, 87 theorems, commit 9cd71fa, 13 November 2026), github.com/dicipler-pixel/neutrinos-leave-lean.\n\n"
           "29. M. Capoferri and D. Vassiliev, *A microlocal pathway to spectral asymmetry: curl and the eta invariant*, arXiv:2502.18307v2 (2025), Theorem 2.1 and Remark 2.6. [Paper](https://arxiv.org/abs/2502.18307v2).\n"
           "30. M. Braverman and T. Kappeler, *Refined analytic torsion*, Journal of Differential Geometry **78** (2008), 193–267, Definitions 3.3–3.4 and 4.2–4.3, Theorem 4.6, and §4.8; regularity at zero and Agmon-angle independence are attributed there to Gilkey. [DOI](https://doi.org/10.4310/jdg/1203000267), [preprint](https://arxiv.org/abs/math/0505537v2).\n"
           "31. A. G. Abanov and M. Braverman, *Topological calculation of the phase of the determinant of a non self-adjoint elliptic operator*, Communications in Mathematical Physics **259** (2005), 287–305, Theorem 3.2 and §§3.5, 3.7. [DOI](https://doi.org/10.1007/s00220-005-1394-6), [preprint](https://arxiv.org/abs/math-ph/0401037v2).\n\n")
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

old11 = 'For this revision, existing workflow evidence was retrieved and checked against the source; no new local Lean build is claimed. The 133 standard-library exact-rational cases were rerun successfully. Numerical and symbolic gate outcomes are reported separately in §21, including predictions that failed despite successful program execution. No formal count certifies a spacetime identification, a thermal state, an area law, or an Einstein–MOND field equation.'
new11 = 'For this revision, existing workflow evidence was retrieved and checked against the source. On 22 December 2026 an independent repair-review run compiled the exact original `Gravity.lean` and `GravityOverlap.lean` hashes above, together with the two Proposition 19 declarations, using installed Lean 4.35.0. All 32 `#print axioms` reports used only `propext`, `Classical.choice` and `Quot.sound`; targeted fresh `leanchecker` runs passed for `Gravity`, `GravityOverlap` and `Paper.Gram`, and all four original false controls were rejected while their negations compiled. A separate explicit $2\\times2$ selected-resolvent regression also compiled and passed `leanchecker`. Two further statement-level supplements are added in this closeout: `GravityRoundTrip.lean` proves repaired Proposition 4 with explicit $m\\ne n$ (three main declarations plus five positive controls), and `R37.lean`/`R37Sharp.lean` prove the forward kept-population speed limit with exact Frobenius-energy normalization and an exact two-level saturation witness (20 declarations). All these declarations use only standard axioms and the corresponding modules pass targeted `leanchecker` under Lean 4.35.0. Statement-level coverage is therefore R4, R8, R9, R21 and R37 (5/38). A new independent finite-dimensional R13 component package proves arbitrary-dimension idempotent rank/trace continuation, resolvent/contour continuity and Lipschitz bounds, finite selected-record continuity and the identity $L_1=\\operatorname{Tr}(P^2)$, with $L_1=\\operatorname{Tr}P=\\operatorname{rank}P$ when the contour candidate is idempotent, and the first derivative $R\\,D\\,R$. Its 41 declarations use only standard axioms and all six modules pass `leanchecker` under Lean 4.35.0. Its Riesz idempotence is not derived from closed-contour Cauchy calculus there, and full $C^r$/analytic inheritance, finite full-trace equivalence and infinite-dimensional selected-trace continuation are not formalized; therefore Theorem 13 remains unformalized as a whole. The pinned 4.33.0 workflow was not rerun locally. The separate Lean-only review dated 18 October 2026 (`Gravity_Lean_Codex_Review_20261018.zip`) reports warning-as-error source checks and a build, an independent `leanchecker` replay, an exact 30-name inventory, an axiom union restricted to `Classical.choice`, `Quot.sound` and `propext`, four mathematical false-control rejections and eight verifier regression tests. It uses the same `GravityOverlap.lean` hash and a `Gravity.lean` that removes five warning causes with all theorem statements and hypotheses unchanged. Its included logs were read for this edition; that warning-cleaned `Gravity.lean` variant was not independently rebuilt here and that review did not rerun the numerical gates. The 133 standard-library exact-rational cases were rerun successfully. Numerical and symbolic gate outcomes are reported separately in §21, including predictions that failed despite successful program execution. No formal count certifies a spacetime identification, a thermal state, an area law, or an Einstein–MOND field equation.'
assert old11 in s
s = s.replace(old11, new11, 1)

old21 = 'Formal evidence has a different provenance: §11 records the exact GitHub source and historical successful workflow. The source hashes, toolchain, resolved dependencies, axiom reports and independent kernel-check outcome were inspected, but no new local Lean compiler run was performed. Fresh Python checks do not substitute for that compiler. Neither kind of finite verification establishes the gravitational interpretation.'
new21 = 'Formal evidence has a different provenance: §11 records the exact GitHub source and historical successful workflow. The source hashes, toolchain, resolved dependencies, axiom reports and independent kernel-check outcome were inspected. The 22 December 2026 repair review then performed the fresh local Lean 4.35.0 compilation, 32-declaration axiom audit, targeted `leanchecker` runs and false-control checks itemized in §11; this did not reproduce the pinned 4.33.0 workflow. A Lean-only review dated 18 October 2026 reports a local Lean 4.33.0 run on the same `GravityOverlap.lean` hash and on a `Gravity.lean` whose theorem statements and hypotheses are unchanged; its included logs were read but that warning-cleaned variant was not rebuilt here. Fresh Python checks address separate numerical claims and do not substitute for Lean checking. Neither kind of finite verification establishes the gravitational interpretation.'
assert old21 in s
s = s.replace(old21, new21, 1)

# ----------------------------- open-minor inherited statement repairs
inherited_statement_repairs = [
    ('**Proposition 4 (Hermitian round trip) \\[T\\].** For a Hermitian generator with distinct real eigenvalues and a self-adjoint probe $V$,', '**Proposition 4 (Hermitian round trip) \\[T\\].** For a Hermitian generator with distinct real eigenvalues and a self-adjoint probe $V$, let $|m\\rangle,|n\\rangle$ be eigenvectors with $m\\ne n$ (equivalently here, $\\lambda_m\\ne\\lambda_n$).', 'M1 / Proposition 4 off-diagonal quantifier'),
    ('Its nineteen seeded instances place the blocks’ walls at different dial values', 'Its nineteen wall-bearing instances among twenty seeds place the blocks’ walls at different dial values', 'I-07 / wall-bearing subset'),
    ('A minimal example has $H_0=\\operatorname{diag}(a,b)$ and Hermitian off-diagonal probe', 'A minimal example with $a\\ne b$ has $H_0=\\operatorname{diag}(a,b)$ and Hermitian off-diagonal probe', 'M1 downstream / nondegenerate two-level example'),
    ('An independent constant-curvature check has eigenvalues', 'An independent constant-sectional-curvature check has eigenvalues', 'I-M9-02 / constant sectional curvature'),
]
for old, new, label in inherited_statement_repairs:
    assert s.count(old) == 1, (label, s.count(old))
    s = s.replace(old, new, 1)

# ------------------------------------ asymptotic / clock-shift repairs (22 Dec 2026)
old_deep = r"""A deep law $f(a)\sim a/a_0$ instead gives $a\sim\sqrt{GMa_0}/r$ and $v^4=GMa_0$ for a circular orbit outside a compact baryonic source."""
new_deep = r"""A deep law $f(a)\sim a/a_0$ as $a\downarrow0$ instead gives $a\sim\sqrt{GMa_0}/r$ and $v^4/(GMa_0)\to1$ as $r\to\infty$ for circular orbits outside a compact baryonic source. The exact equality $v^4=GMa_0$ follows from the separately imposed exact law $f(a)=a/a_0$."""
assert old_deep in s
s = s.replace(old_deep, new_deep, 1)

old_clock = r"""For the clock-shift convention satisfying $UV=e^{2\pi i/d}VU$, with $d\ge3$, $R=e^{2\pi i/d}I$, $w=1$, and

$$
\delta=\frac{\|R-I\|_F^2}{d}=4\sin^2(\pi/d)\longrightarrow0.
$$"""
new_clock = r"""For the irreducible $d\times d$ clock-shift pair $U,V$ satisfying $UV=e^{2\pi i/d}VU$, with $d\ge3$, $R=e^{2\pi i/d}I_d$, $w=1$, and

$$
\delta_d:=\frac{\|R-I_d\|_F^2}{d}=4\sin^2(\pi/d)\longrightarrow0\qquad(d\to\infty).
$$"""
assert old_clock in s
s = s.replace(old_clock, new_clock, 1)

old_wrap = r"""For a general such unitary $R$, let $b=\min_j|\lambda_j+1|$. Since $|\lambda-1|^2+|\lambda+1|^2=4$ on the unit circle, averaging gives $\delta+b^2\le4$, with equality for a scalar relator."""
new_wrap = r"""For a general such $n\times n$ unitary $R$, set $\delta_n=\|R-I_n\|_F^2/n$ (which agrees with $\delta_d$ when $n=d$), and let $b=\min_j|\lambda_j+1|$. Since $|\lambda-1|^2+|\lambda+1|^2=4$ on the unit circle, averaging gives $\delta_n+b^2\le4$, with equality for a scalar relator."""
assert old_wrap in s
s = s.replace(old_wrap, new_wrap, 1)

# --------------------------------------------- Proposition 30 branch and inverse scope
old30 = r"""**Proposition 30 (uniform operator scale is invisible to projector geometry) \[T\].** Let $\alpha>0$ be constant over the parameter patch and let $K(q)$ have a fixed selected cluster and analytic logarithm. Under $K\mapsto\alpha K$ and the corresponding rescaling of its contour,

$$
P_{\alpha C}(\alpha K)=P_C(K),\quad
g^P_{ij}(\alpha K)=g^P_{ij}(K),\quad
Z_{\alpha C}(\alpha K)=Z_C(K)+k\log\alpha .
\qquad\text{(32)}
$$

For a fixed source insertion $B$, its derivative in (27) scales as $\alpha^{-1}$. **Proof.** The change of integration variable $z=\alpha w$ in the Riesz formula gives the first identity. Tangent derivatives are identical; functional calculus gives $\log(\alpha K)=\log K+(\log\alpha)I$ on the selected branch. Equation (27) and $(\alpha K)^{-1}=\alpha^{-1}K^{-1}$ give the final statement. $\square$"""
new30 = r"""**Proposition 30 (uniform operator scale is invisible to projector geometry) \[T\].** Let $\alpha>0$ be constant over the parameter patch and let $K(q)$ have a fixed rank-$k$ selected cluster separated by a contour $C$, with an analytic logarithm $L$ on a neighborhood $\Omega$ of $C$ and its interior. For the scaled record, use the **transported logarithm branch**
$$
L_\alpha(z)=L(z/\alpha)+\log\alpha,\qquad z\in\alpha\Omega,
$$
rather than choosing a new branch independently. Under $K\mapsto\alpha K$ and the corresponding rescaling of its contour,

$$
P_{\alpha C}(\alpha K)=P_C(K),\quad
g^P_{ij}(\alpha K)=g^P_{ij}(K),\quad
Z_{\alpha C}(\alpha K)=Z_C(K)+k\log\alpha .
\qquad\text{(32)}
$$

For a fixed source insertion $B$, if $K(q)$ is also invertible, so that Theorem 26 applies, its derivative in (27) scales as $\alpha^{-1}$. **Proof.** The change of integration variable $z=\alpha w$ in the Riesz formula gives the first identity. Since $\alpha$ is constant on the parameter patch, tangent derivatives are identical, giving the second. For the third, put $R(w)=(wI-K)^{-1}$. Then $L_\alpha(\alpha w)=L(w)+\log\alpha$ and the same change of variable give
$$
Z_{\alpha C}(\alpha K)
=\frac1{2\pi i}\oint_C\bigl(L(w)+\log\alpha\bigr)\operatorname{Tr}R(w)\,dw
=Z_C(K)+(\log\alpha)\operatorname{Tr}P_C(K)
=Z_C(K)+k\log\alpha .
$$
Finally, under the additional invertibility hypothesis, Equation (27), the first identity, and $(\alpha K)^{-1}=\alpha^{-1}K^{-1}$ give $\operatorname{Tr}(BP_{\alpha C}(\alpha K)(\alpha K)^{-1})=\alpha^{-1}\operatorname{Tr}(BP_C(K)K^{-1})$. $\square$"""
assert s.count(old30) == 1
s = s.replace(old30, new30, 1)

# ---------------------------------------- citation/provenance repairs (open parts)
citation_repairs = [
    ('The elemental thin-film work supplies a material warning:', 'The elemental thin-film work in *VOTKP: The Vector of Traits Kept under Peeling* \\[10\\] supplies a material warning:'),
    ('10. T. Ozawa and H. Schomerus, *Geometric contribution to adiabatic amplification in non-Hermitian systems*, Physical Review Research **7**, 013173 (2025). [DOI](https://doi.org/10.1103/PhysRevResearch.7.013173).', '10. J. N. Beasley, *VOTKP: The Vector of Traits Kept under Peeling*, version 2.9 (13 October 2026), §§6.4 and 9. [Record](https://zenodo.org/records/23340757).'),
    ('*Light Keeps the Ledger* studies spectral subspaces, boundary responses, and energy- or transition-resolved measurements;', '*Light Keeps the Ledger* \\[18\\] studies spectral subspaces, boundary responses, and energy- or transition-resolved measurements;'),
    ('This corrects the broader limitation stated in the August IQGT source;', 'This corrects the broader limitation stated in the August IQGT source \\[19\\];'),
    ('*Spectral Stress* supplies a second control:', '*Spectral Stress* \\[22\\] supplies a second control:'),
    ('*What Transport Keeps* separates subspace survival, distinguishability by a pairing, and response to a specified instrument.', '*What Transport Keeps* \\[20\\] separates subspace survival, distinguishability by a pairing, and response to a specified instrument.'),
    ('*Non-Normality Is Connection Energy* shows an exact graph identity relating a nonnormal commutator norm to transported local blocks;', '*Non-Normality Is Connection Energy* \\[23\\] shows an exact graph identity relating a nonnormal commutator norm to transported local blocks;'),
    ('*The Offset Belongs to the Boundary* v31 provides a more exact neighboring logarithm.', '*The Offset Belongs to the Boundary* v31 \\[21\\] provides a more exact neighboring logarithm.'),
    ('Bianconi’s 2026 thermodynamic follow-up studies entropy and effective dark energy', 'Bianconi’s 2026 thermodynamic follow-up \\[24\\] studies entropy and effective dark energy'),
]
for old_citation, new_citation in citation_repairs:
    assert s.count(old_citation) == 1, old_citation
    s = s.replace(old_citation, new_citation, 1)

# ---------------------------------------------------------------- N1 / M6-01 complete seeded-probe protocol
# Apply after the preceding Edition 8 repairs and before the final Unicode cleanup.
old_n1_target = r"""The archived targeted calculation at $\kappa-\kappa_*=0.01$ and step $10^{-3}$ gives excess about $2.2197\times10^{-10}$, close to its quadratic prediction $2.2191\times10^{-10}$."""

new_n1_target = r"""The archived targeted calculation at $\kappa-\kappa_*=0.01$ and step $10^{-3}$ uses the oriented soft-direction protocol specified in §7.1 and gives excess about $2.2197\times10^{-10}$, close to its quadratic prediction $2.2191\times10^{-10}$. The orientation is part of that finite-step protocol; reversing it is a different displacement, not a floating-point effect."""

n1_section_anchor = r"""

## 7.2 An explicit moving projector and moving spectrum"""

n1_section_insert = r"""The numerical instance is fixed by the following draw protocol. Initialize `rng = numpy.random.default_rng(20260820)` (PCG64; the fresh check used NumPy 2.5.3). A complex draw $X$ consumes `rng.normal(size=(6,6))` for its real part and then a second independent $6\times6$ standard-normal array for its imaginary part. Consume six draws $X_1,\ldots,X_6$ without resetting the generator: set $B_1=(X_1+X_1^\dagger)/2$ and $B_2=(X_2+X_2^\dagger)/2$, discard $X_3$ and $X_4$, and set $S_1=(X_5-X_5^\dagger)/2$ and $S_2=(X_6-X_6^\dagger)/2$. The two discarded draws are essential to the subsequent stream. The recovered Gram matrices are

$$
G_H=\begin{pmatrix}
0.008868895201271149&0.005092833342556827\\
0.005092833342556827&0.019628284952858496
\end{pmatrix}.
$$

$$
G_A=\begin{pmatrix}
0.013927474249431165&-0.005215124875411160\\
-0.005215124875411160&0.011644770714448228
\end{pmatrix}.
$$

Both are positive definite. Writing $q=\kappa^2$, the roots of $\det(G_H-qG_A)=0$ in increasing order are $q_1\approx0.393289216671066$ and $q_2\approx2.79053942883442$; the first wall is $\kappa_*=\sqrt{q_1}=0.6271277514757786$, and the second positive wall is $\sqrt{q_2}\approx1.670490774842657$. Thus the analytic-wall witness can be checked directly from the printed Gram matrices, independently of RNG last bits. These numerical values do **not** follow from the adjoint hypotheses alone: $B_1=B_2=S_1=S_2=0$ satisfies them but gives $G_H=G_A=0$ and no isolated generalized-eigenvalue wall. This input convention leaves Proposition 15 unchanged.

For the finite-difference step gate, put $\theta_j=2\pi j/512$ and $z_j=2.5+1.2e^{i\theta_j}$, and approximate the selected Riesz projector by

$$
P_{512}(H)=\frac1{512}\sum_{j=0}^{511}1.2e^{i\theta_j}(z_jI-H)^{-1}.
$$

For each $h\in\{10^{-3},10^{-4},10^{-5},10^{-6}\}$, set $V_i(\kappa)=B_i+\kappa S_i$ and

$$
D_{i,h}(\kappa)=\frac{P_{512}(D_0+hV_i(\kappa))-P_{512}(D_0-hV_i(\kappa))}{2h},
\qquad g^h_{ij}=\frac12\operatorname{Re}\operatorname{Tr}(D_{i,h}D_{j,h}).
$$

Locate the first root $\kappa_h$ of $\det g^h$ by 40 bisection iterations on $[0.6,0.8]$, retaining the sign-changing subinterval. Evaluate $\det g^h$ at $\kappa_h\pm10^{-2}$, and evaluate $4\det g^h-\omega_h^2$ at $\kappa_h-10^{-2}$, where $\omega_h=\operatorname{Re}\{-i\operatorname{Tr}(P_{512}(D_0)[D_{1,h},D_{2,h}])\}$. This is the protocol whose wall spread is reported as $1.21\times10^{-9}$, with the stated signs stable; the fresh independent implementation gives $1.209445876782\times10^{-9}$. The count and trace-log use the same nodes and the principal logarithm at the unchanged matrix $D_0$. The original `GEOWALL-LEDGER-02` wall location used $h=10^{-5}$, the coarse dial grid $\{0,0.2,0.4,0.6,0.8,1.0,1.4,2.0\}$, and 45 bisections on the first sign-changing bracket $[0.6,0.8]$; the convergence gate above instead uses 40 bisections.

The targeted excess quoted in §4 uses $\kappa=\kappa_*+0.01$, the least eigenvalue $\lambda_-\approx-2.21907789658154\times10^{-4}$ of $g(\kappa)=G_H-\kappa^2G_A$, and its unit eigenvector $u$ **oriented with $u_1<0$**. Numerically,

$$
u\approx(-0.9026683699581726,\ 0.43033686093228846)^{\mathsf T},\qquad
V=u_1V_1(\kappa)+u_2V_2(\kappa),\qquad h=10^{-3}.
$$

Let $P_h$ be the Riesz projector of $D_0+hV$ for the eigenvalues inside the same circle, and use the exact $P_0=\operatorname{diag}(1,1,0,0,0,0)$. The archived calculation constructs $P_h$ from right eigenvectors and obtains $\operatorname{Re}\operatorname{Tr}(P_0P_h)-2\approx2.2197\times10^{-10}$, while $-\lambda_-h^2\approx2.2191\times10^{-10}$. A fresh 512-node contour calculation and a 60-digit check agree at that printed precision. Reversing $u$ gives the different one-sided value approximately $2.2184\times10^{-10}$, so the sign convention is required for unrounded reproduction."""

assert old_n1_target in s
s = s.replace(old_n1_target, new_n1_target, 1)
assert n1_section_anchor in s
s = s.replace(n1_section_anchor, "\n\n" + n1_section_insert + n1_section_anchor, 1)


# --------------------------------------------- closeout: M2-I1 and N2 protocols
old_m2_i1 = r"""The reproduced restriction has inertia $(96,98,0)$ at the reported reciprocal operating point, with nearby rows $(97,97,0)$ or $(96,97,1)$. These are useful ansatz-specific measurements, not a contradiction of Theorem 6. The Hermitian control uses its own 97 directions and returns $(48,0,49)$. Replacing $Y$ with $X^\dagger$ creates a Gram control and removes negative directions, but changes the form; it does not show that non-self-adjointness of $P$ alone caused every negative eigenvalue."""
new_m2_i1 = r"""The reproduced restriction has inertia $(96,98,0)$ at $(V_0,s,a)=(1.40,0.50,0)$ in D3 (the 62-page deposit 22088625), Appendices W–X (`INERTIA-05`); examples of the nearby rows are $(97,97,0)$ at $(1.40,0.50,0.40)$ and $(96,97,1)$ at $(1.40,0.60,0.40)$. For each numerical inertia in this paragraph, let $\lambda_j$ be the eigenvalues of the symmetrized restricted Gram matrix on a $d$-direction restriction, put $\Lambda=\max_j|\lambda_j|$ and $\tau=10^{-10}\Lambda$, and count $\lambda_j>\tau$ as positive, $\lambda_j<-\tau$ as negative, and every remaining eigenvalue as zero, so $n_0=d-n_+-n_-$. These zero entries are threshold classifications, not assertions of exact algebraic nullity. These are useful ansatz-specific measurements, not a contradiction of Theorem 6. The Hermitian control uses its own 97 directions and the same relative-zero convention and returns $(48,0,49)$. Replacing $Y$ with $X^\dagger$ creates a Gram control and removes negative directions, but changes the form; it does not show that non-self-adjointness of $P$ alone caused every negative eigenvalue."""
assert old_m2_i1 in s
s = s.replace(old_m2_i1, new_m2_i1, 1)

n2_protocol = r"""For comparison, the locally identified matching Edition 6 checker is `checks/edition6_probe_checks.py`, whose archived `requirements.txt` pins `numpy==2.3.5`. That checker uses the following deterministic protocol: initialize `numpy.random.default_rng(20260924)`; draw `raw = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))`, compute `U, _ = np.linalg.qr(raw)`, and set $K=U\operatorname{diag}(2,3,8)U^\dagger$. Let $P$ be the orthogonal projector onto the first two columns of $U$ and $A=PK^{-1}$, then draw `b = rng.normal(size=3) + 1j * rng.normal(size=3)`; this is one deterministic source, not an ensemble average. With $Z_2(K)=\log\lambda_1(K)+\log\lambda_2(K)$, computed by `np.linalg.eigvalsh` in increasing order and requiring $\lambda_2<\lambda_3$, and $B=bb^\dagger$, evaluate the central difference $(Z_2(K+hB)-Z_2(K-hB))/(2h)$ at $h=10^{-5}$ and compare it with $b^\dagger Ab$ using `np.isclose` with `atol=rtol=2e-8`. No contour is used by this checker. Reconstruct $\widehat A$ from the $e_i,e_i+e_j,e_i+ie_j$ formulas in (29), report $\|\widehat A-A\|_F$, and recover support using eigenvalues above $10^{-9}$; both tomography and support errors must be below $10^{-12}$. The checker also requires $\lambda_{\min}(A)>-10^{-12}$ and, for the silent direction given by the third column of $U$, probe magnitude below $10^{-12}$. The October runtime log and an independent record of its exact protocol are unavailable in the local corpus. The local evidence therefore does not establish that the October run used this exact protocol. The two residuals in the table remain quoted historical outputs, not fresh Edition 8 computations or platform-independent targets. The tolerance-based identities are the reproducible gates; exact floating-point last digits can vary with the numerical library and implementation."""
n2_anchor = 'The added control uses the exact positive matrix'
assert n2_anchor in s
s = s.replace(n2_anchor, n2_protocol + "\n\n" + n2_anchor, 1)



# ---------------------------------------------------------------- N3 finite-difference sensitivity
# Apply before the final Unicode cleanup; independent of the N1 insertion at §7.2.
old_n3 = r"""The new script uses this formula instead of finite differences. The first generalized-eigenvalue wall is $\kappa_*=0.6271277514757786$, agreeing with the supplied finite-difference value. The supplied step-size gate changes $h$ from $10^{-3}$ to $10^{-6}$ and reports wall spread $1.21\times10^{-9}$, with signs stable. The count residual is about $4.4\times10^{-16}$ and trace-log residual about $6.7\times10^{-16}$; these are quadrature checks at the same fixed matrix."""

new_n3 = r"""The new script uses Proposition 15's exact entry formula instead of finite differences. The first generalized-eigenvalue wall is $\kappa_*=0.6271277514757786$, agreeing with the supplied finite-difference value; this analytic generalized-eigenvalue value, not a finite-difference root, is the wall used below.

The legacy `FD-CONVERGE-01` diagnostic uses the same seeded probes, 512 trapezoid nodes on $z=2.5+1.2e^{i\theta}$, central differences with $h\in\{10^{-3},10^{-4},10^{-5},10^{-6}\}$, and 40 determinant-sign bisections on $[0.6,0.8]$. Its substantive gates are wall spread below $10^{-6}$ (C1), determinant relative spreads below $1\%$ with stable signs at $\kappa_h\pm10^{-2}$ (C2), and a stable sign of $4\det g^h-\omega_h^2$ at $\kappa_h-10^{-2}$ (C3, positive in this run). The exact floating-point spread is **not** an implementation-independent constant. The signed offsets from the analytic wall are

| $h$ | right-eigenvector projectors | 512-node contour projectors |
|---:|---:|---:|
| $10^{-3}$ | $+1.2089587109\times10^{-9}$ | $+1.2095042745\times10^{-9}$ |
| $10^{-4}$ | $-6.6924243924\times10^{-13}$ | $+1.2063683386\times10^{-11}$ |
| $10^{-5}$ | $-4.7235326761\times10^{-11}$ | $+5.8397731095\times10^{-14}$ |
| $10^{-6}$ | $-5.3054083349\times10^{-10}$ | $+5.8397731095\times10^{-14}$ |

Thus the retained right-eigenvector implementation reports spread $1.7394995444\times10^{-9}$, whereas the contour protocol reports $1.2094458768\times10^{-9}$ (rounded in the earlier text to $1.21\times10^{-9}$). Both meet C1/C2; the contour run also meets C3. The discrepancy is at the roundoff-amplified small steps and is not a disagreement about the analytic wall.

A separate non-subtractive check makes the truncation and roundoff roles explicit. At the diagonal base write $P_i(t)=\sum_{r\ge0}t^rC_{i,r}$, so that the central-difference tangent is $D_{i,h}=C_{i,1}+h^2C_{i,3}+h^4C_{i,5}+\cdots$. The checker evaluates the higher coefficients from diagonal resolvents with 64-significand-bit arithmetic, substitutes Proposition 15's exact formula for $C_{i,1}$, truncates at $C_{i,11}$ with 1024 nodes, and evaluates scalar roots with 80-digit arithmetic. It obtains wall spread $1.2094872369\times10^{-9}$; the four values of $(\kappa_h-\kappa_*)/h^2$ have relative scatter below $5.0\times10^{-6}$ about their median, confirming the expected $O(h^2)$ wall error. Repeating with 512/2048 nodes and truncation at $C_{i,9}$ passes the predeclared $2\times10^{-17}$ wall-stability and $2\times10^{-5}$ relative-offset gates. These digits are numerical witnesses under stated tolerances, not certified last-digit intervals or new physical constants. [N]

The archived contour implementation reports count residual about $4.4\times10^{-16}$ and trace-log residual about $6.7\times10^{-16}$ at the unchanged matrix $D_0$. These are implementation-specific quadrature floors, not universal targets; fresh summation orders can return different roundoff floors."""

assert old_n3 in s
s = s.replace(old_n3, new_n3, 1)


s = s.replace('\u21d2', r'$\Rightarrow$')
s = s.replace(r'\Gamma_{\rm all}', r'\Gamma_{\mathrm{all}}')
# ---------------------- I5/I6/I8/I9 provenance repair (22 December 2026)
PROVENANCE_REPLACEMENTS = [
    ('I5-filament', 'The current filament revision supplies a complementary example: its fixed invariant subspace can carry Jordan/transient structure while its orthogonal range projector is constant and its projector metric vanishes. These controls delimit the proposed map from spectra and subspaces to geometry; they do not undermine the finite wall theorem proved here.', 'The governing Filament source, **revision 4 (record 22959175)**, supplies a complementary example: its fixed invariant subspace can carry Jordan/transient structure while its orthogonal range projector is constant and its projector metric vanishes. These controls delimit the proposed map from spectra and subspaces to geometry; they do not undermine the finite wall theorem proved here. Revision 5 (record 25219250) is a later metadata record, not a source whose content is transferred here.'),
    ('I6-source-recovery', 'The four deposits in gravity concept DOI [10.5281/zenodo.22023237](https://doi.org/10.5281/zenodo.22023237) form one publication lineage. The attached manuscript label is not the Zenodo deposit number. All four deposited papers and every gravity attachment were recovered for this revision, with published file checksums verified.', 'The four deposits in gravity concept DOI [10.5281/zenodo.22023237](https://doi.org/10.5281/zenodo.22023237) form one publication lineage. The attached manuscript label is not the Zenodo deposit number. For **Edition 7 (4 October 2026)**, all four deposited papers and every gravity attachment were recovered and matched to published file checksums; that recovery is historical input to Edition 8. The 17–18 December 2026 census rechecked the four-record chain and attachment metadata and independently rehashed and repaginated D3 and D4.'),
    ('I8-dated-reconciled-inventory', 'The wider live creator inventory contains **29 families, 60 deposited versions and 119 attachments**. Those are metadata-coverage counts. The removed *Compound eye tool* record survives in DataCite but its Zenodo endpoints return HTTP 410; it is excluded from those live counts. The inventory is tied to the retrieved author identity and registered version relationships, not a guarantee against unknown spellings or private drafts. Full content comparison in this revision covers all four gravity deposits and selected current companion passages. It does not claim a fresh proof audit of every version of every companion.', 'The **4 October 2026 Edition 7 inventory** contains **29 family/version chains, 60 deposited records and 119 attachments**. Its full map lists every record oldest first under each chain; a 22 December 2026 metadata replay confirms 29 distinct concept IDs and 119 files across those 60 records. A separate ORCID latest-version query, recorded on 17–18 December and replayed on 22 December, returns **43 records**: all 29 October chains remain, **14 later chains** were added, and **eight** October chains have newer latest records. Thus 43 is a December latest-record count, not a contradiction of the October 29-chain count or a new total of deposited records or attachments. The October retrieval used creator name “Beasley, Jeromie”, reconciled with DataCite version relationships, and excluded the removed *Compound eye tool* record 22674829 (retained in DataCite while its Zenodo endpoints returned HTTP 410). Unknown spellings and private drafts remain outside both inventories. Edition 7’s content comparison covered all four gravity deposits and selected companion passages; neither inventory claims a fresh proof audit of every version of every companion.'),
    ('I5-table-header', '  Current source                                                                                                               Active contribution to this paper                                                                                        Boundary of transfer', '  Governing cited version (status checked 22 December 2026)                                                                    Active contribution to this paper                                                                                        Boundary of transfer'),
    ('I5-I9-table-afterword', 'The complete family/version map, original metadata, exact download hashes and claim-level audits accompany the paper. Unrelated combinatorial and historical-comparison families are retained in that inventory, not imported as gravitational theorems.', 'All rows above are governing cited versions, not necessarily latest records. The later records relevant to transferred passages are **IQGT 23351266**, **Connection Energy 23787997 (v15)**, **Horizon 23493466 (v10)** and **Filament 25219250 (revision 5, modified 17 December)**. Edition 8 did not re-audit every transferred passage against those later versions; the older cited passages retain the scope stated here.\n\nThe October comparison’s complete family/version map, original metadata, exact download hashes and claim-level audits belong to the separate private research corpus described in §21; they are not all members of the nine-entry Edition 8 source ZIP. Unrelated combinatorial and historical-comparison families are retained in that October inventory, not imported as gravitational theorems.'),
    ('I6-october-table-intro', 'The Edition 6 archive’s 59 manifest entries were checked and matched. Its original programs were left unchanged; execution used a separate working copy. All **19 supplied programs** rerun for this revision completed: fifteen historical gates and four newer checkers. Scientific outcome is read from each program, not inferred from its zero exit code.', 'The following table is **carried forward from Edition 7**, not a fresh Edition 8 rerun. For Edition 7, the Edition 6 archive’s 59 manifest entries were checked and matched. Its original programs were left unchanged; execution used a separate working copy. All **19 supplied programs** rerun for that revision completed: fifteen historical gates and four newer checkers. Scientific outcome was read from each program, not inferred from its zero exit code.'),
    ('I6-october-table-header', '  Check group                        Fresh result on 4 October 2026                                                             Meaning', '  Check group                        Edition 7 rerun result, 4 October 2026 (carried forward)                                   Meaning'),
    ('I6-two-check-dates', 'The added control uses the exact positive matrix $K=\\left(\\begin{smallmatrix}2&1\\\\1&3\\end{smallmatrix}\\right)$.', 'Edition 8’s two additions have different provenance. The §23 bridge output `results/edition8/check_bridge.out` was archived on **17 December 2026**. The corrected §8.1 exponent-repair output `independent_exponent.out`, archived in `results/clock-repair/` on **25 November 2026**, predates Edition 8’s incorporation of that repair. The 21 December errata gate reran both scripts with byte-identical outputs. These dated checks do not redate or replace the inherited October table.\n\nThe added control uses the exact positive matrix $K=\\left(\\begin{smallmatrix}2&1\\\\1&3\\end{smallmatrix}\\right)$.'),
    ('I9-private-corpus-versus-zip', 'The private source package retains the four original gravity deposits, current companion sources used here, recovered proof snapshots, raw inventory, detailed audits, fresh logs, and reproducible manuscript source. The historical and current results are kept distinguishable throughout.', 'Edition 7’s phrase **private source package** refers to the broader research corpus assembled before the later Edition 8 supplement, not to `Gravity_Paper_Edition_8_source.zip`. The corpus is described as retaining the four original gravity deposits, governing companion sources, recovered proof snapshots, raw inventory, detailed audits, dated check logs and reproducible manuscript source; no complete manifest of that separate private corpus is supplied here. The nine-entry Edition 8 ZIP instead contains only `e8.md`, `build_edition8.py`, `check_bridge.py`, `check_bridge.out`, `fig1.png`, `fig2.png`, `EDITION-8-CHANGES.md`, `E8-ERRATA.md` and `Gravity_Paper_Edition_8_description.html`. It does not contain the D1–D4 original deposits or `independent_exponent.py` and its output. The historical and current results are kept distinguishable throughout.'),
    ('I6-conclusion-scope', 'Neither the restored formal proof nor the fresh finite checks supplies a universal $G_N$, a universal MOND scale, a lensing law, or viable unified field equations.', 'Neither the restored formal proof nor the dated finite checks supplies a universal $G_N$, a universal MOND scale, a lensing law, or viable unified field equations.'),
    ('I8-I9-appendix-B', 'The companion comparison report identifies all six deposit pairs and the current metadata mismatch. Its full 60-version inventory is metadata coverage, not a blanket validation of the author’s other papers. The source package includes Markdown, HTML build settings, complete new scripts, source snapshots, original deposited gravity files, and fresh evidence. Existing programs and published records were not edited.', 'The Edition 7 companion comparison (4 October 2026) identifies all six deposit pairs and the metadata mismatch then current. Its **60-version inventory** is the dated October snapshot reconciled in §20, not a live December total or a blanket validation of the author’s other papers. Its source-package sentence describes the separate private research corpus, including Markdown, HTML build settings, new scripts, source snapshots, original deposited gravity files and check evidence; it does not describe the later nine-entry Edition 8 source ZIP, whose exact contents and omissions are stated in §21. Existing programs and published records were not edited.'),
]
for _label, _old, _new in PROVENANCE_REPLACEMENTS:
    assert s.count(_old) == 1, (_label, s.count(_old))
    s = s.replace(_old, _new, 1)

open(out, 'w', encoding='utf-8').write(s)
print("wrote", out, len(s), "chars")
