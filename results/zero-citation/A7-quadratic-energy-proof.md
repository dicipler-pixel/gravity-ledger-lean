# A7: quadratic elimination, source Hessians, and the zero-time memory weight

This fragment is self-contained. It uses no literature citations. Every calculus or matrix identity used below is proved here. The physical energy law, a continuum Green function, and a mass calibration are separate premises; they are not consequences of a trace-logarithm.

## 1. Numbered definitions and premises

**Definition 1 (finite quadratic model).** Let $\mathbb R^n$ have its standard inner product, let $K=K^T$ be positive definite, and put $G=K^{-1}$. Let $e_i$ be the standard basis vectors and $E_i=e_ie_i^T$. For a source vector $J\in\mathbb R^n$, define
$$
\mathcal E(\phi;J)=\frac12\phi^TK\phi-J^T\phi,\qquad \phi\in\mathbb R^n.
$$
The symbols $G_{ij}$ always mean entries of this inverse matrix, not a spacetime metric.

**Definition 2 (source coordinates and position coordinates).** A *local source-strength variation* changes $J$ in direction $e_i$. A *local stiffness insertion* changes $K$ by $sE_i$. A *position variation* changes a spatial parameter on which $K$, and hence $G$, depends while $J$ is held fixed. These are three different operations.

**Definition 3 (full and selected logarithmic records).** For sufficiently small real $s,t$, define
$$
Z(s,t)=\log\det(K+sE_i+tE_j).
$$
For a simple isolated eigenvalue $\lambda>0$ of a symmetric positive-definite matrix, with normalized eigenvector $u$ and spectral projector $P=uu^T$, define its selected record by $Z_\lambda=\log\lambda$.

**Definition 4 (eliminated energy and force).** Write $\mathcal E_*(J)=\min_\phi\mathcal E(\phi;J)$. If a physical position coordinate $x$ enters through $K(x)$, the generalized force conjugate to $x$, after eliminating $\phi$ and holding calibrated sources fixed, is
$$
F_x=-\frac{\partial\mathcal E_*}{\partial x}\Big|_J.
$$
This force convention is part of the physical model.

**Definition 5 (block coupling and memory kernel).** On a finite complex Hilbert space, let $H=H^\dagger$, and let $P=P^2=P^\dagger$. In the decomposition $\operatorname{Ran}P\oplus\ker P$, write
$$
H=\begin{pmatrix}A&B\\B^\dagger&D\end{pmatrix},\qquad
P=\begin{pmatrix}I&0\\0&0\end{pmatrix},\qquad C=[H,P].
$$
Define $\mathcal K(t)=Be^{-itD}B^\dagger$ and $q(X)=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2)$. Time is measured in units with $\hbar=1$.

The premises are therefore:

* **P1 (matrix hypothesis).** $K$ is real symmetric positive definite. This is a hypothesis of the finite theorems, not an asserted property of every operator.
* **P2 (energy premise).** The physical static energy is exactly the quadratic expression in Definition 1, and the physical field is eliminated by minimizing it. The algebra is proved below; the physical identification is assumed.
* **P3 (calibration premise).** When a force is computed, sources are held fixed and the spatial dependence of $G$ is specified. Any separation-independent self-energy subtraction must be justified separately.
* **P4 (optional continuum premises).** For the two displayed examples only, assume either the isolated three-dimensional Poisson Green function $G(r)=1/(4\pi r)$ or the Yukawa Green function $G(r)=e^{-mr}/(4\pi r)$. Neither is derived from an arbitrary finite $K$.
* **P5 (optional gravitational calibration).** The Newtonian identification additionally assumes $q_i=\sqrt{4\pi G_N}\,m_i$, universal mass coupling, energy units, and the stated inertial force law.
* **P6 (selection hypothesis).** The general selected-record derivative is proved for a simple positive eigenvalue with a fixed spectral gap and a smooth normalized eigenvector choice. The exact $2\times2$ calculation below needs no perturbation theorem.
* **P7 (memory-model premise).** For the dynamical derivation of $\mathcal K$, the finite retained-hidden equations are exactly $i\dot x=Ax+By$ and $i\dot y=B^\dagger x+Dy$. The elimination is then proved, not postulated.

## 2. Determinant and inverse differential identities

**Lemma 1 (derivative of an inverse).** If $K(u)$ is invertible and differentiable, then in a direction $C$,
$$
dK^{-1}[C]=-K^{-1}CK^{-1}.
$$

*Proof.* Differentiate $KK^{-1}=I$. The product rule gives $CK^{-1}+K\,dK^{-1}[C]=0$. Multiply on the left by $K^{-1}$. $\square$

**Lemma 2 (first and second full log-determinant derivatives).** For positive-definite $K$ and symmetric directions $B,C$,
$$
d\log\det K[B]=\operatorname{Tr}(K^{-1}B),
$$
and
$$
d^2\log\det K[B,C]=-\operatorname{Tr}(K^{-1}CK^{-1}B).
$$

*Proof.* For a matrix $X$ and scalar $\varepsilon$,
$$
\det(I+\varepsilon X)=1+\varepsilon\operatorname{Tr}X+O(\varepsilon^2).
$$
Indeed, in the permutation expansion of the determinant, the terms of order zero and one come only from the identity permutation: there is no permutation moving exactly one index. Consequently
$$
\begin{aligned}
\det(K+\varepsilon B)
&=\det K\,\det(I+\varepsilon K^{-1}B)\\
&=\det K\,\bigl(1+\varepsilon\operatorname{Tr}(K^{-1}B)+O(\varepsilon^2)\bigr).
\end{aligned}
$$
Thus $d\det K[B]=\det K\,\operatorname{Tr}(K^{-1}B)$. Since $\det K>0$, differentiating the ordinary real logarithm proves the first formula. Differentiate that formula in direction $C$ and use Lemma 1:
$$
d^2\log\det K[B,C]
=\operatorname{Tr}(dK^{-1}[C]B)
=-\operatorname{Tr}(K^{-1}CK^{-1}B).
$$
The order inside the trace is exactly the displayed order. $\square$

**Theorem 1 (full local-insertion Hessian).** With $Z$ as in Definition 3,
$$
\partial_sZ(0,0)=G_{ii},\qquad
\partial_s\partial_tZ(0,0)=-G_{ij}G_{ji}=-G_{ij}^2.
$$

*Proof.* Apply Lemma 2 with $B=E_i$, $C=E_j$. For the first derivative,
$$
\operatorname{Tr}(GE_i)=\operatorname{Tr}(Ge_ie_i^T)=e_i^TGe_i=G_{ii}.
$$
For the second,
$$
GE_jGE_i=(e_j^TGe_i)\,Ge_je_i^T,
$$
whose trace is $G_{ji}G_{ij}$. Symmetry of $G$ gives the final square. $\square$

An off-diagonal first derivative is not supplied by a diagonal insertion $E_i$. If $i\ne j$ and $B=(e_ie_j^T+e_je_i^T)/2$, then directly $\operatorname{Tr}(GB)=G_{ij}$.

## 3. Quadratic-energy elimination and the actual force derivative

**Theorem 2 (unique elimination and source Hessian).** Under P1,
$$
\phi_*=GJ,\qquad \mathcal E_*(J)=-\frac12J^TGJ.
$$
The minimizer is unique. Moreover
$$
\frac{\partial^2\mathcal E_*}{\partial J_i\partial J_j}=-G_{ij}.
$$
For $J=q_1e_i+q_2e_j$,
$$
\mathcal E_*=-\frac12q_1^2G_{ii}-q_1q_2G_{ij}-\frac12q_2^2G_{jj},
$$
so the two-source cross term is $V_{ij}=-q_1q_2G_{ij}$.

*Proof.* Since $K=K^T$ and $G=K^{-1}$, direct expansion gives
$$
\begin{aligned}
\frac12(\phi-GJ)^TK(\phi-GJ)
&=\frac12\phi^TK\phi-\phi^TKGJ+\frac12J^TGKGJ\\
&=\frac12\phi^TK\phi-J^T\phi+\frac12J^TGJ.
\end{aligned}
$$
Hence
$$
\mathcal E(\phi;J)=\frac12(\phi-GJ)^TK(\phi-GJ)-\frac12J^TGJ.
$$
Positive definiteness makes the first term nonnegative, with zero exactly when $\phi=GJ$. The remaining formulas follow by expansion and by differentiating the symmetric quadratic polynomial. $\square$

**Corollary 1 (force uses a position derivative, not a source Hessian).** If $K$ depends on $x$ and $J$ is fixed, then
$$
F_x=\frac12J^T(\partial_xG)J,
\qquad \partial_xG=-G(\partial_xK)G.
$$
In particular, keeping only the pair term gives $F_x=q_1q_2\,\partial_xG_{ij}$. The source Hessian $-G_{ij}$ and the force $q_1q_2\,\partial_xG_{ij}$ are not the same derivative. If self terms vary with $x$, they also contribute to the force.

*Proof.* Differentiate Theorem 2 and use Lemma 1. $\square$

**Conditional radial examples.** Under P4, after omitting separation-independent self energies, the Poisson example has
$$
V(r)=-\frac{q_1q_2}{4\pi r},\qquad
F_r=-V'(r)=-\frac{q_1q_2}{4\pi r^2}.
$$
Thus equal-sign sources attract under Definition 4. The Yukawa example has
$$
F_r=-\frac{q_1q_2}{4\pi r^2}e^{-mr}(1+mr).
$$
Both displays follow by elementary differentiation. Under the additional premise P5, the first display becomes $V=-G_Nm_1m_2/r$ and $F_r=-G_Nm_1m_2/r^2$. This substitution does not derive P4 or P5.

### 3.1 Exact Gaussian counterpart

Define, with a dimensionless exponent,
$$
\mathcal Z(J)=\int_{\mathbb R^n}
\exp\!\left[-\frac12\phi^TK\phi+J^T\phi\right]\,d\phi.
$$

**Theorem 3 (Gaussian elimination).**
$$
\log\mathcal Z(J)=\frac n2\log(2\pi)-\frac12\log\det K
+\frac12J^TGJ.
$$
In particular the determinant term and the source-exchange term coexist and are distinct.

*Proof.* Complete the square as in Theorem 2 and translate $y=\phi-GJ$; translation has Jacobian one. Therefore
$$
\mathcal Z(J)=e^{J^TGJ/2}\int_{\mathbb R^n}e^{-y^TKy/2}\,dy.
$$
It remains to evaluate the source-independent integral without citing a Gaussian formula. Choose an orthogonal $O$ with $O^TKO=\operatorname{diag}(\kappa_1,\dots,\kappa_n)$; this exists by the finite real spectral theorem. To keep that classical step internal, here is a complete proof sketch. The continuous quadratic form $x^TKx$ attains a maximum $\kappa_1$ on the compact unit sphere at some unit vector $u_1$. For every $v\perp u_1$, differentiating $(u_1+tv)^TK(u_1+tv)/\|u_1+tv\|^2$ at $t=0$ gives $u_1^TKv=0$. Consequently $Ku_1=\kappa_1u_1$, and $K$ preserves $u_1^\perp$, since $u_1^TKv=(Ku_1)^Tv=0$ there. Restrict to $u_1^\perp$ and induct to obtain an orthonormal eigenbasis. The orthogonal change $z=O^Ty$ has Jacobian $|\det O|=1$. Hence the integral factorizes as
$$
\prod_{a=1}^n\int_{\mathbb R}e^{-\kappa_a z_a^2/2}\,dz_a
=\prod_{a=1}^n\sqrt{\frac{2\pi}{\kappa_a}}
=\frac{(2\pi)^{n/2}}{\sqrt{\det K}}.
$$
For completeness, the one-dimensional value follows by writing $I^2$ as a polar integral: $I=\int_\mathbb R e^{-z^2/2}dz$ satisfies $I^2=2\pi\int_0^\infty e^{-\rho^2/2}\rho\,d\rho=2\pi$. Scaling $z$ gives the factor $\sqrt{2\pi/\kappa_a}$. Taking logarithms finishes the proof. $\square$

With the energy convention of Definition 1, $J^TGJ/2=-\mathcal E_*(J)$. Thus the Gaussian source term is the negative eliminated energy; the determinant term is not that energy.

## 4. The selected-record Hessian correction

**Theorem 4 (simple selected record).** Let $K(u,v)$ be symmetric positive definite near $K$, and suppose $\lambda$ remains simple and positive, with a smoothly chosen normalized eigenvector $u$ and $P=uu^T$. For symmetric directions $B,C$,
$$
dZ_\lambda[B]=\operatorname{Tr}(PK^{-1}B)
$$
and
$$
\boxed{\;
d^2Z_\lambda[B,C]
=\operatorname{Tr}\!\left(dP[C]K^{-1}B
-PK^{-1}CK^{-1}B\right).\;}
$$
The first term is the projector-derivative correction. Omitting it generally changes the value.

*Proof.* Differentiate $Ku=\lambda u$ in direction $B$:
$$
Bu+K\,du[B]=d\lambda[B]u+\lambda du[B].
$$
Left-multiply by $u^T$. Since $u^Tu=1$ gives $u^Tdu[B]=0$ and $u^TK=\lambda u^T$, we obtain
$$
d\lambda[B]=u^TBu.
$$
Also $K^{-1}u=\lambda^{-1}u$, so
$$
dZ_\lambda[B]=\lambda^{-1}u^TBu
=\operatorname{Tr}(PK^{-1}B).
$$
Differentiate this trace in direction $C$, using the product rule and Lemma 1. This gives exactly the boxed formula. $\square$

For a full-spectrum selection, $P=I$ and $dP=0$, so the formula reduces to Lemma 2. For a proper selected eigenvalue, there is no general reason for $dP[C]$ to vanish.

### 4.1 Exact two-level separation of all three Hessians

Take $i=1$, $j=2$ and
$$
K=\begin{pmatrix}2&1\\1&3\end{pmatrix},
\qquad
G=K^{-1}=\frac15\begin{pmatrix}3&-1\\-1&2\end{pmatrix}.
$$
The three calculations below use explicitly different coordinates.

1. **Eliminated-energy source Hessian.** By Theorem 2,
   $$
   \frac{\partial^2\mathcal E_*}{\partial J_1\partial J_2}
   =-G_{12}=\frac15.
   $$

2. **Full log-determinant insertion Hessian.** Here
   $$
   K(s,t)=\begin{pmatrix}2+s&1\\1&3+t\end{pmatrix},\qquad
   D(s,t):=\det K(s,t)=5+3s+2t+st.
   $$
   Therefore
   $$
   \partial_s\partial_t\log D\big|_0
   =\frac{D_{st}D-D_sD_t}{D^2}\bigg|_0
   =\frac{5-6}{25}=-\frac1{25},
   $$
   agreeing with $-G_{12}^2$.

3. **Lower-selected-eigenvalue record.** The lower eigenvalue of $K(s,t)$ is
   $$
   \lambda_-(s,t)=\frac{5+s+t-\sqrt{4+(1-s+t)^2}}2.
   $$
   Put $r=\sqrt5$ and $\lambda=\lambda_-(0,0)=(5-r)/2$. Writing $R=\sqrt{4+(1-s+t)^2}$, direct differentiation at zero gives
   $$
   R_s=-\frac1r,\qquad R_t=\frac1r,\qquad R_{st}=-\frac4{r^3},
   $$
   and hence
   $$
   \partial_s\lambda_-=\frac12\left(1+\frac1r\right),\qquad
   \partial_t\lambda_-=\frac12\left(1-\frac1r\right),\qquad
   \partial_s\partial_t\lambda_-=\frac2{5r}.
   $$
   Since the product of the first derivatives is $1/5$,
   $$
   \begin{aligned}
   \partial_s\partial_t\log\lambda_-\big|_0
   &=\frac{2}{5r\lambda}-\frac1{5\lambda^2}\\
   &=\frac{2\lambda-r}{5r\lambda^2}
    =\frac{r-1}{50}>0,
   \end{aligned}
   $$
   where the last equality uses only $r^2=5$ and $2\lambda=5-r$.

Thus
$$
\boxed{\frac{\partial^2\mathcal E_*}{\partial J_1\partial J_2}=\frac15,\qquad
\partial_s\partial_t Z=-\frac1{25},\qquad
\partial_s\partial_t Z_{\lambda_-}=\frac{\sqrt5-1}{50}.}
$$
Numerically these are $0.2$, $-0.04$, and approximately $0.02472136$. In particular, even the two logarithmic Hessians have opposite signs. The positive selected value is precisely the projector correction plus the inverse-derivative term in Theorem 4; the full determinant has no projector correction.

This example defeats the proposed identification of a local log-determinant Hessian with an eliminated-energy Hessian. It also shows why an $r^{-2}$ scaling of $-G_{ij}^2$, if present in some continuum model, is a pair susceptibility: differentiating an energy proportional to $r^{-2}$ with respect to $r$ would produce $r^{-3}$, not $r^{-2}$. Theorem 2 instead produces a pair energy proportional to $G(r)$, whose radial derivative has the appropriate force scaling under P4.

## 5. Zero-time memory weight and tangent signs

**Theorem 5 (block elimination).** Under P7, let $U(t)=e^{-itD}$. For every initial $y(0)=y_0$ and every differentiable retained path $x(t)$, the hidden solution is
$$
y(t)=U(t)y_0-i\int_0^tU(t-s)B^\dagger x(s)\,ds.
$$
Substitution into the retained equation gives
$$
\dot x(t)=-iAx(t)-iBU(t)y_0
-\int_0^t\mathcal K(t-s)x(s)\,ds,
\qquad \mathcal K(\tau)=Be^{-iD\tau}B^\dagger.
$$
Consequently
$$
\boxed{\mathcal K(0)=BB^\dagger.}
$$

*Proof.* Differentiate the displayed formula for $y$. The boundary term of the integral is $-iB^\dagger x(t)$, and the remaining terms combine to $-iDy(t)$; hence $i\dot y=B^\dagger x+Dy$. At $t=0$ the formula gives $y(0)=y_0$, so it is the unique solution of the finite linear initial-value problem. Now $\dot x=-iAx-iBy$ and $(-i)(-i)=-1$ yield the displayed memory equation. Setting $\tau=0$ in the definition of $\mathcal K$ proves the last identity. $\square$

**Theorem 6 (coupling norm and the two tangent signs).** With Definition 5,
$$
C=\begin{pmatrix}0&-B\\B^\dagger&0\end{pmatrix},\qquad
C^2=\begin{pmatrix}-BB^\dagger&0\\0&-B^\dagger B\end{pmatrix},
$$
and
$$
\boxed{\|[H,P]\|_F^2=2\operatorname{Tr}(BB^\dagger)
=2\operatorname{Tr}\mathcal K(0).}
$$
Moreover
$$
q(C)=-\operatorname{Tr}\mathcal K(0),\qquad
q(-iC)=+\operatorname{Tr}\mathcal K(0).
$$
The matrix $-iC$ is Hermitian.

*Proof.* The block formula for $C$ follows by multiplying $HP-PH$. Squaring gives the displayed diagonal matrix. The two nonzero block traces satisfy
$$
\operatorname{Tr}(B^\dagger B)
=\sum_{a,b}|B_{ab}|^2
=\operatorname{Tr}(BB^\dagger).
$$
Since $C^\dagger=-C$,
$$
\|C\|_F^2=\operatorname{Tr}(C^\dagger C)
=-\operatorname{Tr}(C^2)=2\operatorname{Tr}(BB^\dagger).
$$
Both traces in $q(C)$ are already real, so $q(C)=-\operatorname{Tr}(BB^\dagger)$. Multiplication by $-i$ satisfies $(-iC)^2=-C^2$, proving the second sign. Finally $(-iC)^\dagger=iC^\dagger=-iC$. $\square$

The two signs have two explicit path interpretations. The similarity path $P_s=e^{sH}Pe^{-sH}$ is idempotent and satisfies $\dot P_0=C$. The unitary path $P_t=e^{-itH}Pe^{itH}$ is an orthogonal projector and satisfies $\dot P_0=-iC$. These statements follow by differentiating the products; no sign is being assigned to time or causation.

If $P$ is a spectral projector of this same $H$, then $H$ and $P$ commute, so $B=0$ and the entire weight vanishes. A nonzero memory weight therefore requires a separately selected or coarse-grained retained space, not the spectral selection of the same operator.

### 5.1 The zero-time value does not reconstruct memory

Take one retained and one hidden dimension, a fixed nonzero scalar $B=b$, and $D=d\in\mathbb R$. Then
$$
\mathcal K_d(t)=|b|^2e^{-idt},\qquad \mathcal K_d(0)=|b|^2
$$
for every $d$. The choices $d=0$ and $d=1$ have the same zero-time weight and the same commutator norm but different kernels at generic $t$. Thus $\mathcal K(0)$ fixes neither the hidden dynamics nor the frequency-dependent memory.

## 6. Failed directions and counterexamples

1. **Trace-log Hessian as a force: false.** It differentiates with respect to stiffness-insertion strengths, whereas force differentiates eliminated energy with respect to position at fixed sources. The exact example in §4.1 also separates the signs and values.
2. **Dropping the selected-projector derivative: false in general.** The lower-eigenvalue calculation gives $(\sqrt5-1)/50$, while the full formula $-G_{12}^2$ gives $-1/25$.
3. **Recovering the whole memory kernel from $\mathcal K(0)$: false.** Section 5.1 gives an explicit one-parameter family of counterexamples.
4. **Dropping positive definiteness: invalid.** For $K=\operatorname{diag}(1,-1)$ and $J=0$, $\mathcal E(0,y;0)=-y^2/2$ is unbounded below, so the claimed minimizer does not exist and the real Gaussian integral diverges.
5. **Discarding self terms without a position-independence argument: invalid.** The general force is $\tfrac12J^T(\partial_xG)J$, which includes every entry of $\partial_xG$, not only the off-diagonal pair term.

## 7. PREMISES LIST and scope

| Premise or identity | Status in this fragment |
|---|---|
| P1: $K=K^T>0$ | Stated hypothesis. All finite elimination and Gaussian conclusions are proved from it. |
| P2: exact quadratic physical energy and minimization | Physical assumption; completing the square, uniqueness, and the eliminated energy are proved in Theorem 2. |
| P3: fixed calibrated sources during position variation | Physical/mathematical convention; the force formula is proved from it in Corollary 1. |
| P4: Poisson or Yukawa continuum kernel | Assumed only for the conditional radial examples; their forces are proved by direct differentiation. |
| P5: $q_i=\sqrt{4\pi G_N}m_i$ and universal inertial interpretation | Assumed, not derived. Only the substitution into the conditional potential is proved. |
| P6: simple isolated positive selected eigenvalue | Stated hypothesis for Theorem 4. Eigenvalue and projector variations are proved; §4.1 independently computes all derivatives exactly. |
| P7: exact finite block Schrödinger equations | Model hypothesis; hidden-variable elimination and the memory equation are proved in Theorem 5. |
| Inverse derivative | Proved in Lemma 1. |
| Full log-determinant first and second derivatives | Proved in Lemma 2 from the permutation expansion of determinants. |
| Real Gaussian normalization | Proved in Theorem 3, including a proof sketch of the finite real spectral theorem and a proof of the one-dimensional Gaussian integral. |
| $\operatorname{Tr}(BB^\dagger)=\operatorname{Tr}(B^\dagger B)$ and Frobenius identities | Proved in Theorem 6 by direct finite sums. |

**Not proved here.** No continuum operator, spatial Green function, universal mass coupling, numerical value of $G_N$, relativistic lensing law, covariant conservation law, or gravitational field equation is derived. No finite trace-logarithm supplies those missing physical premises. The Gaussian determinant term is not identified with an energy, and the zero-time memory weight is not identified with a full response kernel. The Newtonian inverse-square statement is strictly conditional on P2--P5.
