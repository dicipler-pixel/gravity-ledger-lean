# A12 — The neutrino cut: a self-contained proof fragment

## 0. Scope and notation

This fragment proves the operator identities, the two link-energy evaluations, and the kept-population speed limit. It does not derive a gravitational field equation, and it does not derive the physical collision model from a more fundamental transport theory.

All inner products are conjugate-linear in the first argument and linear in the second. For $x,y\in\mathcal H$, the rank-one operator $|x\rangle\langle y|$ sends $z$ to $x\langle y|z\rangle$. The star and dagger both denote the adjoint. The index set for the chain is $\mathbb N_0=\{0,1,2,\ldots\}$.

## 1. Numbered definitions and premises

### Definition 1 (orthogonal cut)

Let $\mathcal H$ be a complex Hilbert space, let $u\in\mathcal H$ satisfy $\|u\|=1$, and define
$$P=|u\rangle\langle u|,\qquad Q=I-P.$$
Thus $P^2=P=P^\dagger$, $Q^2=Q=Q^\dagger$, $PQ=QP=0$, and $P+Q=I$.

### Definition 2 (finite-rank trace and Frobenius norm)

For a finite-rank operator $X$ and an orthonormal basis $\{e_m\}$,
$$\operatorname{Tr}X=\sum_m\langle e_m|X|e_m\rangle,\qquad
\|X\|_F^2=\operatorname{Tr}(X^\dagger X)
=\sum_{m,n}|\langle e_m|X|e_n\rangle|^2.$$
Only finite-rank operators are traced in the general cut identities. For an arbitrary matrix operator on the chain, $\|X\|_F^2$ is defined by the last sum in $[0,+\infty]$. For $X$ with finite-rank $X^2$, define
$$q(X)=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2).$$

### Definition 3 (variance)

For a bounded self-adjoint $H$ and a unit vector $u$,
$$\operatorname{Var}_u(H)=\langle u|H^2|u\rangle-\langle u|H|u\rangle^2.$$
Self-adjointness makes $\langle u|H|u\rangle$ real, so no absolute-value ambiguity arises in the square.

### Premise P1 (general cut)

$H=H^\dagger$ is bounded on $\mathcal H$, $P$ and $Q$ are as in Definition 1, and
$$B=QHP,\qquad C=[H,P]=HP-PH,\qquad E_B=\|PHQ\|_F^2.$$
All these commutators have rank at most two, so their traces and Frobenius norms are finite even when $\mathcal H$ is infinite-dimensional.

### Premise P2 (angular chain)

On the chain, $k\in\mathbb R$, $\mu=\mu^\dagger$ is bounded and tridiagonal in an orthonormal basis $\{|0\rangle,|1\rangle,\ldots\}$, and
$$\langle \ell+1|\mu|\ell\rangle
=\langle \ell|\mu|\ell+1\rangle=c_\ell\in\mathbb R,\qquad
\langle0|\mu|0\rangle=0.$$
The kept projector is $P=|0\rangle\langle0|$. For the two evaluations below, only $c_0^2=1/3$ and $c_1^2=4/15$ are needed. These two values are proved constructively in Section 3 rather than assumed from a recurrence formula. Define $c_s=1/\sqrt3$.

### Premise P3 (link operators)

Let $\mathcal A$ be bounded, anti-Hermitian and tridiagonal, with real $a_\ell$ and
$$\mathcal A_{\ell,\ell+1}=-ia_\ell,\qquad
\mathcal A_{\ell+1,\ell}=-ia_\ell.$$
The second equality follows from the first and $\mathcal A^\dagger=-\mathcal A$. Any diagonal entries of $\mathcal A$ are purely imaginary and will cancel out of the calculation. Let $D$ be bounded, Hermitian and diagonal with real entries $D_\ell$, and put $L=\mathcal A+D$. Sums over $\ell$ range over all existing links; in an infinite chain they are interpreted in $[0,+\infty]$. Boundedness makes the operator commutator unambiguous, but the entrywise identity proved below also holds as an extended nonnegative matrix calculation without that boundedness hypothesis.

### Premise P4 (kept-state dynamics)

For bounded self-adjoint $H$ and the rank-one cut of Definition 1, $v(t)$ is a differentiable solution on a forward time interval of
$$\dot v=-(iH+\Gamma(t)Q)v,$$
where $\Gamma(t)$ is real, nonnegative, and sufficiently regular that the norm identity below can be integrated (piecewise continuity is more than enough), and $\|v(0)\|=1$. Define
$$\alpha(t)=\langle u|v(t)\rangle,\qquad A(t)=|\alpha(t)|^2=\langle v|P|v\rangle,
\qquad N(t)=\|v(t)\|^2.$$

## 2. Elementary facts used later

### Lemma 1 (rank-one trace and adjoint identities)

For $x,y$ in a common Hilbert space (the adjoint formula also holds for a map between two spaces),
$$(|x\rangle\langle y|)^\dagger=|y\rangle\langle x|,\qquad
\operatorname{Tr}(|x\rangle\langle y|)=\langle y|x\rangle.$$
In particular, if $\|u\|=1$ and $B=|w\rangle\langle u|$, then
$$BB^\dagger=|w\rangle\langle w|,\qquad B^\dagger B=\|w\|^2P,$$
$$\operatorname{Tr}(BB^\dagger)=\operatorname{Tr}(B^\dagger B)
=\|B\|_F^2=\|B^\dagger\|_F^2=\|w\|^2.$$

**Proof.** The adjoint identity follows by applying both sides to arbitrary vectors and using the definition of the inner product. For the trace, the orthonormal-basis reconstruction $x=\sum_m e_m\langle e_m|x\rangle$ gives
$$\sum_m\langle e_m|x\rangle\langle y|e_m\rangle=\langle y|x\rangle.$$
The remaining products use only $\langle u|u\rangle=1$ and $\langle w|w\rangle=\|w\|^2$. Finally $\|B\|_F^2=\operatorname{Tr}(B^\dagger B)$, and taking adjoints exchanges the two Frobenius norms. $\square$

### Lemma 2 (Cauchy–Schwarz, including equality)

For $x,y\in\mathcal H$,
$$|\langle x|y\rangle|\le\|x\|\,\|y\|.$$
If $y\ne0$, equality holds exactly when $x=\lambda y$ for some $\lambda\in\mathbb C$.

**Proof.** If $y=0$ the claim is immediate. Otherwise set
$$\lambda=\frac{\langle y|x\rangle}{\|y\|^2},\qquad r=x-\lambda y.$$
Then $\langle y|r\rangle=0$, and expanding $\|r\|^2\ge0$ gives
$$0\le\|x\|^2-\frac{|\langle x|y\rangle|^2}{\|y\|^2}.$$
This proves the inequality. Equality is equivalent to $r=0$, namely $x=\lambda y$. $\square$

## 3. The first two angular coefficients, computed directly

This section proves the only two angular-matrix-element values used later. Let
$$\mathcal H_{\mathrm{ang}}=L^2\bigl([-1,1],dx/2\bigr),\qquad
\langle f|g\rangle=\frac12\int_{-1}^1\overline{f(x)}g(x)\,dx,$$
and let multiplication by $\mu$ be $(\mu f)(x)=xf(x)$. It is bounded and self-adjoint. Define
$$e_0(x)=1,\qquad e_1(x)=\sqrt3\,x,\qquad
e_2(x)=\frac{\sqrt5}{2}(3x^2-1).$$
Odd integrands integrate to zero, and
$$\frac12\int_{-1}^1x^2\,dx=\frac13,\qquad
\frac12\int_{-1}^1x^4\,dx=\frac15.$$
Consequently,
$$\langle e_0|e_1\rangle=\langle e_1|e_2\rangle=0,$$
$$\langle e_0|e_2\rangle=\frac{\sqrt5}{2}\left(3\cdot\frac13-1\right)=0,$$
$$\|e_0\|^2=1,\qquad \|e_1\|^2=3\cdot\frac13=1,$$
and
$$\|e_2\|^2=\frac54\cdot\frac12\int_{-1}^1(9x^4-6x^2+1)\,dx
=\frac54\left(\frac95-2+1\right)=1.$$
Thus $e_0,e_1,e_2$ are orthonormal. Moreover,
$$\mu e_0=x=\frac1{\sqrt3}e_1$$
and
$$\begin{aligned}
\frac1{\sqrt3}e_0+\frac2{\sqrt{15}}e_2
&=\frac1{\sqrt3}+\frac{\sqrt5}{\sqrt{15}}(3x^2-1)\\
&=\frac1{\sqrt3}+\frac1{\sqrt3}(3x^2-1)
=\sqrt3x^2=\mu e_1.
\end{aligned}$$
Therefore
$$c_0=\langle e_1|\mu|e_0\rangle=\frac1{\sqrt3},\qquad c_0^2=\frac13,$$
$$c_1=\langle e_2|\mu|e_1\rangle=\frac2{\sqrt{15}},\qquad c_1^2=\frac4{15}.$$
No higher matrix element is needed for either damping pattern in Theorem 2.

## 4. Theorem 1 (Proposition 34: all forms of the cut weight)

Under P1, put $w=QHu$ and $h=\langle u|H|u\rangle$. Then $h\in\mathbb R$, $Hu=hu+w$, $w\perp u$, and
$$B=QHP=|w\rangle\langle u|,\qquad PHQ=B^\dagger=|u\rangle\langle w|.$$
The common value of all the following expressions is $E=\|w\|^2$:
$$\boxed{
E_B=\|PHQ\|_F^2=\|QHu\|^2
=\tfrac12\|[H,P]\|_F^2
=\operatorname{Tr}(BB^\dagger)
=-q([H,P])=q(-i[H,P])
=\operatorname{Var}_u(H).}
$$

**Proof.** For any $x$,
$$Bx=QH(u\langle u|x\rangle)=\langle u|x\rangle w,$$
so $B=|w\rangle\langle u|$. Since $H$ and the projections are self-adjoint,
$$PHQ=(QHP)^\dagger=B^\dagger.$$
Lemma 1 now gives
$$\|PHQ\|_F^2=\|B^\dagger\|_F^2=\|B\|_F^2
=\operatorname{Tr}(BB^\dagger)=\|w\|^2=\|QHu\|^2.$$

Next, $B^2=(B^\dagger)^2=0$, because $B$ maps $\operatorname{Ran}P$ to $\operatorname{Ran}Q$ and $B^\dagger$ does the reverse. Direct multiplication in the $P,Q$ decomposition gives
$$C=[H,P]=B-B^\dagger.$$
Hence
$$C^2=-BB^\dagger-B^\dagger B,$$
and Lemma 1 yields
$$\operatorname{Tr}(C^2)=-2E,\qquad q(C)=-E.$$
Also $C^\dagger=-C$, so
$$\|C\|_F^2=\operatorname{Tr}(C^\dagger C)
=\operatorname{Tr}(-C^2)=2E.$$
Finally $(-iC)^2=-C^2$, whence
$$q(-iC)=-\tfrac12\operatorname{Re}\operatorname{Tr}(C^2)=E.$$

For the variance, self-adjointness and $Hu=hu+w$ imply
$$\langle u|H^2|u\rangle=\|Hu\|^2=h^2+\|w\|^2,$$
because $h$ is real and $w\perp u$. Subtracting $\langle u|H|u\rangle^2=h^2$ leaves $\operatorname{Var}_u(H)=E$. $\square$

### Corollary 1 (the neutrino value)

Under P2, with $H=k\mu$ and $P=|0\rangle\langle0|$,
$$QH|0\rangle=kc_0|1\rangle,$$
and therefore
$$\boxed{E_B=k^2c_0^2=\frac{k^2}{3}=c_s^2k^2.}$$
For a physical wavenumber with the additional convention $k\ge0$,
$$\sqrt{E_B}=\frac{k}{\sqrt3}=c_sk.$$
Without that convention the correct statement is $\sqrt{E_B}=|k|/\sqrt3$.

**Proof.** Tridiagonality and $\langle0|\mu|0\rangle=0$ give $Q\mu|0\rangle=c_0|1\rangle$. Theorem 1 identifies $E_B$ with the squared norm of this vector. Section 3 proves $c_0^2=1/3$. $\square$

### Block-orientation check

In the ordered decomposition $\operatorname{Ran}P\oplus\operatorname{Ran}Q$,
$$H=\begin{pmatrix}h&w^*\\ w&D\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\w&0\end{pmatrix},\qquad
C=\begin{pmatrix}0&-w^*\\w&0\end{pmatrix}.$$
Thus $PHQ$ is the **upper-right** block $B^\dagger$, while $QHP$ is the **lower-left** block $B$. This orientation is essential in the displayed commutator.

## 5. Theorem 2 (Proposition 35: the link sum and its two evaluations)

Under P3, define $\Delta_\ell=D_{\ell+1}-D_\ell$. Then
$$\boxed{\tfrac18\|[L,L^\dagger]\|_F^2
=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2.}
$$
The left side is finite exactly when the nonnegative sum on the right is finite.

**Proof.** Since $\mathcal A^\dagger=-\mathcal A$ and $D^\dagger=D$,
$$[L,L^\dagger]=[\mathcal A+D,-\mathcal A+D]=2[\mathcal A,D].$$
For a diagonal $D$,
$$[\mathcal A,D]_{mn}=\mathcal A_{mn}(D_n-D_m).$$
The diagonal entries vanish. The two entries on link $\ell$ are
$$[\mathcal A,D]_{\ell,\ell+1}=-ia_\ell\Delta_\ell,$$
$$[\mathcal A,D]_{\ell+1,\ell}
=(-ia_\ell)(D_\ell-D_{\ell+1})=ia_\ell\Delta_\ell.$$
Every other entry is zero. Each link therefore contributes $2a_\ell^2\Delta_\ell^2$ to the squared Frobenius norm, including in the extended-value sense. Thus
$$\tfrac18\|[L,L^\dagger]\|_F^2
=\tfrac18\cdot4\cdot2\sum_\ell a_\ell^2\Delta_\ell^2
=\sum_\ell a_\ell^2\Delta_\ell^2.$$
Purely imaginary diagonal entries of $\mathcal A$ do not change any of these formulas. $\square$

### Corollary 2 (one damping rate)

On the neutrino chain, let $a_\ell=kc_\ell$ and
$$D=-\kappa Q=\operatorname{diag}(0,-\kappa,-\kappa,\ldots),\qquad \kappa\in\mathbb R.$$
Then only link $0$ has a nonzero jump, namely $\Delta_0=-\kappa$, and
$$\boxed{\tfrac18\|[L,L^\dagger]\|_F^2
=a_0^2\kappa^2=\frac{\kappa^2k^2}{3}.}$$

**Proof.** For $\ell\ge1$, $D_{\ell+1}=D_\ell=-\kappa$, so $\Delta_\ell=0$. Theorem 2 leaves the single term $a_0^2\kappa^2$, and $a_0^2=k^2c_0^2=k^2/3$ by Section 3. $\square$

### Corollary 3 (two damping rates)

Let $\kappa_1,\kappa_2\in\mathbb R$ and
$$D=\operatorname{diag}(0,-\kappa_1,-\kappa_2,-\kappa_2,\ldots).$$
Then
$$\boxed{\tfrac18\|[L,L^\dagger]\|_F^2
=\frac{k^2\kappa_1^2}{3}
+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.}
$$

**Proof.** The only nonzero jumps are
$$\Delta_0=-\kappa_1,\qquad
\Delta_1=-\kappa_2-(-\kappa_1)=\kappa_1-\kappa_2.$$
Theorem 2 and the two values proved in Section 3 give
$$k^2c_0^2\kappa_1^2+k^2c_1^2(\kappa_1-\kappa_2)^2
=\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.$$
All later jumps vanish, so there is no convergence issue in either corollary. $\square$

## 6. Theorem 3 (Proposition 36: speed limit of the kept population)

Under P4, with $E_B$ as in Theorem 1, one has at every $t\ge0$ in the interval of existence
$$\boxed{\dot A(t)^2\le4E_B\,A(t)(1-A(t)).}$$

**Proof.** Orthogonal decomposition gives
$$v=Pv+Qv=\alpha u+Qv,\qquad N=A+\|Qv\|^2. \tag{1}$$
Because $P$ is fixed and self-adjoint,
$$\dot A=2\operatorname{Re}\langle Pv|\dot v\rangle.$$
The damping term disappears since $\langle Pv|Qv\rangle=0$. Put $z=\langle Pv|H|v\rangle$. Then
$$\dot A=2\operatorname{Re}(-iz)=2\operatorname{Im}z,$$
where the sign is simply
$$-i(x+iy)=y-ix\quad\Longrightarrow\quad \operatorname{Re}(-iz)=\operatorname{Im}z.$$
Now
$$z=\langle Pv|H|Pv\rangle+\langle Pv|H|Qv\rangle.$$
The first term is real by self-adjointness of $H$. Also
$$z_{\mathrm{cross}}:=\langle Pv|H|Qv\rangle
=\overline{\alpha}\,\langle QHu|Qv\rangle,$$
because $Pv=\alpha u$ and $\langle u|HQ=\langle QHu|$. Consequently
$$\dot A=2\operatorname{Im}z_{\mathrm{cross}}. \tag{2}$$
Using $|\operatorname{Im}z_{\mathrm{cross}}|\le|z_{\mathrm{cross}}|$ and Lemma 2,
$$|\dot A|
\le2|\alpha|\,\|QHu\|\,\|Qv\|
=2\sqrt{E_B A}\,\|Qv\|. \tag{3}$$

It remains to control $\|Qv\|$ by the **initial**, not the instantaneous, norm. The differential equation and self-adjointness of $H$ give
$$\begin{aligned}
\dot N
&=2\operatorname{Re}\langle v|\dot v\rangle\\
&=-2\operatorname{Re}\bigl(i\langle v|H|v\rangle\bigr)
-2\Gamma\langle v|Q|v\rangle\\
&=-2\Gamma\|Qv\|^2\le0. \tag{4}
\end{aligned}$$
Indeed $\langle v|H|v\rangle$ is real and $\langle v|Q|v\rangle=\|Qv\|^2$. Integrating (4) from $0$ to $t$ yields
$$N(t)=1-2\int_0^t\Gamma(s)\|Qv(s)\|^2\,ds\le1. \tag{5}$$
Equation (1) therefore gives both $A\le N\le1$ and
$$\|Qv\|^2=N-A\le1-A.$$
Substitution into (3) gives
$$|\dot A|\le2\sqrt{E_B A}\sqrt{1-A}.$$
Both sides are nonnegative, so squaring proves the claim. $\square$

### Equality conditions in the nondegenerate case

Under $E_B>0$ and $0<A(t)<1$, equality holds at that time if and only if all three of the following hold:

1. $N(t)=1$ (there has been no accumulated norm loss);
2. $Qv(t)$ and $QHu$ are collinear;
3. $z_{\mathrm{cross}}$ is purely imaginary, equivalently $\operatorname{Re}z_{\mathrm{cross}}=0$.

Indeed these are exactly the equality conditions in (5), Cauchy–Schwarz, and $|\operatorname{Im}z_{\mathrm{cross}}|\le|z_{\mathrm{cross}}|$, respectively. The assumption $A<1$ together with $N=1$ ensures $Qv\ne0$.

### Exact saturation example (sharpness, not an extra premise)

Take $\mathcal H=\mathbb C^2$, $u=(1,0)^T$, $\Gamma=0$, a real $\omega\ne0$, and
$$H=\begin{pmatrix}0&\omega\\\omega&0\end{pmatrix},\qquad
v(t)=\begin{pmatrix}\cos(\omega t)\\-i\sin(\omega t)\end{pmatrix}.$$
Then $\dot v=-iHv$, $\|v(0)\|=1$, $E_B=\omega^2$, and $A=\cos^2(\omega t)$. Hence
$$\dot A^2=4\omega^2\sin^2(\omega t)\cos^2(\omega t)
=4E_BA(1-A)$$
for every $t$. This also checks the sign in (2): for small positive $t$, $\dot A<0$.

## 7. PREMISES LIST

| Name | Status | Exactly how it is used |
|---|---|---|
| Hilbert-space axioms, adjoint, orthonormal bases | Definitional framework | Definitions 1–3; finite-rank trace calculations |
| P1: bounded self-adjoint $H$, unit $u$, orthogonal rank-one $P$ | Theorem hypothesis | Theorem 1 and its chain corollary |
| P2: real $k$, bounded self-adjoint tridiagonal $\mu$, real neighbour coefficients | Model hypothesis | Corollary 1 and identification $a_\ell=kc_\ell$ |
| Values $c_0^2=1/3$, $c_1^2=4/15$ | **Proved**, not assumed | Explicit angular integration and polynomial identities in Section 3 |
| P3: bounded anti-Hermitian tridiagonal $\mathcal A$, bounded real diagonal $D$, $L=\mathcal A+D$ | Theorem hypothesis (needed only for operator domains, not the entrywise sum) | Theorem 2 and both damping corollaries |
| One-rate and two-rate diagonal patterns | Explicitly stated model cases | Corollaries 2 and 3 |
| P4: differentiable solution, real $\Gamma\ge0$, $\|v(0)\|=1$ | Theorem hypothesis | Theorem 3, especially the integrated norm loss (5) |
| $k\ge0$ | Optional sign convention only | Converts $\sqrt{E_B}=|k|/\sqrt3$ to $\sqrt{E_B}=k/\sqrt3$ |
| Cauchy–Schwarz and its equality case | **Proved** as Lemma 2 | Inequality (3) and equality characterization |
| Rank-one trace/adjoint identities | **Proved** as Lemma 1 | All equivalent forms of $E_B$ |

No external theorem, literature citation, numerical result, or custom axiom is used. Infinite-chain Frobenius equalities are equalities of nonnegative extended values; the one-rate and two-rate commutators have only finitely many nonzero entries.

## 8. What is not proved

* The physical derivation of the linearised neutrino collision equation, the identification of its variables with measured neutrino data, and the physical interpretation of $c_s$ as a radiation sound speed are modelling statements, not consequences of these operator identities.
* No continuum-limit theorem, numerical trajectory value, collapse threshold, or pole-onset value is proved here.
* No gravitational field equation, gravitational coupling, cosmological constant, horizon law, or metric wall follows from these results. $E_B$ is a Hilbert-space cut weight; the identities above do not turn it into a gravitational coupling.
