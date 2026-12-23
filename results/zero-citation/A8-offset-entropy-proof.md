# A8: boundary-offset speed limit and the same-reference entropy obstruction

This fragment is self-contained. It uses finite-dimensional linear algebra and real calculus only. No identification of the offset with thermodynamic entropy, or of either scalar with a gravitational variable, is assumed.

## 1. Numbered definitions and standing hypotheses

**Definition 1 (projector cut and offset).** Let $\mathcal H=\mathbb C^n$ and $\mathcal A=\mathbb C^m$ with the standard inner products. Let $E:\mathcal A\to\mathcal H$ be a fixed isometry, so $E^\dagger E=I_m$. A differentiable path $P(t)$ is an **orthogonal projector path** if
$$P(t)^2=P(t)=P(t)^\dagger.$$
Its reduced covariance and signed offset are
$$C(t):=E^\dagger P(t)E,\qquad
\tau(t):=\operatorname{Tr}\log(I-C(t))-\operatorname{Tr}\log C(t).$$
The logarithms are the real spectral logarithms of positive Hermitian matrices.

**Premise S1 (interior cut).** At every time under consideration, $0<C(t)<I_m$ in the Hermitian order. Thus every eigenvalue $c_j$ lies in $(0,1)$. All inverses below exist, and $\tau$ is real and finite.

**Definition 2 (speed and inverse-covariance weight).** Put
$$\dot P:=\frac{dP}{dt},\qquad
g:=\frac12\|\dot P\|_F^2,\qquad
S:=\operatorname{Tr}\big[(C(I-C))^{-1}\big].$$
Here $\|X\|_F^2:=\operatorname{Tr}(X^\dagger X)$. Define the Hermitian matrices
$$W:=-(C(I-C))^{-1},\qquad F:=EWE^\dagger,\qquad
T:=[P,[P,F]].$$
The symbol $S$ is only the displayed inverse-covariance trace; it is not defined to be an entropy.

**Definition 3 (same-reference quantum relative entropy).** For full-rank density matrices $\rho,\sigma$ on a finite-dimensional Hilbert space, define
$$D(\rho\Vert\sigma):=\operatorname{Tr}\rho(\log\rho-\log\sigma).$$
A density matrix is positive Hermitian and has trace one.

**Definition 4 (scalar record used in the obstruction).** On a neighborhood of $y=0$ (in particular for $|y|<1/4$), define
$$Z(y):=\log\left(2+\frac y{10}\right),\qquad
\Delta Z(y):=Z(y)-Z(0)=\log\left(1+\frac y{20}\right).$$
This is the rank-one selected trace-log record whose selected eigenvalue is $2+y/10$. The obstruction below starts from this explicit formula and does not require any further property of a moving projector.

## 2. Two calculus lemmas

**Lemma 1 (trace-log derivative).** If $A(t)$ is a differentiable path of positive Hermitian matrices, then
$$\frac d{dt}\operatorname{Tr}\log A(t)
=\operatorname{Tr}(A(t)^{-1}\dot A(t)).$$
No commutativity of $A$ and $\dot A$ is needed.

*Proof.* For a scalar $a>0$,
$$\log a=\int_0^\infty\left(\frac1{1+s}-\frac1{a+s}\right)ds.$$
The same spectral formula defines $\log A$. Differentiating the resolvent gives
$$\frac d{dt}(A+sI)^{-1}
=-(A+sI)^{-1}\dot A(A+sI)^{-1}.$$
Taking a trace and using cyclicity yields
$$\frac d{dt}\operatorname{Tr}\log A
=\int_0^\infty \operatorname{Tr}\big((A+sI)^{-2}\dot A\big)ds
=\operatorname{Tr}(A^{-1}\dot A),$$
because $\int_0^\infty(A+sI)^{-2}ds=A^{-1}$. Local positivity gives the domination needed to differentiate under the integral; alternatively, the last calculation can be performed on each compact time interval. The resolvent formula also shows that $A\mapsto\log A$ is differentiable on positive matrices. $\square$

**Lemma 2 (real Cauchy--Schwarz and its equality case).** For Hermitian $X,Y$,
$$\langle X,Y\rangle_{\rm HS}:=\operatorname{Tr}(XY)$$
is a real positive-definite inner product, and
$$|\operatorname{Tr}(XY)|^2\le \|X\|_F^2\|Y\|_F^2.$$
Equality holds exactly when $X,Y$ are linearly dependent over $\mathbb R$.

*Proof.* Cyclicity gives $\overline{\operatorname{Tr}(XY)}=\operatorname{Tr}(YX)=\operatorname{Tr}(XY)$, so the pairing is real. Positive definiteness is $\operatorname{Tr}(X^2)=\sum_{jk}|X_{jk}|^2$. If $Y=0$, the claim is immediate. Otherwise, with $r=\operatorname{Tr}(XY)/\|Y\|_F^2$,
$$0\le\|X-rY\|_F^2
=\|X\|_F^2-\frac{|\operatorname{Tr}(XY)|^2}{\|Y\|_F^2}.$$
The left side is zero precisely when $X=rY$; this also covers all zero-vector cases. $\square$

## 3. Offset speed limit

**Theorem 1 (sharp offset speed limit).** Under Definition 1, Definition 2, and Premise S1,
$$\boxed{\dot\tau^{\,2}\le 4gS.}$$
Moreover, equality holds if and only if there is a real $\lambda$ such that
$$\dot P=\lambda T.$$
Conversely, every equality tangent is realized by unitary projector motion: for any real $\lambda$, the Hermitian operator
$$H_\lambda:=i\lambda[T,P]$$
satisfies $-i[H_\lambda,P]=\lambda T$.

### Proof, Step 1: differentiate the offset

Since $C$ and $I-C$ commute,
$$(I-C)^{-1}+C^{-1}=(C(I-C))^{-1}=-W.$$
Lemma 1 therefore gives
$$\dot\tau
=-\operatorname{Tr}\big[((I-C)^{-1}+C^{-1})\dot C\big]
=\operatorname{Tr}(W\dot C).$$
Because $\dot C=E^\dagger\dot P E$, cyclicity of the trace lifts this identity to the full space:
$$\dot\tau=\operatorname{Tr}_{\mathcal H}(F\dot P). \tag{1}$$

### Proof, Step 2: only the crossing part contributes

Write $Q:=I-P$. Differentiating $P^2=P$ gives
$$P\dot P+\dot PP=\dot P. \tag{2}$$
Multiplying (2) by $P$ on both sides, and by $Q$ on both sides, gives respectively
$$P\dot PP=0,\qquad Q\dot PQ=0.$$
Consequently
$$\dot P=P\dot PQ+Q\dot PP. \tag{3}$$
Direct expansion of the double commutator gives
$$T=PF+FP-2PFP=PFQ+QFP. \tag{4}$$
Thus $T$ is precisely the $P/Q$-off-diagonal part of $F$. Block cyclicity (or substitution of (3) and (4)) gives
$$\operatorname{Tr}(F\dot P)=\operatorname{Tr}(T\dot P). \tag{5}$$
Both $T$ and $\dot P$ are Hermitian, so Lemma 2 and (1) imply
$$\dot\tau^{\,2}\le \|T\|_F^2\|\dot P\|_F^2
=2g\|T\|_F^2. \tag{6}$$

### Proof, Step 3: evaluate the crossing norm exactly

From (4), the two rectangular terms in $T$ are adjoints and have orthogonal domain and range sectors. Hence
$$\|T\|_F^2=2\operatorname{Tr}(PFQFP)
=2\operatorname{Tr}(PF^2-PFPF). \tag{7}$$
Using $F=EWE^\dagger$, $E^\dagger E=I$, and cyclicity,
$$\operatorname{Tr}(PF^2)=\operatorname{Tr}(CW^2),\qquad
\operatorname{Tr}(PFPF)=\operatorname{Tr}(CWCW).$$
Since $W$ is a function of $C$, it commutes with $C$, so
$$CW^2-CWCW=W^2C(I-C)=-W.$$
Equation (7) therefore becomes the exact identity
$$\boxed{\|T\|_F^2=-2\operatorname{Tr}W=2S.} \tag{8}$$
Substitution into (6) proves $\dot\tau^2\le4gS$.

### Proof, Step 4: equality and its generator

By Lemma 2, equality in (6) holds precisely when $\dot P=\lambda T$ for some real $\lambda$ (including all zero cases). Because $T$ is off-diagonal, applying (4) with $T$ in place of $F$ gives
$$[P,[P,T]]=T. \tag{9}$$
Also $[T,P]^\dagger=-[T,P]$, so $H:=i\lambda[T,P]$ is Hermitian. Finally,
$$-i[H,P]
=\lambda[[T,P],P]
=\lambda[P,[P,T]]
=\lambda T,$$
where the middle equality is direct expansion. This proves the stated generation claim. $\square$

**Positivity remark.** Premise S1 gives $c_j(1-c_j)>0$, hence
$$S=\sum_j\frac1{c_j(1-c_j)}>0.$$
Thus there is no hidden division by a vanishing $S$ in any equality discussion.

**Corollary 1 (unitary projector motion).** If $H=H^\dagger$ and $\dot P=-i[H,P]$, then
$$g=\|PHQ\|_F^2,\qquad |\dot\tau|\le2\sqrt{\|PHQ\|_F^2\,S}.$$
In particular, $PHQ=0$ implies $\dot P=0$ and $\dot\tau=0$.

*Proof.* The only nonzero blocks of $[H,P]$ are
$$P[H,P]Q=-PHQ,\qquad Q[H,P]P=QHP=(PHQ)^\dagger.$$
They are adjoints and therefore have equal Frobenius norms. The tangent identities (2)--(3) show that there are no additional diagonal blocks in $\dot P$. Thus $\|\dot P\|_F^2=2\|PHQ\|_F^2$, which gives $g=\|PHQ\|_F^2$. If $PHQ=0$, both crossing blocks vanish, so $\dot P=0$. $\square$

## 4. The bound is attained on an exact trajectory

**Theorem 2 (sharpness).** For every integer $m\ge1$ and real $\Omega\ne0$, there is a unitarily moving projector path on $\mathbb C^{2m}$, with an $m$-dimensional accessible subspace, on which $\dot\tau^2=4gS$ throughout every interval where Premise S1 holds.

*Construction and verification.* Let $J=\left(\begin{smallmatrix}0&I_m\\I_m&0\end{smallmatrix}\right)$, $H=\Omega J$, and for $\sigma\in\{+1,-1\}$ set
$$P_\sigma(0)=\frac12\begin{pmatrix}I_m&i\sigma I_m\\-i\sigma I_m&I_m\end{pmatrix},
\qquad P_\sigma(t)=e^{-iHt}P_\sigma(0)e^{iHt}.$$
Direct multiplication gives $P_\sigma(0)^2=P_\sigma(0)=P_\sigma(0)^\dagger$, and unitary conjugation preserves these properties. Let $E$ select the first $m$ coordinates. Writing $c=\cos(\Omega t)$ and $s=\sin(\Omega t)$, so $e^{-iHt}=cI-isJ$, block multiplication yields
$$C_\sigma(t)=\frac12\big(1-\sigma\sin(2\Omega t)\big)I_m. \tag{10}$$
On any interval where $\cos(2\Omega t)\ne0$, Premise S1 holds. Equation (10) gives
$$S=\frac{4m}{\cos^2(2\Omega t)},\qquad
\tau=m\log\frac{1+\sigma\sin(2\Omega t)}{1-\sigma\sin(2\Omega t)},$$
and therefore
$$\dot\tau=\frac{4\sigma m\Omega}{\cos(2\Omega t)},\qquad
\dot\tau^2=\frac{16m^2\Omega^2}{\cos^2(2\Omega t)}. \tag{11}$$
At $t=0$, $[J,P_\sigma(0)]=-i\sigma\operatorname{diag}(I_m,-I_m)$, hence
$$\dot P_\sigma(0)=-i[H,P_\sigma(0)]
=-\sigma\Omega\operatorname{diag}(I_m,-I_m).$$
Thus $\|\dot P_\sigma(0)\|_F^2=2m\Omega^2$. Frobenius norms are invariant under the unitary conjugation, so $g=m\Omega^2$ for all $t$. Consequently
$$4gS=4(m\Omega^2)\frac{4m}{\cos^2(2\Omega t)}
=\dot\tau^2.$$
This is equality on an interval, not merely a one-time Cauchy--Schwarz test. $\square$

## 5. Independent one-mode exact-gap check

**Proposition 1 (one accessible mode).** Let
$$P(t)=\begin{pmatrix}c(t)&b(t)\\\overline{b(t)}&1-c(t)\end{pmatrix}$$
be idempotent for every $t$, differentiable at the time under consideration, with $0<c<1$. Then $|b|^2=c(1-c)$, $g=\dot c^2+|\dot b|^2$, $S=1/[c(1-c)]$, and
$$\boxed{4gS-\dot\tau^2
=\frac{4(\operatorname{Im}(\bar b\dot b))^2}{c^2(1-c)^2}.} \tag{12}$$
Equality holds exactly when $\dot b=\mu b$ for some real $\mu$.

*Proof.* Idempotency gives $|b|^2=c(1-c)$ and differentiation gives
$$2\operatorname{Re}(\bar b\dot b)=\dot c(1-2c).$$
Also $\dot\tau=-\dot c/[c(1-c)]$. Put $r=c(1-c)$ and $J=\operatorname{Im}(\bar b\dot b)$. Then
$$4gS-\dot\tau^2
=\frac{4r\dot c^2+4r|\dot b|^2-\dot c^2}{r^2}.$$
The complex modulus identity and the derivative constraint give
$$r|\dot b|^2=|\bar b\dot b|^2
=\frac14\dot c^2(1-2c)^2+J^2.$$
The numerator is therefore
$$\dot c^2\big[4c(1-c)+(1-2c)^2-1\big]+4J^2=4J^2.$$
Since $b\ne0$, the condition $J=0$ says exactly that $\bar b\dot b$ is real, equivalently $\dot b=\mu b$ with $\mu\in\mathbb R$. $\square$

## 6. Relative entropy is stationary at coincident states

**Lemma 3 (scalar logarithm inequality).** For every $x>0$,
$$\log x\ge1-\frac1x,$$
with equality only at $x=1$.

*Proof.* The function $h(x)=\log x-1+1/x$ has $h(1)=0$ and $h'(x)=(x-1)/x^2$. It strictly decreases on $(0,1)$ and strictly increases on $(1,\infty)$, so its unique minimum is zero at $x=1$. $\square$

**Lemma 4 (self-contained nonnegativity of quantum relative entropy).** For full-rank finite-dimensional density matrices $\rho,\sigma$,
$$D(\rho\Vert\sigma)\ge0,$$
and directly from the definition, $D(\rho\Vert\rho)=0$.

*Proof.* Diagonalize
$$\rho=\sum_i p_i|u_i\rangle\langle u_i|,\qquad
\sigma=\sum_a s_a|v_a\rangle\langle v_a|,$$
with $p_i,s_a>0$ and $\sum_i p_i=\sum_a s_a=1$. Define $w_{ia}=|\langle u_i|v_a\rangle|^2$. Unitary changes of basis imply
$$\sum_a w_{ia}=\sum_i w_{ia}=1.$$
Expanding both traces in these eigenbases gives
$$D(\rho\Vert\sigma)
=\sum_{i,a}w_{ia}\,p_i\log\frac{p_i}{s_a}. \tag{13}$$
Lemma 3 with $x=p_i/s_a$, multiplied by $p_i$, gives
$$p_i\log\frac{p_i}{s_a}\ge p_i-s_a.$$
Therefore
$$D(\rho\Vert\sigma)
\ge\sum_{i,a}w_{ia}(p_i-s_a)
=\sum_i p_i-\sum_a s_a=0. \tag{14}$$
This proves nonnegativity without assuming that $\rho$ and $\sigma$ commute. The equality $D(\rho\Vert\rho)=0$ is immediate because every summand in (13), or the defining trace expression itself, vanishes when the two arguments coincide. (For the obstruction below only nonnegativity and this coincident-state value are used.) $\square$

**Theorem 3 (coincident-state stationarity).** Let $\rho(y)$ be a differentiable full-rank density-matrix path near $y=0$, keep $\rho_0:=\rho(0)$ fixed as the second argument, and define
$$f(y):=D(\rho(y)\Vert\rho_0).$$
If $f$ is differentiable at $0$, then
$$f(0)=0,\qquad f(y)\ge0,\qquad f'(0)=0. \tag{15}$$
If $f$ is twice differentiable, then additionally
$$f(y)=\frac12f''(0)y^2+o(y^2),\qquad f''(0)\ge0. \tag{16}$$
Differentiability is automatic for a $C^1$ full-rank path by Lemma 1's resolvent representation and the product rule.

*Proof.* Lemma 4 gives $f(y)\ge0$ and $f(0)=0$. For $h>0$, the two difference quotients obey
$$\frac{f(h)-f(0)}h\ge0,\qquad
\frac{f(-h)-f(0)}{-h}\le0.$$
Letting $h\downarrow0$ and using existence of the two-sided derivative forces $f'(0)=0$. Taylor expansion at a twice-differentiable local minimum gives (16); negativity of $f''(0)$ would produce negative values arbitrarily close to zero. $\square$

## 7. No-go against the linear trace-log increment

**Theorem 4 (same-reference obstruction).** With $f$ as in Theorem 3 and $\Delta Z$ as in Definition 4, there is no real constant $c$ and no two-sided neighborhood of $0$ on which
$$\Delta Z(y)=c\,f(y). \tag{17}$$

*Proof.* Definition 4 and the ordinary derivative of the logarithm give
$$\Delta Z(0)=0,\qquad (\Delta Z)'(0)=\frac1{20},\qquad
\Delta Z(y)=\frac y{20}+O(y^2). \tag{18}$$
Differentiating the hypothetical identity (17) at $y=0$ and using Theorem 3 would give
$$\frac1{20}=c\,f'(0)=0,$$
a contradiction. This includes $c=0$, since $\Delta Z$ is not the zero function. $\square$

The argument excludes a constant multiple with the **same fixed reference**. It does not address a moving reference, a $y$-dependent multiplier, a nonsmooth construction, or a differently specified functional.

## 8. Explicit diagonal-spectrum expansion

This check is independent of the general minimum argument. Define
$$p_1(y)=\frac{20+y}{70+3y},\qquad p_2(y)=\frac{50+2y}{70+3y},$$
and $q_j=p_j(0)$. Near zero these are positive and sum to one. Their classical same-reference relative entropy is
$$f_{\rm diag}(y):=\sum_{j=1}^2p_j(y)\log\frac{p_j(y)}{q_j}.$$
Then
$$\boxed{f_{\rm diag}(y)=\frac{y^2}{98000}+O(y^3)},\qquad
\boxed{f_{\rm diag}''(0)=\frac1{49000}}. \tag{19}$$

*Proof.* Direct differentiation gives
$$q_1=\frac27,\quad q_2=\frac57,\quad
p_1'(0)=\frac1{490},\quad p_2'(0)=-\frac1{490}.$$
Since $\sum_jp_j'(y)=0$,
$$f_{\rm diag}'(0)=\sum_jp_j'(0)\log\frac{p_j(0)}{q_j}=0.$$
Differentiating once more and evaluating at zero gives
$$f_{\rm diag}''(0)=\sum_j\frac{p_j'(0)^2}{q_j}
=\frac1{490^2}\left(\frac72+\frac75\right)
=\frac1{49000}.$$
Real analyticity near zero and Taylor's formula give the quadratic coefficient $\tfrac12f_{\rm diag}''(0)=1/98000$ and the $O(y^3)$ remainder. $\square$

These diagonal probabilities are only an artificially normalized spectrum used to test the entropy expansion. They do not turn an oblique operator into a physical density matrix. The positive quadratic Fisher coefficient in (19) is also distinct from any projector-form coefficient.

## 9. PREMISES LIST

1. **Finite-dimensional standard Hilbert spaces and fixed isometry $E$** — standing mathematical hypothesis; all used trace, adjoint, and block identities are expanded in the proofs.
2. **Differentiable orthogonal-projector path $P$** — assumed. The tangent equations (2)--(3) are proved.
3. **Interior covariance $0<C<I$ (Premise S1)** — assumed. It supplies real logarithms, inverses, and $S>0$. The boundary case is not treated.
4. **Definitions of $\tau,g,S,W,F,T$** — definitions, not empirical premises.
5. **Trace-log derivative and Cauchy--Schwarz** — proved in Lemmas 1--2, not imported as unproved assumptions.
6. **Hermitian generator and $\dot P=-i[H,P]$** — assumed only in Corollary 1 and Theorem 2. The relation $g=\|PHQ\|_F^2$ and the equality generator are proved.
7. **Full-rank finite-dimensional density matrices and fixed reference $\rho_0$** — assumed for Theorems 3--4.
8. **Differentiability of the same-reference relative entropy at zero** — stated explicitly in Theorem 3 and automatic for a $C^1$ full-rank path by the resolvent formula in Lemma 1. Only first differentiability is needed for the no-go; twice differentiability is used only for (16).
9. **Nonnegativity of quantum relative entropy** — proved from the scalar logarithm inequality in Lemmas 3--4, not cited.
10. **The explicit record $\Delta Z(y)=\log(1+y/20)$** — a definition of the record being compared. Its linear coefficient is computed directly. No contour or gravitational premise is used.
11. **The displayed diagonal probabilities** — definitions for the independent expansion only; their coefficients are computed directly.

There are no unproved named assumptions in the speed-limit or no-go proofs beyond the explicitly stated domain, smoothness, and generator hypotheses above.

## 10. What is not proved

- The results do not derive a gravitational field equation, a spacetime metric, an entropy--area law, or a physical unit conversion.
- The speed limit bounds the signed offset $\tau$, not von Neumann entropy production. The scalar $S$ is an inverse-covariance trace, not an entropy by definition.
- The speed proof is finite-dimensional and assumes strict interior covariance. It does not by itself extend to singular covariance or to infinite-dimensional trace-class settings.
- The no-go concerns ordinary same-reference relative entropy with the stated smoothness. It does not rule out every possible state pair, moving reference, relative-entropy variant, or nonlinear relation.
- The normalized diagonal-spectrum example is an algebraic illustration only; no physical state interpretation is established.
