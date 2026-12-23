.ultramath/smxx9eo4p/m6/paper_part.md

# Operators and tangent geometry

## 1. Finite operators and the Riesz integral

**Definition 1.1 (matrix conventions).** Let $V=\mathbb C^n$ with its standard inner product. For $A\in M_n(\mathbb C)$, write $A^\dagger$ for its conjugate transpose and define
$$
\operatorname{Tr}A=\sum_{a=1}^nA_{aa},\qquad
\|A\|=\sup_{\|x\|=1}\|Ax\|,\qquad
\|A\|_F^2=\operatorname{Tr}(A^\dagger A).
$$
An **idempotent** satisfies $P^2=P$; an **orthogonal projector** additionally satisfies $P^\dagger=P$. The resolvent is $R_H(z)=(zI-H)^{-1}$, whenever this inverse exists, and the spectrum $\sigma(H)$ is the set of $z$ for which it does not exist. All parameter spaces below are real unless analyticity in a complex parameter is stated explicitly.

**Lemma 1.2 (trace and norm identities).** For compatible finite matrices,
$$
\operatorname{Tr}(AB)=\operatorname{Tr}(BA),\qquad
\operatorname{Tr}(A^\dagger)=\overline{\operatorname{Tr}A},\qquad
|\operatorname{Tr}A|\le n\|A\|.
$$
Also $\|A\|_F^2=\sum_{a,b}|A_{ab}|^2$, and the operator norm is submultiplicative.

*Proof.* The first identity follows by interchanging the finite sums in $\sum_{a,b}A_{ab}B_{ba}$. The next two identities are immediate from conjugate transposition and from $|A_{aa}|\le\|A\|$. The Frobenius expression is the entrywise expansion of $\operatorname{Tr}(A^\dagger A)$. Finally, $\|ABx\|\le\|A\|\,\|Bx\|\le\|A\|\,\|B\|\,\|x\|$. $\square$

**Definition 1.3 (admissible contour and records).** An **admissible contour** for $H$ is a positively oriented, piecewise-$C^1$ Jordan contour $\Gamma$ of finite length which bounds a bounded open set $\Omega$ and satisfies $\sigma(H)\cap\Gamma=\varnothing$. Define matrix integrals entrywise and put
$$
P_\Gamma(H)=\frac1{2\pi i}\oint_\Gamma R_H(z)\,dz.
$$
If $f$ is holomorphic on a neighborhood of $\overline\Omega$, define
$$
L_{f,\Gamma}(H)=\frac1{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}R_H(z)\,dz
=\operatorname{Tr}\!\left(\frac1{2\pi i}\oint_\Gamma f(z)R_H(z)\,dz\right).
$$
Write $N_\Gamma=L_{1,\Gamma}$. If a holomorphic logarithm has been specified on the same neighborhood, write $Z_\Gamma=L_{\log,\Gamma}$. A separated spectrum alone does not choose such a logarithm.

The next lemma isolates the only planar integration facts needed below and derives them from a rectangle calculation.

**Lemma 1.4 (scalar contour calculus).** If $h$ is holomorphic on an open set $O$, its closed-contour integral is unchanged by a piecewise-$C^1$ homotopy inside $O$. For $a\notin\Gamma$,
$$
\frac1{2\pi i}\oint_\Gamma\frac{dz}{z-a}=\nu_\Gamma(a),
$$
where $\nu_\Gamma(a)$ is $1$ for $a\in\Omega$ and $0$ outside $\overline\Omega$.

*Proof.* For a rectangle $R$, Fubini's theorem and the one-variable fundamental theorem give
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Indeed, applying the same calculation to $P\,dx+Q\,dy$ proves the rectangle identity $\oint(P\,dx+Q\,dy)=\iint(Q_x-P_y)\,dx\,dy$; substituting $h\,dz=(u+iv)(dx+i\,dy)$ gives the displayed formula. Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations.

For the second statement, deform a small positively oriented circle about an interior $a$ to $\Gamma$ without crossing $a$. On the circle $z=a+re^{i\theta}$, direct integration gives
$$
\frac1{2\pi i}\int_0^{2\pi}\frac{ir e^{i\theta}}{re^{i\theta}}\,d\theta=1.
$$
If $a$ is exterior, the integrand is holomorphic throughout the enclosed region and the integral vanishes. $\square$

**Theorem 1.5 (the Riesz integral is the spectral idempotent).** Let $P=P_\Gamma(H)$. Then
$$
P^2=P,\qquad HP=PH.
$$
Consequently $V=\operatorname{Ran}P\oplus\ker P$, both summands are $H$-invariant, and
$$
\sigma(H|_{\operatorname{Ran}P})=\sigma(H)\cap\Omega,\qquad
\sigma(H|_{\ker P})=\sigma(H)\setminus\Omega.
$$
In particular,
$$
N_\Gamma=\operatorname{Tr}P=\operatorname{rank}P.
$$
We call this integer the **enclosed algebraic count**; no diagonalizability is required.

*Proof.* The resolvent identity
$$
R_H(z)-R_H(w)=(w-z)R_H(z)R_H(w)
$$
follows by inserting $R_H(w)^{-1}-R_H(z)^{-1}=(w-z)I$. Deform $\Gamma$ to disjoint outer and inner contours $\Gamma^{\rm o}$ and $\Gamma^{\rm i}$ in the resolvent set. Writing $R(z)=R_H(z)$, we obtain
$$
\begin{aligned}
P^2
&=\frac1{(2\pi i)^2}\oint_{\Gamma^{\rm o}}\oint_{\Gamma^{\rm i}}
 R(z)R(w)\,dw\,dz\\
&=\frac1{(2\pi i)^2}\oint_{\Gamma^{\rm o}}\oint_{\Gamma^{\rm i}}
 \frac{R(z)-R(w)}{w-z}\,dw\,dz=P.
\end{aligned}
$$
The $R(z)$ term vanishes because $z$ is outside $\Gamma^{\rm i}$. For the other term, $w$ is inside $\Gamma^{\rm o}$ and $\oint_{\Gamma^{\rm o}}(w-z)^{-1}dz=-2\pi i$. Continuous finite-contour integrals may be interchanged by their Riemann-sum definition.

Each $R(z)$ commutes with $H$, so $P$ does also. If $x=Px$, then $Hx=PHx$ lies in $\operatorname{Ran}P$; if $Px=0$, then $P(Hx)=HPx=0$. The decomposition $x=Px+(I-P)x$ is direct, since $x=Py$ and $Px=0$ imply $x=P^2y=Px=0$. Thus $P$ is the identity on its range and zero on its kernel.

To locate the spectra, fix $z\notin\Gamma$ and define
$$
B_z=\frac1{2\pi i}\oint_\Gamma\frac{R(w)}{z-w}\,dw.
$$
It commutes with $H$ and $P$ and preserves both summands. From $(zI-H)=(z-w)I+(wI-H)$ and $(wI-H)R(w)=I$,
$$
(zI-H)B_z=P-\nu_\Gamma(z)I.
$$
If $z$ is exterior, restriction to $\operatorname{Ran}P$ gives $(zI-H)B_z=I$ there, so $z$ is not in the spectrum on that summand. If $z$ is interior, restriction to $\ker P$ gives $(zI-H)(-B_z)=I$, so $z$ is not in the spectrum on that summand. Since no spectral point lies on $\Gamma$, the two displayed spectra follow. Finally, in any basis adapted to the direct sum, $P=I_{\operatorname{Ran}P}\oplus0$, so its trace is its rank. Linearity of trace gives $N_\Gamma=\operatorname{Tr}P$. $\square$

**Theorem 1.6 (fixed-contour continuation).** Let $K$ be compact and connected, let $H:K\to M_n(\mathbb C)$ be continuous, and suppose one fixed admissible $\Gamma$ lies in the resolvent set of every $H(t)$. Then $P(t)=P_\Gamma(H(t))$ and $L_f(t)=L_{f,\Gamma}(H(t))$ are continuous, and $N_\Gamma(t)$ is constant. If $H$ is Lipschitz, both are Lipschitz. On a parameter neighborhood, $C^r$ regularity, real analyticity, or complex analyticity of $H$ is inherited by $P$ and $L_f$. For a $C^1$ family,
$$
\partial_iP(t)=\frac1{2\pi i}\oint_\Gamma
 R(t,z)\,(\partial_iH(t))\,R(t,z)\,dz.
$$

*Proof.* Matrix inversion is continuous where $\det\ne0$, by the cofactor formula. Hence $R(t,z)$ is continuous on the compact set $K\times\Gamma$ and has a uniform bound $\|R(t,z)\|\le M$. The resolvent identity gives
$$
R(t,z)-R(s,z)=R(t,z)(H(t)-H(s))R(s,z),
$$
and integration gives
$$
\|P(t)-P(s)\|\le\frac{\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|.
$$
If $C_f=\sup_{z\in\Gamma}|f(z)|$, then similarly
$$
|L_f(t)-L_f(s)|\le\frac{nC_f\operatorname{length}\Gamma}{2\pi}M^2
 \|H(t)-H(s)\|.
$$
These estimates prove continuity and the Lipschitz assertion.

Differentiating $R(t,z)(zI-H(t))=I$ yields
$$
\partial_iR=R(\partial_iH)R.
$$
The derivative is jointly continuous on compact contour neighborhoods, so difference quotients converge uniformly and may be integrated. This proves the displayed derivative. Higher derivatives are finite sums of products of resolvents and derivatives of $H$, which proves the $C^r$ statement inductively.

For analyticity, put $\Delta=H(t+\delta)-H(t)$. If $\|R(t,z)\Delta\|<1$, then
$$
R(t+\delta,z)=\sum_{a=0}^\infty (R(t,z)\Delta)^aR(t,z),
$$
because $zI-H(t+\delta)=(zI-H(t))(I-R(t,z)\Delta)$. The series is locally uniform in $z$. Substituting the power series for $H(t+\delta)$ and integrating term by term proves analytic dependence. Finally, $\operatorname{Tr}P(t)$ is a continuous integer on a connected space; its nonempty level sets are open and closed, so it is constant. $\square$

## 2. The full complex-idempotent tangent space

**Definition 2.1 (tangent form and probe form).** For $0\le k\le n$, let
$$
\mathcal M_{n,k}=\{P\in M_n(\mathbb C):P^2=P,\ \operatorname{rank}P=k\}.
$$
A curve tangent at $P$ is $D=\dot P(0)$ for a smooth curve in $\mathcal M_{n,k}$ based at $P$. Define
$$
b(D,E)=\tfrac12\operatorname{Re}\operatorname{Tr}(DE),\qquad
q(D)=b(D,D).
$$
If $D_i$ are coordinate derivatives, write $g_{ij}=b(D_i,D_j)$. An **inertia triple** is ordered as $(n_+,n_-,n_0)$.

**Lemma 2.2 (off-diagonal tangent algebra).** If $PD+DP=D$ and $\Pi=I-P$, then
$$
PDP=0,\qquad \Pi D\Pi=0,\qquad
D=PD\Pi+\Pi DP.
$$
For two such tangents put $X_i=PD_i\Pi$ and $Y_i=\Pi D_iP$. Then
$$
D_iD_j=X_iY_j+Y_iX_j,\qquad
b(D_i,D_j)=\tfrac12\operatorname{Re}\operatorname{Tr}(X_iY_j+Y_iX_j).
$$
If $Q_{ij}=\operatorname{Tr}(PD_iD_j)$, then
$$
Q_{ij}=\operatorname{Tr}(X_iY_j),\qquad
\frac{\operatorname{Re}Q_{ij}+\operatorname{Re}Q_{ji}}2=g_{ij}.
$$

*Proof.* Left-multiplying the tangent equation by $P$ gives $PDP=0$. Expanding $\Pi D\Pi=D-DP-PD+PDP$ gives the second vanishing identity, and $I=P+\Pi$ gives the decomposition. Same-side products vanish because $P\Pi=\Pi P=0$, proving the product formula and hence the formula for $b$. Finally, $PD_iD_j=X_iY_j$; exchanging $i,j$ and using trace cyclicity proves the statement about $Q$. No Hermitian symmetry of the raw complex matrix $Q$ is assumed. $\square$

**Lemma 2.3 (normalization and actual tangency).** Every $P\in\mathcal M_{n,k}$ has the form $SP_0S^{-1}$, where $P_0=I_k\oplus0$ and $S$ is invertible. Its full curve-tangent space is exactly
$$
T_P\mathcal M_{n,k}=\left\{S\begin{pmatrix}0&X\\Y&0\end{pmatrix}S^{-1}:
 X\in M_{k,n-k}(\mathbb C),\ Y\in M_{n-k,k}(\mathbb C)\right\}.
$$
Thus $\dim_{\mathbb R}T_P\mathcal M_{n,k}=4k(n-k)$.

*Proof.* The range-kernel decomposition supplies a basis in which $P=P_0$, which proves normalization. Differentiating $P(t)^2=P(t)$ gives $PD+DP=D$. At $P_0$, block multiplication shows that this equation is equivalent to vanishing diagonal blocks.

Conversely, for arbitrary $X,Y$, define
$$
C=\begin{pmatrix}0&-X\\Y&0\end{pmatrix},\qquad
P(t)=Se^{tC}P_0e^{-tC}S^{-1}.
$$
The matrix exponential converges absolutely because $\|C^a\|/a!\le\|C\|^a/a!$, and differentiating its series at $t=0$ gives $(e^{tC})'|_0=C$. Therefore $P(t)$ is a smooth idempotent path of rank $k$ and
$$
\dot P(0)=S[C,P_0]S^{-1}
=S\begin{pmatrix}0&X\\Y&0\end{pmatrix}S^{-1}.
$$
The two blocks have $k(n-k)$ independent complex entries each. $\square$

**Theorem 2.4 (neutral nondegenerate signature).** On the entire real vector space $T_P\mathcal M_{n,k}$,
$$
\boxed{(n_+,n_-,n_0)=(2k(n-k),\,2k(n-k),\,0).}
$$

*Proof.* Similarity preserves the trace form, so work at $P_0$. For $D$ with blocks $X,Y$, Lemma 2.3 and rectangular trace cyclicity give
$$
q(D)=\operatorname{Re}\operatorname{Tr}(XY).
$$
Define real-linear coordinates
$$
U=\frac{X+Y^\dagger}{2},\qquad V=\frac{X-Y^\dagger}{2},
$$
with inverse $X=U+V$ and $Y=U^\dagger-V^\dagger$. Then
$$
XY=UU^\dagger-VV^\dagger+VU^\dagger-UV^\dagger.
$$
If $z=\operatorname{Tr}(UV^\dagger)$, the last two traces are $\overline z-z$, which is purely imaginary. Hence
$$
q(D)=\|U\|_F^2-\|V\|_F^2.
$$
The real and imaginary parts of the entries of $U$ and $V$ are independent coordinates. In these coordinates the form is a sum of $2k(n-k)$ positive squares and $2k(n-k)$ negative squares. This proves both nondegeneracy and the stated inertia. The endpoint cases $k=0$ and $k=n$ are included. $\square$

Nondegeneracy does not forbid nonzero isotropic tangents. For example, at $n=2,k=1$, the blocks $X=1,Y=i$ give a nonzero tangent with $q=0$.

## 3. Restricted inertia and the orthogonal slice

**Definition 3.1 (probe restriction).** A probe is a finite-dimensional real vector space $E$ with a real-linear map $J:E\to T_P\mathcal M_{n,k}$. Its measured form is $q_J(v)=q(Jv)$, with Gram matrix $G_{ab}=b(Je_a,Je_b)$ in a basis $(e_a)$.

**Lemma 3.2 (internal diagonalization and basis invariance).** Every symmetric bilinear form on a finite-dimensional real space has a basis in which its matrix is $\operatorname{diag}(I_p,-I_m,0_z)$. The numbers $p,m,z$ are independent of the basis, and an invertible coordinate change $G\mapsto A^TGA$ preserves them.

*Proof.* If the form is nonzero, polarization produces $v$ with $q(v)\ne0$. The decomposition
$$
x=\left(x-\frac{B(v,x)}{q(v)}v\right)+\frac{B(v,x)}{q(v)}v
$$
splits the space into $\operatorname{span}\{v\}$ and its $B$-orthogonal complement. Scale $v$ so that $q(v)=\pm1$ and induct on the complement. This gives the diagonal form.

In that form, let $V_+$ be the span of the positive coordinates. If $W$ is any subspace on which $q$ is positive definite, projection of $W$ to $V_+$ along the nonpositive coordinates is injective: a vector in its kernel has $q\le0$. Hence $\dim W\le p$, so $p$ is the maximum dimension of a positive-definite subspace. Applying this to $-q$ characterizes $m$, and $z=\dim V-p-m$. An invertible congruence transports maximal definite subspaces without changing their dimensions. $\square$

**Theorem 3.3 (a restriction has its own inertia).** If $\dim E=m$ and the inertia of $q_J$ is $(p,n,z)$, then
$$
p+n+z=m,\qquad p+n\le\operatorname{rank}J,\qquad
z\ge\dim\ker J,\qquad p,n\le2k(n-k).
$$
Its inertia is invariant under an invertible real change of probe basis. No exact-half law holds for an arbitrary restriction.

*Proof.* The first equality is the definition of inertia, and basis invariance is Lemma 3.2. Since $\ker J$ lies in the radical, $z\ge\dim\ker J$. Descending to $E/\ker J$, whose dimension is $\operatorname{rank}J$, gives $p+n\le\operatorname{rank}J$. A positive- or negative-definite subspace of $E$ maps injectively under $J$, so the full-space bounds in Theorem 2.4 give the last two inequalities. The examples below show that no stronger neutrality rule is possible. $\square$

**Example 3.4 (definite, mixed, and null restrictions).** At $P=\operatorname{diag}(1,0)$, define
$$
D_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
D_2=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\quad
D_3=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
D_4=\begin{pmatrix}0&i\\i&0\end{pmatrix}.
$$
Their full Gram matrix is $\operatorname{diag}(1,1,-1,-1)$. Thus the real spans of $\{D_1,D_2\}$, $\{D_3,D_4\}$, and $\{D_1,D_2,D_3\}$ have respective inertias $(2,0,0)$, $(0,2,0)$, and $(2,1,0)$. The nonzero tangent
$$
D_0=\begin{pmatrix}0&i\\0&0\end{pmatrix}
$$
has $q(D_0)=0$, so its injective one-dimensional probe has inertia $(0,0,1)$. Conversely,
$$
D_+=\begin{pmatrix}0&2\\1&0\end{pmatrix}
$$
is outside the Hermitian slice but has $q(D_+)=2$. Leaving that slice removes a guarantee; it does not force negativity or nullity.

**Theorem 3.5 (positivity for Hermitian tangents).** Let $D(v)=\sum_i v_iD_i$ with real $v$, and suppose every $D_i$ is Hermitian. Then
$$
g(v,v)=\tfrac12\|D(v)\|_F^2\ge0,
$$
with equality exactly when $D(v)=0$. Consequently the nullspace of $G=(g_{ij})$ is exactly the kernel of $J(v)=D(v)$, and $\operatorname{rank}G=\dim_{\mathbb R}\operatorname{Ran}J$.

*Proof.* Since $D(v)^\dagger=D(v)$,
$$
\operatorname{Tr}(D(v)^2)=\operatorname{Tr}(D(v)^\dagger D(v))=\|D(v)\|_F^2.
$$
The Frobenius norm vanishes only at zero. If $Gv=0$, then $v^TGv=0$; conversely, if $v^TGv=0$, then $D(v)=0$ and therefore $w^TGv=b(D(w),D(v))=0$ for every $w$, proving $Gv=0$. $\square$

**Theorem 3.6 (the complete orthogonal-projector slice).** At an orthogonal projector $P$ of rank $k$, derivatives of paths through orthogonal projectors are exactly the Hermitian solutions of $PD+DP=D$. In an orthonormal basis with $P=I_k\oplus0$, they are
$$
D_X=\begin{pmatrix}0&X\\X^\dagger&0\end{pmatrix},
\qquad q(D_X)=\|X\|_F^2.
$$
This slice has real dimension $2k(n-k)$ and inertia $(2k(n-k),0,0)$. More generally, an $m$-direction probe $J$ whose range lies in this slice has inertia
$$
(\operatorname{rank}J,0,m-\operatorname{rank}J).
$$

*Proof.* Differentiating $P(t)^\dagger=P(t)$ proves necessity, and Lemma 2.2 gives the block form. Conversely, define
$$
A_X=\begin{pmatrix}0&-X\\X^\dagger&0\end{pmatrix},\qquad U(t)=e^{tA_X}.
$$
Then $A_X^\dagger=-A_X$. Differentiating $U(t)^\dagger U(t)$ shows that it is constantly $I$, so $U(t)$ is unitary. The path $P(t)=U(t)PU(t)^{-1}$ consists of orthogonal projectors and has derivative $[A_X,P]=D_X$. Direct multiplication gives
$$
D_X^2=XX^\dagger\oplus X^\dagger X,
$$
whose trace is $2\|X\|_F^2$. The final probe statement follows because its radical is exactly $\ker J$. $\square$

**Counterexample 3.7 (a self-adjoint base projector is not enough).** Let
$$
P_-(t)=\begin{pmatrix}
1+t^2&t\\
-t-t^3&-t^2
\end{pmatrix},\qquad |t|<1.
$$
Its trace is $1$ and its determinant is $0$, so $P_-(t)^2=P_-(t)$. The base $P_-(0)=\operatorname{diag}(1,0)$ is orthogonal, yet
$$
D=P_-'(0)=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad D^2=-I,\qquad q(D)=-1.
$$
Thus positivity requires the Hermitian-tangent hypothesis, not merely self-adjointness of the base point.

## 4. Overlap and the local cap

**Lemma 4.1 (orthogonal-projector cap).** If $P,R$ are orthogonal projectors and $\operatorname{rank}P=k$, then
$$
0\le\operatorname{Tr}(PR)\le k.
$$

*Proof.* Choose an orthonormal basis $u_1,\ldots,u_k$ of $\operatorname{Ran}P$. Then
$$
\operatorname{Tr}(PR)=\sum_{a=1}^k\langle u_a,Ru_a\rangle
=\sum_{a=1}^k\|Ru_a\|^2.
$$
Since $R$ is an orthogonal projector, every summand lies between $0$ and $1$. $\square$

**Lemma 4.2 (local trace constancy is automatic).** Suppose $P(t)$ is idempotent for sufficiently small $t$ and continuous at $t=0$. Then $\operatorname{Tr}P(t)$ is the integer $\operatorname{rank}P(t)$ and is constant near zero. In particular, differentiability at zero makes a separate equal-real-trace premise redundant.

*Proof.* The range-kernel decomposition in Theorem 1.5 applies to every idempotent and shows $\operatorname{Tr}P(t)=\operatorname{rank}P(t)\in\mathbb Z$. The trace is a polynomial in the entries, hence continuous at zero. A continuous integer-valued function is locally constant: if its value at zero is $k$, continuity with tolerance $1/2$ forces the value to remain $k$ near zero. $\square$

**Theorem 4.3 (exact overlap identity and differentiable local excess).** Let $P^2=P$, $Q^2=Q$, and $\operatorname{Re}\operatorname{Tr}P=\operatorname{Re}\operatorname{Tr}Q=k$. Then
$$
\boxed{\operatorname{Re}\operatorname{Tr}(PQ)
=k-\tfrac12\operatorname{Re}\operatorname{Tr}(Q-P)^2.}
$$
If $P(t)$ is idempotent near zero and entrywise differentiable at zero, with $P=P(0)$ and $D=P'(0)$, then
$$
\boxed{\operatorname{Re}\operatorname{Tr}(P(0)P(t))
=k-q(D)t^2+o(t^2).}
$$
Only differentiability at the base point is required. If $q(D)<0$, the real overlap exceeds $k$ strictly on both sides for every sufficiently small nonzero $t$. Conversely, if the real overlap is at most $k$ on a punctured two-sided neighborhood, then $q(D)\ge0$.

*Proof.* Without commuting any factors,
$$
(Q-P)^2=Q-QP-PQ+P.
$$
Trace cyclicity gives $\operatorname{Tr}(QP)=\operatorname{Tr}(PQ)$, and taking real parts proves the exact identity.

For the path statement, Lemma 4.2 supplies the common trace $k$. Differentiability at zero gives
$$
\Delta(t)=P(t)-P(0)=tD+R(t),\qquad R(t)/t\to0.
$$
Therefore
$$
\frac{\Delta(t)^2}{t^2}
=D^2+D\frac{R(t)}t+\frac{R(t)}tD+
\frac{R(t)}t\frac{R(t)}t\longrightarrow D^2.
$$
Substitution into the exact identity proves the quadratic expansion. If $q(D)<0$, choose $0<\varepsilon<-q(D)$; sufficiently close to zero the normalized excess is at least $-q(D)-\varepsilon>0$. If instead the overlap is at most $k$ on both sides, the normalized excess is nonpositive and its limit $-q(D)$ must be nonpositive. $\square$

Nonnegativity is necessary under a two-sided local cap, but it is not sufficient, and the null case carries no sign information. The following exact families make these limitations precise.

**Proposition 4.4 (oblique overlap counterexamples).** Write $E=\operatorname{diag}(1,0)$. Every family below has trace $1$, determinant $0$, and hence is idempotent; moreover $P(0)=E$ and $\operatorname{Tr}(EP(t))$ is its $(1,1)$ entry.

1. The family $P_-(t)$ of Counterexample 3.7 has $q(P_-'(0))=-1$ and overlap $1+t^2$. It violates the orthogonal cap on both sides, so Lemma 4.1 cannot be extended to oblique idempotents.
2. The family
   $$
   P_0(t)=\begin{pmatrix}1+t^3&t\\-t^2-t^5&-t^3\end{pmatrix}
   $$
   has derivative $\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$, hence $q=0$, but overlap $1+t^3$. It exceeds the cap for $t>0$ and lies below it for $t<0$.
3. The family
   $$
   P_{0+}(t)=\begin{pmatrix}1+t^4&t\\-t^3-t^7&-t^4\end{pmatrix}
   $$
   has the same null derivative but overlap $1+t^4$, a strict two-sided excess at fourth order.
4. The family $R(t)=\left(\begin{smallmatrix}1&t\\0&0\end{smallmatrix}\right)$ has that same null derivative and overlap identically $1$.
5. The family
   $$
   P_+(t)=\begin{pmatrix}
   1-t^2+t^4&t\\
   t-2t^3+2t^5-t^7&t^2-t^4
   \end{pmatrix}
   $$
   has $P_+'(0)=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $q=1$, while its overlap excess is $-t^2+t^4=t^2(t^2-1)$. The cap therefore holds exactly for $|t|\le1$ and fails for $|t|>1$. Positive local behavior gives no global cap or finite-displacement onset.

*Proof.* In each case the trace and determinant are read directly from the displayed entries. A $2\times2$ matrix of trace $1$ and determinant $0$ satisfies $P^2-(\operatorname{Tr}P)P+(\det P)I=0$ by direct entrywise multiplication, so $P^2=P$. Differentiating the first row and squaring the stated derivatives gives every $q$ value; the overlap is the first diagonal entry. $\square$

**Proposition 4.5 (cap-respecting regions need not be nested).** For real $s$, define
$$
P_s=\begin{pmatrix}1+s&1+s\\-s&-s\end{pmatrix},\qquad R=E.
$$
Then $P_s^2=P_s$, $\operatorname{Tr}P_s=1$, and $\operatorname{Tr}(RP_s)=1+s$. With $s=\tfrac12\sin\theta$, the cap-respecting parameter set is $\{\theta:\sin\theta\le0\}$, a union of alternating intervals rather than a nested family of regions.

*Proof.* The trace is $1$ and the determinant is zero, so idempotency follows as above. The overlap and the parameter-set calculation are immediate. $\square$

## 5. Premises list and scope

### Proved in this section

- Finite trace cyclicity, the trace-norm bound, and all Frobenius identities, by finite sums.
- The required scalar contour deformation and winding formulas, from the rectangle integration identity and direct circular integration.
- Idempotency, commutation, spectral range separation, and rank/trace of the finite Riesz integral; fixed-contour continuity, Lipschitz estimates, inherited regularity, differentiation, analyticity, and constancy of the enclosed count.
- Nilpotent block functional traces, with matrix dimension distinguished from nilpotence order (Lemma 1.5A).
- The full off-diagonal tangent space, including actual realization of every formal tangent by an exponential curve; its exact neutral nondegenerate signature.
- Finite real diagonalization and inertia invariance; all restricted-inertia bounds and the exact Hermitian-slice count.
- Positivity and the kernel/rank statement for Hermitian tangents, and realization of the entire orthogonal-projector slice by unitary paths.
- The orthogonal cap, automatic local constancy of rank and trace, the exact two-idempotent overlap identity, and the one-point-differentiability quadratic limit.
- Every displayed counterexample by exact matrix arithmetic.

### Hypotheses assumed where stated, not smuggled into conclusions

1. All operators are finite complex matrices. No infinite-dimensional trace-class or contour theorem is asserted.
2. The Riesz results assume an admissible common contour and the stated regularity of $H$; $L_f$ additionally assumes $f$ holomorphic on the stated neighborhood, and $Z$ assumes an actual holomorphic logarithm.
3. The neutral-signature theorem assumes a fixed-rank complex idempotent and uses its **entire real curve-tangent space**. A restricted result assumes specified $E$ and real-linear $J$.
4. Positivity assumes Hermitian tangents; the stronger block identification and unitary realization use an orthogonal base projector and an orthonormal adapted basis.
5. The overlap path theorem assumes local idempotency and entrywise differentiability at the single base point. Equal real trace on that path is proved, not assumed.
6. Orthogonality is used only for Lemma 4.1 and the orthogonal-slice results, not for the general overlap identity.

No literature result, numerical inertia count, Jordan normal form, or diagonalizability premise is used.

### What this section does not prove

- It does not prove positivity on the full complex-idempotent tangent space, exact-half inertia for a restricted probe, or nonpositivity away from the orthogonal slice.
- It does not derive ansatz-specific numerical inertia triples without an explicit probe map or Gram matrix.
- It does not prove that a nonnegative or null tangent value gives a two-sided cap, that positive local behavior controls a finite displacement, or that oblique cap-respecting regions are nested.
- It does not interpret an oblique overlap as a probability or fidelity, and it does not extend the orthogonal cap to oblique idempotents.
- It does not identify $g$ with a spacetime metric, assign a physical meaning to $N$ or $Z$, or derive dynamics, a gravitational action, or a gravitational field equation.
