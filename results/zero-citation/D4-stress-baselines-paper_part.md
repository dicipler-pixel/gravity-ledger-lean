# 4. Stress, scalar baselines, and logarithmic records

This section is finite-dimensional except where a regional projector on a lattice Hilbert space is considered explicitly. All logarithms are natural. The adjoint is denoted by $X^\dagger$, the commutator by $[X,Y]=XY-YX$, and the Frobenius and trace norms by $\|X\|_F$ and $\|X\|_1$, respectively. No physical identification of a matrix parameter with a spacetime coordinate is part of the notation.

## 4.1. Definitions and standing objects

**Definition 4.1 (non-normality commutator and stress).** For $K\in M_n(\mathbb C)$, define
$$
C(K):=[K,K^\dagger]=KK^\dagger-K^\dagger K,
\qquad
\Phi(K):=\frac12\|C(K)\|_F^2.
$$
A functional $J$ is *commutator-only* if there is a function $f$, with no separate argument containing $K$ or the baseline parameter, such that $J(K)=f(C(K))$.

**Definition 4.2 (spectral-gradient forms).** On a real parameter patch with coordinates $x_1,\ldots,x_p$, suppose that $m$ complex-valued scalar branches $\lambda_1,\ldots,\lambda_m$ have first derivatives and put $a_{ki}=\partial_i\lambda_k$. For weights $w_k>0$, define
$$
\Sigma_{ij}:=\sum_{k=1}^m w_k\operatorname{Re}(\overline{a_{ki}}a_{kj}),
\qquad
\mathcal B_{ij}:=\sum_{k=1}^m w_k\operatorname{Re}(a_{ki}a_{kj}).
$$
Only $\Sigma$ is the conjugated spectral-gradient Gram form; $\mathcal B$ is its unconjugated bilinear cousin. Equivalently, with $A_{ki}=\sqrt{w_k}\,a_{ki}$,
$$
\Sigma=\operatorname{Re}(A^\dagger A),\qquad
\mathcal B=\operatorname{Re}(A^{\mathsf T}A).
$$

**Definition 4.3 (finite-order nonnegative branch).** A real function $\lambda$, defined on a two-sided neighborhood of $0$, has a zero of finite order $r\geq1$ there if
$$
\lambda(t)=ct^r+o(|t|^r),\qquad c\neq0.
$$
It is a nonnegative finite-order branch if also $\lambda(t)\geq0$ on that neighborhood. When $\lambda\geq0$, its associated line-element magnitude is $\sqrt{\lambda(t)}\,|dt|$. The phrase *line-element exponent* refers only to the power of $|t|$ in $\sqrt{\lambda(t)}$.

**Definition 4.4 (raw finite count and trace-log).** For a positive Hermitian matrix $H\in M_n(\mathbb C)$ with eigenvalues $\theta_j>0$, define
$$
N(H):=\operatorname{Tr}I=n,\qquad
Z(H):=\operatorname{Tr}\log H=\sum_{j=1}^n\log\theta_j=\log\det H.
$$
These are full-spectrum records. They are not the regional entropy defined below.

**Definition 4.5 (regional projector records).** Let $\Pi=\Pi^\dagger=\Pi^2$ be an orthogonal projector on a lattice Hilbert space, and let $A$ be a finite set of lattice sites. Let $P=P_A$ be orthogonal projection onto $\ell^2(A)$ and set $Q=I-P$. Define
$$
C_A:=P\Pi P\big|_{\ell^2(A)},\qquad B_A:=P\Pi Q,
$$
and
$$
N_A:=\operatorname{Tr}C_A,\qquad
F_A:=\operatorname{Tr}\big(C_A(I-C_A)\big),
$$
$$
S_A:=-\operatorname{Tr}\big[C_A\log C_A+(I-C_A)\log(I-C_A)\big],
$$
with $0\log0:=0$. Write
$$
h(\nu):=-\nu\log\nu-(1-\nu)\log(1-\nu),
\qquad 0\leq\nu\leq1.
$$
Because $A$ is finite, $C_A$ is a finite Hermitian matrix and $B_A$ has finite rank. Define the boundary row scale
$$
\kappa_A:=\sum_{x\in A}
\Big(\sum_{y\notin A}|\Pi_{xy}|^2\Big)^{1/2}.
$$
Each row norm is finite: projection algebra gives
$\sum_y|\Pi_{xy}|^2=\Pi_{xx}\leq1$.

The dependency order is: scalar-shift algebra; Gram algebra; scalar finite-order parity; raw trace-record comparisons; regional compression algebra; scalar entropy estimate; trace-norm and area bounds; conditional volume and logarithmic asymptotics.

## 4.2. Exact scalar-baseline blindness

**Theorem 4.1 (scalar shifts are invisible to commutator-only functionals).** For every $K\in M_n(\mathbb C)$ and every $z\in\mathbb C$,
$$
C(K+zI)=C(K).
$$
Consequently $\Phi(K+zI)=\Phi(K)$ and, for every commutator-only functional $J$,
$$
J(K+zI)=J(K).
$$
More generally, if a parameter $\Lambda$ enters only through
$K_\Lambda=K_0+s(\Lambda)I$, where $s$ is any scalar function, then every commutator-only functional of $K_\Lambda$ is independent of $\Lambda$.

*Proof.* Direct expansion gives
$$
\begin{aligned}
(K+zI)(K^\dagger+\bar z I)
&=KK^\dagger+\bar zK+zK^\dagger+|z|^2I,\\
(K^\dagger+\bar z I)(K+zI)
&=K^\dagger K+\bar zK+zK^\dagger+|z|^2I.
\end{aligned}
$$
Subtracting cancels all terms containing $z$. Substitution into $f$, and in particular into the squared Frobenius norm, proves the remaining assertions. No normality, invertibility, regularity of $f$, or linearity of $s$ is required. $\square$

**Example 4.1 (direct parameter dependence breaks the conclusion).** The functional $J(K,\Lambda)=\Lambda^2$ is not commutator-only in the sense of Definition 4.1. Likewise $\operatorname{Tr}(K+zI)=\operatorname{Tr}K+nz$, so dependence on $K$ itself can detect a scalar shift.

**Example 4.2 (a non-scalar insertion need not be invisible).** For real $\lambda$, put
$$
K_\lambda=\begin{pmatrix}\lambda&1\\0&0\end{pmatrix}
=K_0+\lambda\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$
Exact multiplication gives
$$
C(K_\lambda)=
\begin{pmatrix}1&-\lambda\\-\lambda&-1\end{pmatrix},
\qquad
\Phi(K_\lambda)=1+\lambda^2.
$$
Thus Theorem 4.1 is specifically a statement about scalar multiples of the identity.

## 4.3. Conjugated spectral-gradient geometry

**Theorem 4.2 (Gram positivity, kernel, and rank).** The matrix $\Sigma$ of Definition 4.2 is real symmetric positive semidefinite. For every $v\in\mathbb R^p$,
$$
v^{\mathsf T}\Sigma v=\sum_{k=1}^m w_k
\left|\sum_{i=1}^p a_{ki}v_i\right|^2=\|Av\|_2^2\geq0,
$$
and its real kernel is
$$
\ker_{\mathbb R}\Sigma=\{v\in\mathbb R^p:Av=0\}.
$$
In particular $\det\Sigma\geq0$, and
$$
\operatorname{rank}\Sigma\leq\min(p,2m).
$$

*Proof.* For real $v$,
$$
v^{\mathsf T}\Sigma v
=\operatorname{Re}(v^\dagger A^\dagger Av)
=\operatorname{Re}\|Av\|_2^2=\|Av\|_2^2.
$$
This proves positivity and the kernel formula. Symmetry follows by taking real parts of the Hermitian matrix $A^\dagger A$.

For the rank bound, regard $\mathbb C^m$ as a $2m$-dimensional real Hilbert space with inner product $\langle u,w\rangle_{\mathbb R}=\operatorname{Re}(u^\dagger w)$. Let $u_i$ be the $i$-th column of $A$. Then $\Sigma_{ij}=\langle u_i,u_j\rangle_{\mathbb R}$. For real coefficients $c_i$, linearity shows that $\sum_i c_iu_i=0$ implies $\Sigma c=0$. Conversely, $\Sigma c=0$ implies
$$
0=c^{\mathsf T}\Sigma c=\left\|\sum_i c_iu_i\right\|_2^2,
$$
so $\sum_i c_iu_i=0$. Hence the nullity of $\Sigma$ equals the number of independent real linear relations among the $p$ vectors $u_i$. Therefore $\operatorname{rank}\Sigma$ equals the dimension of their real span, which is at most both $p$ and $\dim_{\mathbb R}\mathbb C^m=2m$. $\square$

**Example 4.3 (one complex gradient can have real rank two).** With one mode, two parameters, unit weight, and
$$
\lambda(x,y)=x+iy,\qquad (a_1,a_2)=(1,i),
$$
one obtains $\Sigma=I_2$. Thus one nonzero complex gradient does not imply real rank one.

**Example 4.4 (spectral pairing also does not force rank one).** For
$$
\lambda_+(x,y)=x+iy,\qquad \lambda_-(x,y)=-(x+iy),
$$
the gradient rows are $(1,i)$ and $(-1,-i)$. With unit weights,
$$
A^\dagger A=2\begin{pmatrix}1&i\\-i&1\end{pmatrix},
\qquad
\Sigma=2I_2.
$$
Pairing alone therefore supplies no real alignment of gradient directions.

**Example 4.5 (removing conjugation can destroy positivity, but need not).** For the paired gradients of Example 4.4,
$$
\mathcal B=2\begin{pmatrix}1&0\\0&-1\end{pmatrix},
$$
which is indefinite. For the single gradient $(1,i)$, $\mathcal B=\operatorname{diag}(1,-1)$. On the other hand, in one parameter, $a=i$ gives $\mathcal B=(-1)$, while $a=1+i$ gives $\mathcal B=(0)$. Thus nonreality does not imply indefiniteness. If every gradient is real, $\mathcal B=\Sigma$ and both forms are positive semidefinite.

**Example 4.6 (even-order scalar zeros do not mean even-order matrix entries).** Let
$$
A(t)=\begin{pmatrix}t&t^2\\0&t^2\end{pmatrix}.
$$
Then
$$
\Sigma(t)=A(t)^{\mathsf T}A(t)
=\begin{pmatrix}t^2&t^3\\t^3&2t^4\end{pmatrix},
\qquad \det\Sigma(t)=t^6.
$$
This matrix is positive semidefinite on a two-sided neighborhood of zero, but its off-diagonal entry has an odd-order zero. The parity theorem below applies to nonnegative scalar quadratic forms and scalar eigenvalues with finite-order zeros, not to every entry.

## 4.4. Finite-order lapse parity

**Lemma 4.3 (two-sided nonnegativity forces even order).** If $\lambda$ satisfies Definition 4.3 and is nonnegative on a two-sided neighborhood of zero, then $r=2m$ for some positive integer $m$, $c>0$, and
$$
\sqrt{\lambda(t)}=\sqrt c\,|t|^m\bigl(1+o(1)\bigr).
$$

*Proof.* Dividing the expansion by $|t|^r$ gives
$$
\frac{\lambda(t)}{|t|^r}=c\left(\frac{t}{|t|}\right)^r+o(1).
$$
If $r$ is odd, the one-sided limits are $c$ and $-c$. Since $c\neq0$, one side is negative near zero, contradicting nonnegativity. Hence $r$ is even. With $r=2m$, nonnegativity forces $c>0$, and
$$
\lambda(t)=c|t|^{2m}(1+o(1)).
$$
Taking square roots and using $\sqrt{1+u}=1+o(1)$ as $u\to0$ proves the asymptotic. $\square$

**Theorem 4.4 (precise finite-order lapse obstruction).** Suppose that on a two-sided smooth path a squared lapse is exactly $N^2(t)=\lambda(t)$, where $\lambda$ is nonnegative and has a finite-order zero at $t=0$. Then $N(t)$ cannot be asymptotic to a nonzero constant times $|t|^{1/2}$. Instead,
$$
N(t)=\sqrt c\,|t|^m(1+o(1))
$$
for a positive integer $m$. In particular, if *non-extremal* is defined to mean a simple zero $N^2(t)\sim ct$ with $c\neq0$, that possibility is excluded. The same conclusion holds if $N^2(t)=\chi(t)\lambda(t)$ and $\chi(t)\to\chi_0>0$.

*Proof.* Lemma 4.3 gives the displayed asymptotic. Exponent $1/2$ would require $m=1/2$, which is impossible. A simple zero is precisely the case $2m=1$, also impossible. For the final assertion, $\chi(t)\lambda(t)=\chi_0c\,t^{2m}+o(|t|^{2m})$, so Lemma 4.3 applies with $c$ replaced by $\chi_0c$. $\square$

**Corollary 4.4.1 (one-sided integrated length).** Under the hypotheses of Lemma 4.3, assume additionally that $\sqrt{\lambda}$ is Lebesgue integrable on $[-d_0,0]$ for some $d_0>0$. For $0<d\leq d_0$, define
$$
L(d):=\int_{-d}^0\sqrt{\lambda(t)}\,dt,\qquad d\downarrow0.
$$
Then
$$
L(d)=\frac{\sqrt c}{m+1}\,d^{m+1}\bigl(1+o(1)\bigr).
$$

*Proof.* The asymptotic in Lemma 4.3 is uniform on sufficiently small one-sided intervals by the meaning of $o(1)$. Integration gives
$$
L(d)=\sqrt c(1+o(1))\int_{-d}^0|t|^m\,dt
=\frac{\sqrt c}{m+1}d^{m+1}(1+o(1)).
$$
$\square$

**Example 4.7 (scope of the obstruction).** The following examples delimit Theorem 4.4.

1. $\lambda(t)=t^4$ is nonnegative and gives $\sqrt\lambda=t^2$. Higher even orders are allowed; an exactly double zero is not forced.
2. $\lambda(0)=0$ and $\lambda(t)=e^{-1/t^2}$ for $t\neq0$ is smooth and nonnegative but has no finite-order expansion with a nonzero leading coefficient.
3. On the one-sided domain $t\geq0$, $\lambda(t)=t$ gives $\sqrt\lambda=t^{1/2}$. The two-sided hypothesis is essential. Equivalently, $A(t)=(\sqrt t)$ gives a one-sided Gram form $\Sigma(t)=(t)$, but $A$ is not differentiable at the boundary.
4. Both $t^2$ and $t^4$ vanish at a point through which a parameter path continues. Nonnegativity excludes a sign crossing, not passage through the zero locus.
5. If $N^2=t^2$, then $N=|t|$ is not two-sided differentiable at zero. The theorem concerns powers in the chosen parameter; it does not identify that parameter with a horizon coordinate or proper distance.

## 4.5. Raw logarithmic records: why an area law is not automatic

**Theorem 4.5 (count and raw trace-log carry independent information).** For positive Hermitian $H\in M_n(\mathbb C)$, $H'\in M_{n'}(\mathbb C)$, and $s>0$,
$$
N(H\oplus H')=N(H)+N(H'),\qquad Z(H\oplus H')=Z(H)+Z(H').
$$
In particular,
$$
N(H\oplus I_r)=N(H)+r,\qquad Z(H\oplus I_r)=Z(H),
$$
whereas
$$
N(sH)=N(H),\qquad Z(sH)=Z(H)+n\log s.
$$
Writing $H^{\oplus m}$ for the direct sum of $m$ identical copies, induction gives $N(H^{\oplus m})=mN(H)$ and $Z(H^{\oplus m})=mZ(H)$.

*Proof.* The eigenvalues of $H\oplus H'$ are those of $H$ together with those of $H'$, including multiplicity; summing their number and logarithms proves the first pair. Taking $H'=I_r$ gives the unit-block formulas. The eigenvalues of $sH$ are $s\theta_j$, so summing $\log(s\theta_j)=\log s+\log\theta_j$ proves the scaling pair. $\square$

**Theorem 4.6 (conditional volume term of a raw trace-log).** Fix a region $\Omega$ in momentum coordinates and suppose that the selected lattice modes satisfy the lattice-point asymptote
$$
N_\ell:=\#\{k\in\mathbb Z^d:k/\ell\in\Omega\}
=\ell^d\operatorname{vol}(\Omega)+o(\ell^d).
$$
Suppose further that their eigenvalues are $\lambda_{\ell,k}=\rho(k/\ell)$ and that the Riemann sums for $\log\rho$ converge:
$$
\ell^{-d}\sum_{k/\ell\in\Omega}\log\rho(k/\ell)
=\int_\Omega\log\rho(u)\,du+o(1).
$$
Then the raw trace-log satisfies
$$
Z_\ell:=\sum_{k/\ell\in\Omega}\log\lambda_{\ell,k}
=\ell^d\int_\Omega\log\rho(u)\,du+o(\ell^d).
$$

*Proof.* Substitute $\lambda_{\ell,k}=\rho(k/\ell)$ into the definition of $Z_\ell$ and multiply the assumed Riemann-sum asymptote by $\ell^d$. $\square$

**Example 4.8 (an exact raw volume law).** In spatial dimension $d$, take $H_\ell=2I_{\ell^d}$. Then
$$
N_\ell=\ell^d,\qquad Z_\ell=\ell^d\log2.
$$
For $\ell=d=2$, the count is $4$ and the trace-log is $4\log2$. A raw trace-log therefore need not have area scaling. An area law requires a specified subtraction or cancellation and further spectral asymptotics; it does not follow from the definitions of count and trace-log.

## 4.6. Exact regional projector algebra

**Lemma 4.7 (compression and cross-boundary block).** With the notation of Definition 4.5,
$$
0\leq C_A\leq I,
\qquad
C_A-C_A^2=B_AB_A^\dagger.
$$
Moreover,
$$
N_A=\sum_{x\in A}\Pi_{xx},
\qquad
F_A=\|B_A\|_F^2.
$$
If $\nu_j$ are the eigenvalues of $C_A$, then $0\leq\nu_j\leq1$ and
$$
N_A=\sum_j\nu_j,\qquad
F_A=\sum_j\nu_j(1-\nu_j),\qquad
S_A=\sum_jh(\nu_j).
$$

*Proof.* Since $0\leq\Pi\leq I$, its orthogonal compression satisfies $0\leq C_A\leq I$. Using $P+Q=I$, $P^2=P$, and $Q^2=Q$,
$$
C_A-C_A^2
=P\Pi P-P\Pi P\Pi P
=P\Pi Q\Pi P
=B_AB_A^\dagger
$$
on $\ell^2(A)$. The trace of a compression in the site basis is the diagonal sum, and
$$
\operatorname{Tr}(B_AB_A^\dagger)=\|B_A\|_F^2.
$$
The spectral formulas follow by diagonalizing the finite Hermitian matrix $C_A$ and evaluating each scalar function on its eigenvalues. $\square$

**Lemma 4.8 (elementary entropy estimate).** For $0\leq\nu\leq1$,
$$
0\leq h(\nu)\leq\sqrt2\,\sqrt{\nu(1-\nu)}.
$$

*Proof.* For $0<t<1$, set $u=-\tfrac12\log t\geq0$. The series for $\sinh u$ has nonnegative terms and starts with $u$, so
$$
-\log t=2u\leq2\sinh u=t^{-1/2}-t^{1/2}.
$$
Applying this at $t=\nu$ and $t=1-\nu$ gives
$$
\begin{aligned}
h(\nu)
&\leq \nu(\nu^{-1/2}-\nu^{1/2})
 +(1-\nu)\big((1-\nu)^{-1/2}-(1-\nu)^{1/2}\big)\\
&=\sqrt\nu(1-\nu)+\nu\sqrt{1-\nu}\\
&=\sqrt{\nu(1-\nu)}\big(\sqrt{1-\nu}+\sqrt\nu\big)\\
&\leq\sqrt2\,\sqrt{\nu(1-\nu)},
\end{aligned}
$$
where $(\sqrt\nu+\sqrt{1-\nu})^2\leq2$ follows from $2\sqrt{\nu(1-\nu)}\leq1$. At $\nu=0$ or $1$ both sides are zero. $\square$

**Theorem 4.9 (entropy and fluctuation are controlled by the boundary block).** The regional records satisfy
$$
S_A\leq\sqrt2\,\|B_A\|_1,
\qquad
F_A\leq\|B_A\|_1,
\qquad
\|B_A\|_1\leq\kappa_A.
$$
Consequently, if a family of regions satisfies
$$
\kappa_A\leq C_\partial\,\ell^{d-1},
$$
then
$$
S_A\leq\sqrt2\,C_\partial\,\ell^{d-1},
\qquad
F_A\leq C_\partial\,\ell^{d-1}.
$$

*Proof.* Let $s_j\geq0$ be the singular values of $B_A$. By Lemma 4.7, the nonzero numbers $s_j^2$ are exactly the nonzero eigenvalues $\nu(1-\nu)$ of $C_A-C_A^2$, with multiplicities. Hence
$$
\|B_A\|_1=\sum_js_j=\sum_\nu\sqrt{\nu(1-\nu)}.
$$
Summing Lemma 4.8 over the eigenvalues of $C_A$ proves the entropy bound.

Since $B_A$ is a product of orthogonal projections, $\|B_A\|_{2\to2}\leq1$, so every singular value satisfies $0\leq s_j\leq1$. Therefore $s_j^2\leq s_j$, and
$$
F_A=\|B_A\|_F^2=\sum_js_j^2\leq\sum_js_j=\|B_A\|_1.
$$
For the row estimate, let $e_x$ be the basis vector at $x\in A$ and let $b_x$ be the row vector $(\Pi_{xy})_{y\notin A}$. Then
$$
B_A=\sum_{x\in A}e_xb_x^{\mathsf T}.
$$
Each summand has rank at most one and trace norm $\|e_x\|_2\|b_x\|_2=\|b_x\|_2$. The triangle inequality for the trace norm yields
$$
\|B_A\|_1\leq\sum_{x\in A}\|b_x\|_2=\kappa_A.
$$
Substitution of the assumed area bound on $\kappa_A$ completes the proof. $\square$

**Corollary 4.9.1 (finite-rank bounds).** If $\operatorname{rank}B_A=r_A$, then at most $r_A$ eigenvalues of $C_A$ lie strictly between $0$ and $1$, and
$$
S_A\leq r_A\log2,\qquad F_A\leq r_A/4.
$$

*Proof.* The kernels of $B_AB_A^\dagger$ and $B_A^\dagger$ agree: if $B_AB_A^\dagger x=0$, then $x^\dagger B_AB_A^\dagger x=\|B_A^\dagger x\|_2^2=0$. Hence $\operatorname{rank}(B_AB_A^\dagger)=r_A$, so at most $r_A$ values $\nu(1-\nu)$ are nonzero. Every other $\nu$ is $0$ or $1$ and contributes zero to both records. For intermediate $\nu$, $h(\nu)\leq\log2$ and $\nu(1-\nu)\leq1/4$; the first estimate follows from $h(\nu)=h(1-\nu)$ and $h'(\nu)=\log((1-\nu)/\nu)$, and the second from $(\nu-\tfrac12)^2\geq0$. $\square$

## 4.7. Volume counts, area bounds, and logarithmic criteria

**Theorem 4.10 (exact count volume under constant diagonal density).** If $\Pi_{xx}=\rho$ for every $x\in A$, then
$$
N_A=\rho|A|.
$$
In particular, if a cubic lattice region $A_\ell$ has $\ell^d$ sites, then $N_{A_\ell}=\rho\ell^d$.

*Proof.* Lemma 4.7 gives $N_A=\sum_{x\in A}\Pi_{xx}=\sum_{x\in A}\rho=\rho|A|$. $\square$

**Theorem 4.11 (exponential locality implies an area upper bound).** Suppose $\Pi$ is an orthogonal projector on $\mathbb Z^d$ and there are $C_0<\infty$ and $\xi>0$ such that
$$
|\Pi_{xy}|\leq C_0e^{-\|x-y\|_1/\xi}
\qquad(x,y\in\mathbb Z^d).
$$
For $A_\ell=\{0,\ldots,\ell-1\}^d$, there is a finite constant $C_\partial=C_\partial(d,C_0,\xi)$ such that
$$
\kappa_{A_\ell}\leq C_\partial\ell^{d-1}.
$$
Consequently,
$$
S_{A_\ell}\leq\sqrt2\,C_\partial\ell^{d-1},
\qquad
F_{A_\ell}\leq C_\partial\ell^{d-1}.
$$

*Proof.* For $x\in A_\ell$, define
$$
r(x):=\operatorname{dist}_1(x,\mathbb Z^d\setminus A_\ell)
=1+\min_i\{x_i,\ell-1-x_i\}.
$$
The locality premise gives
$$
\sum_{y\notin A_\ell}|\Pi_{xy}|^2
\leq C_0^2\sum_{\|z\|_1\geq r(x)}e^{-2\|z\|_1/\xi}
=:C_0^2T(r(x)).
$$
Let $b_\ell(r):=\#\{x\in A_\ell:r(x)=r\}$. For fixed $r$, a minimizing coordinate must lie on one of at most $2d$ inward face layers, each containing at most $\ell^{d-1}$ points. Thus $b_\ell(r)\leq2d\ell^{d-1}$, and
$$
\kappa_{A_\ell}
\leq C_0\sum_{r\geq1}b_\ell(r)\sqrt{T(r)}
\leq2dC_0\ell^{d-1}\sum_{r\geq1}\sqrt{T(r)}.
$$

It remains to sum the tail. The number of lattice points on an $\ell^1$ sphere is
$$
N_d(0)=1,\qquad
N_d(k)=\sum_{j=1}^{\min(d,k)}\binom dj2^j\binom{k-1}{j-1}
\quad(k\geq1).
$$
Indeed, choose the $j$ nonzero coordinates, choose their signs, and choose a composition of $k$ into $j$ positive magnitudes. Hence $N_d(k)$ is bounded by a constant times $(1+k)^{d-1}$. With $q=e^{-2/\xi}<1$, there are constants $C_d$ and $C_{d,q}$ such that
$$
\begin{aligned}
T(r)
&=\sum_{k\geq r}N_d(k)q^k\\
&\leq C_d\sum_{n\geq0}(1+r+n)^{d-1}q^{r+n}\\
&\leq C_d(1+r)^{d-1}q^r
 \sum_{n\geq0}(1+n)^{d-1}q^n\\
&\leq C_{d,q}(1+r)^{d-1}q^r.
\end{aligned}
$$
The last series is finite by the ratio test. Therefore $\sqrt{T(r)}$ is bounded by a polynomial in $r$ times $e^{-r/\xi}$, whose sum over $r$ is finite, again by the ratio test. Define $C_\partial$ to be $2dC_0$ times that finite sum and apply Theorem 4.9. $\square$

**Corollary 4.11.1 (finite-range projector).** If instead $\Pi_{xy}=0$ whenever $\|x-y\|_1>R$, then
$$
S_{A_\ell}\leq(2dR\log2)\ell^{d-1},
\qquad
F_{A_\ell}\leq\frac{dR}{2}\ell^{d-1}.
$$

*Proof.* Only rows in an inner boundary shell of thickness $R$ can be nonzero in $B_{A_\ell}$. That shell has at most $2dR\ell^{d-1}$ sites, so $\operatorname{rank}B_{A_\ell}\leq2dR\ell^{d-1}$. Apply Corollary 4.9.1. $\square$

**Theorem 4.12 (conditional eigenvalue-count criterion for a logarithmic area correction).** For any finite region $A$, let
$$
M_A:=\#\{j:0<\nu_j<1\}.
$$
Then $S_A\leq M_A\log2$. In particular, if
$$
M_{A_\ell}\leq C\ell^{d-1}\log\ell,
$$
then
$$
S_{A_\ell}\leq C\log2\,\ell^{d-1}\log\ell.
$$
Conversely, if at least $m_{A_\ell}$ eigenvalues lie in $[\delta,1-\delta]$ for a fixed $0<\delta\leq1/2$, then
$$
S_{A_\ell}\geq m_{A_\ell}h(\delta).
$$

*Proof.* Eigenvalues $0$ and $1$ contribute zero, and every intermediate eigenvalue contributes at most $\log2$. For the lower bound, $h(\nu)=h(1-\nu)$ and $h'(\nu)=\log((1-\nu)/\nu)$, so $h$ increases on $[0,1/2]$ and decreases on $[1/2,1]$. Therefore $h(\nu)\geq h(\delta)>0$ throughout $[\delta,1-\delta]$. $\square$

**Example 4.9 (volume count is compatible with zero boundary records).** The projector $\Pi=I$ satisfies $\Pi_{xx}=1$ and hence $N_A=|A|$. Yet $C_A=I$, $B_A=0$, and $S_A=F_A=0$. The projector $\Pi=0$ gives zero for all three records. Thus count volume alone implies neither a nonzero area record nor an area asymptotic coefficient.

## 4.8. Premises list

### Proved in this section

1. The scalar-shift identity $C(K+zI)=C(K)$ and invariance of every commutator-only functional, from direct matrix multiplication.
2. The exact non-scalar-insertion counterexample and the paired-gradient, unconjugated-form, and entrywise-zero counterexamples.
3. Positive semidefiniteness, the real-kernel formula, and $\operatorname{rank}\Sigma\leq\min(p,2m)$ for the finite conjugated spectral-gradient form.
4. Even order and the square-root asymptotic for every two-sided nonnegative scalar with a nonzero finite-order leading term, together with the one-sided integrated-length asymptotic.
5. The finite count/trace-log identities and the conditional raw volume asymptotic, with the Riemann-sum convergence explicitly stated as a premise.
6. The regional compression identity, count and fluctuation formulas, scalar entropy inequality, trace-norm bounds, finite-rank bounds, and the bound $S_A\leq\sqrt2\|B_A\|_1$.
7. Exact count volume when constant diagonal density is supplied; area upper bounds when the boundary-row bound, exponential locality, or finite range is supplied; and the conditional intermediate-eigenvalue criterion for logarithmic upper and lower bounds.
8. The determinant phase-wrap statement and its $d\ge3$ root-of-unity example (Proposition 4.12A).

### Assumed for the corresponding application, not derived from the algebra

| Premise | Where it is used |
|---|---|
| $K_\Lambda=K_0+s(\Lambda)I$ and no separate $K$- or $\Lambda$-argument in the functional | The baseline-blindness application of Theorem 4.1 |
| Existence of the spectral first derivatives, finitely many retained modes, and positive weights | Definition 4.2 and Theorem 4.2 |
| A literal identification $N^2=\lambda$ (or a nonvanishing positive factor times it), a two-sided parameter neighborhood, and finite order | The lapse conclusion of Theorem 4.4 |
| The definition of “non-extremal” as a simple zero of $N^2$ | The non-extremal exclusion in Theorem 4.4 |
| The displayed lattice-point asymptote and Riemann-sum convergence | The raw trace-log asymptote in Theorem 4.6 |
| $\Pi$ is an orthogonal projector and $A$ is finite | All regional statements |
| $\Pi_{xx}=\rho$ on the region | The exact volume statement in Theorem 4.10 |
| $\kappa_{A_\ell}\leq C_\partial\ell^{d-1}$ | The direct conditional area bounds in Theorem 4.9 |
| Exponential off-diagonal decay, or alternatively finite range | The sufficient area bounds in Theorem 4.11 and Corollary 4.11.1 |
| The stated intermediate-eigenvalue upper or lower counts | The logarithmic conclusions in Theorem 4.12 |

All inequalities, projection identities, singular-value bookkeeping, and lattice-tail estimates used after these premises are stated are derived above. No numerical fit or external mathematical assertion is used as a proof step.

## 4.9. What this section does not prove

- It does not exclude a cosmological-constant parameter in an action with direct parameter dependence, non-scalar insertion, or dependence on anything other than $[K,K^\dagger]$.
- It does not assign a universal sign to the unconjugated bilinear form, and it does not claim real rank one from one complex gradient or from spectral pairing.
- It does not force an exactly quadratic zero, assign a finite exponent to a flat zero, or exclude a square-root lapse on a one-sided parameter domain. It does not identify a Gram zero with a horizon or $\sqrt\lambda$ with a spacetime lapse without the extra identification stated above.
- It does not derive a universal area law for a raw trace-log. The exact family $H_\ell=2I_{\ell^d}$ has a raw volume term.
- It does not derive exponential projector locality from a Hamiltonian spectral gap. Such a derivation would require a specified Hamiltonian and additional analysis.
- It does not prove a nonzero area lower bound, an asymptotic area coefficient, or a model-specific gapless $\ell^{d-1}\log\ell$ law. Theorem 4.12 only isolates sufficient eigenvalue-count premises.
- It does not reproduce numerical slopes or turn numerical records into analytical asymptotics.
- It does not derive an entropy identification, gravitational field equation, force law, conservation law, or spacetime dynamics.
