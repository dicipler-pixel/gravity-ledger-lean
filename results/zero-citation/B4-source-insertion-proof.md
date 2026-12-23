# Independent source-insertion susceptibility fragment

## 1. Scope and notation

Work on $V=\mathbb C^n$ with its standard inner product, conjugate-linear in the first argument. Let $K$ be invertible and let $C$ be a fixed positively oriented contour separating a selected spectral set from the rest of the spectrum and from zero. Suppose that $\log z$ is holomorphic on the contour domain used below, and that the same contour remains admissible for $K+tB$ for sufficiently small $t$. Define

$$
R_z=(zI-K)^{-1},\qquad
P=\frac1{2\pi i}\oint_C R_z\,dz,
\qquad
Z_C(K)=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}R_z\,dz.
$$

These are definitions, not premises about gravity. The contour and logarithm hypotheses are the analytic premises of the response theorem.

## 2. First derivative, reconstructed from the resolvent

Differentiating $(zI-K-tB)R_z(t)=I$ gives $\partial_tR_z(t)|_0=R_zBR_z$. Consequently, using cyclicity of the finite trace and $\partial_zR_z=-R_z^2$,

$$
\begin{aligned}
\partial_tZ_C(K+tB)\big|_0
&=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(R_zBR_z)\,dz\\
&=-\frac1{2\pi i}\oint_C\log z\,\partial_z\operatorname{Tr}(BR_z)\,dz\\
&=\frac1{2\pi i}\oint_C z^{-1}\operatorname{Tr}(BR_z)\,dz .
\end{aligned}
$$

The last step is integration by parts on a closed contour. Holomorphic functional calculus evaluates the final resolvent integral as $K^{-1}P$ on the selected part and zero on the unselected part. Hence

$$
\boxed{\ \partial_tZ_C(K+tB)\big|_0=\operatorname{Tr}(PK^{-1}B).\ }
\tag{1}
$$

For $B=bb^\dagger$, put $A=PK^{-1}$. Then

$$
q_C(b):=\partial_tZ_C(K+tbb^\dagger)\big|_0
=\operatorname{Tr}(Abb^\dagger)=b^\dagger Ab.
\tag{2}
$$

If $C$ selects the whole spectrum, $P=I$ and (1) is the derivative of the chosen branch of $\log\det K$. At no point did this argument differentiate an eigenvector, so selected degeneracies and Jordan blocks cause no exception. This independent derivation is organized around the single operator $A=PK^{-1}$, rather than an eigenvalue-by-eigenvalue treatment.

## 3. Positive self-adjoint case and source tomography

Assume now that $K=K^\dagger>0$. Its finite spectral resolution is $K=\sum_\lambda\lambda P_\lambda$, with orthogonal eigenprojectors and multiplicities included. If $J$ is selected,

$$
A=PK^{-1}=\sum_{\lambda\in J}\lambda^{-1}P_\lambda.
\tag{3}
$$

Thus $A=A^\dagger\ge0$ and

$$
q_C(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\ge0.
\tag{4}
$$

Every coefficient on a selected eigenspace is strictly positive, so $q_C(b)=0$ exactly when $Pb=0$. The quadratic form also determines $A$. In an orthonormal basis,

$$
\begin{aligned}
A_{ii}&=q_C(e_i),\\
2\operatorname{Re}A_{ij}&=q_C(e_i+e_j)-q_C(e_i)-q_C(e_j),\\
-2\operatorname{Im}A_{ij}&=q_C(e_i+ie_j)-q_C(e_i)-q_C(e_j),\qquad i<j.
\end{aligned}
\tag{5}
$$

These follow by expansion; the last cross terms are $iA_{ij}-i\overline{A_{ij}}=-2\operatorname{Im}A_{ij}$. Equation (3) shows that $A$ is zero on $\ker P$ and strictly positive on $\operatorname{Ran}P$, so its support projection is exactly $P$. The result does not supply a physical inner product, realizable insertions, calibrated units, or probe access.

## 4. General obstruction to positivity for an oblique selection

**Lemma (accretive response excludes an oblique spectral projector).** Let $P$ be the spectral projector of an invertible $K$, and put $A=PK^{-1}$. If

$$
\operatorname{Re}b^\dagger Ab\ge0\qquad\text{for every }b\in V,
\tag{6}
$$

then $P=P^\dagger$. Thus, if $P$ is oblique, some probe has strictly negative real response.

**Proof.** Since $K$ commutes with its spectral projector, both $\operatorname{Ran}P$ and $\ker P=\operatorname{Ran}(I-P)$ are $K$-invariant. Invertibility gives

$$
\operatorname{Ran}A=\operatorname{Ran}P,\qquad \ker A=\ker P.
\tag{7}
$$

Let $H=(A+A^\dagger)/2$. Hypothesis (6) says $H\ge0$. If $x\in\ker A$, then $x^\dagger Hx=0$, and positivity implies $Hx=0$. Since $Ax=0$, this yields $A^\dagger x=0$. Hence $\ker A\subseteq\ker A^\dagger$; the kernels have equal dimension and therefore coincide. Taking orthogonal complements gives

$$
\operatorname{Ran}A=(\ker A^\dagger)^\perp=(\ker A)^\perp.
$$

By (7), $\operatorname{Ran}P=(\ker P)^\perp$. An idempotent whose range and kernel are orthogonal complements is the orthogonal projector onto its range. $\square$

This is only a necessary condition: when $P$ is orthogonal, positivity still depends on the selected block of $K^{-1}$. Positive self-adjointness is a clean sufficient condition, not a consequence of positive eigenvalues alone.

One scalar aggregate survives without self-adjointness. If all selected eigenvalues $\lambda_j$ are positive real, counted algebraically, then for every orthonormal basis

$$
\sum_iq_C(e_i)=\operatorname{Tr}A
=\operatorname{Tr}_{\operatorname{Ran}P}K^{-1}
=\sum_j\lambda_j^{-1}>0.
\tag{8}
$$

Jordan blocks do not change this trace. Equation (8) is not a positive response measure: individual summands can be negative or nonreal.

## 5. Exact oblique family and counterexamples

For real $a\ne0$ and distinct $\lambda,\mu>0$, generate an oblique example by similarity:

$$
S=\begin{pmatrix}1&a\\0&1\end{pmatrix},\qquad
K=S\begin{pmatrix}\lambda&0\\0&\mu\end{pmatrix}S^{-1}
=\begin{pmatrix}\lambda&a(\mu-\lambda)\\0&\mu\end{pmatrix},
$$

$$
P=S\begin{pmatrix}1&0\\0&0\end{pmatrix}S^{-1}
=\begin{pmatrix}1&-a\\0&0\end{pmatrix},\qquad
A=PK^{-1}=\frac1\lambda P
=\begin{pmatrix}1/\lambda&-a/\lambda\\0&0\end{pmatrix}.
$$

Both eigenvalues are positive, but $P\ne P^\dagger$. For a real probe $(x,y)^T$,

$$
q_C(x,y)=\frac{x^2-axy}{\lambda},\qquad
\det\frac{A+A^T}{2}=-\frac{a^2}{4\lambda^2}<0.
\tag{9}
$$

Thus even the real quadratic response is indefinite for every nonzero $a$, and $q_C(1,1)=(1-a)/\lambda<0$ when $a>1$.

The same number follows by differentiating the selected eigenvalue. At the base point, $r=(1,0)^T$ and $\ell=(1,-a)$ satisfy $Kr=\lambda r$, $\ell K=\lambda\ell$, and $\ell r=1$. For the simple eigenvalue branch under $K(t)=K+tbb^\dagger$, differentiating $K(t)r(t)=\lambda(t)r(t)$ and contracting with $\ell$ gives $\lambda'(0)=\ell bb^\dagger r/(\ell r)$. With $b=(1,1)^T$, $\lambda'(0)=1-a$, hence $\lambda'(0)/\lambda=(1-a)/\lambda$.

Two exact instances are

$$
K=\begin{pmatrix}2&9\\0&5\end{pmatrix},\quad
P=\begin{pmatrix}1&-3\\0&0\end{pmatrix},\quad
PK^{-1}=\begin{pmatrix}1/2&-3/2\\0&0\end{pmatrix},\quad
b=\begin{pmatrix}1\\1\end{pmatrix},
$$

for which $q_C(b)=-1$ and the selected eigenvalue has derivative $-2$; and the additional example

$$
K=\begin{pmatrix}3&8\\0&7\end{pmatrix},\quad
P=\begin{pmatrix}1&-2\\0&0\end{pmatrix},\quad
PK^{-1}=\begin{pmatrix}1/3&-2/3\\0&0\end{pmatrix},\quad
b=\begin{pmatrix}1\\1\end{pmatrix},
$$

for which $q_C(b)=-1/3$ and the selected eigenvalue has derivative $-1$. These are negative source responses, not negative thermodynamic energies.

## 6. Second source derivative and the projector term

For insertion directions $B$ and $D$, differentiating (1) gives

$$
\boxed{\ d^2Z_C[B,D]
=\operatorname{Tr}\!\left(dP[D]K^{-1}B-PK^{-1}DK^{-1}B\right).\ }
\tag{10}
$$

The first term is generally nonzero. Only for a full selection, or under a separately proved invariance of $P$, may it be dropped.

For a full selection and real symmetric positive definite $K$, let $G=K^{-1}$. Then

$$
d\log\det K[B]=\operatorname{Tr}(GB),\qquad
d^2\log\det K[B,D]=-\operatorname{Tr}(GDGB).
\tag{11}
$$

With $E_i=e_ie_i^T$, $B=E_i$, and $D=E_j$,

$$
\partial_sZ=G_{ii},\qquad
\partial_s\partial_tZ=-G_{ij}G_{ji}=-G_{ij}^2.
\tag{12}
$$

For the exact sign-control, take

$$
K=\begin{pmatrix}2&1\\1&3\end{pmatrix},\qquad
G=K^{-1}=\frac15\begin{pmatrix}3&-1\\-1&2\end{pmatrix}.
$$

For $K(s,t)=K+sE_1+tE_2$, its lower eigenvalue is

$$
\lambda(s,t)=\frac{5+s+t-\sqrt{(s-t-1)^2+4}}2.
$$

At zero, with $r=\sqrt5$ and $\lambda_0=(5-r)/2$,

$$
\lambda_s=\frac{r+1}{2r},\qquad
\lambda_t=\frac{r-1}{2r},\qquad
\lambda_{st}=\frac{2}{5r},\qquad
\lambda_s\lambda_t=\frac15.
$$

Therefore

$$
\partial_s\partial_t\log\lambda(0,0)
=\frac{\lambda_{st}}{\lambda_0}-\frac{\lambda_s\lambda_t}{\lambda_0^2}
=\frac{2\lambda_0-r}{5r\lambda_0^2}
=\frac{r-1}{50}>0,
\tag{13}
$$

where $\lambda_0^2=5\lambda_0-5$ gives the last simplification. The full log-determinant mixed derivative is instead $-G_{12}^2=-1/25<0$. An independent normalized-eigenvector perturbation calculation in the script gives the same coefficient. No universal sign for a selected second response follows from the full determinant formula.

## 7. Susceptibility is not a spatial force

The variables $s,t$ are source strengths, not physical separation. If a separately specified kernel obeys $G_{ij}\sim c/r$, the mixed full log weight has leading term $-stc^2/r^2$. Its radial derivative scales as $r^{-3}$, and even that operation is not a force law unless an energy interpretation is supplied.

A sufficient additional model is the physical static quadratic energy

$$
\mathcal E(\phi;J)=\frac12\phi^TK\phi-J^T\phi,
\qquad K=K^T>0.
\tag{14}
$$

Completing the square gives

$$
\mathcal E(\phi;J)
=\frac12(\phi-GJ)^TK(\phi-GJ)-\frac12J^TGJ.
$$

Hence $\phi_*=GJ$ is the unique minimizer and $\mathcal E_*(J)=-J^TGJ/2$. For $J=q_1e_i+q_2e_j$, the interaction term is $V_{ij}=-q_1q_2G_{ij}$. If the model separately asserts $G_{ij}\sim c/r$ and identifies force with $-\partial_rV_{ij}$, its magnitude has inverse-square scaling. That conclusion uses the quadratic physical energy, source calibration, kernel asymptotic, and force identification. None follows from a trace-log susceptibility alone, and no gravitational field equation is claimed here.

## 8. Premise ledger for a zero-citation presentation

### Proved in this fragment

1. The resolvent derivative, trace steps, closed-contour integration by parts, and first response formula (1).
2. The positive self-adjoint response, its exact silent subspace, and polarization formulas.
3. The accretivity-implies-orthogonality lemma and aggregate trace identity.
4. The exact oblique family, both explicit negative-response matrices, and eigenvalue-derivative check.
5. The selected and full second derivatives and exact sign-control.
6. The quadratic-energy elimination and conditional interaction term.

### Analytic hypotheses and internal prerequisites

1. **ASSUMED:** $K$ is invertible; $C$ remains admissible under the stated small insertions; a holomorphic logarithm exists on the stated contour domain, excluding zero.
2. **PROOF SKETCH TO INCLUDE:** differentiation under the contour integral follows from compactness of $C$ and uniform resolvent bounds, by estimating the difference quotients uniformly.
3. **DEFINITION/PROOF SKETCH TO INCLUDE:** holomorphic functional calculus is defined by the resolvent contour integral; the needed evaluation is $K^{-1}P=(2\pi i)^{-1}\oint_Cz^{-1}R_z\,dz$ on the selected component.
4. **PROOF SKETCH TO INCLUDE:** the Hermitian spectral resolution follows by induction: maximize $x^\dagger Kx$ on the unit sphere, obtain one eigenvector from the first-order condition, restrict to its orthogonal complement, and repeat. If omitted, finite spectral resolution is an explicit assumption.
5. **PROOF SKETCH TO INCLUDE:** simple-eigenvalue branches are locally smooth by implicit differentiation of the characteristic polynomial at a root with nonzero first derivative; contraction with a left eigenvector then gives the derivative formula.

### Extra physical premises

A known physical inner product, realizable calibrated insertions, and sufficient probe access are required for tomography. A force claim additionally requires (14), an identification of $J$ with physical sources, a spatial Green-kernel asymptotic, and the force/energy identification. These are not established by the matrix response theorem.

## 9. Edition 8 audit outcome

No false statement was found in the audited source-response statements as printed. In particular, $(\sqrt5-1)/50$ and $-1/25$ reproduce. Three corrections would be necessary only for stronger variants:

- Positive eigenvalues of a general invertible $K$ do not imply positive probe response; use positive self-adjointness or another explicit accretivity hypothesis.
- A selected second derivative must include $dP[D]$ as in (10); the full-spectrum formula alone is insufficient.
- A source Hessian is a susceptibility, not an inverse-square spatial force; Section 7 lists separate required premises.

The exact script and exit-zero output are `source_check.py` and `source_check.out`. Its characteristic-root and eigenvalue-perturbation calculations independently confirm the coefficient, not replace the proofs.
