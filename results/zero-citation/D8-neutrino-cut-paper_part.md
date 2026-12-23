# 8. The neutrino cut

This section proves the operator identities of the cut, computes the two angular coefficients used by the chain model, evaluates the link energy for both damping profiles, and proves the speed limit for the kept population. The physical collision law and the physical meanings of the chain parameters are not consequences of these calculations.

All inner products are conjugate-linear in the first argument and linear in the second. For vectors $x,y$, the rank-one operator $|x\rangle\langle y|$ sends $z$ to $x\langle y|z\rangle$. The symbols $X^\dagger$ and $X^*$ both denote the adjoint. On a chain, the index set is $\mathbb N_0=\{0,1,2,\ldots\}$, unless a finite chain is specified.

## 8.1. Operator conventions and two elementary lemmas

**Definition 8.1 (trace, Frobenius norm, and $q$).** On a finite-dimensional space, or for a finite-rank operator $X$ on a Hilbert space, put
$$
\operatorname{Tr}X=\sum_m\langle e_m|X|e_m\rangle,\qquad
\|X\|_F^2=\operatorname{Tr}(X^\dagger X)
=\sum_{m,n}|\langle e_m|X|e_n\rangle|^2,
$$
where $\{e_m\}$ is an orthonormal basis. For an arbitrary matrix operator on a chain, the last sum defines $\|X\|_F^2$ in $[0,+\infty]$. When $X^2$ has finite rank, define
$$
q(X)=\frac12\operatorname{Re}\operatorname{Tr}(X^2).
$$
An extended nonnegative sum means the supremum of its finite partial sums. This definition makes the order of summation immaterial: every finite sum is bounded by any other finite sum containing the same terms, and taking suprema gives equality.

**Definition 8.2 (orthogonal cut).** Let $\mathcal H$ be a complex Hilbert space, let $u\in\mathcal H$ have norm one, and define
$$
P=|u\rangle\langle u|,\qquad Q=I-P.
$$
Thus $P$ and $Q$ are orthogonal projectors, $P+Q=I$, and $PQ=QP=0$. For a bounded self-adjoint operator $H$, define
$$
B=QHP,\qquad C=[H,P]=HP-PH,\qquad E_B=\|PHQ\|_F^2.
$$
These commutators have rank at most two, so all their traces below are finite.

**Lemma 8.1 (rank-one products and traces).** For vectors $x,y$,
$$
(|x\rangle\langle y|)^\dagger=|y\rangle\langle x|,
\qquad \operatorname{Tr}(|x\rangle\langle y|)=\langle y|x\rangle.
$$
If $\|u\|=1$ and $B=|w\rangle\langle u|$, then
$$
BB^\dagger=|w\rangle\langle w|,\qquad B^\dagger B=\|w\|^2P,
$$
and
$$
\operatorname{Tr}(BB^\dagger)=\operatorname{Tr}(B^\dagger B)
=\|B\|_F^2=\|B^\dagger\|_F^2=\|w\|^2.
$$

*Proof.* The adjoint formula follows by applying both sides to an arbitrary vector. For the trace, expand $x=\sum_m e_m\langle e_m|x\rangle$ to obtain
$$
\sum_m\langle e_m|x\rangle\langle y|e_m\rangle
=\langle y|x\rangle.
$$
The product formulas use only $\langle u|u\rangle=1$. Their traces are $\langle w|w\rangle$ and $\|w\|^2\langle u|u\rangle$, respectively. Taking adjoints shows that $B$ and $B^\dagger$ have the same Frobenius norm. $\square$

**Lemma 8.2 (inner-product estimate and its equality case).** For $x,y\in\mathcal H$,
$$
|\langle x|y\rangle|\leq\|x\|\,\|y\|.
$$
If $y\ne0$, equality holds exactly when $x=\lambda y$ for some $\lambda\in\mathbb C$.

*Proof.* The case $y=0$ is immediate. Otherwise put
$$
\lambda=\frac{\langle y|x\rangle}{\|y\|^2},\qquad r=x-\lambda y.
$$
Then $\langle y|r\rangle=0$. Expanding $\|r\|^2\geq0$ gives
$$
0\leq\|x\|^2-\frac{|\langle y|x\rangle|^2}{\|y\|^2},
$$
which is the desired inequality. Equality is equivalent to $r=0$, namely $x=\lambda y$. $\square$

## 8.2. All forms of the cut weight

**Theorem 8.3 (cut-weight identities).** Under Definition 8.2, put
$$
w=QHu,\qquad h=\langle u|H|u\rangle.
$$
Then $h$ is real, $Hu=hu+w$, $w\perp u$, and
$$
B=QHP=|w\rangle\langle u|,\qquad PHQ=B^\dagger=|u\rangle\langle w|.
$$
All of the expressions below have the common value $E=\|w\|^2$:
$$
\boxed{
E_B=\|PHQ\|_F^2=\|QHu\|^2
=\frac12\|[H,P]\|_F^2
=\operatorname{Tr}(BB^\dagger)
=-q([H,P])=q(-i[H,P])
=\operatorname{Var}_u(H),
}
$$
where
$$
\operatorname{Var}_u(H)=\langle u|H^2|u\rangle-\langle u|H|u\rangle^2.
$$
Moreover $E_B=0$ exactly when $u$ is an eigenvector of $H$, equivalently when $[H,P]=0$.

*Proof.* For every $x$,
$$
Bx=QH(u\langle u|x\rangle)=\langle u|x\rangle w,
$$
so $B=|w\rangle\langle u|$. Self-adjointness of $H,P,Q$ gives $PHQ=(QHP)^\dagger=B^\dagger$. Lemma 8.1 therefore yields
$$
\|PHQ\|_F^2=\|B^\dagger\|_F^2=\|B\|_F^2
=\operatorname{Tr}(BB^\dagger)=\|w\|^2.
$$
Since $B$ maps the kept subspace to the discarded subspace and $B^\dagger$ does the reverse, $B^2=(B^\dagger)^2=0$. Direct block multiplication gives
$$
C=[H,P]=B-B^\dagger,
\qquad C^2=-BB^\dagger-B^\dagger B.
$$
Consequently $\operatorname{Tr}(C^2)=-2E$, and hence $q(C)=-E$. Also $C^\dagger=-C$, so
$$
\|C\|_F^2=\operatorname{Tr}(C^\dagger C)
=\operatorname{Tr}(-C^2)=2E.
$$
Finally $(-iC)^2=-C^2$, which gives $q(-iC)=E$.

For the variance form, self-adjointness makes $h$ real, and orthogonality gives
$$
\langle u|H^2|u\rangle=\|Hu\|^2=h^2+\|w\|^2.
$$
Subtracting $h^2$ leaves $\operatorname{Var}_u(H)=E$. Finally $w=0$ is equivalent to $Hu=hu$, and the identities show that it is also equivalent to $[H,P]=0$. $\square$

**Block-orientation convention.** In the ordered decomposition $\operatorname{Ran}P\oplus\operatorname{Ran}Q$,
$$
H=\begin{pmatrix}h&w^*\\w&D\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\w&0\end{pmatrix},\qquad
[H,P]=\begin{pmatrix}0&-w^*\\w&0\end{pmatrix}.
$$
Thus $PHQ=B^\dagger$ is the upper-right block and $QHP=B$ is the lower-left block. With this convention,
$$
[H,P]^2=\begin{pmatrix}-w^*w&0\\0&-ww^*\end{pmatrix}.
$$
Interchanging the two meanings of $B$ reverses the displayed commutator and is not permitted.

**Remark 8.4 (arbitrary-rank finite version).** Rank one is needed only for the residual-vector expression $\|QHu\|^2$ and the scalar variance. In a finite-dimensional space, the same block calculation for any orthogonal projector $P$ proves
$$
\|PHQ\|_F^2=\frac12\|[H,P]\|_F^2
=\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P]).
$$

## 8.3. Angular coefficients by direct integration

**Definition 8.5 (angular realization).** Let
$$
\mathcal H_{\mathrm{ang}}=L^2([-1,1],dx/2),\qquad
\langle f|g\rangle=\frac12\int_{-1}^1\overline{f(x)}g(x)\,dx,
$$
and let $(\mu f)(x)=xf(x)$. This multiplication operator is bounded and self-adjoint. Define
$$
e_0(x)=1,\qquad e_1(x)=\sqrt3\,x,\qquad
e_2(x)=\frac{\sqrt5}{2}(3x^2-1).
$$
The coefficients $c_0,c_1$ are the adjacent matrix elements of $\mu$ in these functions, and $c_s$ is defined by $c_s=1/\sqrt3$.

**Lemma 8.6 (the first two coefficients).** The functions $e_0,e_1,e_2$ are orthonormal and satisfy
$$
\mu e_0=\frac1{\sqrt3}e_1,\qquad
\mu e_1=\frac1{\sqrt3}e_0+\frac2{\sqrt{15}}e_2.
$$
In particular,
$$
\boxed{c_0=\langle e_1|\mu|e_0\rangle=\frac1{\sqrt3},\quad c_0^2=\frac13,}
$$
and
$$
\boxed{c_1=\langle e_2|\mu|e_1\rangle=\frac2{\sqrt{15}},\quad c_1^2=\frac4{15}.}
$$
These are exact identities in the angular function space, not identities in a three-state truncation.

*Proof.* Odd integrands integrate to zero. Direct antiderivatives give
$$
\frac12\int_{-1}^1x^2\,dx=\frac13,\qquad
\frac12\int_{-1}^1x^4\,dx=\frac15.
$$
Hence $\langle e_0|e_1\rangle=\langle e_1|e_2\rangle=0$ and
$$
\langle e_0|e_2\rangle=\frac{\sqrt5}{2}\left(3\cdot\frac13-1\right)=0.
$$
The squared norms are
$$
\|e_0\|^2=1,\qquad \|e_1\|^2=3\cdot\frac13=1,
$$
and
$$
\begin{aligned}
\|e_2\|^2
&=\frac54\cdot\frac12\int_{-1}^1(9x^4-6x^2+1)\,dx\\
&=\frac54\left(\frac95-2+1\right)=1.
\end{aligned}
$$
The first recurrence is $x=(1/\sqrt3)e_1(x)$. For the second,
$$
\begin{aligned}
\frac1{\sqrt3}e_0(x)+\frac2{\sqrt{15}}e_2(x)
&=\frac1{\sqrt3}+\frac{\sqrt5}{\sqrt{15}}(3x^2-1)\\
&=\frac1{\sqrt3}+\frac1{\sqrt3}(3x^2-1)
=\sqrt3x^2=\mu e_1(x).
\end{aligned}
$$
Taking the indicated inner products proves the coefficient formulas. $\square$

**Corollary 8.7 (the angular cut weight).** Let $k\in\mathbb R$, $H=k\mu$, and $P=|e_0\rangle\langle e_0|$. Then
$$
QH|e_0\rangle=kc_0|e_1\rangle,
$$
and therefore
$$
\boxed{E_B=k^2c_0^2=\frac{k^2}{3}=c_s^2k^2,\qquad
\sqrt{E_B}=\frac{|k|}{\sqrt3}.}
$$
With the additional convention $k\geq0$, the last formula reads $\sqrt{E_B}=k/\sqrt3=c_sk$.

*Proof.* Lemma 8.6 gives $\mu e_0=c_0e_1$ and $e_1\perp e_0$. Theorem 8.3 identifies $E_B$ with the squared norm of $QH|e_0\rangle$. $\square$

The algebraic definition $c_s=1/\sqrt3$ is now justified. Calling $c_s$ a physical radiation sound speed, or identifying $k$ with a measured wavenumber, is a separate model calibration.

## 8.4. The link sum and the two damping profiles

**Definition 8.8 (link operator).** On a finite or infinite orthonormal chain, let $\mathcal A$ be bounded, anti-Hermitian, and tridiagonal, with real $a_\ell$ and
$$
\mathcal A_{\ell,\ell+1}=-ia_\ell,
\qquad \mathcal A_{\ell+1,\ell}=-ia_\ell.
$$
The second equality follows from the first and $\mathcal A^\dagger=-\mathcal A$. Purely imaginary diagonal entries are allowed. Let $D$ be bounded, Hermitian, and diagonal with real entries $D_\ell$, and put $L=\mathcal A+D$.

**Theorem 8.9 (link-sum identity).** Under Definition 8.8, let $\Delta_\ell=D_{\ell+1}-D_\ell$. Then, as an equality in $[0,+\infty]$,
$$
\boxed{\frac18\|[L,L^\dagger]\|_F^2
=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2.}
$$
The left side is finite exactly when the sum on the right is finite.

*Proof.* Since $\mathcal A^\dagger=-\mathcal A$ and $D^\dagger=D$,
$$
[L,L^\dagger]=[\mathcal A+D,-\mathcal A+D]=2[\mathcal A,D].
$$
For diagonal $D$,
$$
[\mathcal A,D]_{mn}=\mathcal A_{mn}(D_n-D_m).
$$
Its diagonal entries vanish. On link $\ell$, the upper and lower entries are respectively
$$
-ia_\ell\Delta_\ell,
\qquad (-ia_\ell)(D_\ell-D_{\ell+1})=ia_\ell\Delta_\ell.
$$
Every other entry vanishes. Each link therefore contributes $2a_\ell^2\Delta_\ell^2$ to the squared Frobenius norm. Summing finite sets of links and taking the supremum proves the extended-valued identity. Explicitly,
$$
\frac18\cdot4\cdot2\sum_\ell a_\ell^2\Delta_\ell^2
=\sum_\ell a_\ell^2\Delta_\ell^2.
$$
Diagonal entries of $\mathcal A$ play no role. $\square$

For the next two corollaries, assume the chain identification $a_\ell=kc_\ell$ on the links that occur. No values of $c_\ell$ beyond Lemma 8.6 are used.

**Corollary 8.10 (one damping rate).** Let $\kappa\in\mathbb R$ and
$$
D=-\kappa Q=\operatorname{diag}(0,-\kappa,-\kappa,\ldots).
$$
Only link $0$ has a nonzero jump, and
$$
\boxed{\frac18\|[L,L^\dagger]\|_F^2
=a_0^2\kappa^2=\frac{\kappa^2k^2}{3}.}
$$

*Proof.* For $\ell\geq1$, $D_{\ell+1}=D_\ell=-\kappa$, while $\Delta_0=-\kappa$. Theorem 8.9 leaves only $a_0^2\kappa^2$, and Lemma 8.6 gives $a_0^2=k^2/3$. $\square$

**Corollary 8.11 (two damping rates).** Let $\kappa_1,\kappa_2\in\mathbb R$ and
$$
D=\operatorname{diag}(0,-\kappa_1,-\kappa_2,-\kappa_2,\ldots).
$$
Then
$$
\boxed{\frac18\|[L,L^\dagger]\|_F^2
=\frac{k^2\kappa_1^2}{3}
+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.}
$$

*Proof.* The only nonzero jumps are
$$
\Delta_0=-\kappa_1,
\qquad \Delta_1=-\kappa_2-(-\kappa_1)=\kappa_1-\kappa_2.
$$
Substitution of $a_0^2=k^2/3$ and $a_1^2=4k^2/15$ into Theorem 8.9 proves the formula. Both corollaries have finitely many nonzero links, so no convergence issue remains. $\square$

## 8.5. Speed limit of the kept population

**Definition 8.12 (damped kept-state evolution).** Let $H=H^\dagger$ be bounded and let $P=|u\rangle\langle u|$ be the rank-one cut. On a forward time interval, let $v(t)$ be a differentiable solution of
$$
\dot v=-(iH+\Gamma(t)Q)v,
$$
where $\Gamma(t)$ is a real nonnegative scalar, regular enough that the norm identity below can be integrated; piecewise continuity suffices. Assume $\|v(0)\|=1$ and define
$$
\alpha(t)=\langle u|v(t)\rangle,\qquad
A(t)=|\alpha(t)|^2=\langle v|P|v\rangle,\qquad
N(t)=\|v(t)\|^2.
$$

**Theorem 8.13 (norm-resolved speed limit).** Under Definition 8.12, at every time in the forward interval of existence,
$$
0\leq A\leq N\leq1,
$$
and
$$
\boxed{\dot A^2\leq4E_BA(N-A)\leq4E_BA(1-A).}
$$
In particular,
$$
\boxed{\dot A(t)^2\leq4E_BA(t)(1-A(t)).}
$$
Here $E_B=\|QHu\|^2$, as in Theorem 8.3.

*Proof.* Orthogonal decomposition gives
$$
v=Pv+Qv=\alpha u+Qv,
\qquad N=A+\|Qv\|^2. \tag{8.1}
$$
Because $P$ is fixed and self-adjoint,
$$
\dot A=2\operatorname{Re}\langle Pv|\dot v\rangle.
$$
The damping term vanishes from this expression because $\langle Pv|Qv\rangle=0$. Put $z=\langle Pv|H|v\rangle$. Then
$$
\dot A=2\operatorname{Re}(-iz)=2\operatorname{Im}z,
$$
since $-i(x+iy)=y-ix$. Split $v=Pv+Qv$. The kept diagonal contribution $\langle Pv|H|Pv\rangle$ is real, so only
$$
z_{\mathrm{cross}}=\langle Pv|H|Qv\rangle
=\overline\alpha\,\langle QHu|Qv\rangle
$$
contributes to the imaginary part. Here $\langle u|HQ=\langle QHu|$ by self-adjointness. Therefore
$$
\dot A=2\operatorname{Im}z_{\mathrm{cross}}. \tag{8.2}
$$
Lemma 8.2 and $|\operatorname{Im}z_{\mathrm{cross}}|\leq|z_{\mathrm{cross}}|$ give
$$
|\dot A|\leq2|\alpha|\,\|QHu\|\,\|Qv\|
=2\sqrt{E_BA(N-A)}. \tag{8.3}
$$
It remains to bound $N$ by the initial norm. Self-adjointness of $H$ and the scalar damping law yield
$$
\begin{aligned}
\dot N
&=2\operatorname{Re}\langle v|\dot v\rangle\\
&=-2\operatorname{Re}\bigl(i\langle v|H|v\rangle\bigr)
-2\Gamma\langle v|Q|v\rangle\\
&=-2\Gamma\|Qv\|^2\leq0.
\end{aligned} \tag{8.4}
$$
Integration from $0$ to $t$ gives the exact identity
$$
N(t)=1-2\int_0^t\Gamma(s)\|Qv(s)\|^2\,ds\leq1. \tag{8.5}
$$
Thus $A\leq N\leq1$ and $\|Qv\|^2=N-A\leq1-A$. Substitution into (8.3), followed by squaring the nonnegative quantities, proves both displayed bounds. $\square$

The forward-time direction and the initial unit norm are essential: it is (8.5), not an assumed instantaneous normalization, that supplies $N\leq1$.

**Proposition 8.14 (equality conditions).** Consider the final bound in Theorem 8.13.

1. If $E_B=0$ or $A=0$, both sides vanish.
2. If $A=1$, then $N=1$ and $Qv=0$, and again both sides vanish.
3. In the nondegenerate case $E_B>0$ and $0<A<1$, equality holds at that time if and only if there is $\lambda\in\mathbb C$ such that
$$
N=1,\qquad Qv=\lambda QHu,
$$
$$
\operatorname{Re}(\overline\alpha\lambda)=0,
\qquad |\lambda|^2E_B=1-A.
$$
Equivalently, there has been no accumulated norm loss, the discarded vector is aligned with the residual vector, and its phase and magnitude saturate respectively the imaginary-part estimate and the norm estimate.

*Proof.* If $E_B=0$, then $QHu=0$; if $A=0$, then $\alpha=0$. In either case (8.2) gives $\dot A=0$, while the right side is zero. If $A=1$, the inequalities $A\leq N\leq1$ and (8.1) force $N=1$ and $Qv=0$.

In the nondegenerate case, inspect the three estimates used in (8.3) and after (8.5). Equality in the last estimate requires $N=1$. Equality in Lemma 8.2 requires $Qv=\lambda QHu$; the vector $Qv$ is nonzero because $\|Qv\|^2=1-A>0$. With $r=QHu$,
$$
z_{\mathrm{cross}}=\overline\alpha\langle r|\lambda r\rangle
=\overline\alpha\lambda E_B,
$$
so equality in $|\operatorname{Im}z_{\mathrm{cross}}|\leq|z_{\mathrm{cross}}|$ is exactly $\operatorname{Re}(\overline\alpha\lambda)=0$. Finally $N=1$ and (8.1) give $|\lambda|^2E_B=1-A$. Conversely, these four conditions make every estimate an equality. $\square$

**Proposition 8.15 (exact saturation family).** The inequality is sharp at every time on a nontrivial trajectory. Take $\mathcal H=\mathbb C^2$, $u=(1,0)^T$, $\Gamma=0$, a real $\omega\ne0$, and
$$
H=\begin{pmatrix}0&\omega\\\omega&0\end{pmatrix},
\qquad
v(t)=\begin{pmatrix}\cos(\omega t)\\-i\sin(\omega t)\end{pmatrix}.
$$
Then $\dot v=-iHv$, $\|v(0)\|=1$, $E_B=\omega^2$, and $A=\cos^2(\omega t)$. Consequently
$$
\dot A^2=4\omega^2\sin^2(\omega t)\cos^2(\omega t)
=4E_BA(1-A)
$$
for every $t$.

*Proof.* Direct differentiation verifies the differential equation and the formula for $A$. The residual is $QHu=(0,\omega)^T$, whose squared norm is $\omega^2$. The final equality follows by substitution. $\square$

## 8.6. Sharp hypotheses: exact counterexamples

The following examples delimit the theorem; none contradicts it under Definition 8.12.

**Example 8.16 (an arbitrary positive operator cannot replace the scalar rate).** Let
$$
H=0,\qquad P=\begin{pmatrix}1&0\\0&0\end{pmatrix},
\qquad Q=I-P,\qquad
\Gamma=\begin{pmatrix}2&1\\1&1\end{pmatrix},
\qquad v(0)=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.
$$
The eigenvalues of $\Gamma$ are $(3\pm\sqrt5)/2>0$. If the evolution is interpreted with this operator in place of the scalar rate, then
$$
\Gamma Q=\begin{pmatrix}0&1\\0&1\end{pmatrix},
\qquad \dot v(0)=-v(0).
$$
But $E_B=0$, $\dot A(0)=-1$, and $\dot N(0)=-2$. The proposed inequality would read $1\leq0$, even though the norm is initially decreasing. The defect is $P\Gamma Q\ne0$, so damping enters $\dot A$. The proof does extend to an operator rate if $P\Gamma Q=0$ and $\operatorname{Re}\langle w|\Gamma|w\rangle\geq0$ for every $w\in\operatorname{Ran}Q$; a block-diagonal Hermitian rate with nonnegative discarded block is sufficient.

**Example 8.17 (self-adjointness is essential to the full identity chain).** Let $u=(1,0)^T$ and
$$
H=\begin{pmatrix}1&2\\0&3\end{pmatrix}.
$$
The seven quantities in the order displayed in Theorem 8.3 are respectively
$$
4,\quad0,\quad2,\quad0,\quad0,\quad0,\quad0.
$$
In particular $\|PHQ\|_F^2=4$, whereas the residual, trace, $q$, and variance expressions vanish. Positive eigenvalues or triangular form cannot replace self-adjointness in this theorem.

**Example 8.18 (negative scalar damping is not allowed).** Let $H$ be the matrix of Proposition 8.15 with $\omega=1$, let $\Gamma=-1$, and let $v(0)=u$. The generator is
$$
M=-iH+Q=\begin{pmatrix}0&-i\\-i&1\end{pmatrix},
\qquad (M-\tfrac12I)^2=-\tfrac34I.
$$
The power series and the square identity give, term by term,
$$
e^{Mt}=e^{t/2}\left[\cos(\tfrac{\sqrt3t}{2})I
+\frac2{\sqrt3}\sin(\tfrac{\sqrt3t}{2})(M-\tfrac12I)\right].
$$
At $t=2\pi/\sqrt3$, the sine vanishes and the cosine is $-1$, so
$$
e^{Mt}=-e^{\pi/\sqrt3}I,
\qquad v(t)=-e^{\pi/\sqrt3}u.
$$
At that time $A=e^{2\pi/\sqrt3}>1$, $Qv=0$, and $\dot A=0$, whereas $4E_BA(1-A)<0$.

**Example 8.19 (initial normalization is not removable).** Take the same two-level Hamiltonian with $\omega=1$, $\Gamma=0$, and $v(0)=2u$. Then
$$
v(t)=2\cos t\,u-2i\sin t\,QHu.
$$
At $t=\pi/4$, $A=2$, $\dot A=-4$, and $\dot A^2=16$, while $4E_BA(1-A)=-8$.

## 8.7. Premises list

| Premise or statement | Status in this section | Use |
|---|---|---|
| Hilbert-space inner product, adjoint, orthogonal projection | Definitional framework | All cut and evolution statements |
| Trace, Frobenius norm, and $q$ | Defined in Definition 8.1; needed rank-one identities proved in Lemma 8.1 | Theorem 8.3 and link calculations |
| Inner-product estimate and equality case | **Proved here**, Lemma 8.2 | Speed estimate and equality conditions |
| Bounded self-adjoint $H$ and unit vector $u$ | Explicit theorem hypotheses | Theorem 8.3; self-adjointness is delimited by Example 8.17 |
| Rank-one orthogonal $P=|u\rangle\langle u|$ | Explicit theorem hypothesis | Residual and variance forms; finite arbitrary-rank identities are separated in Remark 8.4 |
| Angular functions and multiplication by $x$ | Defined here | Lemma 8.6 and Corollary 8.7 |
| $c_0^2=1/3$ and $c_1^2=4/15$ | **Proved here** by elementary integration and polynomial identities | Angular cut and both rate evaluations |
| $c_s=1/\sqrt3$ | **Proved algebraically** as a normalization | Corollary 8.7 |
| Bounded anti-Hermitian tridiagonal $\mathcal A$ and bounded real diagonal $D$ | Explicit model hypotheses for the operator formulation | Theorem 8.9; the entrywise sum also has an extended-valued reading |
| $a_\ell=kc_\ell$ on the contributing links | **Assumed chain identification** | Corollaries 8.10 and 8.11 |
| One-rate and two-rate diagonal profiles | Explicitly stipulated model cases | Corollaries 8.10 and 8.11 |
| Differentiable solution of the displayed evolution equation | Explicit theorem hypothesis; no separate existence theorem is needed | Theorem 8.13 |
| Real scalar $\Gamma(t)\geq0$ | **Assumed dynamics**; not an arbitrary positive operator | Norm loss (8.5); Example 8.16 |
| $\|v(0)\|=1$ and forward time | Explicit hypotheses | $N\leq1$; Examples 8.18 and 8.19 |
| $k\geq0$ | Optional sign convention only | Replacing $|k|$ by $k$ |
| Physical meanings of $k$, $c_s$, $\kappa$, $\kappa_1$, and $\kappa_2$ | **Not proved; external model calibration if used** | No algebraic step depends on these interpretations |

No external theorem, literature citation, numerical trajectory, or custom axiom is used. For a general infinite chain, Theorem 8.9 is an equality of extended nonnegative values. Both damping corollaries have finite support and therefore finite Frobenius norms without an additional convergence assumption.

## 8.8. What this section does not prove

This section does not derive the linearized neutrino collision equation from a transport theory, prove the existence of a physical system obeying Definition 8.12, identify its variables with measured neutrino data, or establish the physical sound-speed interpretation of $c_s$. It proves no continuum limit, flavor-evolution law, numerical trajectory value, collapse threshold, or pole-onset value. It also derives no gravitational field equation, gravitational coupling, horizon law, area law, metric wall, or cosmological constant. In particular, the symbol $E_B$ is a Hilbert-space cut weight; the identities above do not turn it into a gravitational coupling.

# Appendix A. What is not derived in this manuscript

This appendix separates internal algebra and analysis from physical completion. A conditional calculation can be exact after its premises are stipulated without deriving those premises. Likewise, coefficient matching, a numerical experiment, and an observational test are three different activities.

## A.1. Physical scales, units, and parameter dictionaries

The finite operator theory does not determine a unit of length, time, mass, energy, temperature, or acceleration. In particular, it does not derive numerical values or physical origins for Newton's constant $G$, the Planck length $\ell_P$, the speed of light $c$, Planck's constant $\hbar$, Boltzmann's constant $k_B$, a cosmological constant $\Lambda$, the acceleration scales $a_0$ and $a_D$, a cutoff frequency $\omega_D$, or neutrino masses, mixing angles, interaction rates, and background densities.

The normalization $\beta=\ell_P^2/(48\pi)$ matches a stipulated trace-log coefficient to a stipulated Einstein-Hilbert normalization; it does not predict $G$ or $\ell_P$. The screen relation $a_0=6a_D/\pi^2$ is a consequence of a stipulated thermal response, not a measurement-free derivation of either acceleration. The identification $c_s=1/\sqrt3$ is exact angular algebra, while its interpretation as a physical sound speed is an additional premise. Similar remarks apply to $k$, $\kappa$, $\kappa_1$, and $\kappa_2$ in the chain.

## A.2. Covariant dynamics and gravitational completion

A sector trace expansion and its linear Einstein coefficient do not by themselves yield a gravitational field equation. A completed theory would still require, at minimum:

1. a full spacetime action and measure, including matter and boundary terms;
2. a specification of the independent fields and a full variation with respect to them;
3. control of every higher-curvature term and every additional propagating sector;
4. constraint analysis, a well-posed initial-value formulation, and stability and causality analysis;
5. a matter-coupling prescription and a demonstration of consistency with the contracted Bianchi identities;
6. a derivation of the appropriate stress-energy conservation law, rather than its insertion by assumption.

None of the finite projector, moving-wall, source-response, cut, or speed-limit theorems supplies these steps. No spacetime metric, horizon, black-hole entropy, cosmological evolution, tensor-propagation speed, or metric wall is derived from the finite operator identities. Discarding a quadratic topological term also requires its own compactness, boundary, and variation hypotheses; those hypotheses are not established by a coefficient identity.

## A.3. Source response, static forces, and screen dynamics

The second derivative of a trace-log with respect to source strengths is a susceptibility. It is not, without further structure, a derivative with respect to physical separation. An inverse-square force requires the separate static-energy premise, a physical Green kernel, spatial interpretation of the source labels, universal mass coupling, energy units, and an inertial-response law. Completing a square in a quadratic energy proves only the algebraic cross term.

The screen branch assumes its area-to-count law, energy-to-mass relation, acceleration-to-temperature relation, mode density, cutoff, and test-particle response. Under those premises, the high-acceleration and deep-response asymptotics can be computed, but the premises themselves are not derived. The relation $v^4=GMa_0$ is exact only after imposing the idealized deep law and the circular-orbit relation; the general thermal model gives asymptotics and corrections instead. For a fixed finite midpoint spectrum, the deep-response limit differs from the continuum limit, and taking the number of modes to infinity requires an explicit order-of-limits prescription. No galaxy rotation curve, halo profile, or formation history follows from the algebraic scaling alone.

The neutrino chain is likewise a stipulated dynamical model. The operator results do not derive its collision kernel, damping profile, continuum limit, thermodynamic state, flavor content, or relation to a measured source. Long-time existence and numerical integration are separate issues from the pointwise bound along any differentiable solution.

## A.4. Geometry, entropy, counts, and area

The projector form called a metric in the finite sections is not thereby a spacetime metric. Local positivity does not imply a global overlap cap, and a Hermitian proxy need not have the same boundary as the raw two-parameter form. Scalar-baseline blindness is only invariance of functionals whose entire input is the commutator; it does not forbid assigning a constant or otherwise externally prescribed physical value.

A relative-entropy construction with a fixed reference proves positivity and stationarity at the coincident state. It does not identify a physical entropy, prove a second law, or rule out constructions using different references. Selected trace-logs and spectral counts do not by themselves define spatial regions, volumes, or areas. For full-spectrum records, or when a direct-sum contour and logarithm branch select precisely the union of compatibly selected summand clusters, both records are additive under direct sums: the eigenvalues of $H\oplus K$ are the union of those of $H$ and $K$, including multiplicity, so the counts add and the logarithms sum. Adjoining a unit-eigenvalue block changes the count but leaves the trace-log unchanged, so neither a count-volume law nor a trace-log-area law follows without further spatial and spectral premises. Any such law requires an explicit spatial operator, region rule, spectrum, scaling law, and thermodynamic limit. No universal area law, horizon entropy, or unique preparation history is proved.

## A.5. Lensing and other relativistic observables

No photon propagation law or null-geodesic equation is derived. Consequently the manuscript does not derive a deflection angle, lensing potential, magnification, shear, Einstein radius, image multiplicity, or time delay. A circular-orbit relation for massive test particles does not determine the propagation of light. Nor do the source susceptibility or the screen scaling supply a relativistic lensing calculation.

The same limitation applies to gravitational radiation, Shapiro-type delays, redshift, cosmological distances, structure formation, and early-universe correlators: each requires field equations, a spacetime geometry, and observable-specific dynamics that are not supplied by the finite identities.

## A.6. Numerical experiments and observational tests

A deterministic matrix computation can verify arithmetic, exhibit a counterexample, or explore a stipulated model. It cannot supply a missing physical identification. Sampled inertia triples, wall scans, exponent fits, instrument floors, count or trace-log slopes, collapse thresholds, and trajectory maxima are not general theorems unless separately proved. Any retained numerical value requires its raw input, deterministic algorithm, tolerances, and output; a simulation is not an observation.

No observational test is completed in this manuscript. There is no derivation of a data likelihood, selection function, noise model, systematic-error budget, parameter posterior, or goodness-of-fit statistic, and no comparison with an identified experimental or astronomical data set. Accordingly, no empirical confirmation, exclusion, detection significance, or observational parameter constraint is claimed. Establishing such a test would require both the physical completion listed above and a separately documented data analysis.
