.ultramath/smxx6xie6/m7/proof.md

# A6. Source insertion, positive selected weight, and the oblique obstruction

All matrices below are finite complex matrices. There are no literature references. The two background facts used are stated explicitly in §2 with proof sketches; everything specific to the source response is proved from them.

## 1. Numbered definitions and standing hypotheses

**Definition 1 (inner product and adjoint).** On $\mathbb C^n$, use the inner product linear in its second argument, and write $b^\dagger$ for the conjugate transpose of $b$. Thus $\operatorname{Tr}(Abb^\dagger)=b^\dagger Ab$ for every $A\in M_n(\mathbb C)$.

**Definition 2 (an admissible logarithmic contour).** Let $K\in M_n(\mathbb C)$. An *admissible logarithmic contour* is a positively oriented, piecewise-$C^1$, simple closed contour $C$, with bounded interior $\Omega$, such that:

1. no eigenvalue of $K$ lies on $C$;
2. the selected set is $J:=\sigma(K)\cap\Omega$, and every unselected eigenvalue lies outside $\Omega\cup C$;
3. there are an open set $U\supset\overline\Omega$ and a holomorphic function $\ell:U\to\mathbb C$ satisfying $\exp\ell(z)=z$ and $\ell'(z)=z^{-1}$.

In particular $0\notin U$, hence $0$ is outside $C$. No assumption of diagonalizability or normality is made. Write $\log z=\ell(z)$ on $U$.

**Definition 3 (resolvent, selected projector, and selected trace-log).** For $z\in C$, put
$$R(z)=(zI-K)^{-1},$$
and define
$$P_C(K):=\frac1{2\pi i}\oint_C R(z)\,dz,\qquad
Z_C(K):=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}R(z)\,dz.$$
When $K$ is clear, write $P_C=P_C(K)$.

**Definition 4 (rank-one source response).** For $b\in\mathbb C^n$ and real $t$, the source family is $K(t)=K+tbb^\dagger$. Whenever $C$ remains admissible, define
$$q_C(b):=\left.\frac{d}{dt}Z_C(K+tbb^\dagger)\right|_{t=0}.$$
More generally, a fixed $B\in M_n(\mathbb C)$ gives the source family $K+tB$. The word *susceptibility* below means only a derivative with respect to such a source strength, not a derivative with respect to spatial position.

## 2. Explicit background premises, with proof sketches

**Background Premise BC (basic contour calculus).** We use closed-contour integration by parts, invariance of integrals of rational matrix entries under deformation avoiding their poles, and
$$\frac1{2\pi i}\oint_C(z-\lambda)^{-1}\,dz=
\begin{cases}1,&\lambda\in\Omega,\\0,&\lambda\notin\overline\Omega.\end{cases}\tag{BC}$$

*Self-contained proof sketch.* Integration by parts follows by parametrizing each $C^1$ piece and applying the one-variable product rule; the endpoint terms cancel on a closed contour. For rational functions, partial fractions reduce closed integrals to polynomials and powers $(z-a)^{-m}$. Polynomial terms and terms with $m\ge2$ have explicit primitives, so their closed integrals vanish. For $m=1$, deform through a pole-free region to a small circle about $a$ when $a$ is inside, and parametrize $z=a+re^{i\theta}$; the integral is $2\pi i$. If $a$ is outside, the integrand has a local primitive throughout a polygonal approximation of the enclosed region, and the integral is zero. The required deformation principle for rational functions can itself be proved by triangulating a pole-free deformation region and using complex differentiability on triangles (the bisection/Goursat argument). This is the only contour-analysis input; no named functional-calculus theorem is invoked.

**Background Premise EV (extreme value on a finite unit sphere).** A continuous real function on $\{x\in\mathbb C^n:x^\dagger x=1\}$ attains a maximum.

*Self-contained proof sketch.* Identify $\mathbb C^n$ with $\mathbb R^{2n}$. The sphere is closed and bounded. Repeated bisection of a bounding cube gives a convergent subsequence of any bounded sequence; closedness preserves the limit. If a continuous $f$ were unbounded on the sphere, a sequence on which $|f|$ tends to infinity would have a convergent subsequence, contradicting continuity. Taking a sequence approaching $\sup f$ and then a convergent subsequence gives a maximizer.

## 3. Elementary resolvent lemmas

**Lemma 1 (a contour integral involving $z^{-1}$).** Under Definition 2,
$$\frac1{2\pi i}\oint_Cz^{-1}R(z)\,dz=P_CK^{-1}.\tag{1}$$

*Proof.* From $R(z)(zI-K)=I$ we obtain $R(z)K=zR(z)-I$. Right-multiplying by $K^{-1}$ gives
$$R(z)=zR(z)K^{-1}-K^{-1},$$
and hence
$$z^{-1}R(z)=R(z)K^{-1}-z^{-1}K^{-1}.\tag{2}$$
Because $z^{-1}=\ell'(z)$ on $U$, its integral around the closed contour is zero. Integrating (2) proves (1). $\square$

**Lemma 2 (uniform source expansion).** Fix $B$ and put $R_t(z)=(zI-K-tB)^{-1}$. There are $\delta,C_0>0$ such that, for $|t|<\delta$ and all $z\in C$, $R_t(z)$ exists and
$$R_t(z)=R(z)+tR(z)BR(z)+t^2E_t(z),\qquad \|E_t(z)\|\le C_0.\tag{3}$$

*Proof.* The compact contour $C$ has no eigenvalue of $K$, so $M:=\max_{z\in C}\|R(z)\|$ is finite. The identity
$$zI-K-tB=(zI-K)(I-tR(z)B)$$
and the convergent geometric series for $|t|M\|B\|<1$ give
$$R_t(z)=(I-tR(z)B)^{-1}R(z)
=R(z)+tR(z)BR(z)+\sum_{m\ge2}t^m(R(z)B)^mR(z).$$
The last series has a uniform quadratic bound. $\square$

## 4. Theorem 26: the complete selected source derivative

**Theorem 1 (selected trace-log source derivative).** Let $K$ be invertible and let $C$ be admissible as in Definition 2. For every fixed $B\in M_n(\mathbb C)$,
$$\boxed{\left.\frac{d}{dt}Z_C(K+tB)\right|_{0}
=\operatorname{Tr}(P_CK^{-1}B).}\tag{4}$$
In particular, for $B=bb^\dagger$,
$$q_C(b)=b^\dagger P_CK^{-1}b.\tag{5}$$
The formula holds with degeneracies and nontrivial Jordan blocks inside the selected cluster.

*Proof.* Lemma 2 makes $C$ pole-free for $K+tB$ for all sufficiently small $t$ and justifies differentiating under the finite contour integral. At $t=0$,
$$\begin{aligned}
\left.\frac{d}{dt}Z_C(K+tB)\right|_0
&=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(RBR)\,dz\\
&=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(BR^2)\,dz,
\end{aligned}\tag{6}$$
where the second equality is trace cyclicity. Since $\partial_zR=-R^2$ and $\partial_z\operatorname{Tr}(BR)=\operatorname{Tr}(B\partial_zR)$, (6) equals
$$-\frac1{2\pi i}\oint_C\log z\,\partial_z\operatorname{Tr}(BR)\,dz
=\frac1{2\pi i}\oint_Cz^{-1}\operatorname{Tr}(BR)\,dz.$$
The last step is closed-contour integration by parts and $\ell'(z)=z^{-1}$. Lemma 1 now gives
$$\frac1{2\pi i}\oint_Cz^{-1}\operatorname{Tr}(BR)\,dz
=\operatorname{Tr}(BP_CK^{-1})=\operatorname{Tr}(P_CK^{-1}B).$$
For $B=bb^\dagger$, Definition 1 gives (5). No eigenvector was differentiated, and no diagonalizability assumption entered. $\square$

### Full-spectrum specialization and an independent determinant check

**Proposition 2 (full trace-log).** If $C$ encloses all of $\sigma(K)$ and satisfies the logarithm condition in Definition 2, then $P_C=I$, and (4) becomes
$$\left.\frac{d}{dt}Z_C(K+tB)\right|_0=\operatorname{Tr}(K^{-1}B).\tag{7}$$
This agrees with the derivative of a locally smooth branch of $\log\det(K+tB)$.

*Proof.* Deform $C$, avoiding the finite set $\sigma(K)$, to a circle $|z|=\rho$ with $\rho>\|K\|$; this is legitimate for each rational resolvent entry by BC. On that circle,
$$R(z)=z^{-1}(I-z^{-1}K)^{-1}=\sum_{m=0}^{\infty}K^m z^{-m-1}$$
uniformly. Direct parametrization gives $(2\pi i)^{-1}\oint z^{-m-1}dz=1$ for $m=0$ and $0$ otherwise. Thus $P_C=I$, and Theorem 1 gives (7).

Independently, $\det(K+tB)=\det K\,\det(I+tK^{-1}B)$. In the Leibniz expansion of $\det(I+tX)$, every term without a diagonal linear factor has at least two factors of $t$: a permutation moving exactly one point cannot exist. Therefore
$$\det(I+tX)=1+t\operatorname{Tr}X+O(t^2).\tag{8}$$
Taking the local logarithmic derivative with $X=K^{-1}B$ proves the determinant form of (7). $\square$

## 5. Positive self-adjoint selection

We first prove the finite spectral resolution used below, rather than importing it as an unnamed theorem.

**Lemma 3 (finite Hermitian spectral resolution).** If $K=K^\dagger$, there are distinct real $\lambda$ and orthogonal projectors $P_\lambda$ such that
$$P_\lambda^2=P_\lambda=P_\lambda^\dagger,\qquad P_\lambda P_\mu=0\ (\lambda\ne\mu),\qquad
I=\sum_\lambda P_\lambda,\qquad K=\sum_\lambda\lambda P_\lambda.\tag{9}$$
If $K>0$, every $\lambda$ is positive.

*Proof.* By EV, $x^\dagger Kx$ attains its maximum on the unit sphere at some $u$. Put $\mu=u^\dagger Ku$. For any $v\perp u$, maximize along $x_\varepsilon=(u+\varepsilon v)/\|u+\varepsilon v\|$. Hermiticity gives
$$x_\varepsilon^\dagger Kx_\varepsilon
=\frac{\mu+2\varepsilon\operatorname{Re}(v^\dagger Ku)+\varepsilon^2v^\dagger Kv}
{1+\varepsilon^2v^\dagger v}.$$
The derivative at zero is $2\operatorname{Re}(v^\dagger Ku)$, so it vanishes. Replacing $v$ by $iv$ also gives $2\operatorname{Im}(v^\dagger Ku)=0$, using $\operatorname{Re}(-iw)=\operatorname{Im}w$. Hence $v^\dagger Ku=0$ for every $v\perp u$. Since $Ku-\mu u\perp u$, taking $v=Ku-\mu u$ yields $Ku=\mu u$. Also $u^\perp$ is invariant: for $v\perp u$, $u^\dagger Kv=(Ku)^\dagger v=\mu u^\dagger v=0$. Restrict to $u^\perp$ and repeat; dimension decreases until an orthonormal eigenbasis is obtained. Summing $uu^\dagger$ over eigenvectors with the same eigenvalue gives (9). Positivity follows from $\lambda=u^\dagger Ku>0$ on each unit eigenvector. $\square$

**Lemma 4 (contour selects precisely the orthogonal eigenprojectors).** Let $K=K^\dagger>0$, and let $C$ enclose exactly the subset $J$ of its spectrum. Then
$$P_C=\sum_{\lambda\in J}P_\lambda,\qquad
A:=P_CK^{-1}=\sum_{\lambda\in J}\lambda^{-1}P_\lambda.\tag{10}$$

*Proof.* From (9), $zI-K=\sum_\lambda(z-\lambda)P_\lambda$, so orthogonality gives
$$R(z)=\sum_\lambda(z-\lambda)^{-1}P_\lambda.$$
Integrate term by term and apply (BC). This proves the first equality. The second follows from $K^{-1}=\sum_\lambda\lambda^{-1}P_\lambda$ and orthogonality. $\square$

**Corollary 5 (positive selected spectral weight and silent probes).** Under the hypotheses of Lemma 4,
$$\boxed{q_C(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\ge0.}\tag{11}$$
Moreover,
$$q_C(b)=0\quad\Longleftrightarrow\quad P_Cb=0.\tag{12}$$
Thus $q_C$ is strictly positive on every nonzero vector in $\operatorname{Ran}P_C$, while a source supported entirely in $\ker P_C$ is silent even though the selected cluster and its record exist.

*Proof.* Equation (5) and Lemma 4 give (11). Every coefficient $\lambda^{-1}$ is strictly positive, so a sum of nonnegative terms vanishes exactly when $P_\lambda b=0$ for every selected $\lambda$, equivalently $P_Cb=0$. $\square$

**Corollary 6 (complete finite source tomography).** In a known orthonormal basis $\{e_i\}$, let $A_{ij}=e_i^\dagger Ae_j$. Measurements of $q_C$ at $e_i$, $e_i+e_j$, and $e_i+ie_j$ for $i<j$ determine
$$\begin{aligned}
A_{ii}&=q_C(e_i),\\
2\operatorname{Re}A_{ij}&=q_C(e_i+e_j)-q_C(e_i)-q_C(e_j),\\
-2\operatorname{Im}A_{ij}&=q_C(e_i+ie_j)-q_C(e_i)-q_C(e_j).
\end{aligned}\tag{13}$$
The orthogonal support projection of $A$ is exactly $P_C$. Hence the whole family of calibrated source derivatives determines the selected subspace; the unperturbed scalar $Z_C$ alone does not.

*Proof.* Expand the Hermitian quadratic forms. For $b=e_i+e_j$, the off-diagonal contribution is $A_{ij}+A_{ji}=2\operatorname{Re}A_{ij}$. For $b=e_i+ie_j$, it is
$$iA_{ij}-iA_{ji}=i(A_{ij}-A_{ij}^*)=-2\operatorname{Im}A_{ij}.$$
Diagonal terms have coefficients $1$ in both probes, yielding (13). By (10), $A$ is zero on $\ker P_C$ and is a positive definite Hermitian operator on $\operatorname{Ran}P_C$; therefore $\operatorname{Ran}A=\operatorname{Ran}P_C$. $\square$

## 6. Why positive eigenvalues alone do not suffice

**Lemma 7 (general diagonalizable response).** Let $K=S\operatorname{diag}(\lambda_1,\ldots,\lambda_n)S^{-1}$ with nonzero eigenvalues, and select a set $J$ by an admissible contour. Put $r_a=Se_a$ and let $\ell_a=e_a^TS^{-1}$ be the corresponding left row, so $\ell_ar_c=\delta_{ac}$. Then
$$P_C=\sum_{a\in J}r_a\ell_a,\qquad
P_CK^{-1}=\sum_{a\in J}\lambda_a^{-1}r_a\ell_a,$$
and consequently
$$q_C(b)=\sum_{a\in J}\lambda_a^{-1}(b^\dagger r_a)(\ell_ab).\tag{14}$$
The product $(b^\dagger r_a)(\ell_ab)$ need not be a squared norm, or even be real and nonnegative, unless additional orthogonality is supplied.

*Proof.* Similarity gives $R(z)=S(zI-\operatorname{diag}\lambda)^{-1}S^{-1}$. Integrate and use (BC), then multiply by $K^{-1}=S\operatorname{diag}(\lambda_a^{-1})S^{-1}$. Equation (14) is (5). $\square$

**Counterexample 8 (the stated oblique example, checked two ways).** Take
$$S=\begin{pmatrix}1&3\\0&1\end{pmatrix},\qquad
K=S\begin{pmatrix}2&0\\0&5\end{pmatrix}S^{-1}
=\begin{pmatrix}2&9\\0&5\end{pmatrix},$$
select only the eigenvalue $2$, and take $b=(1,1)^T$. Then
$$P_C=S\begin{pmatrix}1&0\\0&0\end{pmatrix}S^{-1}
=\begin{pmatrix}1&-3\\0&0\end{pmatrix},\qquad
K^{-1}=\begin{pmatrix}\tfrac12&-\tfrac9{10}\\0&\tfrac15\end{pmatrix},$$
so
$$P_CK^{-1}=\begin{pmatrix}\tfrac12&-\tfrac32\\0&0\end{pmatrix},
\qquad \boxed{q_C(b)=b^TP_CK^{-1}b=-1.}\tag{15}$$
Both eigenvalues $2,5$ are positive, but $P_C\ne P_C^\dagger$, and $q_C$ is negative even for this real matrix and real source.

*Independent eigenvalue check.* Here $bb^T=\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$ and
$$K+tbb^T=\begin{pmatrix}2+t&9+t\\t&5+t\end{pmatrix}.$$
Its characteristic polynomial is exactly
$$\chi_t(x)=x^2-(7+2t)x+10-2t.$$
Near $t=0$, the root tending to $2$ is
$$\lambda_-(t)=\frac{7+2t-\sqrt{9+36t+4t^2}}2.$$
Thus $\lambda_-(0)=2$ and
$$\lambda_-'(0)=1-\frac{36}{4\sqrt9}=-2.$$
The selected trace-log is $\log\lambda_-(t)$, so its derivative is $\lambda_-'(0)/\lambda_-(0)=-1$, agreeing with (15). The other root tends to $5$, so a sufficiently small contour around $2$ remains admissible for sufficiently small $|t|$. $\square$

This is not a negative thermodynamic energy and not a counterexample to Corollary 5. It shows precisely that positive eigenvalues without self-adjointness (or an equivalent positive-response premise) do not make an oblique selected response a positive measure.

## 7. PREMISES LIST

1. **Finite complex matrix algebra** — proved where used: trace cyclicity, adjoints, resolvent identities, matrix geometric series, and determinant expansion (8).
2. **BC, basic contour calculus** — explicitly named background assumption; exact statements and a self-contained proof sketch are in §2. Used for closed integration by parts, rational-contour deformation, and the scalar residue evaluation. No general holomorphic functional calculus or Jordan theorem is assumed.
3. **EV, extreme value on a finite unit sphere** — explicitly named background assumption; a self-contained compactness proof sketch is in §2. Used only to prove the Hermitian spectral resolution in Lemma 3.
4. **Admissibility and analytic-log hypotheses of Definition 2** — premises of Theorem 1, not proved from invertibility alone. They include fixed-contour separation and exclusion of zero.
5. **Positive self-adjointness $K=K^\dagger>0$** — premise of Lemma 4 and Corollaries 5–6, not of Theorem 1. It is essential for positivity and support tomography.
6. **Known orthonormal basis and measurable calibrated probes** — premises only of the tomography interpretation in Corollary 6. No physical implementability is proved.
7. **Simple eigenvalue regularity** — not assumed in Theorem 1 or Corollary 5. The explicit quadratic formula is used only for the independent check in Counterexample 8.

## 8. Scope and what is not proved

- Theorem 1 is finite-dimensional. Trace-class, closed-operator, contour, and branch hypotheses for an infinite-dimensional extension are not supplied here.
- Positivity is proved for the rank-one Hermitian source $bb^\dagger$ with positive self-adjoint $K$. For arbitrary $B$, or for nonnormal $K$, the derivative need not be real or nonnegative.
- A zero response means only $P_Cb=0$ in the positive setting; it does not imply that the selected cluster is empty.
- No physical calibration, optical source, gravitational mass identification, spatial force, or gravitational field equation follows from these source derivatives. In particular, (4), (7), and (11) are source susceptibilities, not variational Einstein equations.
- No failed algebraic direction is being concealed: the contour proof, the positive support statement, and the printed oblique numerical values were all independently checked above. The positive conclusion fails precisely when the self-adjoint/orthogonal-selection premise is removed.
