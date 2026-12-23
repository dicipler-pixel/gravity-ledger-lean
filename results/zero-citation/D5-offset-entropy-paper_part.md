# Offset speed limit and the relative-entropy obstruction

This section is finite-dimensional and self-contained. The offset $\tau$ and the scalar $S$ are defined only by the formulas below. Neither is presumed to be a thermodynamic or gravitational entropy.

## 1. Definitions and standing hypotheses

**Definition 1 (projector cut and signed offset).** Let $\mathcal H=\mathbb C^n$ and $\mathcal A=\mathbb C^m$, with their standard inner products, and let $E:\mathcal A\to\mathcal H$ be a fixed isometry, so $E^\dagger E=I_m$. A differentiable path $P(t)$ on $\mathcal H$ is an *orthogonal projector path* if
$$
P(t)^2=P(t)=P(t)^\dagger.
$$
Its reduced covariance and signed offset are
$$
C(t):=E^\dagger P(t)E,\qquad
\tau(t):=\operatorname{Tr}\log(I-C(t))-\operatorname{Tr}\log C(t),
$$
where the logarithms are the real spectral logarithms of positive Hermitian matrices.

**Premise S1 (strictly interior cut).** Throughout each interval under consideration,
$$
0<C(t)<I_m
$$
in the Hermitian order. Equivalently, every eigenvalue $c_j(t)$ of $C(t)$ belongs to $(0,1)$. Thus all logarithms and inverses below exist, and $\tau$ is real and finite.

**Definition 2 (speed, weight, and crossing operator).** Put
$$
\dot P:=\frac{dP}{dt},\qquad
 g:=\frac12\|\dot P\|_F^2,\qquad
 S:=\operatorname{Tr}\big[(C(I-C))^{-1}\big],
$$
where $\|X\|_F^2:=\operatorname{Tr}(X^\dagger X)$. Define the Hermitian matrices
$$
W:=-(C(I-C))^{-1},\qquad F:=EWE^\dagger,\qquad
T:=[P,[P,F]].
$$
The symbol $S$ denotes only this inverse-covariance trace.

**Definition 3 (same-reference quantum relative entropy).** A density matrix is a positive Hermitian matrix of trace one. For full-rank density matrices $\rho,\sigma$ on a finite-dimensional Hilbert space, define
$$
D(\rho\Vert\sigma):=\operatorname{Tr}\big[\rho(\log\rho-\log\sigma)\big].
$$
The *same-reference* function associated with a path $\rho(y)$ is
$D(\rho(y)\Vert\rho(0))$: the second argument is fixed at the state at $y=0$.

**Definition 4 (scalar trace-log record).** On a neighborhood of $y=0$, in particular for $|y|<20$, define
$$
Z(y):=\log\left(2+\frac y{10}\right),\qquad
\Delta Z(y):=Z(y)-Z(0)=\log\left(1+\frac y{20}\right).
$$
This explicit scalar record is the only property of the moving trace-log needed in the obstruction theorem.

## 2. Two preliminary lemmas

**Lemma 1 (trace-log derivative).** If $A(t)$ is a differentiable path of positive Hermitian matrices, then
$$
\frac d{dt}\operatorname{Tr}\log A(t)
=\operatorname{Tr}(A(t)^{-1}\dot A(t)).
$$
No commutativity of $A$ and $\dot A$ is required.

*Proof.* Fix $t_0$ and choose a positively oriented contour $C$ in the open right half-plane enclosing every eigenvalue of $A(t_0)$. Continuity of $A$ and the uniform resolvent estimate in Lemma R.23 keep $C$ admissible for $A(t)$ near $t_0$. Use the principal logarithm. The finite spectral resolution and scalar contour evaluations give
$$
\log A(t)=\frac1{2\pi i}\oint_C\log z\,(zI-A(t))^{-1}dz,
\qquad \operatorname{Tr}\log A(t)=Z_C(A(t)).
$$
If $B=A'(t_0)$, then $A(t)=A(t_0)+(t-t_0)B+o(|t-t_0|)$. The uniform resolvent expansion therefore yields
$$
(zI-A(t))^{-1}=R_z+(t-t_0)R_zBR_z+o(|t-t_0|)
$$
uniformly on $C$, where $R_z=(zI-A(t_0))^{-1}$. Integration gives differentiability of the matrix logarithm along the path. Taking traces and applying the integration-by-parts calculation in Theorem R.25 to the full spectrum gives
$$
\left.\frac d{dt}\operatorname{Tr}\log A(t)\right|_{t_0}
=\operatorname{Tr}(A(t_0)^{-1}B).
$$
Trace cyclicity, not commutativity of $A$ and $A'$, is used. The matrix-valued contour expansion also proves the differentiability assertion used for relative entropy below. $\square$

**Lemma 2 (real Hilbert–Schmidt estimate and equality).** For Hermitian $X,Y$,
$$
\langle X,Y\rangle_{\rm HS}:=\operatorname{Tr}(XY)
$$
is a real positive-definite inner product, and
$$
|\operatorname{Tr}(XY)|^2\leq\|X\|_F^2\|Y\|_F^2.
$$
Equality holds exactly when $X$ and $Y$ are linearly dependent over $\mathbb R$.

*Proof.* Hermiticity and cyclicity give
$$
\overline{\operatorname{Tr}(XY)}
=\operatorname{Tr}(YX)=\operatorname{Tr}(XY),
$$
so the pairing is real. Positive definiteness follows from
$\operatorname{Tr}(X^2)=\sum_{jk}|X_{jk}|^2$. If $Y=0$, the assertion is immediate. Otherwise put $r=\operatorname{Tr}(XY)/\|Y\|_F^2\in\mathbb R$. Then
$$
0\leq\|X-rY\|_F^2
=\|X\|_F^2-\frac{|\operatorname{Tr}(XY)|^2}{\|Y\|_F^2}.
$$
Equality is equivalent to $X=rY$; the case $Y=0$ is covered by $Y=0X$. $\square$

## 3. The sharp offset speed limit

**Theorem 1 (offset speed limit, norm identity, and equality generator).** Under Definitions 1–2 and Premise S1,
$$
\boxed{\dot\tau^{\,2}\leq4gS.}
$$
Moreover,
$$
\boxed{\|T\|_F^2=2S,}
$$
and equality holds if and only if there is a real $\lambda$ such that
$$
\dot P=\lambda T.
$$
Every such equality tangent is realized by unitary projector motion: for any real $\lambda$, the Hermitian operator
$$
H_\lambda:=i\lambda[T,P]
$$
satisfies $-i[H_\lambda,P]=\lambda T$.

*Proof.* Since $C$ and $I-C$ commute,
$$
(I-C)^{-1}+C^{-1}=(C(I-C))^{-1}=-W.
$$
Lemma 1 and $\dot C=E^\dagger\dot P E$ therefore give
$$
\dot\tau
=-\operatorname{Tr}\big[((I-C)^{-1}+C^{-1})\dot C\big]
=\operatorname{Tr}(W\dot C)
=\operatorname{Tr}_{\mathcal H}(F\dot P). \tag{1}
$$

Write $Q:=I-P$. Differentiating $P^2=P$ gives
$$
P\dot P+\dot PP=\dot P. \tag{2}
$$
Multiplying (2) by $P$ on both sides, and by $Q$ on both sides, yields respectively
$$
P\dot PP=0,\qquad Q\dot PQ=0,
$$
and hence
$$
\dot P=P\dot PQ+Q\dot PP. \tag{3}
$$
Direct expansion of the double commutator gives
$$
T=PF+FP-2PFP=PFQ+QFP. \tag{4}
$$
Thus $T$ is exactly the $P/Q$-off-diagonal part of $F$. Substitution of (3) and (4), or block trace cyclicity, gives
$$
\operatorname{Tr}(F\dot P)=\operatorname{Tr}(T\dot P). \tag{5}
$$
Both $T$ and $\dot P$ are Hermitian. Equations (1), (5), and Lemma 2 consequently imply
$$
\dot\tau^{\,2}
\leq\|T\|_F^2\|\dot P\|_F^2
=2g\|T\|_F^2. \tag{6}
$$

It remains to evaluate $\|T\|_F^2$. The two rectangular terms in (4) are adjoints and occupy orthogonal domain and range sectors, so
$$
\|T\|_F^2
=2\operatorname{Tr}(PFQFP)
=2\operatorname{Tr}(PF^2-PFPF). \tag{7}
$$
Using $F=EWE^\dagger$, $E^\dagger E=I_m$, and trace cyclicity,
$$
\operatorname{Tr}(PF^2)=\operatorname{Tr}(CW^2),\qquad
\operatorname{Tr}(PFPF)=\operatorname{Tr}(CWCW).
$$
Since $W$ is a function of $C$, it commutes with $C$, and therefore
$$
CW^2-CWCW=W^2C(I-C)=-W.
$$
Equation (7) becomes
$$
\|T\|_F^2=-2\operatorname{Tr}W=2S. \tag{8}
$$
Substitution into (6) proves the speed limit.

By Lemma 2, equality in (6) holds precisely when $\dot P=\lambda T$ for some real $\lambda$. Premise S1 gives
$$
S=\sum_j\frac1{c_j(1-c_j)}>0,
$$
so (8) also shows that $T\neq0$; there is no hidden zero-denominator exception.

Finally, because $T$ is off-diagonal, the same computation as (4), with $T$ in place of $F$, gives
$$
[P,[P,T]]=T. \tag{9}
$$
Also $[T,P]^\dagger=-[T,P]$, so $H_\lambda=i\lambda[T,P]$ is Hermitian. Direct expansion of nested commutators yields
$$
-i[H_\lambda,P]
=\lambda[[T,P],P]
=\lambda[P,[P,T]]
=\lambda T.
$$
This proves both the equality characterization and its unitary realization. $\square$

**Corollary 1 (unitary-motion form).** If $H=H^\dagger$ and $\dot P=-i[H,P]$, then
$$
g=\|PHQ\|_F^2,\qquad
|\dot\tau|\leq2\sqrt{\|PHQ\|_F^2\,S}.
$$
In particular, $PHQ=0$ implies $\dot P=0$ and $\dot\tau=0$.

*Proof.* The only nonzero blocks of $[H,P]$ in the $(P,Q)$ decomposition are
$$
P[H,P]Q=-PHQ,\qquad Q[H,P]P=QHP=(PHQ)^\dagger.
$$
They have equal Frobenius norms. Equations (2)–(3) exclude diagonal blocks of $\dot P$, so
$\|\dot P\|_F^2=2\|PHQ\|_F^2$, which proves $g=\|PHQ\|_F^2$. The displayed bound is then Theorem 1. If $PHQ=0$, both crossing blocks vanish, so $\dot P=0$ and (1) gives $\dot\tau=0$. $\square$

## 4. Exact defect and exact saturation

**Proposition 1 (one-accessible-mode defect).** Let
$$
P(t)=
\begin{pmatrix}
c(t)&b(t)\\
\overline{b(t)}&1-c(t)
\end{pmatrix}
$$
be idempotent for every $t$ and differentiable at the time under consideration, with $0<c<1$. Then
$$
|b|^2=c(1-c),\qquad g=\dot c^2+|\dot b|^2,
\qquad S=\frac1{c(1-c)},
$$
and
$$
\boxed{4gS-\dot\tau^2
=\frac{4(\operatorname{Im}(\bar b\dot b))^2}{c^2(1-c)^2}.} \tag{10}
$$
Equality holds exactly when $\dot b=\mu b$ for some real $\mu$.

*Proof.* Idempotency gives $|b|^2=c(1-c)$, and differentiation gives
$$
2\operatorname{Re}(\bar b\dot b)=(1-2c)\dot c. \tag{11}
$$
Also $\dot\tau=-\dot c/[c(1-c)]$. Put $r=c(1-c)$ and $J=\operatorname{Im}(\bar b\dot b)$. Direct substitution gives
$$
4gS-\dot\tau^2
=\frac{4r\dot c^2+4r|\dot b|^2-\dot c^2}{r^2}. \tag{12}
$$
Since $r=|b|^2$, the complex modulus identity and (11) imply
$$
r|\dot b|^2=|\bar b\dot b|^2
=\frac14\dot c^2(1-2c)^2+J^2.
$$
The numerator in (12) is consequently
$$
\dot c^2\big[4c(1-c)+(1-2c)^2-1\big]+4J^2=4J^2,
$$
which proves (10). Because $b\neq0$, the condition $J=0$ says exactly that $\bar b\dot b$ is real, equivalently $\dot b=\mu b$ with $\mu\in\mathbb R$. $\square$

**Theorem 2 (an exact trajectory saturating the bound).** For every integer $m\geq1$ and real $\Omega\neq0$, there is a unitarily moving orthogonal projector path on $\mathbb C^{2m}$, with an $m$-dimensional accessible subspace, such that
$$
\dot\tau^2=4gS
$$
throughout every interval on which Premise S1 holds.

*Construction and proof.* Let
$$
J=\begin{pmatrix}0&I_m\\I_m&0\end{pmatrix},\qquad H=\Omega J,
$$
and, for $\sigma\in\{+1,-1\}$, set
$$
P_\sigma(0)=\frac12
\begin{pmatrix}
I_m&i\sigma I_m\\
-i\sigma I_m&I_m
\end{pmatrix},
\qquad
P_\sigma(t)=e^{-iHt}P_\sigma(0)e^{iHt}.
$$
Direct multiplication gives $P_\sigma(0)^2=P_\sigma(0)=P_\sigma(0)^\dagger$, and unitary conjugation preserves these properties. Let $E$ select the first $m$ coordinates. Since $J^2=I$, with $c=\cos(\Omega t)$ and $s=\sin(\Omega t)$ we have $e^{-iHt}=cI-isJ$. Block multiplication then yields
$$
C_\sigma(t)=\frac12\big(1-\sigma\sin(2\Omega t)\big)I_m. \tag{13}
$$
Premise S1 holds exactly on intervals where $\cos(2\Omega t)\neq0$. On each such interval, (13) gives
$$
S=\frac{4m}{\cos^2(2\Omega t)},\qquad
\tau=m\log\frac{1+\sigma\sin(2\Omega t)}{1-\sigma\sin(2\Omega t)},
$$
and hence
$$
\dot\tau=\frac{4\sigma m\Omega}{\cos(2\Omega t)},\qquad
\dot\tau^2=\frac{16m^2\Omega^2}{\cos^2(2\Omega t)}. \tag{14}
$$
At $t=0$,
$$
[J,P_\sigma(0)]=-i\sigma\operatorname{diag}(I_m,-I_m),
$$
so
$$
\dot P_\sigma(0)=-i[H,P_\sigma(0)]
=-\sigma\Omega\operatorname{diag}(I_m,-I_m).
$$
Thus $\|\dot P_\sigma(0)\|_F^2=2m\Omega^2$. Frobenius norms are invariant under the unitary conjugation defining the path, so $g=m\Omega^2$ for all $t$. Therefore
$$
4gS=4(m\Omega^2)\frac{4m}{\cos^2(2\Omega t)}=\dot\tau^2.
$$
This is equality on an entire admissible interval, not merely at an isolated tangent. $\square$

## 5. Relative-entropy positivity and coincident-state stationarity

**Lemma 3 (scalar logarithm inequality).** For every $x>0$,
$$
\log x\geq1-\frac1x,
$$
with equality only at $x=1$.

*Proof.* The function $h(x)=\log x-1+1/x$ satisfies $h(1)=0$ and $h'(x)=(x-1)/x^2$. It strictly decreases on $(0,1)$ and strictly increases on $(1,\infty)$, so its unique minimum is zero at $x=1$. $\square$

**Theorem 3 (self-contained nonnegativity and equality case for quantum relative entropy).** For full-rank finite-dimensional density matrices $\rho,\sigma$,
$$
D(\rho\Vert\sigma)\geq0,
$$
with equality if and only if $\rho=\sigma$.

*Proof.* Diagonalize
$$
\rho=\sum_i p_i|u_i\rangle\langle u_i|,\qquad
\sigma=\sum_a s_a|v_a\rangle\langle v_a|,
$$
with $p_i,s_a>0$ and $\sum_i p_i=\sum_a s_a=1$. Define
$$
w_{ia}:=|\langle u_i|v_a\rangle|^2.
$$
The two bases are orthonormal, so
$$
\sum_a w_{ia}=\sum_i w_{ia}=1. \tag{15}
$$
Expanding both traces in these eigenbases gives
$$
D(\rho\Vert\sigma)
=\sum_{i,a}w_{ia}\,p_i\log\frac{p_i}{s_a}. \tag{16}
$$
Lemma 3 with $x=p_i/s_a$, multiplied by $p_i$, gives
$$
p_i\log\frac{p_i}{s_a}\geq p_i-s_a.
$$
Therefore
$$
D(\rho\Vert\sigma)
\geq\sum_{i,a}w_{ia}(p_i-s_a)
=\sum_i p_i-\sum_a s_a=0, \tag{17}
$$
where (15) was used in the last equality. This proof does not assume that $\rho$ and $\sigma$ commute. If $D(\rho\Vert\sigma)=0$, equality must hold in every scalar inequality used to obtain (17); hence each nonnegative term $w_{ia}(p_i\log(p_i/s_a)-p_i+s_a)$ vanishes. Thus $w_{ia}>0$ implies $p_i=s_a$ by the equality case of Lemma 3. Consequently
$$
\sigma u_i=\sum_a s_a|v_a\rangle\langle v_a|u_i\rangle
=p_i\sum_a|v_a\rangle\langle v_a|u_i\rangle=p_i u_i=\rho u_i
$$
for every $i$. Since the $u_i$ are a basis, $\sigma=\rho$. Conversely, $D(\rho\Vert\rho)=0$ directly from the definition. $\square$

**Theorem 4 (coincident-state stationarity).** Let $\rho(y)$ be a full-rank density-matrix path near $y=0$, keep $\rho_0:=\rho(0)$ fixed as the second argument, and define
$$
f(y):=D(\rho(y)\Vert\rho_0).
$$
If $f$ is differentiable at $0$, then
$$
f(0)=0,\qquad f(y)\geq0,\qquad f'(0)=0. \tag{18}
$$
If $f$ is twice differentiable, then additionally
$$
f(y)=\frac12f''(0)y^2+o(y^2),\qquad f''(0)\geq0. \tag{19}
$$
For a $C^1$ full-rank path, the resolvent representation in Lemma 1 and the product rule make $f$ differentiable, so the first conclusion needs no separate smoothness hypothesis beyond $C^1$.

*Proof.* Theorem 3 gives $f(y)\geq0$ and $f(0)=0$. For $h>0$,
$$
\frac{f(h)-f(0)}h\geq0,\qquad
\frac{f(-h)-f(0)}{-h}\leq0.
$$
Letting $h\downarrow0$ and using existence of the two-sided derivative forces $f'(0)=0$. The second-order expansion at a twice-differentiable local minimum gives (19); if $f''(0)$ were negative, the expansion would contradict nonnegativity arbitrarily close to zero. $\square$

## 6. The same-reference obstruction and its exact scope

**Theorem 5 (no constant multiple of the same-reference entropy equals the linear record).** With $f$ as in Theorem 4 and $\Delta Z$ as in Definition 4, there is no real constant $c$ and no two-sided neighborhood of $0$ on which
$$
\Delta Z(y)=c\,f(y). \tag{20}
$$

*Proof.* Definition 4 gives
$$
\Delta Z(0)=0,\qquad(\Delta Z)'(0)=\frac1{20},
$$
and direct expansion of the logarithm gives $\Delta Z(y)=y/20+O(y^2)$. Differentiating the hypothetical identity (20) at $y=0$ and using Theorem 4 would imply
$$
\frac1{20}=c f'(0)=0,
$$
a contradiction. This includes $c=0$. $\square$

The words *same reference* are essential to this argument. The next proposition shows that an arbitrary fixed reference need not make the first derivative vanish. It does not assert that a different reference supplies an alternative identity with $\Delta Z$; it delimits the proof.

**Proposition 2 (different-reference caveat).** Define, near $y=0$,
$$
p_1(y)=\frac{20+y}{70+3y},\qquad
p_2(y)=\frac{50+2y}{70+3y},\qquad
\rho(y)=\operatorname{diag}(p_1(y),p_2(y)),
$$
and let $\sigma=\operatorname{diag}(1/2,1/2)$. Then $\rho(y)$ is a full-rank density matrix near zero, but
$$
\left.\frac{d}{dy}D(\rho(y)\Vert\sigma)\right|_{0}
=\frac{\log(2/5)}{490}\neq0. \tag{21}
$$
Thus coincident-state stationarity cannot be inferred for an arbitrary fixed second argument.

*Proof.* Near zero both probabilities are positive and $p_1+p_2=1$. Direct differentiation gives
$$
p_1(0)=\frac27,\qquad p_2(0)=\frac57,\qquad
p_1'(0)=\frac1{490},\qquad p_2'(0)=-\frac1{490}.
$$
Since $\sum_jp_j'(y)=0$, differentiating the diagonal trace formula yields
$$
\left.\frac{d}{dy}D(\rho(y)\Vert\sigma)\right|_0
=\sum_jp_j'(0)\log\frac{p_j(0)}{\sigma_{jj}}
=\frac1{490}\log\frac{4/7}{10/7}
=\frac{\log(2/5)}{490}.
$$
The last quantity is nonzero. $\square$

**Proposition 3 (explicit same-reference quadratic expansion).** For the probabilities in Proposition 2, put $q_j=p_j(0)$ and define
$$
f_{\rm diag}(y):=\sum_{j=1}^2p_j(y)\log\frac{p_j(y)}{q_j}.
$$
Then
$$
\boxed{f_{\rm diag}(y)=\frac{y^2}{98000}+O(y^3)},
\qquad
\boxed{f_{\rm diag}''(0)=\frac1{49000}}. \tag{22}
$$

*Proof.* Using $q_1=2/7$, $q_2=5/7$ and the derivatives computed above, $\sum_jp_j'(y)=0$ gives
$$
f_{\rm diag}'(y)=\sum_jp_j'(y)\log\frac{p_j(y)}{q_j},
$$
so $f_{\rm diag}'(0)=0$. Differentiating once more and evaluating at zero gives
$$
f_{\rm diag}''(0)
=\sum_j\frac{p_j'(0)^2}{q_j}
=\frac1{490^2}\left(\frac72+\frac75\right)
=\frac1{49000}.
$$
The functions are real analytic near zero, so the second-order expansion has quadratic coefficient $1/98000$ and an $O(y^3)$ remainder. $\square$

These diagonal probabilities are an algebraic example only. Their positive quadratic coefficient is not identified with the projector speed $g$ or the inverse-covariance scalar $S$.

## 7. PREMISES LIST

### Proved here

1. The trace-log derivative without a commutativity assumption, and the real Hilbert–Schmidt inequality with its equality case: Lemmas 1–2.
2. The crossing-block decomposition of $\dot P$, the exact identity $\|T\|_F^2=2S$, the bound $\dot\tau^2\leq4gS$, its real equality condition, and the Hermitian generator of every equality tangent: Theorem 1.
3. The unitary-motion formula $g=\|PHQ\|_F^2$ and the freezing implication $PHQ=0\Rightarrow\dot P=\dot\tau=0$: Corollary 1.
4. The exact one-mode defect and its equality condition: Proposition 1.
5. The exact unitarily moving family saturating the bound on every admissible interval: Theorem 2.
6. Quantum relative-entropy nonnegativity and its equality case from the scalar logarithm inequality and spectral overlaps: Lemma 3 and Theorem 3.
7. Coincident-state stationarity and its second-order consequence: Theorem 4.
8. The same-reference no-go, the explicit different-reference derivative, and the diagonal quadratic expansion: Theorem 5 and Propositions 2–3.
9. The general regional Schur identity and its exact balanced specialization (Theorem 0.1A).

### Assumed, not derived here

1. **Finite operator setting:** finite-dimensional standard Hilbert spaces and a fixed isometry $E$. The trace, adjoint, spectral, and block identities used afterward are proved or expanded here.
2. **Projector kinematics:** a differentiable orthogonal-projector path $P(t)$. A Hermitian generator and $\dot P=-i[H,P]$ are additionally assumed only in Corollary 1 and in the constructed family of Theorem 2, where that relation is verified directly.
3. **Strict interior covariance:** $0<C<I$ throughout the speed-limit argument. This supplies the real logarithms, all inverses, and $S>0$. Boundary covariance is not covered.
4. **State hypotheses for entropy:** full-rank finite-dimensional density matrices, a smooth path for the local statements, and the fixed reference $\rho_0=\rho(0)$ for Theorems 4–5. Full rank ensures that every logarithm is finite.
5. **Explicit comparison record:** $\Delta Z(y)=\log(1+y/20)$ is a definition, not a derived physical law. No contour, spacetime, or gravitational premise enters its no-go argument.
6. **Physical interpretations:** a Gaussian regional-state interpretation of $C$, an identification of $\rho$ with a physical state, and any thermodynamic meaning of $\tau$ or $S$ would require additional premises and are not used in the proofs.

No literature citation is used in this section. The residual standard contour/deformation toolkit is registered as a mathematical dependency in Part 0, not as a physical premise.

## 8. What this section does not prove

- It does not derive a gravitational field equation, a spacetime metric, an entropy–area law, physical units, or any numerical physical scale.
- It bounds the signed offset $\tau$, not von Neumann entropy production. The scalar $S$ is an inverse-covariance trace, not an entropy by definition.
- It assumes strict $0<C<I$ and finite dimension. It does not establish the bound for singular covariance, at a boundary-crossing time, or in an infinite-dimensional trace-class setting.
- It does not derive the projector dynamics from a physical Hamiltonian. The Hermitian-generator statements prove algebraic realization only.
- The no-go applies to the stated smooth, ordinary, same-reference relative entropy and a constant multiplier. It does not rule out moving references, support-changing constructions, state-dependent multipliers, nonsmooth constructions, nonlinear relations, or differently specified entropy functionals.
- The different-reference example shows only that the stationarity step can fail; it does not construct a competing physical entropy or an equality with $\Delta Z$.
- The exact saturation and diagonal-spectrum examples are mathematical models. They are not experiments, observational tests, or evidence for a gravitational interpretation.
