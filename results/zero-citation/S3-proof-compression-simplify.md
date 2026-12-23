.ultramath/smxx9fwyz/m8/simplify.md

# S3 proof-compression memo

## Scope and evidence

I read the accepted `A1`, `A7`, `A9`, `A10`, `A11`, and `B12` fragments and measured all `*-proof.md` files. The longest accepted fragments by word count are A1, A9, A7, A11, and A10. At inspection time, `.ultramath/smxx9eo4p/m1` through `m8` contained no manuscript files, so these edits apply to accepted fragments and their corresponding passages when imported by ASSEMBLY; unseen assembly prose is not claimed to have been audited.

All replacements preserve the stated hypotheses and conclusions. Equation numbers refer to the named source fragment. A symbolic check confirmed A7's selected Hessian $(\sqrt5-1)/50$ and A10's constant-curvature coefficients $3R$, $17R^2/24$, and $157R^3/432$. A marker scan of accepted Markdown found no `\cite`, bibliography, DOI, arXiv, URL, or numeric-reference citation.

## Exact edit ledger

| Priority | Exact source location | Edit | What disappears | What must remain |
|---|---|---|---|---|
| 1 | A11 lines 86–250, §§3–4 | Replace Lemmas 1–3 and Theorem 2's proof by Appendix A. Keep statements and (2)–(10). | Repeated estimates, recursive incomplete-gamma bookkeeping, and prose restating substitutions. | The bijection/Jacobian in the internal $\zeta(2)$ proof, uniformity of the high-$t$ error, and exponentially small low-$t$ error. |
| 2 | A11 lines 252–260, 266–295, 299–350, 353–409 | Replace only proofs by Appendix A. | The long uniform-continuity expansion and redundant restatements. | Continuity/strict monotonicity for roots, $s\to\infty$ before the offset expansion, P5/P6 scope, and both orders of limits. |
| 3 | A10 lines 84–207, §§2–3 | Merge Lemmas 1–3 into one sector-trace lemma and fold Corollary 1 into Theorem 1 using Appendix B. Retain old labels as cross-reference aliases if needed. | Three repetitions of the $E^{ab}$ basis and a separate one-line corollary proof. | The factor $2$ in the two-form matrix, factor $4$ in its square, and explicit remainder (9). |
| 4 | A1 lines 84–106, Theorem 2 | Replace only the proof by Appendix C. | Duplicate continuity arguments for $P$ and $L_f$. | Uniform resolvent bound, estimates (13)–(14), Neumann series, and connectedness for constancy of $N$. |
| 5 | A7 lines 150–178, Theorem 3 | Replace only the proof by Appendix D. | Repetitive “for completeness” prose. | Spectral induction, orthogonal Jacobian, polar Gaussian evaluation, and determinant factor. |
| 6 | A9 lines 204–233, Theorem 8 | Replace only the proof by Appendix E. | Exact shell formula used only to get a polynomial bound, and extra tail bookkeeping. | A proved polynomial shell bound, exponential decay of $\sqrt{T(r)}$, and face-layer count $2d\ell^{d-1}$. |
| 7 | A10 lines 242–295, Theorem 3 | Compress arithmetic to: linear $1+4/4+6/6=3$; quadratic $\tfrac12(1+4/16+6/36)=17/24$; cubic $\tfrac13(1+4/64+6/216)=157/432$. | Repeated expansion prose. | $\operatorname{Ric}^2=R^2/4$, $\operatorname{Riem}^2=R^2/6$ as independent check; this is not a metric variation. |

Do **not** delete counterexamples while executing these merges: they prove independence of hypotheses, not duplicate derivations.

## Appendix A — drop-in compressed A11 analytic core

### A.1 Lemmas 1–3 and Theorem 2

**Lemma 1 (Bose factor).** Let $h(u)=u/(e^u-1)$ for $u>0$ and $h(0)=1$. Then $0<h\le1$, $h$ strictly decreases,
$$h(z)=1-\frac z2+O(z^2)\quad(z\downarrow0),\tag{2}$$
and $h(u)\le2e^{-u/2}$ for $u\ge1$.

*Proof.* Since $e^u\ge1+u$, $0<h\le1$. Also $h'=q/(e^u-1)^2$, where $q=e^u-1-ue^u$, $q(0)=0$, and $q'=-ue^u<0$; hence $h$ strictly decreases. Taking the reciprocal of $(e^z-1)/z=1+z/2+O(z^2)$ gives (2). Finally, $\sinh x\ge x$ yields $e^u-1=2e^{u/2}\sinh(u/2)\ge ue^{u/2}$, so in fact $h(u)\le e^{-u/2}$ for every $u>0$. $\square$

**Lemma 2 (Bose–zeta integral and Basel value).** For $p\ge0$,
$$C_p:=\int_0^\infty\frac{u^{p+1}}{e^u-1}\,du
=\Gamma(p+2)\zeta(p+2),\qquad C_0=\frac{\pi^2}{6},\tag{4}$$
where $\Gamma(s)=\int_0^\infty x^{s-1}e^{-x}dx$ and $\zeta(s)=\sum_{n\ge1}n^{-s}$.

*Proof.* Expand $(e^u-1)^{-1}=\sum_{n\ge1}e^{-nu}$. Nonnegative termwise integration and $x=nu$ give the first identity. For $C_0$, put $S=(0,1)^2$ and $\Delta=\{u,v>0:u+v<\pi/2\}$. On $\Delta$, define
$$x=\frac{\sin u}{\cos v},\qquad y=\frac{\sin v}{\cos u}.$$
Here $x,y<1$ because $\sin u<\cos v$ and $\sin v<\cos u$. Conversely, for $(x,y)\in S$, the unique $u,v\in(0,\pi/2)$ with
$$\cos^2u=\frac{1-x^2}{1-x^2y^2},\qquad
\cos^2v=\frac{1-y^2}{1-x^2y^2}$$
satisfy $\sin u=x\cos v$, $\sin v=y\cos u$; moreover $x<1$ gives $\sin u<\cos v$, hence $u+v<\pi/2$. Thus this is a bijection $\Delta\to S$, with
$$\frac{\partial(x,y)}{\partial(u,v)}=1-x^2y^2.$$
Nonnegative termwise integration and substitution give
$$\sum_{n\ge0}\frac1{(2n+1)^2}
=\iint_S\frac{dx\,dy}{1-x^2y^2}
=\iint_\Delta du\,dv=\frac{\pi^2}{8}.$$
Splitting $\zeta(2)$ into odd and even terms gives $\zeta(2)=\pi^2/8+\zeta(2)/4$, hence $\zeta(2)=\pi^2/6$; $\Gamma(2)=1$ completes the proof. $\square$

**Lemma 3 (cutoff tail).** If $J_p(Y)=\int_0^Y u^{p+1}/(e^u-1)\,du$, then
$$0\le C_p-J_p(Y)=O_p(Y^{p+1}e^{-Y})\quad(Y\to\infty).\tag{5}$$

*Proof.* For $u\ge Y\ge1$, $e^u-1\ge(1-e^{-1})e^u$. Take also $Y\ge2(p+1)$. Then $u^{p+1}e^{-u/2}$ is nonincreasing for $u\ge Y$, since its logarithmic derivative is $(p+1)/u-1/2$. Consequently
$$\begin{aligned}
C_p-J_p(Y)
&\le(1-e^{-1})^{-1}\int_Y^\infty u^{p+1}e^{-u}\,du\\
&\le(1-e^{-1})^{-1}Y^{p+1}e^{-Y/2}\int_Y^\infty e^{-u/2}\,du\\
&=2(1-e^{-1})^{-1}Y^{p+1}e^{-Y}.
\end{aligned}$$
$\square$

**Theorem 2.** Keep the source statement, including (6)–(10), unchanged. Replace its proof by:

*Proof.* The substitution $u=\hbar\omega/(k_BT)$ in P4 gives (6); $x=\omega/\omega_D$ gives (7). Since $0<h(x/t)<1$ for $x>0$, (7) gives $0<f_p<1$; strict decrease of $h$ gives strict increase of $f_p$ in $t$. Formula (2) is uniform for $0\le x\le1$ as $t\to\infty$, so
$$f_p(t)=(p+1)\int_0^1x^p\left(1-\frac{x}{2t}+O(x^2t^{-2})\right)dx
=1-\frac{p+1}{2(p+2)t}+O(t^{-2}),$$
which is (8). Putting $Y=1/t$ in (6) and using Lemmas 2–3 gives
$$f_p(t)=(p+1)t^{p+1}\left[C_p+O_p(t^{-(p+1)}e^{-1/t})\right]
=(p+1)C_pt^{p+1}+O_p(e^{-1/t}),$$
hence (9) and (10). $\square$

### A.2 Remaining screen proofs

**Corollary 1.** Put $F(a)=af_p(a/a_D)$. It is continuous and strictly increasing, with $F(a)\to0$ as $a\to0$ by (9) and $F(a)\to\infty$ as $a\to\infty$ by (8); hence (11) has exactly one root. If $a\ge\varepsilon$, then $a_N=F(a)\ge F(\varepsilon)$, so $a_N\to0$ forces $a\to0$. Conversely $f_p<1$ gives $a>a_N$, so $a_N\to\infty$ forces $a\to\infty$. $\square$

**Theorem 3.** With $s=a/a_D$ and $n=a_N/a_D$, Corollary 1 gives $s\to\infty$ when $n\to\infty$. Equation (8) yields
$$n=sf_0(s)=s-\frac14+O(s^{-1}),$$
so $s-n=1/4+O(s^{-1})$. Thus $a-a_N=a_D/4+o(a_D)$ and $a/a_N=s/n\to1$. The last value follows from $a_0=6a_D/\pi^2$. $\square$

**Theorem 4 and Corollary 2.** Corollary 1 gives $t=a/a_D\to0$ as $a_N/a_D\to0$. Therefore
$$\frac{a_N}{a}=f_p(t)\sim K_pt^{p+1}=K_p(a/a_D)^{p+1},$$
which is (13). Substitution of $a_N=GM/r^2$ and $v^2=ar$ gives (14). For $p=0$, $K_0=\pi^2/6$ and $a_D/K_0=a_0$, giving (16) and $v^4=(ar)^2\sim GMa_0$. Direct substitution proves the idealized exact law $f(a)=a/a_0$; universality additionally uses P5. $\square$

**Theorem 5.** For $t\le1/(2m)$, $u_1=1/(2mt)\ge1$. Positivity and monotonicity of $h$, followed by the stronger bound in Lemma 1, give
$$0<f_m(t)\le h(u_1)\le e^{-u_1/2}=e^{-1/(4mt)}\le2e^{-1/(4mt)},$$
which implies (18) and the first limit in (20). For fixed $t$, $\varphi_t(x)=h(x/t)$ is continuous on $[0,1]$, and $f_m(t)$ is the midpoint sum of $\int_0^1\varphi_t=f_0(t)$. If $\omega_t$ is its modulus of continuity, the elementary midpoint estimate gives
$$|f_m(t)-f_0(t)|\le\omega_t(1/m)\to0,$$
by uniform continuity. This proves (19); the second iterated limit is $\lim_{t\to0}f_0(t)/t=\pi^2/6$. $\square$

**Safety of the deletions.** The original minimization of $e^{u/2}/u$ is replaced by an exact hyperbolic identity; the recursion in $I_q(Y)$ by monotonicity of $u^{p+1}e^{-u/2}$; the six-line Riemann-sum estimate by the modulus estimate, whose definition is included. No asymptotic is weakened.

## Appendix B — merged A10 sector and expansion proof

Replace A10 Lemmas 1–3 by:

**Sector-trace lemma.** $\operatorname{Tr}_0A_0=\operatorname{Tr}_1A_1=\operatorname{Tr}_2A_2=R$ and $\operatorname{Tr}_0A_0^2=R^2$, $\operatorname{Tr}_1A_1^2=\operatorname{Ric}^2$, $\operatorname{Tr}_2A_2^2=\operatorname{Riem}^2$.

*Proof.* The scalar identities are immediate, and $\operatorname{Tr}_1A_1=R_\mu{}^\mu=R$, $\operatorname{Tr}_1A_1^2=R_\mu{}^\nu R_\nu{}^\mu=\operatorname{Ric}^2$. In the basis $E^{ab}=\theta^a\wedge\theta^b$, $a<b$, the unhalved definition (1) gives $B_{(ab),(cd)}=2R_{ab}{}^{cd}$. Hence
$$\operatorname{Tr}_2A_2=2\sum_{a<b}R_{ab}{}^{ab}
=\sum_{a,b}R_{ab}{}^{ab}
=h^{ac}h^{bd}R_{cbad}=h^{bd}\operatorname{Ric}_{bd}=R,$$
using antisymmetry and the contraction in Definition 1. Similarly,
$$\operatorname{Tr}_2A_2^2
=4\sum_{a<b,c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}
=\sum_{a,b,c,d}R_{ab}{}^{cd}R_{cd}{}^{ab}
=R_{abcd}R^{abcd}=\operatorname{Riem}^2,$$
using pair symmetry and four equal antisymmetric contributions. $\square$

Retain after it: “Halving (1) would instead give $\operatorname{Tr}_2A_2=R/2$ and $\operatorname{Tr}_2A_2^2=\operatorname{Riem}^2/4$, so the normalization is a hypothesis, not a proof convention.”

Fold Corollary 1 into Theorem 1 by adding $Q=\mathrm{GB}+5\operatorname{Ric}^2$ and (10) to its statement. Replace both proofs by:

*Proof.* Under P3, trace $-\log(I-\beta\mathbb R)=\sum_{m\ge1}\beta^m\mathbb R^m/m$ term by term. The sector-trace lemma gives $\operatorname{Tr}_{11}\mathbb R=3R$ and $\operatorname{Tr}_{11}\mathbb R^2=Q$. For $m\ge3$, the absolute trace of the $m$th term is at most $11|\beta|^m\|\mathbb R\|^m$; summing the geometric series yields (9). Finally,
$$Q=R^2+\operatorname{Ric}^2+(\mathrm{GB}-R^2+4\operatorname{Ric}^2)
=\mathrm{GB}+5\operatorname{Ric}^2,$$
which gives (10). No topological assertion is used. $\square$

## Appendix C — compressed A1 continuation proof

Keep A1 Theorem 2's statement and (11)–(15); replace its proof by:

*Proof.* Matrix inversion is continuous where $\det\ne0$, so $R(t,z)$ is continuous on the compact parameter/contour set and $M=\sup\|R(t,z)\|<\infty$. The resolvent identity
$$R(t,z)-R(s,z)=R(t,z)(H(t)-H(s))R(s,z)$$
and integration over $\Gamma$ give
$$\|P(t)-P(s)\|\le\frac{\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|,$$
$$|L_f(t)-L_f(s)|\le\frac{nC_f\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|,\qquad C_f=\sup_\Gamma|f|.$$
These are (13)–(14), and prove continuity and the Lipschitz assertion. Differentiating $R(zI-H)=I$ gives $\partial_iR=R(\partial_iH)R$; joint continuity of this derivative permits differentiation under the finite integral and yields (11). Higher derivatives are finite sums of resolvent products and derivatives of $H$, so the same argument gives $C^r$ regularity.

For analyticity, put $\Delta=H(t+\delta)-H(t)$. Whenever $\|R(t,z)\Delta\|<1$,
$$R(t+\delta,z)=\sum_{a\ge0}(R(t,z)\Delta)^aR(t,z),$$
locally uniformly in $z$. If $H$ is analytic, this is a convergent power series in $\delta$; termwise integration proves analyticity of $P$ and $L_f$, with the same local power-series argument in the real case. Finally, $\operatorname{Tr}P(t)$ is continuous and, by Theorem 1, integer-valued; it is constant because the parameter space is connected. $\square$

**Removed steps:** the separate derivations of continuity for the two integrals and the repeated product-rule induction prose. The actual estimates and the analytic regularity argument remain.

## Appendix D — compressed A7 Gaussian proof

Keep A7 Theorem 3's statement; replace its proof by:

*Proof.* Completing the square and translating $y=\phi-GJ$ gives
$$\mathcal Z(J)=e^{J^TGJ/2}\int_{\mathbb R^n}e^{-y^TKy/2}\,dy.$$
To evaluate the remaining integral internally, first obtain an orthogonal eigenbasis as follows. A maximizer $u_1$ of $x^TKx$ on the unit sphere satisfies $u_1^TKv=0$ for every $v\perp u_1$ (differentiate the normalized Rayleigh quotient). Thus $Ku_1=\kappa_1u_1$ and $K$ preserves $u_1^\perp$; induction on dimension yields an orthogonal $O$ with $O^TKO=\operatorname{diag}(\kappa_a)$. Since $|\det O|=1$, the change $z=O^Ty$ factorizes the integral as
$$\prod_a\int_{\mathbb R}e^{-\kappa_az_a^2/2}dz_a
=\prod_a\sqrt{\frac{2\pi}{\kappa_a}}
=\frac{(2\pi)^{n/2}}{\sqrt{\det K}}.$$
Here $I=\int_{\mathbb R}e^{-z^2/2}dz$ satisfies $I^2=2\pi\int_0^\infty e^{-\rho^2/2}\rho\,d\rho=2\pi$ by polar coordinates, and scaling gives each factor. Taking logarithms proves the theorem. $\square$

Do not replace the spectral induction by “diagonalize $K$” unless the finite real spectral theorem has already been proved earlier in the assembled paper.

## Appendix E — compressed A9 locality proof

Keep A9 Theorem 8's statement; replace its proof by:

*Proof.* Let $r(x)=\operatorname{dist}_1(x,\mathbb Z^d\setminus A_\ell)$ and $b_\ell(r)=\#\{x:r(x)=r\}$. P5 gives
$$\sum_{y\notin A_\ell}|\Pi_{xy}|^2\le C_0^2T(r(x)),\qquad
T(r)=\sum_{\|z\|_1\ge r}e^{-2\|z\|_1/\xi}.$$
For fixed $r$, the minimizing coordinate lies on at most $2d$ inward face layers, each of size at most $\ell^{d-1}$; hence $b_\ell(r)\le2d\ell^{d-1}$ and
$$\kappa_{A_\ell}\le2dC_0\ell^{d-1}\sum_{r\ge1}\sqrt{T(r)}.$$
To see that the sum is finite, let $N_d(k)=\#\{z\in\mathbb Z^d:\|z\|_1=k\}$ and $q=e^{-2/\xi}$. Assigning signs to a nonnegative vector gives
$$N_d(k)\le2^d\binom{k+d-1}{d-1}\le C_d(1+k)^{d-1}.$$
Writing $k=r+n$ and using $1+r+n\le(1+r)(1+n)$ therefore yields
$$T(r)=\sum_{k\ge r}N_d(k)q^k
\le C_{d,q}(1+r)^{d-1}q^r.$$
Thus $\sqrt{T(r)}\le C'_{d,q}(1+r)^{(d-1)/2}e^{-r/\xi}$, whose sum over $r$ is finite. Taking $C_\partial=2dC_0\sum_r\sqrt{T(r)}$ proves P4; Theorem 6 gives the two displayed bounds. $\square$

The binomial bound replaces the exact shell formula but is still proved, not cited.

## Unified notation to apply while inserting the compressed proofs

This table prevents the compression from reintroducing clashes. It is intentionally limited to notation occurring in the accepted core.

| Symbol | Single meaning | Required disambiguation |
|---|---|---|
| $q(X)$ | $\tfrac12\operatorname{Re}\operatorname{Tr}(X^2)$ | Rename A7 source charges to $\mathsf q_i$ where both occur. |
| $g(D,E)$, $g_{ij}$ | $\tfrac12\operatorname{Re}\operatorname{Tr}(DE)$ and $g(D_i,D_j)$ | Spacetime metric is $h_{\mu\nu}$; $G=K^{-1}$ in A7 is not $G_N$ or a metric. |
| $D_i$ | $\partial_iP$ | Hidden diagonal block becomes $D_{\rm hid}$; integration domain is $\mathcal D$. |
| $P_C$ | Contour-selected spectral idempotent | An orthogonal retained projector is $P$; do not assume $P_C=P_C^\dagger$ without Hermiticity. |
| $\Gamma$ | Fixed spectral contour | Rename the nonnegative damping coefficient $\Gamma_{\rm damp}(t)$. |
| $Z_C$ | $(2\pi i)^{-1}\oint_C\log z\,\operatorname{Tr}(zI-K)^{-1}dz$ | Full trace-log requires a full-spectrum contour; a proper selection need not retain all terms. |
| $K$ | Finite operator/stiffness in the algebraic core | Replace A10's constant-curvature scalar $K$ by $\kappa_{\rm cc}$; memory kernel remains $\mathcal K(t)$. |
| $B$ | Always $B=QHP$, the lower-left block | $H=\begin{pmatrix}A&B^\dagger\\B&D_{\rm hid}\end{pmatrix}$, $[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix}$, and $[H,P]^2=\operatorname{diag}(-B^\dagger B,-BB^\dagger)$. |
| $E_B$ | $\|PHQ\|_F^2=\operatorname{Tr}(BB^\dagger)$ | For rank-one $P$, this equals $\operatorname{Var}_u(H)$ and $q(-i[H,P])$, not $q([H,P])$. |
| $\mathcal K(t)$ | With the global $B=QHP$, $B^\dagger e^{-itD_{\rm hid}}B$ | A7's present upper-right-$B$ formula $Be^{-itD}B^\dagger$ must be converted together with the dynamical equations, not in isolation. |
| $A$ | $PHP$, the kept Hamiltonian block | Use $\mathcal R$ for a lattice region and $\mathcal A$ for a drive amplitude. |
| $N$ | Selected algebraic count $\operatorname{Tr}P_C$ | Rename $\|v(t)\|^2$ in the speed limit to $\mathscr N(t)$; $N_A$ remains the explicitly defined regional/screen count. |
| $\lambda$ | Eigenvalue or explicitly defined scalar soft branch | Do not also use it for a contour parameter or cosmological constant. |
| $\beta$ | Coefficient in $I-\beta\mathbb R$ | Its calibration is an input, not a derived prediction. |
| $\tau_A$ | $\operatorname{Tr}K_A=\log\det(I-C_A)-\log\det C_A$ | Do not use $\tau$ simultaneously for memory time; use $s$ or $\sigma$ there. |
| $\mathcal S[h]$, $S_A$ | Action and entropy, respectively | The calligraphic action avoids identifying the two. |

## Where further shortening would break rigour

1. **A1 Assumption AC.** The Green/deformation paragraph is a proof sketch of a named analytic premise, not a complete proof of general Jordan-contour homology. Either retain AC explicitly or expand that argument; do not delete it and relabel the contour results as unconditional.
2. **A1 primary decomposition.** It is needed only for generalized eigenspaces and algebraic multiplicities, not for $\operatorname{Tr}P=\operatorname{rank}P$. Keep its proof/premise if the stronger spectral-range conclusion remains.
3. **A10 two-form normalization.** Removing the unhalved convention or the factor-of-two derivation invalidates $3R$ and $\operatorname{Riem}^2$.
4. **A10 leading variation.** Lemma 4's $\delta R_{\mu\nu}$ divergence and compact-support/boundary premise cannot be cut. Even with them, (19) is only the variation of the truncated leading action, not of the full trace-log.
5. **A11 physical premises.** P1–P7 are inputs. The root, offset, and rotation laws do not derive $G$, $a_0$, a universal cutoff, or orbital mechanics. The continuum and finite-mode limits must not be interchanged without an extra joint-limit hypothesis.
6. **A7 selected Hessian.** The $dP[C]$ term is essential. The exact two-level values $1/5$, $-1/25$, and $(\sqrt5-1)/50$ are an independent check that full determinant, selected record, and eliminated energy differ.
7. **A7 memory sign.** Under the unified lower-left-$B$ convention, the kernel is $B^\dagger e^{-itD_{\rm hid}}B$. Changing only the block display would make the memory proof wrong.
8. **A9 entropy/locality.** Keep $0\le\nu\le1$, endpoint conventions, and trace-norm hypotheses. P5 is an assumption; a spectral gap alone is not proved to imply it.
9. **Independent counterexamples.** C1 (negative tangent at an orthogonal base), C2 (oblique negative response), C3 (block convention), and the finite-step excess example must remain available to the main text; none is redundant with the compressed proofs.
10. **Numerics and physical values.** Numerical checks corroborate formulas but are not proof steps. The screen's numerical conversions are conversions of an assumed $a_0$; coefficient matching in A10 does not derive $G$.

## Expected effect

The replacements remove roughly half of A11's analytic proof prose, one third of A10's sector/expansion section, and substantial repetition from the A1, A7, and A9 proofs without changing a theorem's logical status. No statement marked **ASSUMED** is promoted to **PROVED**, and no numerical result is used as a premise.
