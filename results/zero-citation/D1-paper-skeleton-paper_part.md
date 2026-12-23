.ultramath/smxx9eo4p/m1/paper_part.md

# Part 0 — Dependency architecture and global premise ledger

**Assembly date:** 21 December 2026

This part fixes the logical order of the manuscript. It is not a substitute for the proofs in the later sections: every item marked **PROVED HERE** has its complete proof in the indicated manuscript section. **ASSUMED** denotes an explicit hypothesis, and **COMPUTED HERE** denotes a reproducible calculation, never a proof of a general theorem. No numerical experiment supplies a missing physical premise.

## 0.1 Global definitions and notation quarantine

### Definition 0.1 — Finite operator setting

Unless a section explicitly states otherwise, the ambient space is $\mathbb C^n$ with its standard inner product. For $X\in M_n(\mathbb C)$, define
$$
q(X):=\frac12\operatorname{Re}\operatorname{Tr}(X^2),\qquad
\langle X,Y\rangle_F:=\operatorname{Tr}(X^\dagger Y),\qquad
\|X\|_F^2:=\langle X,X\rangle_F.
$$
An inertia triple is always ordered as $(n_+,n_-,n_0)$. The words *projector* mean an idempotent; *orthogonal projector* means $P^2=P=P^\dagger$. Similarity-normalized idempotents and orthogonal projectors are never interchanged silently.

### Definition 0.2 — Contour records

A positively oriented finite contour $\mathcal C$ is *admissible* for $K$ if it lies in the resolvent set and encloses precisely the selected spectral cluster. Define
$$
P_{\mathcal C}(K):=\frac1{2\pi i}\oint_{\mathcal C}(zI-K)^{-1}\,dz,
$$
and, for $f$ holomorphic on a neighborhood of the contour and enclosed spectrum,
$$
L_f(K):=\frac1{2\pi i}\oint_{\mathcal C}f(z)\operatorname{Tr}(zI-K)^{-1}\,dz.
$$
Put $N_{\mathcal C}=L_1$ and $Z_{\mathcal C}=L_{\log}$ for one explicitly specified analytic logarithm. Contour admissibility, spectral separation, and the branch are theorem hypotheses, not conclusions of the notation.

### Definition 0.3 — Tangent quantities

On a real parameter chart of idempotents, write $D_i=\partial_iP$ and define
$$
g^P(D,E):=\frac12\operatorname{Re}\operatorname{Tr}(DE),\qquad
 g^P_{ij}:=g^P(D_i,D_j),
$$
$$
Q_{ij}:=\operatorname{Tr}(PD_iD_j),\qquad
\omega:=\operatorname{Re}\{-i\operatorname{Tr}(P[D_1,D_2])\},
$$
$$
\widehat Q:=\begin{pmatrix}
 g^P_{11}&g^P_{12}+i\omega/2\\
 g^P_{12}-i\omega/2&g^P_{22}
\end{pmatrix}.
$$
The raw $Q$, the trace form $g^P$, and the Hermitian proxy $\widehat Q$ are distinct objects. Neither $g^P$ nor $\widehat Q$ is identified with a spacetime metric.

### Definition 0.4 — Distinct regional, response, and dynamical symbols

The following symbols remain distinct throughout.

* In source response, $G^K=K^{-1}$; its entries are not metric components.
* In the offset theorem, $g^{\mathrm{off}}=\tfrac12\|\dot P\|_F^2$ and $S^{\mathrm{off}}=\operatorname{Tr}[C(I-C)]^{-1}$. The latter is not called an entropy.
* In regional calculations, $S_A$ is the explicitly defined binary spectrum sum.
* In the covariant branch, $h$ is the Lorentzian metric and $S_{\mathrm{cov}}[h]$ is the stipulated action.
* In the cut theorem, $B_{\mathrm{cut}}:=QHP$ is the lower-left block. In the eliminated-memory calculation, $B_{\mathrm{ur}}$ denotes the upper-right block. Thus
  $$
  H=\begin{pmatrix}A&B_{\mathrm{ur}}\\B_{\mathrm{ur}}^\dagger&D\end{pmatrix},
  \qquad B_{\mathrm{cut}}=B_{\mathrm{ur}}^\dagger,
  $$
  and $[H,P]$ has upper-right $-B_{\mathrm{ur}}$ and lower-left $B_{\mathrm{cut}}$.
* The contour is $\mathcal C$; the nonnegative scalar damping rate in the kept-population theorem is $\gamma(t)$. No arbitrary positive damping operator is substituted for $\gamma(t)$.

### Lemma 0.1 — Rank and trace are locally constant on a continuous idempotent path

**Statement.** If $A$ is a finite idempotent, then $\operatorname{Tr}A=\operatorname{rank}A\in\mathbb Z$. If $A(t)$ is idempotent near $0$ and continuous at $0$, then $\operatorname{Tr}A(t)=\operatorname{Tr}A(0)$ on a sufficiently small neighborhood.

**Proof.** A basis adapted to the direct sum $\operatorname{Ran}A\oplus\ker A$ represents $A$ by $\operatorname{diag}(I_k,0)$, where $k=\operatorname{rank}A$. Similarity invariance of trace gives $\operatorname{Tr}A=k$. Use the entrywise maximum norm $\|X\|_{\max}=\max_{i,j}|X_{ij}|$. Continuity at $0$ gives $\|A(t)-A(0)\|_{\max}<1/n$ for small $t$. Hence
$$
|\operatorname{Tr}A(t)-\operatorname{Tr}A(0)|
\leq n\|A(t)-A(0)\|_{\max}<1.
$$
Both traces are integers, so they agree. $\square$

Consequently, the equal-real-trace premise in the local overlap theorem is redundant once continuity at the base point and local idempotency are assumed. No second derivative is needed.

### Lemma 0.2 — Orthogonal overlap cap

**Statement.** If $P,R$ are orthogonal projectors and $\operatorname{rank}P=k$, then $0\leq\operatorname{Tr}(PR)\leq k$.

**Proof.** Choose an orthonormal basis $u_1,\ldots,u_k$ of $\operatorname{Ran}P$. Then
$$
\operatorname{Tr}(PR)=\sum_{a=1}^k\langle u_a,Ru_a\rangle
=\sum_{a=1}^k\|Ru_a\|^2.
$$
Since $0\leq R\leq I$, every summand lies in $[0,1]$. $\square$

This proof does not apply to oblique idempotents, and no oblique global cap or nesting assertion is made.

### Lemma 0.3 — Count and trace-log have no universal volume/area relation

**Statement.** The contour definitions alone imply neither a count-volume law nor a trace-log-area law.

**Proof.** Full-spectrum $K=\operatorname{diag}(2,3)$ has $N=2$ and $Z=\log6$, with no region or boundary specified. A direct sum of $m$ identical copies gives $N_m=mN$ and $Z_m=mZ$. Positive scaling $\alpha K$, with the transported branch $\ell_\alpha(z)=\ell(z/\alpha)+\log\alpha$, leaves $N$ unchanged and changes $Z$ by $\operatorname{Tr}P_{\mathcal C}\log\alpha$. Appending a unit eigenvalue leaves $Z$ unchanged but increases $N$. These operations are incompatible with a universal relation between the two records and an independently specified area. $\square$

### Theorem 0.4 — Logical separation of the branches

**Statement.** The finite operator theorems, the covariant coefficient calculation, and the screen asymptotics form three separate branches. This manuscript derives neither physical branch from the finite wall example or from the other physical branch.

**Proof.** Sections 1–8 use only their stated operator, contour, lattice, and real-analysis hypotheses. Section 9 additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Section 10 instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Sections 1–8, and no argument in this manuscript derives either set from the other. The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\square$

## 0.2 Dependency-ordered body of the manuscript

The required order is
$$
\boxed{1\to2\to3\to4\to5\to6\to7\to8},\qquad
\boxed{0\to9},\qquad \boxed{0\to10}.
$$
Sections 9 and 10 are developed as separate conditional branches, and this manuscript derives neither from the other. Reproducible computations and optional operational models come last and cannot feed backward into the mathematical proofs.

### Section 1 — Resolvents, spectral projectors, and continuation

**Definitions 1.1 and 1.3 of Part I.** Adapted block form, resolvent, matrix contour integral, enclosed algebraic count, and parameter regularity are defined before any theorem is stated. A preliminary scalar contour lemma proves deformation from the rectangle integration identity and the winding integral by direct circular integration.

**Theorem 1.5 of Part I — Riesz projector. PROVED HERE.** Under Definition 0.2, $P=P_{\mathcal C}$ is an idempotent commuting with $K$. Its range and kernel are $K$-invariant, $V=\operatorname{Ran}P\oplus\ker P$, and, if $\Omega$ is the contour interior,
$$
\sigma(K|_{\operatorname{Ran}P})=\sigma(K)\cap\Omega,
\qquad \sigma(K|_{\ker P})=\sigma(K)\setminus\Omega.
$$
Moreover $\operatorname{Tr}P=\operatorname{rank}P$ is the enclosed algebraic count. The proof uses a double-contour resolvent calculation for idempotence and explicit inverses on the two summands for the spectral statements. It needs neither diagonalizability, Jordan normal form, nor polynomial primary decomposition. Jordan blocks are allowed.

**Theorem 1.6 of Part I — Fixed-contour continuation. PROVED HERE.** If $K(t)$ varies on a compact parameter interval while one fixed contour remains resolvent-free, then a uniform resolvent bound and
$$
R(t)-R(s)=R(t)(K(t)-K(s))R(s)
$$
transfer continuity, Lipschitz regularity, $C^r$ regularity, or analyticity from $K$ to $P_{\mathcal C}$ and $L_f$. In particular,
$$
\partial_iP_{\mathcal C}=\frac1{2\pi i}\oint_{\mathcal C}R(\partial_iK)R\,dz,
$$
and $N_{\mathcal C}$ is constant. The proof prints the compactness estimate, the differentiated resolvent identity, and the finite-integration justification.

**Lemma 1.5A of Part I — Nilpotent block traces. PROVED HERE.** For $J\in M_d(\mathbb C)$ of the form $J=\lambda I_d+X$ with $X^m=0$,
$$
f(J)=\sum_{r=0}^{m-1}\frac{f^{(r)}(\lambda)}{r!}X^r,
\qquad \operatorname{Tr}f(J)=d\,f(\lambda).
$$
Indeed, every eigenvalue of a nilpotent matrix is zero, so $X^r$ is traceless for every $r\geq1$. Thus nilpotent structure can change conditioning and eigenvectors without changing this trace; the coefficient is the matrix dimension $d$, not generally the nilpotence order $m$.

### Section 2 — Operators and tangent geometry

**Lemmas 2.2 and 2.3 of Part I — Exact tangent space. PROVED HERE.** Differentiating $P^2=P$ gives $PD+DP=D$, hence $PDP=0$ and $(I-P)D(I-P)=0$. In a similarity-adapted basis every tangent, and only such a matrix, has the form
$$
D=\begin{pmatrix}0&X\\Y&0\end{pmatrix}.
$$
Conversely, an explicit exponential similarity path realizes every pair $(X,Y)$. Therefore the full real tangent dimension is $4k(n-k)$, and
$$
g^P(D_i,D_j)=\frac12\operatorname{Re}\operatorname{Tr}(X_iY_j+Y_iX_j).
$$

**Theorem 2.4 of Part I — Neutral unrestricted signature. PROVED HERE.** The invertible real coordinates
$$
U=\frac{X+Y^\dagger}{2},\qquad V=\frac{X-Y^\dagger}{2}
$$
give $q(D)=\|U\|_F^2-\|V\|_F^2$. Hence
$$
(n_+,n_-,n_0)=(2k(n-k),2k(n-k),0).
$$
The manuscript includes the finite completing-the-square proof of inertia invariance; no restricted exact-half claim follows.

**Theorems 3.3 and 3.5–3.6 of Part I — Probe restrictions and orthogonal slice. PROVED HERE.** For a real-linear derivative $J:E\to T_PM$ from an $m$-dimensional probe space, the pullback inertia is basis-independent and satisfies
$$
p+n+z=m,\quad p+n\leq\operatorname{rank}J,\quad
z\geq\dim\ker J,\quad p,n\leq2k(n-k).
$$
On Hermitian tangents, $q(D)=\tfrac12\|D\|_F^2\geq0$, with equality exactly when $D=0$. The full Hermitian tangent slice at an orthogonal projector has inertia $(2k(n-k),0,0)$; an $m$-direction probe into it has inertia $(\operatorname{rank}J,0,m-\operatorname{rank}J)$.

**Example 3.4 and Counterexample 3.7 of Part I — Restricted probes and base self-adjointness. PROVED HERE.** The accepted explicit rank-one idempotent path has orthogonal base $\operatorname{diag}(1,0)$ and a non-Hermitian tangent with negative $q$. Positive, negative, and injective-null one-dimensional probes are also printed. These examples are placed immediately after the probe and orthogonal-slice theorems, not in a causal discussion of sampled inertia.

### Section 3 — Overlap, reciprocity, and proxy boundaries

**Theorem 4.3 of Part I — Exact overlap identity. PROVED HERE.** For finite idempotents $A,B$,
$$
2\operatorname{Re}\operatorname{Tr}(AB)
=\operatorname{Re}\operatorname{Tr}(A+B)
-\operatorname{Re}\operatorname{Tr}((B-A)^2).
$$
If their common real trace is $k$, then
$$
\operatorname{Re}\operatorname{Tr}(AB)
=k-\frac12\operatorname{Re}\operatorname{Tr}((B-A)^2).
$$
For a path differentiable only at the base point, Lemma 0.1 and $\Delta=tD+o(t)$ yield
$$
O(t)-k=-q(D)t^2+o(t^2).
$$

**Theorem 4.3 of Part I, local cap criterion. PROVED HERE.** If $q(D)<0$, then $O(t)>k$ strictly on a deleted two-sided neighborhood. If a two-sided local upper cap holds, then $q(D)\geq0$. Exact null-direction examples show cubic sign change, quartic two-sided excess, and identically zero excess. A positive tangent gives no global cap, finite-displacement onset, or nesting theorem.

**Theorem 3.3 — Single-partner reciprocal determinant. PROVED HERE.** Assume $B=B^T$ is invertible, $H^TB=BH$, $V_a^TB=BV_a$, and the two eigenvalues are simple and distinct, with $R_j^TBR_j=1$ and $\ell_j=BR_j$. Then
$$
\ell_m^TV_aR_n=\ell_n^TV_aR_m=:M_a,
\qquad u_a=\frac{M_a}{\lambda_m-\lambda_n}.
$$
For $g_{ab}=\operatorname{Re}(u_au_b)$,
$$
\det g=-[\operatorname{Im}(\bar u_1u_2)]^2\leq0.
$$
It is identically zero only after an additional phase-alignment hypothesis. The explicit $u=(1,i)$ realization gives $g=\operatorname{diag}(1,-1)$ and refutes the unqualified zero claim. Partner sums can be positive definite and are outside this theorem.

**Theorem 3.4 — Proxy positivity and nesting. PROVED HERE.** A real symmetric two-by-two proxy satisfies
$$
\widehat Q\succeq0\iff g_{11}\geq0,\quad g_{22}\geq0,
\quad4\det g\geq\omega^2.
$$
Thus $\{4\det g\geq\omega^2\}\subseteq\{\det g\geq0\}$, strictly when $\omega\ne0$. In the reciprocal single-partner sector the proxy condition forces both $\operatorname{Im}(\bar u_1u_2)=0$ and $\omega=0$. Checking only $\det\widehat Q\geq0$ is insufficient, as $\operatorname{diag}(0,-1)$ shows.

### Section 4 — The explicit moving wall and record independence

**Definition 4.1.** On $|x|,|y|<1/4$, set $z=x+iy$, $w=x+iy^2$, and
$$
P=\frac1{1+zw}\begin{pmatrix}1&w\\z&zw\end{pmatrix}.
$$

**Theorem 4.2 — Regular moving wall. PROVED HERE.** Direct multiplication and differentiation prove $P^2=P$, $\operatorname{Tr}P=1$, and
$$
g^P(0,y)=\frac1{(1-y^3)^2}\begin{pmatrix}1&0\\0&-2y\end{pmatrix},
\qquad \det g^P(0,y)=\frac{-2y}{(1-y^3)^4}.
$$
The wall tangent $P_y(0,0)=iE_{21}$ is nonzero and nilpotent. For
$$
K=(2+y/10)P+(5+y/5)(I-P),
$$
the eigenvalue separation is $3+y/10>0$. The fixed circle $|z-2|=1/2$ selects only $2+y/10$ and yields
$$
P_{\mathcal C}=P,\qquad N_{\mathcal C}=1,\qquad Z_{\mathcal C}=\log(2+y/10)
$$
on both sides and at the wall. The scalar contour integrals are evaluated by convergent expansions. This is an oblique-idempotent example, not an orthogonal-slice signature theorem.

**Theorem 4.3 — Finite-step excess and distinct proxy wall. PROVED HERE.** At displacement $(0,y)\to(0,y+h)$,
$$
\operatorname{Re}\operatorname{Tr}(P(0,y)P(0,y+h))-1
=\frac{h^2(2y+h)}{(1-y^3)(1-(y+h)^3)}.
$$
At $y=0$ the excess is $h^3/(1-h^3)$. At $y=-1/10$, $h=1/4$, it is exactly $25000/7980973>0$, despite local positivity. Also
$$
\omega(0,y)=\frac{1-2y}{(1-y^3)^2},\qquad
\det\widehat Q(0,y)=-\frac{(1+2y)^2}{4(1-y^3)^4}<0.
$$
The proxy boundary and the trace-form wall therefore differ.

**Proposition 4.4 — Geometry and selected spectrum are independent. PROVED HERE.** For $K(q)=\lambda(q)P(q)+\mu(q)(I-P(q))$ with separated branches, $P_{\mathcal C}=P(q)$, $N_{\mathcal C}=\operatorname{rank}P$, $Z_{\mathcal C}=\operatorname{rank}P\,\log\lambda$, and $g^P$ depends only on $P(q)$. Fixing $P$ while varying $\lambda$, or fixing $\lambda$ while varying $P$, proves that neither record determines the other. Scaling by $\alpha>0$ with the transported branch $\ell_\alpha(z)=\ell(z/\alpha)+\log\alpha$ leaves projector geometry unchanged and adds $k\log\alpha$ to $Z_{\mathcal C}$; for invertible $K$, a fixed source derivative scales by $\alpha^{-1}$. Projector geometry alone fixes no physical energy or acceleration scale.

### Section 5 — Source response, quadratic elimination, and memory

**Theorem 5.1 — Selected source derivative. PROVED HERE.** For finite invertible $K$ and an admissible logarithmic contour,
$$
dZ_{\mathcal C}[B]
=\operatorname{Tr}\left(B\frac1{2\pi i}\oint_{\mathcal C}\log z\,R(z)^2\,dz\right)
=\operatorname{Tr}(P_{\mathcal C}K^{-1}B).
$$
The proof uses only the resolvent derivative, integration by parts, trace cyclicity, and a direct contour evaluation. It covers degeneracies and Jordan blocks. For $B=bb^\dagger$, the response is $b^\dagger P_{\mathcal C}K^{-1}b$.

**Theorem 5.2 — Positive self-adjoint response and tomography. PROVED HERE.** If $K=K^\dagger>0$, then
$$
q_{\mathcal C}(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\geq0,
$$
with nullspace exactly $\ker P_{\mathcal C}$. For $A=P_{\mathcal C}K^{-1}$, polarization with probes $e_i$, $e_i+e_j$, and $e_i+ie_j$ recovers every entry of $A$, including the sign $-2\operatorname{Im}A_{ij}$. This is algebraic tomography, not a claim about physical instruments.

**Theorem 5.3 — General oblique obstruction. PROVED HERE.** If
$$
\operatorname{Re}b^\dagger P_{\mathcal C}K^{-1}b\geq0
$$
for every probe $b$, then $P_{\mathcal C}$ is orthogonal. The proof identifies the range and kernel of $A=P_{\mathcal C}K^{-1}$ with those of $P_{\mathcal C}$, then tests positivity of $(A+A^\dagger)/2$ on complementary range vectors. Every oblique spectral selection therefore admits a negative-real-response probe. The exact family
$$
K=\begin{pmatrix}\lambda&a(\mu-\lambda)\\0&\mu\end{pmatrix},\qquad
P_{\mathcal C}=\begin{pmatrix}1&-a\\0&0\end{pmatrix}
$$
gives $q_{\mathcal C}(x,y)=(x^2-axy)/\lambda$ for real probes. Positive selected eigenvalues alone never suffice.

**Theorem 5.4 — Susceptibilities, including the selected correction. PROVED HERE.** The full record obeys
$$
d\log\det K[B]=\operatorname{Tr}(K^{-1}B),\qquad
d^2\log\det K[B,C]=-\operatorname{Tr}(K^{-1}CK^{-1}B).
$$
For real symmetric positive definite $K$ and diagonal insertions $E_i,E_j$, the mixed coefficient is $-G^K_{ij}G^K_{ji}=-(G^K_{ij})^2$. For a selected cluster,
$$
d^2Z_{\mathcal C}[B,C]
=\operatorname{Tr}\{dP_{\mathcal C}[C]K^{-1}B-P_{\mathcal C}K^{-1}CK^{-1}B\}.
$$
The projector-derivative term is indispensable. The exact $K=((2,1),(1,3))$ example separates eliminated-energy Hessian $1/5$, full-log Hessian $-1/25$, and lower-selected Hessian $(\sqrt5-1)/50>0$. These are source-strength susceptibilities, not derivatives in physical separation.

**Theorem 5.5 — Conditional static-energy elimination. ALGEBRA PROVED HERE; PHYSICS ASSUMED.** Given the additional physical premise
$$
\mathcal E(\phi;J)=\frac12\phi^TK\phi-J^T\phi,\qquad K=K^T>0,
$$
completion of the square proves $\phi_*=K^{-1}J$ and $\mathcal E_*=-\tfrac12J^TK^{-1}J$. The pair term is $-q_1q_2G^K_{ij}$, and the force conjugate to an independently specified position coordinate is $F_x=\tfrac12J^T(\partial_xG^K)J$. The finite Gaussian normalization is derived by diagonalization and a one-dimensional integral. Any Poisson or Yukawa kernel, universal mass coupling, source calibration, and inertial interpretation is a separate physical premise.

**Theorem 5.6 — Eliminated hidden block. PROVED HERE FROM THE STATED MODEL.** For the exact finite equations $i\dot x=Ax+B_{\mathrm{ur}}y$, $i\dot y=B_{\mathrm{ur}}^\dagger x+Dy$, elimination gives
$$
\mathcal K(t)=B_{\mathrm{ur}}e^{-itD}B_{\mathrm{ur}}^\dagger,
\qquad \mathcal K(0)=B_{\mathrm{ur}}B_{\mathrm{ur}}^\dagger.
$$
Consequently $\|[H,P]\|_F^2=2\operatorname{Tr}\mathcal K(0)$ and $q(-i[H,P])=\operatorname{Tr}\mathcal K(0)$. The zero-time value does not determine $\mathcal K(t)$ for $t\ne0$.

### Section 6 — Stress, scalar baselines, and logarithmic records

**Theorem 6.1 — Commutator-only scalar blindness. PROVED HERE.** For every scalar $c$,
$$
[K+cI,(K+cI)^\dagger]=[K,K^\dagger].
$$
Every functional whose entire operator input is this commutator, with no separate $K$ or $c$ argument, is invariant under $K\mapsto K+cI$. This does not constrain non-scalar insertions, other couplings, or explicitly assigned constant functionals.

**Theorem 6.2 — Conjugated spectral-gradient Gram form. PROVED HERE.** For $a_{ki}=\partial_i\lambda_k$ and positive weights $w_k$, with finite or absolutely convergent sums,
$$
\Sigma_{ij}=\operatorname{Re}\sum_k w_k\overline{a_{ki}}a_{kj}
$$
is positive semidefinite and $\operatorname{rank}\Sigma\leq\min(p,2m)$ for $m$ modes. The proof evaluates $v^T\Sigma v=\sum_k w_k|\sum_i a_{ki}v_i|^2$. Paired complex gradients need not give rank one, and the unconjugated cousin can be indefinite; nonreality alone does not force indefiniteness.

**Theorem 6.3 — Finite-order parity and integrated length. PROVED HERE.** If a two-sided nonnegative scalar satisfies $\lambda(t)=ct^r+o(|t|^r)$ with $c\ne0$, then $r$ is even and $c>0$, so
$$
\sqrt{\lambda(t)}=\sqrt c\,|t|^{r/2}(1+o(1)).
$$
Suppose that $\lambda(t_*-\tau)=c\tau^n(1+o(1))$ with $n>0$ and $c>0$, and that $\sqrt{|\lambda|}$ is Lebesgue integrable on $[t_*-d_0,t_*]$ for some $d_0>0$. Then, for $0<d\leq d_0$,
$$
L(d):=\int_{t_*-d}^{t_*}\sqrt{|\lambda(t)|}\,dt
=\frac{\sqrt c}{1+n/2}d^{1+n/2}(1+o(1)).
$$
Calling $\sqrt\lambda$ a lapse or $L$ an operational clock requires additional spacetime and measurement premises. Flat zeros and one-sided boundary examples are excluded from the theorem.

**Theorem 6.4 — Regional identities and entropy bound. PROVED HERE.** For an orthogonal one-particle projector $\Pi$, finite region $A$, $P=P_A$, $Q=I-P$,
$$
C_A=P\Pi P|_A,\qquad B_A=P\Pi Q,
$$
the compression identity is $C_A-C_A^2=B_AB_A^\dagger$. With $N_A=\operatorname{Tr}C_A$, $F_A=\operatorname{Tr}C_A(I-C_A)$, and $S_A=\sum_\nu h(\nu)$ over the eigenvalues of $C_A$,
$$
N_A=\sum_{x\in A}\Pi_{xx},\qquad F_A=\|B_A\|_F^2,
$$
$$
S_A\leq\sqrt2\,\|B_A\|_1,
\qquad F_A\leq\|B_A\|_1\leq\kappa_A,
$$
where $\kappa_A=\sum_{x\in A}(\sum_{y\notin A}|\Pi_{xy}|^2)^{1/2}$. The proof includes the scalar inequality $h(\nu)\leq\sqrt{2\nu(1-\nu)}$ and singular-value bookkeeping.

**Theorem 6.5 — Conditional volume and area statements. PROVED HERE FROM EXPLICIT LOCALITY PREMISES.** If $\Pi_{xx}=\rho$ on $A$, then $N_A=\rho|A|$. If $\kappa_{A_\ell}\leq C_\partial\ell^{d-1}$, Theorem 6.4 gives the corresponding upper bounds. Exponential off-diagonal decay and finite propagation range are proved as separate sufficient conditions. An intermediate-eigenvalue count gives only the stated conditional logarithmic correction. No spectral-gap-to-locality theorem, nonzero area lower bound, universal asymptotic coefficient, or raw-trace-log-area law is asserted.

**Proposition 6.6 — Determinant phase wrap. PROVED HERE.** For unitary $U,V$ on a $d$-dimensional space, $R=UVU^\dagger V^\dagger$ is unitary and $\det R=1$. If $-1$ is outside its spectrum, principal eigenvalue arguments satisfy $(2\pi)^{-1}\sum_j\operatorname{Arg}\lambda_j(R)\in\mathbb Z$. Indeed, the exponential of that sum is $\det R=1$. In the additional commutation example, suppose $d\geq3$ and $UV=e^{2\pi i/d}VU$. Then $R=e^{2\pi i/d}I$, the integer is one, and $\|R-I\|_F^2/d=4\sin^2(\pi/d)$ by direct evaluation. The hypothesis $d\geq3$ is necessary: at $d=1$ the phase integer is zero, while at $d=2$ the spectrum contains $-1$, contrary to the standing premise.

### Section 7 — Offset speed limit and same-reference entropy

**Theorem 7.1 — Regional determinant residual. PROVED HERE; PHYSICAL STATE ASSUMED.** Let
$$
C=\begin{pmatrix}C_{xx}&c^\dagger\\c&C_B\end{pmatrix},
\qquad0<C<I,
$$
with scalar $C_{xx}$, and assume $\det(I-C_B)=\det C_B$. Define
$$
s_1=C_{xx}-c^\dagger C_B^{-1}c,\qquad
s_0=1-C_{xx}-c^\dagger(I-C_B)^{-1}c.
$$
Then $\tau=\log\det(I-C)-\log\det C=\log(s_0/s_1)$.

**Proof.** The determinant Schur-complement identity gives $\det C=\det C_B\,s_1$ and $\det(I-C)=\det(I-C_B)\,s_0$. Divide and use the determinant-balance hypothesis. Strict interiority supplies positivity and invertibility. $\square$

A number-conserving Gaussian state and its physical region interpretation are additional assumptions. The next theorem is a matrix inequality and does not depend on that interpretation.

**Theorem 7.2 — Offset speed limit. PROVED HERE.** Let $E$ be a fixed isometry, let $P(t)$ be a differentiable orthogonal-projector path, and assume strictly $0<C=E^\dagger PE<I$. Define
$$
\tau=\operatorname{Tr}\log(I-C)-\operatorname{Tr}\log C,\quad
 g^{\mathrm{off}}=\frac12\|\dot P\|_F^2,\quad
 S^{\mathrm{off}}=\operatorname{Tr}[C(I-C)]^{-1},
$$
$$
W=-[C(I-C)]^{-1},\qquad F=EWE^\dagger,
\qquad T=PFQ+QFP=[P,[P,F]].
$$
Then
$$
\dot\tau=\operatorname{Tr}(F\dot P)=\operatorname{Tr}(T\dot P),
\qquad \|T\|_F^2=2S^{\mathrm{off}},
$$
and therefore
$$
\boxed{\dot\tau^2\leq4g^{\mathrm{off}}S^{\mathrm{off}}}.
$$
The determinant derivative does not require $C$ and $\dot C$ to commute. The proof uses only crossing blocks, the isometry identities, and real Hilbert–Schmidt Cauchy–Schwarz.

**Theorem 7.3 — Equality, generator, defect, and saturation. PROVED HERE.** Equality holds exactly when $\dot P=\lambda T$ for a real scalar $\lambda$. The Hermitian matrix $H_\lambda=i\lambda[T,P]$ satisfies $-i[H_\lambda,P]=\lambda T$. Under unitary motion $\dot P=-i[H,P]$,
$$
g^{\mathrm{off}}=\|PHQ\|_F^2,
$$
so $PHQ=0$ freezes the offset. In the one-mode parametrization $P=((c,b),(\bar b,1-c))$,
$$
4g^{\mathrm{off}}S^{\mathrm{off}}-\dot\tau^2
=\frac{4(\operatorname{Im}(\bar b\dot b))^2}{c^2(1-c)^2}.
$$
The printed direct-sum unitary family has $C=\tfrac12(1-\sigma\sin2\Omega t)I_m$ and saturates the bound identically on every interval with $\cos(2\Omega t)\ne0$.

**Theorem 7.4 — Relative entropy and the same-reference no-go. PROVED HERE.** For full-rank density matrices, write $\rho=\sum_i p_i|u_i\rangle\langle u_i|$ and $\sigma=\sum_a s_a|v_a\rangle\langle v_a|$, and put $w_{ia}=|\langle v_a|u_i\rangle|^2$. The overlap matrix is doubly stochastic, and the scalar inequality $r\log r-r+1\geq0$ gives
$$
D(\rho\Vert\sigma)
=\sum_{i,a}w_{ia}\left(p_i\log\frac{p_i}{s_a}-p_i+s_a\right)\geq0.
$$
If equality holds, every summand vanishes. Strict convexity of the scalar factor gives $p_i=s_a$ whenever $w_{ia}>0$. Thus each $u_i$ is supported only on $\sigma$-eigenvectors of eigenvalue $p_i$, so $\sigma u_i=p_i u_i$ for every $i$. Since the $u_i$ form a basis, $\sigma=\rho$; conversely $D(\rho\Vert\rho)=0$. This proves the full equality case rather than assuming it.

For a differentiable full-rank path and fixed coincident reference $\rho(0)$, $D(\rho(y)\Vert\rho(0))$ has zero first derivative at $y=0$. Since the moving-wall record obeys
$$
Z(y)-Z(0)=\log(1+y/20)=y/20+O(y^2),
$$
no nonzero constant multiple of this same-reference relative entropy equals that increment on a two-sided neighborhood. The explicit diagonal example has
$$
D(\rho(y)\Vert\rho(0))=\frac{y^2}{98000}+O(y^3),
\qquad D''(0)=\frac1{49000}.
$$
A different fixed reference can have a nonzero linear term; the words *same reference* are essential.

### Section 8 — The neutrino cut

**Theorem 8.1 — Cut identities with fixed block orientation. PROVED HERE.** Let $H=H^\dagger$, $P=P^2=P^\dagger$, $Q=I-P$, and $B_{\mathrm{cut}}=QHP$. Then
$$
[H,P]=\begin{pmatrix}0&-B_{\mathrm{cut}}^\dagger\\B_{\mathrm{cut}}&0\end{pmatrix},
$$
and
$$
q([H,P])=-\operatorname{Tr}(B_{\mathrm{cut}}B_{\mathrm{cut}}^\dagger),
\qquad q(-i[H,P])=+\operatorname{Tr}(B_{\mathrm{cut}}B_{\mathrm{cut}}^\dagger).
$$
For rank-one $P=|u\rangle\langle u|$, all of the following are equal:
$$
E_B=\|PHQ\|_F^2=\|QHu\|^2
=\frac12\|[H,P]\|_F^2
=\operatorname{Tr}(B_{\mathrm{cut}}B_{\mathrm{cut}}^\dagger)
=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).
$$

**Theorem 8.2 — Angular coefficients and link sum. PROVED HERE.** Direct integration in $L^2([-1,1],dx/2)$ gives $c_0^2=1/3$ and $c_1^2=4/15$; no recurrence is imported. For $L=\mathcal A+D$, with anti-Hermitian tridiagonal $\mathcal A$, Hermitian diagonal $D$, and $\mathcal A_{\ell,\ell+1}=-ia_\ell$,
$$
[L,L^\dagger]=2[\mathcal A,D],
$$
$$
\frac18\|[L,L^\dagger]\|_F^2
=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2,
$$
as an extended nonnegative sum in the infinite case. With the stipulated $a_\ell=kc_\ell$, the one-rate and two-rate evaluations are
$$
\frac{\kappa^2k^2}{3},\qquad
\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.
$$
With $c_s^2=1/3$, $E_B=k^2/3=c_s^2k^2$; if $k$ is not declared nonnegative, $\sqrt{E_B}=|k|/\sqrt3$.

**Theorem 8.3 — Kept-population speed limit. PROVED HERE.** On a forward-time interval of existence, assume
$$
\dot v=-(iH+\gamma(t)Q)v,\qquad H=H^\dagger,\quad
\gamma(t)\geq0\ \text{is scalar},\quad \|v(0)\|=1.
$$
For $P=|u\rangle\langle u|$, $A=\langle v|Pv\rangle$, and $N=\|v\|^2$,
$$
\dot N=-2\Gamma(t)\|Qv\|^2\leq0,\qquad \|Qv\|^2=N-A\leq1-A,
$$
$$
\dot A=2\operatorname{Im}\{\overline{\langle u|v\rangle}\langle u|Hv\rangle\}.
$$
Cauchy–Schwarz gives the stronger intermediate bound and then
$$
\boxed{\dot A^2\leq4E_BA(N-A)\leq4E_BA(1-A)}.
$$
In the nondegenerate equality case, the final equality requires $N=1$, alignment of $Qv$ with $QH^*u$, and the phase saturating the imaginary-part estimate. An exact two-dimensional trajectory saturates the bound at every time. The printed positive-operator damping counterexample, negative-damping counterexample, and unnormalized-initial-state counterexample delimit the hypotheses.

### Section 9 — Conditional covariant coefficient branch

**Definition 9.1 — ASSUMED COV-ACTION.** A smooth four-dimensional Lorentzian manifold, curvature signs, integration domain, and measure are given. On $\Lambda^0\oplus\Lambda^1\oplus\Lambda^2$, define $\mathbb R=A_0\oplus A_1\oplus A_2$ with $A_0=R$, $(A_1\omega)_\mu=R_\mu{}^\nu\omega_\nu$, and the essential **unhalved** two-form action
$$
(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd},
$$
summing over all $c,d$. Set $K=I-\beta\mathbb R$ and stipulate
$$
S_{\mathrm{cov}}[h]=-\ell_P^{-4}\int\sqrt{-h}\,
\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h])\,d^4x.
$$
Convergence, integrability, logarithm/contour branches, and boundary treatment are explicit hypotheses.

**Theorem 9.2 — Sector traces and local expansion. PROVED HERE.** Orthonormal-frame contractions, including the antisymmetric pair basis on $\Lambda^2$, prove
$$
\operatorname{Tr}A_i=R\quad(i=0,1,2),
$$
$$
\operatorname{Tr}A_0^2=R^2,\quad \operatorname{Tr}A_1^2=\operatorname{Ric}^2,
\quad \operatorname{Tr}A_2^2=\operatorname{Riem}^2.
$$
Hence $\operatorname{Tr}_{11}\mathbb R=3R$ and, with an explicit geometric-series remainder,
$$
-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)
=3\beta R+\frac12\beta^2Q+O(\beta^3\mathbb R^3),
$$
$$
Q=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2
=\mathrm{GB}+5\operatorname{Ric}^2.
$$
The last identity is algebraic. No topological or variational Gauss–Bonnet statement is used to discard a term. Half normalization on $\Lambda^2$ gives $5R/2$, not $3R$, and is a failed convention for this target.

**Theorem 9.3 — Normalization and constant-sectional control. PROVED HERE.** The general matching condition is $\beta=\ell_P^4/(48\pi G)$. With the additional calibration $\ell_P^2=G$, this is $\beta=\ell_P^2/(48\pi)$ and the linear action coefficient is $1/(16\pi G)$. On constant-sectional-curvature backgrounds the sector eigenvalues are $R$ once, $R/4$ four times, and $R/6$ six times, giving
$$
3\beta R+\frac{17}{24}\beta^2R^2+\frac{157}{432}\beta^3R^3
+O((\beta R)^4).
$$
A proper sector contour on this background retains only $|S|/3$ of the full linear term. Constant scalar curvature without constant sectional curvature is insufficient for this expansion.

**Theorem 9.4 — $Z_{\mathcal C}$ alone gives no field equation. PROVED HERE.** An explicit finite operator path with fixed background record and arbitrary first derivative demonstrates underdetermination. Separately varying the truncated linear term is not a variation of the full trace-log action. Matter terms, full metric variation, boundary conditions, higher-curvature control, conservation, constraints, and propagation are not supplied by the coefficient calculation.

### Section 10 — Conditional screen branch

**Definition 10.1 — ASSUMED SCREEN AND THERMAL INPUT.** Postulate explicitly
$$
N_A=\frac{4\pi r^2c^3}{G\hbar},\qquad
Mc^2=\frac12N_Ak_BTf(T),\qquad
k_BT=\frac{\hbar a}{2\pi c},
$$
ordinary inertial response, and $a_N=GM/r^2$. For fixed $p\geq0$, also postulate
$$
\rho_p(\omega)=(p+1)N_A\frac{\omega^p}{\omega_D^{p+1}},\quad
U=\frac12\int_0^{\omega_D}\rho_p(\omega)
\frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\quad f_p=\frac{2U}{N_Ak_BT}.
$$
With $t=T/T_D=a/a_D$, $T_D=\hbar\omega_D/k_B$, and $a_D=2\pi c\omega_D$, universality of $a_D$ and the circular-orbit law $v^2/r=a$ are separate assumptions.

**Theorem 10.2 — Screen equation and unique root. PROVED HERE.** Substitution gives
$$
af_p(a/a_D)=a_N.
$$
For $a_N>0$, strict monotonicity and the endpoint limits prove existence and uniqueness of the positive acceleration root. The exact specialization $f=1$ gives $a=a_N$, conditional on the inertial identification.

**Theorem 10.3 — Thermal asymptotics. PROVED HERE.** Substitution and nonnegative series integration give
$$
f_p(t)=(p+1)t^{p+1}\int_0^{1/t}\frac{u^{p+1}}{e^u-1}\,du,
$$
$$
f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1}\quad(t\downarrow0),
\qquad f_p(t)\to1\quad(t\to\infty).
$$
The Bose–zeta integral and $\zeta(2)=\pi^2/6$ are proved internally. For $p=0$,
$$
f_0(t)=1-\frac1{4t}+O(t^{-2}),
$$
and the sharper accepted expansion may be printed with its proof.

**Theorem 10.4 — Deep and high-acceleration consequences. PROVED HERE.** In general, $a\propto r^{-2/(p+2)}$ and $v\propto r^{p/(2(p+2))}$ in the deep regime. For $p=0$,
$$
a_0=\frac{6a_D}{\pi^2},\qquad a\sim\sqrt{a_0a_N},
\qquad \frac{v^4}{GMa_0}\to1.
$$
The equality $v^4=GMa_0$ is exact only under the separately idealized exact deep law $f(a)=a/a_0$. In the high-acceleration branch,
$$
a-a_N\to\frac{a_D}{4}=\frac{\pi^2a_0}{24}.
$$
For $p=1$, $a\propto r^{-2/3}$ and $v\propto r^{1/6}$, so positive normalized spectra do not universally imply flat speeds.

**Theorem 10.5 — Finite midpoint modes and order of limits. PROVED HERE.** For
$$
f_m(t)=\frac1m\sum_{j=1}^m\frac{u_j}{e^{u_j}-1},
\qquad u_j=\frac{j-1/2}{mt},
$$
fixed finite $m$ gives exponentially small $f_m(t)/t$ as $t\downarrow0$. For fixed $t>0$, midpoint sums converge to the continuum flat response as $m\to\infty$, after which $f(t)/t\to\pi^2/6$ as $t\downarrow0$. The limits do not commute; a controlled continuum, zero-gap, zero-mode, or equivalent mechanism is required for the strict deep law.

### Section 11 — Optional operational and computational appendices

The second-order driven two-band coefficient and its conjugate-arm phase identity may be retained only after the Hamiltonian, isolated gap, drive, convergence conditions, and both resolvent expansions are printed in full. They are **ASSUMED perturbative model; coefficient algebra PROVED HERE**, not an exact finite-amplitude law or an observation. If that expansion is not included, this optional subsection is removed without affecting any earlier theorem.

Every retained numerical table is **COMPUTED HERE** and must ship with raw input, deterministic code, algorithm, grid, tolerances, and raw output. The exact wall, coefficient, counterexample, entropy, and saturation checks corroborate but never replace the proofs. Finite-grid exponent fits are model-specific consistency checks, not exact vanishing-order determinations or operational-clock evidence.

## 0.3 Master PREMISES LIST

### A. Proved here, after the indicated sections are inserted

1. Finite trace, adjoint, Frobenius, rank-trace, determinant, Schur-complement, and Cauchy–Schwarz facts, with their equality cases.
2. Riesz idempotence, spectral ranges, rank/count, Jordan traces, fixed-contour continuation, and derivative formulas.
3. Full tangent parametrization and neutral signature; probe inertia bounds; Hermitian-slice positivity; every counterexample to stronger readings.
4. Orthogonal overlap cap; exact oblique overlap identity; differentiable local excess; redundancy of equal real trace; null and finite-displacement counterexamples.
5. Single-partner reciprocity, the nonpositive determinant formula, the extra phase-alignment hypothesis, and exact proxy nesting.
6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, record/geometry independence, and the compatible-transport scale corollary.
7. Selected source first and second derivatives, positive Hermitian response, tomography, general oblique obstruction, and all Hessian examples.
8. Quadratic-energy elimination, conditional Gaussian algebra, hidden-block elimination, and zero-time memory identities.
9. Scalar-baseline invariance, conjugated Gram positivity and rank, finite-order parity, integrated-length asymptotics, determinant phase wrap, regional compression identities, the entropy/trace-norm bound, and conditional locality estimates.
10. The strict-interior offset speed limit, $\|T\|_F^2=2S^{\mathrm{off}}$, real equality generator, one-mode defect, exact saturation, relative-entropy positivity, coincident-state stationarity, and same-reference no-go.
11. Cut identities with $B_{\mathrm{cut}}=QHP$, direct angular integrations, link sum and both rates, scalar-rate population bound, equality conditions, exact saturation, and all removed-hypothesis counterexamples.
12. Form-space sector traces, unhalved two-form normalization, local remainder, $Q=\mathrm{GB}+5\operatorname{Ric}^2$, normalization algebra, constant-sectional coefficients through cubic order, proper-contour deficit on that background, and underdetermination of a field equation.
13. Screen substitution, positive-root existence and uniqueness, thermal integral and both asymptotic regimes, internal $\zeta(2)$ evaluation, radial exponents, high-acceleration offset, and finite-mode order of limits.

### B. Mathematical hypotheses, not proved universal properties

* Finite dimension is the default. Any infinite-dimensional extension assumes bounded operators, domains, trace existence or finite-rank projections, convergence, and the corresponding contour hypotheses.
* Parameter regularity, compact parameter sets, fixed-contour admissibility, spectral separation, analytic branches, and integrable uniform remainders hold only where stated.
* Hermitian or orthogonal-projector hypotheses are local to the positive-slice, offset, regional, and cut theorems; the full tangent and moving-wall theorems concern general idempotents.
* The offset theorem requires strict $0<C<I$. Its boundary and singular-covariance cases are not covered.
* Relative-entropy conclusions use full-rank finite density matrices and the same fixed reference at the coincident point.
* Regional area bounds require explicit locality or the stated boundary-block bound. Exponential decay and finite range are assumptions proved sufficient, not derived from a gap.
* Infinite-chain link equalities are extended nonnegative equalities; the two physical rate examples have finite support.
* Physical state interpretations of covariance, entropy, isometry, and number-conserving Gaussian models are separate from the matrix identities.

### C. Physical and modelling premises that remain assumed

1. **COV-ACTION:** Lorentzian geometry, $K=I-\beta\mathbb R$, unhalved two-form action, stipulated full action and prefactor, integration measure, logarithm/contour branch, and boundary treatment.
2. **COV-CALIBRATION:** $\ell_P^2=G$ and the chosen $\beta$. These match a coefficient; they do not predict $G$.
3. **COV-COMPLETION:** matter coupling, full field equations, boundary variation, conservation, constraints, stable tensor propagation, lensing, and observational interpretation. No section proves this completion.
4. **FIELD-ENERGY:** exact positive quadratic static energy, minimization as physical elimination, fixed calibrated sources, spatial Green kernel, universal mass coupling, energy units, and inertial response.
5. **SCREEN:** areal slot count, response-energy balance, acceleration–temperature relation, ordinary inertia, compact spherical exterior, and nonrelativistic circular motion.
6. **THERMAL:** normalized mode density, half-weight response energy, cutoff, and continuum or finite-mode spectrum. A source-independent cutoff is an additional universality premise.
7. **CHAIN:** the physical angular-chain identification $a_\ell=kc_\ell$, the two damping patterns, the interpretation of $c_s$, and the physical neutrino equation. The coefficients $1/3$ and $4/15$ themselves are proved.
8. **GAUSSIAN-REGION:** the physical state and region split. The Schur identity additionally needs the displayed determinant balance; the offset inequality itself does not.
9. **RESPONSE-IMPLEMENTATION:** realizable calibrated probes are required only for operational tomography; Proposition R.38 separately stipulates its exact retained/hidden equations and any physical memory realization. The polarization, variation-of-constants, and zero-time identities are proved independently of those realizations.
10. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.
11. **DATA:** every numerical input, empirical scale, and observational comparison. Computed examples do not derive these values.

## 0.4 Assembly gaps and required dispositions

### Gap 1 — Remaining elementary proof expansions

Section 1 now uses the direct double-resolvent and range/kernel spectral proof. Its scalar contour deformation and winding formulas are proved from the rectangle integration identity and direct circular integration. Consequently, neither polynomial primary decomposition nor generalized-eigenspace dimension theory is a dependency of Theorems 1.2–1.3, and the older named primary-decomposition premise is removed. The scalar contour premise is discharged in Section 1 rather than deferred to an appendix.

For the strict fully derived standard elsewhere in the paper, finite Fubini and differentiation under parameter integrals should be displayed by finite Riemann-sum or uniform-estimate arguments wherever they are not already proved. The short sketches of the finite real spectral theorem via Rayleigh extrema, the Gaussian integral, and nonnegative termwise integration must likewise be promoted to full proofs wherever they are used. These are the remaining elementary proof-completion tasks; no citation may replace them.

The manuscript is citation-free, but citation-free is not by itself a proof that every standard mathematical ingredient has been derived. Proposition R.37 still uses nonnegative two-dimensional integration and polar change of variables for the Gaussian integral, and Lemma 1.4 still uses general planar contour-deformation and winding facts. These are mathematical library dependencies, distinct from the explicitly registered physical premises. They must either be proved internally or explicitly delimited as standard-mathematics premises before the manuscript is described as strictly self-contained.

### Editorial note — Local proof numbering and notation

The parts use local theorem numbers and local symbol scopes for $B$, $C$, $g$, $S$, $P$, and $\Gamma$. Definition 0.4 distinguishes the overloaded symbols, and cross-part references name their target lemmas. In particular, the upper-right memory block and lower-left cut block must not be concatenated under one symbol. The older skeleton's statement that the offset module is incomplete is superseded by Section 7's complete proof.

### Gap 3 — Optional operational response is under-specified

The skeleton gives only the target second-order coefficient and phase algebra. It does not yet print a complete Hamiltonian, all convergence/conditioning hypotheses, and the promised two-resolvent derivation. Retain it only after those are supplied; otherwise delete it. It is not needed by the main paper.

### Gap 4 — Numerical material with missing raw premises must be removed

Do not promote the historical restricted ansatz triples, fixed-probe  
threshold $\kappa_*=0.6271277514757786$, sample-dependent random maxima, collapse thresholds, or observational tables without their explicit matrices/raw data and deterministic algorithms. The integrated-length exponents have a fresh analytic-projector computation and may appear only with that script, inputs, grids, and output. The older raw clock grids remain absent. Rounded percentages computed from rounded exponents must not be overinterpreted.

### Gap 5 — Infinite-dimensional scope must not be smuggled in

The finite proofs do not establish infinite trace-class functional calculus, singular covariance limits, continuum neutrino transport, or a screen continuum limit. Either restrict the relevant statements to the proved finite/finite-rank setting or add the analytic hypotheses and proofs explicitly.

### Gap 6 — Classical ingredients must be proved or left conditional

The screen fragment already proves $\zeta(2)=\pi^2/6$, so it is not an external dependency. The form-space proof does not prove a topological Gauss–Bonnet theorem; the simplest sound disposition is to retain the algebraic $Q$ and never discard $\mathrm{GB}$ as topological. The continuum Poisson/Yukawa kernels remain assumed physical examples unless their distribution derivations are added in full. None of these gaps licenses a citation.

## 0.5 What this part and the assembled sections do not prove

The manuscript does not derive $G$, $a_0$, $\Lambda$, particle masses, physical cutoffs, or any other empirical scale from finite projector geometry. It does not derive a gravitational field equation, matter action, covariant conservation, relativistic dynamics, lensing, tensor propagation, stability, or an observational test. It does not identify the matrix wall with a horizon, $g^P$ with a spacetime metric, $S^{\mathrm{off}}$ with thermodynamic entropy, or a finite-order line element with an operational clock.

It also proves no global oblique overlap cap or nesting, no positivity for arbitrary probes or oblique source selections, no arbitrary-positive-operator damping bound, no universal raw trace-log-area law, no nonzero area lower bound, no exact $v^4=GMa_0$ outside the idealized deep law, and no strict finite-positive-mode square-root regime. No numerical simulation is a mathematical proof or an observational confirmation. The assembly is mathematical prose with independent exact and numerical checks; it is not a Lean formalization.
