# Finite Operator Records and Conditional Physical Models
## Fully expanded edition — a citation-free derivation with explicit mathematical and physical premises

**Assembled:** 21 December 2026  
**Status:** mathematical manuscript, not a Lean formalization and not an observational paper

This manuscript derives its finite operator, contour, tangent, overlap, source,
regional, offset and cut results internally. Two subsequent branches are kept
explicitly conditional: a stipulated covariant trace-log action and a stipulated
screen/thermal model. No literature citation is used, including citation of the
author's earlier work. Physical laws, units, calibrations and data are never
silently promoted from assumptions to theorems. In particular, no gravitational
field equation follows from a trace-log alone.

---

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

The following symbols are local to their stated sections and are not identified with one another.

* In source response, $G^K=K^{-1}$; its entries are not metric components.
* In the offset theorem, $g=\tfrac12\|\dot P\|_F^2$ and $S=\operatorname{Tr}[C(I-C)]^{-1}$. The latter is not called an entropy.
* In regional calculations, $S_A$ is the explicitly defined binary spectrum sum.
* In the covariant branch, $h$ is the Lorentzian metric and $S[h]$ is the stipulated action.
* In the cut theorem, $B:=QHP$ is the lower-left block. In the eliminated-memory calculation, $B_{\mathrm{ur}}$ denotes the upper-right block. Thus
  $$
  H=\begin{pmatrix}A&B_{\mathrm{ur}}\\B_{\mathrm{ur}}^\dagger&D\end{pmatrix},
  \qquad B=B_{\mathrm{ur}}^\dagger,
  $$
  and $[H,P]$ has upper-right $-B_{\mathrm{ur}}$ and lower-left $B$.
* Contour symbols are local to their definitions ($\Gamma$, $C$, or $\mathcal C$). The nonnegative scalar damping rate in the kept-population theorem is $\Gamma(t)$; no arbitrary positive damping operator is substituted for it. The gamma function $\Gamma(s)$ in Part VII is a separate locally defined function.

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

**Proof.** Parts I–V use only their stated operator, contour, lattice, and real-analysis hypotheses. Part VI additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Part VII instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Parts I–V, and no argument in this manuscript derives either set from the other. The explicit moving wall in Part II only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\square$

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
 g=\frac12\|\dot P\|_F^2,\quad
 S=\operatorname{Tr}[C(I-C)]^{-1},
$$
$$
W=-[C(I-C)]^{-1},\qquad F=EWE^\dagger,
\qquad T=PFQ+QFP=[P,[P,F]].
$$
Then
$$
\dot\tau=\operatorname{Tr}(F\dot P)=\operatorname{Tr}(T\dot P),
\qquad \|T\|_F^2=2S,
$$
and therefore
$$
\boxed{\dot\tau^2\leq4gS}.
$$
The determinant derivative does not require $C$ and $\dot C$ to commute. The proof uses only crossing blocks, the isometry identities, and real Hilbert–Schmidt Cauchy–Schwarz.

**Theorem 7.3 — Equality, generator, defect, and saturation. PROVED HERE.** Equality holds exactly when $\dot P=\lambda T$ for a real scalar $\lambda$. The Hermitian matrix $H_\lambda=i\lambda[T,P]$ satisfies $-i[H_\lambda,P]=\lambda T$. Under unitary motion $\dot P=-i[H,P]$,
$$
g=\|PHQ\|_F^2,
$$
so $PHQ=0$ freezes the offset. In the one-mode parametrization $P=((c,b),(\bar b,1-c))$,
$$
4gS-\dot\tau^2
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

**Theorem 8.1 — Cut identities with fixed block orientation. PROVED HERE.** Let $H=H^\dagger$, $P=P^2=P^\dagger$, $Q=I-P$, and $B=QHP$. Then
$$
[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix},
$$
and
$$
q([H,P])=-\operatorname{Tr}(BB^\dagger),
\qquad q(-i[H,P])=+\operatorname{Tr}(BB^\dagger).
$$
For rank-one $P=|u\rangle\langle u|$, all of the following are equal:
$$
E_B=\|PHQ\|_F^2=\|QHu\|^2
=\frac12\|[H,P]\|_F^2
=\operatorname{Tr}(BB^\dagger)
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
\dot v=-(iH+\Gamma(t)Q)v,\qquad H=H^\dagger,\quad
\Gamma(t)\geq0\ \text{is scalar},\quad \|v(0)\|=1.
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
S[h]=-\ell_P^{-4}\int\sqrt{-h}\,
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
A proper sector contour on this background retains only $|\mathcal S|/3$ of the full linear term. Constant scalar curvature without constant sectional curvature is insufficient for this expansion.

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

### A. Results proved in the body

1. Finite trace, adjoint, Frobenius, rank-trace, determinant, Schur-complement, and Cauchy–Schwarz facts, with their equality cases.
2. Riesz idempotence, spectral ranges, rank/count, Jordan traces, fixed-contour continuation, and derivative formulas.
3. Full tangent parametrization and neutral signature; probe inertia bounds; Hermitian-slice positivity; every counterexample to stronger readings.
4. Orthogonal overlap cap; exact oblique overlap identity; differentiable local excess; redundancy of equal real trace; null and finite-displacement counterexamples.
5. Single-partner reciprocity, the nonpositive determinant formula, the extra phase-alignment hypothesis, and exact proxy nesting.
6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, record/geometry independence, and the compatible-transport scale corollary.
7. Selected source first and second derivatives, positive Hermitian response, tomography, general oblique obstruction, and all Hessian examples.
8. Quadratic-energy elimination, conditional Gaussian algebra, hidden-block elimination, and zero-time memory identities.
9. Scalar-baseline invariance, conjugated Gram positivity and rank, finite-order parity, integrated-length asymptotics, determinant phase wrap, regional compression identities, the entropy/trace-norm bound, and conditional locality estimates.
10. The strict-interior offset speed limit, $\|T\|_F^2=2S$, real equality generator, one-mode defect, exact saturation, relative-entropy positivity, coincident-state stationarity, and same-reference no-go.
11. Cut identities with $B=QHP$, direct angular integrations, link sum and both rates, scalar-rate population bound, equality conditions, exact saturation, and all removed-hypothesis counterexamples.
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

The manuscript does not derive $G$, $a_0$, $\Lambda$, particle masses, physical cutoffs, or any other empirical scale from finite projector geometry. It does not derive a gravitational field equation, matter action, covariant conservation, relativistic dynamics, lensing, tensor propagation, stability, or an observational test. It does not identify the matrix wall with a horizon, $g^P$ with a spacetime metric, $S$ with thermodynamic entropy, or a finite-order line element with an operational clock.

It also proves no global oblique overlap cap or nesting, no positivity for arbitrary probes or oblique source selections, no arbitrary-positive-operator damping bound, no universal raw trace-log-area law, no nonzero area lower bound, no exact $v^4=GMa_0$ outside the idealized deep law, and no strict finite-positive-mode square-root regime. No numerical simulation is a mathematical proof or an observational confirmation. The assembly is mathematical prose with independent exact and numerical checks; it is not a Lean formalization.

---

# Part I — Operators and tangent geometry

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

*Proof.* Let $R=[a,b]\times[c,d]$ and let $P,Q$ be $C^1$ on a neighborhood of $R$. Parametrizing the four oriented sides and applying the one-variable fundamental theorem on each slice give
$$
\oint_{\partial R}P\,dx+Q\,dy
=\int_c^d\!\!\int_a^b Q_x(x,y)\,dx\,dy
-\int_a^b\!\!\int_c^d P_y(x,y)\,dy\,dx.
$$
Each iterated integral here equals the corresponding rectangle Riemann integral. Indeed, uniform continuity makes the values on a sufficiently fine cell differ by less than any prescribed $\varepsilon$; thus an arbitrary rectangular Riemann sum is approximated by one using paired slice samples, and that double sum can be evaluated successively. Consequently
$$
\oint_{\partial R}P\,dx+Q\,dy=\iint_R(Q_x-P_y)\,dx\,dy.
$$
Substituting $P=h$ and $Q=ih$, equivalently $h\,dz=(u+iv)(dx+i\,dy)$, gives
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations.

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

**Lemma 1.5A (nilpotent block traces).** Let $J=\lambda I_d+X\in M_d(\mathbb C)$ with $X^m=0$, and let $f$ be holomorphic near $\lambda$. Then
$$
f(J)=\sum_{r=0}^{m-1}\frac{f^{(r)}(\lambda)}{r!}X^r,
\qquad \operatorname{Tr}f(J)=d f(\lambda).
$$

*Proof.* Since $\lambda I$ commutes with $X$, the convergent Taylor series of $f$ gives the finite sum. For every $r\geq1$, $X^r$ is again nilpotent. To prove that a nilpotent $Y$ is traceless without triangularization, put $p(t)=\det(I+tY)$. For sufficiently large $m$, the finite geometric identity
$$
(I+tY)\sum_{j=0}^{m-1}(-tY)^j=I
$$
shows that $p(t)$ times another scalar polynomial is $1$, so $p$ is constant. Direct permutation expansion of $\det(I+tY)$ has linear coefficient $\operatorname{Tr}Y$, which is therefore zero. Applying this argument to $Y=X^r$ gives $\operatorname{Tr}X^r=0$. Only the term $f(\lambda)I_d$ contributes to the trace. The coefficient is the matrix dimension $d$, not generally the nilpotence order $m$. $\square$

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

*Proof.* Lemma 0.1, proved directly from the range--kernel decomposition of an arbitrary idempotent, gives $\operatorname{Tr}P(t)=\operatorname{rank}P(t)\in\mathbb Z$. The trace is a polynomial in the entries, hence continuous at zero. A continuous integer-valued function is locally constant: if its value at zero is $k$, continuity with tolerance $1/2$ forces the value to remain $k$ near zero. $\square$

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

---

# Part II — Reciprocity, moving wall, and source response

## R.1 Scope and finite-dimensional conventions

All vector spaces in this section are finite-dimensional. Matrices act on $\mathbb C^n$, with conjugate transpose $A^\dagger$ and standard inner product $x^\dagger y$, conjugate-linear in $x$. The transpose without conjugation is $A^T$. Trace means the ordinary finite matrix trace, so $\operatorname{Tr}(XY)=\operatorname{Tr}(YX)$ and $\operatorname{Tr}(xy^T)=y^Tx$.

There are three separate constructions below. First, a complex-bilinear symmetry gives an exact two-state tangent calculation. Second, an explicit two-parameter idempotent chart gives a moving signature wall and exact contour records. Third, a selected resolvent integral gives source-strength derivatives. Neither the word “metric” nor the word “source” has a spacetime meaning here: the former is a specified real symmetric matrix and the latter is a matrix perturbation.

For a real two-parameter matrix family $P(x,y)$, write $D_x=\partial_xP$, $D_y=\partial_yP$ and define

$$
g_{ab}=\frac12\operatorname{Re}\operatorname{Tr}(D_aD_b),\qquad a,b\in\{x,y\}.
$$

For real $a,b,c,\Omega$, the associated algebraic proxy notation is

$$
g=\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad
\widehat Q=\begin{pmatrix}a&b+i\Omega/2\\b-i\Omega/2&c\end{pmatrix}.
\tag{R.1}
$$

The proxy is Hermitian. It is not identified with the generally non-Hermitian complex tensor $\mathcal Q$ introduced below.

## R.2 Bilinear reciprocity and the exact one-partner tangent

**Definition R.1 (complex-bilinear symmetry).** Let $B=B^T$ be invertible. A matrix $X$ is $B$-symmetric when

$$
X^TB=BX.
$$

Equivalently, $BX$ is complex symmetric. This is bilinear symmetry, not self-adjointness for a sesquilinear inner product.

**Standing hypotheses R.2 (a normalized two-state summand).** The matrices $H,V_1,V_2$ are $B$-symmetric. Two distinct simple eigenvalues $\lambda_m,\lambda_n$ of $H$ have right eigenvectors $R_m,R_n$ satisfying

$$
HR_j=\lambda_jR_j,\qquad R_j^TBR_j=1.
$$

Non-isotropy of these eigenvectors is therefore part of the hypothesis. Put $\ell_j=BR_j$ and $\Delta=\lambda_m-\lambda_n\ne0$. For the exact resolvent calculation, the state space is $\operatorname{span}\{R_m,R_n\}$ and $H=\lambda_mP_m+\lambda_nP_n$, where

$$
P_j=R_j\ell_j^T,\qquad E=R_m\ell_n^T,\qquad F=R_n\ell_m^T.
$$

In a larger system, the same calculation is understood as the selected $(m,n)$ cross-resolvent summand only; no sum over other partners is implicit.

A positively oriented contour $\Gamma$ encloses $\lambda_m$ and excludes $\lambda_n$. For $R_z=(zI-H)^{-1}$, define

$$
D_a=\frac1{2\pi i}\oint_\Gamma R_zV_aR_z\,dz.
$$

**Lemma R.3 (left eigenvectors and transition algebra).** Under Standing hypotheses R.2,

$$
\ell_j^TH=\lambda_j\ell_j^T,\qquad
\ell_m^TR_n=\ell_n^TR_m=0,
$$

and

$$
P_j^2=P_j,\quad P_mP_n=P_nP_m=0,\quad \operatorname{Tr}P_j=1,
$$

$$
E^2=F^2=0,\qquad EF=P_m,\qquad FE=P_n.
$$

**Proof.** Bilinear symmetry gives

$$
\ell_j^TH=R_j^TBH=R_j^TH^TB
=\lambda_jR_j^TB=\lambda_j\ell_j^T.
$$

Evaluating $\ell_m^THR_n$ in the two possible orders gives
$\lambda_n\ell_m^TR_n=\lambda_m\ell_m^TR_n$, hence $\ell_m^TR_n=0$; interchange $m,n$ for the other pairing. All remaining identities follow by expanding the rank-one products and using $\ell_j^TR_j=1$. $\square$

**Lemma R.4 (two-state resolvent and scalar contour integrals).** On the two-state space,

$$
I=P_m+P_n,\qquad
R_z=\frac{P_m}{z-\lambda_m}+\frac{P_n}{z-\lambda_n}.
\tag{R.2}
$$

Moreover,

$$
\frac1{2\pi i}\oint_\Gamma\frac{dz}{z-\lambda_m}=1,
\qquad
\frac1{2\pi i}\oint_\Gamma\frac{dz}{z-\lambda_n}=0,
\qquad
\oint_\Gamma\frac{dz}{(z-\lambda_j)^2}=0.
\tag{R.3}
$$

**Proof.** Lemma R.3 and $H=\lambda_mP_m+\lambda_nP_n$ give (R.2) by direct multiplication. For the first scalar integral, deform $\Gamma$ without crossing $\lambda_m$ to a positively oriented circle about $\lambda_m$ and parametrize it. In the second, the integrand has a local primitive throughout the enclosed region. In the third, $-(z-\lambda_j)^{-1}$ is a primitive on the contour, so the integral around a closed contour vanishes. $\square$

**Theorem R.5 (normalized reciprocity and the exact tangent).** For each $a\in\{1,2\}$,

$$
\ell_m^TV_aR_n=\ell_n^TV_aR_m=:M_a.
$$

With $u_a=M_a/\Delta$,

$$
D_a=u_a(E+F).
\tag{R.4}
$$

**Proof.** Since $BV_a$ is complex symmetric and transposition preserves a scalar,

$$
\ell_m^TV_aR_n=R_m^TBV_aR_n
=R_n^T(BV_a)^TR_m
=\ell_n^TV_aR_m.
$$

For the tangent, differentiation of $A(t)^{-1}$, where $A(t)=zI-H-tV_a$, follows from

$$
A(t)^{-1}-A(0)^{-1}=tA(t)^{-1}V_aA(0)^{-1}.
$$

Thus the directional resolvent derivative is $R_zV_aR_z$. Insert (R.2). Terms with two equal spectral projectors contain $(z-\lambda_j)^{-2}$ and integrate to zero. The remaining term is

$$
\frac{P_mV_aP_n+P_nV_aP_m}{(z-\lambda_m)(z-\lambda_n)}.
$$

Using

$$
\frac1{(z-\lambda_m)(z-\lambda_n)}
=\frac1\Delta\left(\frac1{z-\lambda_m}-\frac1{z-\lambda_n}\right)
$$

and (R.3), its contour integral is
$(P_mV_aP_n+P_nV_aP_m)/\Delta$. Finally,

$$
P_mV_aP_n=M_aE,\qquad P_nV_aP_m=M_aF,
$$

where the second coefficient uses the reciprocity identity just proved. $\square$

**Definition R.6 (one-partner round-trip forms).** For $a,b\in\{1,2\}$, put

$$
\mathcal Q_{ab}=\operatorname{Tr}(P_mD_aD_b),\qquad
g_{ab}=\frac12\operatorname{Re}\operatorname{Tr}(D_aD_b).
$$

The real part and the factor $1/2$ are part of the definition.

**Theorem R.7 (complex rank one and the real determinant).** The forms in Definition R.6 satisfy

$$
\mathcal Q_{ab}=u_au_b,\qquad g_{ab}=\operatorname{Re}(u_au_b).
\tag{R.5}
$$

Consequently $\mathcal Q=uu^T$, $\det\mathcal Q=0$, and, writing $u_a=x_a+iy_a$ with real $x_a,y_a$,

$$
g=xx^T-yy^T,
$$

$$
\boxed{\ \det g=-(x_1y_2-y_1x_2)^2
=-\big[\operatorname{Im}(\overline{u_1}u_2)\big]^2\le0.\ }
\tag{R.6}
$$

If $\operatorname{Im}(\overline{u_1}u_2)\ne0$, then $g$ has inertia $(1,1)$. If it vanishes, $g$ has rank at most one and may be zero.

**Proof.** From (R.4) and Lemma R.3,

$$
D_aD_b=u_au_b(E+F)^2=u_au_b(EF+FE)
=u_au_b(P_m+P_n).
$$

Hence $\operatorname{Tr}(D_aD_b)=2u_au_b$ and
$P_mD_aD_b=u_au_bP_m$, whose trace is $u_au_b$. This proves (R.5). Expanding the real part gives $g=xx^T-yy^T$, and direct expansion gives

$$
\begin{aligned}
\det g
&=(x_1^2-y_1^2)(x_2^2-y_2^2)-(x_1x_2-y_1y_2)^2\\
&=-x_1^2y_2^2+2x_1x_2y_1y_2-y_1^2x_2^2\\
&=-(x_1y_2-y_1x_2)^2.
\end{aligned}
$$

Also $\overline{u_1}u_2=(x_1x_2+y_1y_2)+i(x_1y_2-y_1x_2)$.

For the inertia assertion, write $q(X,Y)=aX^2+2bXY+cY^2$. If $a\ne0$,

$$
q=a\left(X+\frac{bY}{a}\right)^2+\frac{\det g}{a}Y^2.
$$

When $\det g<0$, the two coefficients have opposite signs. The case $c\ne0$ follows by interchanging coordinates. If $a=c=0$ and $\det g<0$, then $b\ne0$ and $q=2bXY$ takes opposite signs at $(1,1)$ and $(1,-1)$. Thus the form is nondegenerate with inertia $(1,1)$. If the determinant is zero, real linear dependence of $x$ and $y$ makes $xx^T-yy^T$ have rank at most one. $\square$

**Corollary R.8 (the extra phase-alignment hypothesis).** If, in addition,

$$
u_a=e^{i\theta}r_a,\qquad r_a\in\mathbb R,\qquad a=1,2,
$$

then

$$
g=\cos(2\theta)\,rr^T,\qquad \det g=0.
$$

Real amplitudes give $g=rr^T$; common phase $\pi/2$ gives $g=-rr^T$; common phase $\pi/4$ gives $g=0$.

**Proof.** Substitute into (R.5) and use $\operatorname{Re}e^{2i\theta}=\cos2\theta$. $\square$

**Counterexample R.9 (the unqualified claim $\det g\equiv0$ is false).** Take

$$
B=I,\qquad H=\operatorname{diag}(1,0),\qquad R_m=e_1,\qquad R_n=e_2,
$$

$$
V_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
V_2=\begin{pmatrix}0&i\\i&0\end{pmatrix}.
$$

All are complex symmetric, the eigenvectors satisfy the required normalization, and $\Delta=1$. Here $u_1=1$, $u_2=i$, so

$$
\mathcal Q=\begin{pmatrix}1&i\\i&-1\end{pmatrix},
\qquad \det\mathcal Q=0,
\qquad
g=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad \det g=-1.
$$

Thus the complex tensor is identically rank one, but the real trace form is not. Theorem R.7 is also limited to one transition: a sum of two independent real rank-one terms can have positive determinant, so no unrestricted partner-sum extension is claimed.

## R.3 Proxy positivity and exact nesting

**Theorem R.10 (Hermitian two-by-two positivity).** For the matrices in (R.1), put $\delta=\det g=ac-b^2$. Then

$$
\det\widehat Q=\delta-\frac{\Omega^2}{4}
$$

and

$$
\boxed{\ \widehat Q\succeq0
\iff a\ge0,\quad c\ge0,\quad 4\delta\ge\Omega^2.\ }
\tag{R.7}
$$

**Proof.** The determinant identity is direct expansion. Put $q=b+i\Omega/2$, so $|q|^2=b^2+\Omega^2/4$. If $a>0$, then for every $v\in\mathbb C^2$,

$$
v^\dagger\widehat Qv
=a\left|v_1+\frac{q}{a}v_2\right|^2
+\left(c-\frac{|q|^2}{a}\right)|v_2|^2.
$$

Positivity is therefore equivalent to $c-|q|^2/a\ge0$, namely $\det\widehat Q\ge0$; necessity follows by choosing $v_1=-qv_2/a$. This condition also forces $c\ge0$.

If $a=0$, positivity forces $q=0$. Otherwise choose $v_2=1$ and $v_1=-tq/|q|$ with real $t$, obtaining $v^\dagger\widehat Qv=-2t|q|+c$, which is negative for large $t$. When $a=q=0$, positivity is exactly $c\ge0$. Combining the cases gives (R.7). $\square$

**Theorem R.11 (strict nesting, including the zero-curvature qualification).** On all real triples $(g,\Omega)$ in (R.1), define

$$
\mathscr P=\{\widehat Q\succeq0\},\qquad
\mathscr L=\{4\det g\ge\Omega^2\},\qquad
\mathscr D=\{\det g\ge0\}.
$$

Then

$$
\mathscr P\subsetneq\mathscr L\subsetneq\mathscr D.
$$

More precisely:

1. $\mathscr L\subseteq\mathscr D$ because $\Omega^2\ge0$. For each fixed $\Omega\ne0$ the inclusion is strict; for example, $g=0$ belongs to $\mathscr D$ but not to $\mathscr L$.
2. On $4\det g=\Omega^2$ with $\Omega\ne0$, one has $\det g=\Omega^2/4>0$. The proxy boundary is then strictly inside $\det g>0$, not on $\det g=0$.
3. If $\Omega=0$ is fixed, then $\mathscr L=\mathscr D$. Strict nesting of these two determinant conditions is therefore not uniform at zero curvature.
4. $\mathscr P$ is strictly smaller than $\mathscr L$: $g=\operatorname{diag}(0,-1)$ and $\Omega=0$ satisfy $4\det g=\Omega^2$ but violate the diagonal condition in (R.7).

**Proof.** Every assertion follows from Theorem R.10 and the displayed examples. $\square$

**Corollary R.12 (the reciprocal one-partner sector).** In the setting of Theorem R.7, put $\eta=\operatorname{Im}(\overline{u_1}u_2)$. Then

$$
\det g\ge0\iff\eta=0,
$$

whereas

$$
4\det g\ge\Omega^2
\iff -4\eta^2\ge\Omega^2
\iff \eta=0\ \text{and}\ \Omega=0.
$$

The proxy can be positive semidefinite only when these two conditions hold and the diagonal entries of $g$ are nonnegative. In particular, determinant inequalities alone never supply a positivity test.

## R.4 The explicit moving wall

**Definition R.13 (chart and generator).** Let $U=(-1/4,1/4)^2$ and put

$$
z=x+iy,\qquad w=x+iy^2,\qquad a=1+zw,
$$

$$
P=\frac1a\begin{pmatrix}1&w\\z&zw\end{pmatrix},
\qquad Q=I-P.
$$

These are complex idempotents, not assumed orthogonal. Define

$$
\lambda=2+\frac{y}{10},\qquad \mu=5+\frac{y}{5},
\qquad H=\lambda P+\mu Q.
$$

“No exceptional degeneracy” will mean that $H$ is diagonalizable with two distinct eigenvalues; this explicitly excludes both coalescence and defectiveness.

**Definition R.14 (fixed-contour records).** Let $\Gamma$ be the positively oriented circle $\gamma(\theta)=2+\tfrac12e^{i\theta}$, $0\le\theta\le2\pi$. Define

$$
P_\Gamma(H)=\frac1{2\pi i}\oint_\Gamma(\zeta I-H)^{-1}\,d\zeta,
$$

$$
N=\frac1{2\pi i}\oint_\Gamma
\operatorname{Tr}(\zeta I-H)^{-1}\,d\zeta,
$$

$$
Z=\frac1{2\pi i}\oint_\Gamma\operatorname{Log}\zeta\,
\operatorname{Tr}(\zeta I-H)^{-1}\,d\zeta,
$$

where $\operatorname{Log}$ is the principal logarithm on the open right half-plane.

**Lemma R.15 (regularity and idempotency of the chart).** Throughout $U$, $a\ne0$, and $P,Q$ are complementary analytic rank-one idempotents.

**Proof.** The parameter bounds give $|z|<1/2$, $|w|<1/4+1/16=5/16$, and hence $|zw|<5/32<1$. Thus $a\ne0$. Put $u=(1,z)^T$, $v=(1,w)^T$, and $M=uv^T$. Since $v^Tu=a$, one has $M^2=aM$, so $P=M/a$ satisfies $P^2=P$. Moreover $\operatorname{Tr}P=(1+zw)/a=1$, and $P$ has rank one because $M\ne0$ is a column-row product. Finally $Q^2=Q$, $PQ=QP=0$, $P+Q=I$, and $\operatorname{Tr}Q=1$. $\square$

On $y=0$, $P(x,0)$ is Hermitian. On $x=0$,

$$
P(0,y)=\frac1{1-y^3}
\begin{pmatrix}1&iy^2\\iy&-y^3\end{pmatrix}.
\tag{R.8}
$$

For $0<|y|<1/4$ this is generally not Hermitian. The signature change below is therefore an oblique-idempotent phenomenon, not a calculation on an orthogonal-projector tangent slice.

**Lemma R.16 (parametric tangent traces).** Treating $z,w$ as independent variables in the differentiation calculation,

$$
P_z=\frac{A}{a^2},\qquad P_w=\frac{B}{a^2},
$$

where

$$
A=\begin{pmatrix}-w&-w^2\\1&w\end{pmatrix},
\qquad
B=\begin{pmatrix}-z&1\\-z^2&z\end{pmatrix}.
$$

These matrices satisfy

$$
A^2=B^2=0,\qquad \operatorname{Tr}(AB)=\operatorname{Tr}(BA)=a^2,
$$

and hence

$$
\operatorname{Tr}(P_z^2)=\operatorname{Tr}(P_w^2)=0,
\qquad
\operatorname{Tr}(P_zP_w)=\operatorname{Tr}(P_wP_z)=a^{-2}.
\tag{R.9}
$$

**Proof.** Direct differentiation gives $A,B$. Direct multiplication gives $A^2=B^2=0$. The diagonal entries of $AB$ are $zw+z^2w^2$ and $1+zw$, whose sum is $a^2$. Trace cyclicity completes the proof. $\square$

**Theorem R.17 (the wall and its nonzero null tangent).** On $x=0$,

$$
\boxed{\ g(0,y)=\frac1{(1-y^3)^2}
\begin{pmatrix}1&0\\0&-2y\end{pmatrix},\qquad
\det g(0,y)=\frac{-2y}{(1-y^3)^4}.\ }
\tag{R.10}
$$

Thus $g$ is positive definite for $y<0$, rank-one positive semidefinite for $y=0$, and indefinite of signature $(1,1)$ for $y>0$. The determinant vanishes on this segment only at $y=0$, and $\partial_y\det g(0,0)=-2$. At the wall,

$$
D_y(0,0)=\begin{pmatrix}0&0\\i&0\end{pmatrix}\ne0,
\qquad D_y(0,0)^2=0.
$$

**Proof.** For a real tangent vector $\xi$, put
$\zeta_\xi=\xi_x+i\xi_y$ and $\omega_\xi=\xi_x+2iy\xi_y$. Its directional derivative is $D_\xi P=P_z\zeta_\xi+P_w\omega_\xi$. By (R.9),

$$
\frac12\operatorname{Tr}(D_\xi P\,D_\eta P)
=\frac{\zeta_\xi\omega_\eta+\omega_\xi\zeta_\eta}{2a^2}.
\tag{R.11}
$$

For coordinate vectors, $(\zeta_x,\omega_x)=(1,1)$ and $(\zeta_y,\omega_y)=(i,2iy)$. On $x=0$, $a=1-y^3$ is real and positive. Substitution into (R.11), followed by the real part in the definition of $g$, gives (R.10). The signature and transversality statements follow immediately. At $z=w=0$, $P_z=A=E_{21}$ and $\partial_yw=0$, so $D_y=iE_{21}$. Its square is zero although it is nonzero. $\square$

**Theorem R.18 (no exceptional point in the chart).** For every $(x,y)\in U$, $H$ has simple real spectrum $\{\lambda,\mu\}$, is diagonalizable, and has spectral projectors $P,Q$. Its resolvent is

$$
(\zeta I-H)^{-1}=\frac{P}{\zeta-\lambda}+\frac{Q}{\zeta-\mu}
\tag{R.12}
$$

for $\zeta\notin\{\lambda,\mu\}$. In particular, no exceptional degeneracy occurs on either side of the wall or at it.

**Proof.** The complementary ranges of $P,Q$ are one-dimensional and span $\mathbb C^2$. The generator $H$ acts on them by $\lambda,\mu$, and

$$
\mu-\lambda=3+\frac{y}{10}>3-\frac1{40}>0.
$$

Direct multiplication using the idempotent algebra proves (R.12), which also excludes every other eigenvalue. The two ranges are therefore one-dimensional eigenspaces, and both eigenvalues have algebraic multiplicity one. $\square$

**Lemma R.19 (the circular contour integrals, evaluated directly).** If $a_0>0$, $|a_0-2|<1/2$, and $b>0$, $|b-2|>1/2$, then

$$
\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta-a_0}=1,
\qquad
\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta-b}=0,
\tag{R.13}
$$

$$
\frac1{2\pi i}\oint_\Gamma\frac{\operatorname{Log}\zeta}{\zeta-a_0}\,d\zeta
=\log a_0,
\qquad
\frac1{2\pi i}\oint_\Gamma\frac{\operatorname{Log}\zeta}{\zeta-b}\,d\zeta=0.
\tag{R.14}
$$

Also $(2\pi i)^{-1}\oint_\Gamma\zeta^{-1}\,d\zeta=0$.

**Proof.** Put $r=1/2$ and $\zeta=2+re^{i\theta}$. Every series below converges uniformly because its geometric ratio is strictly less than one, so termwise integration is justified by the geometric-tail bound.

For $t=a_0-2$,

$$
\frac{d\zeta}{\zeta-a_0}
=\frac{i\,d\theta}{1-(t/r)e^{-i\theta}}
=i\sum_{n=0}^\infty(t/r)^ne^{-in\theta}\,d\theta.
$$

Only $n=0$ survives integration, giving $2\pi i$. For $s=b-2$,

$$
\frac{d\zeta}{\zeta-b}
=-\frac{ir}{s}\sum_{n=0}^\infty(r/s)^ne^{i(n+1)\theta}\,d\theta,
$$

whose integral is zero because every term has strictly positive Fourier frequency. The same calculation with $b=0$ and $s=-2$ applies to the pole at $0$, proving (R.13) and the final claim.

On $\Gamma$,

$$
\operatorname{Log}\zeta
=\log2+\sum_{m=1}^{\infty}\frac{(-1)^{m+1}}m
\left(\frac{r}{2}\right)^me^{im\theta}.
\tag{R.15}
$$

This follows by integrating the geometric series for $u/(1+u)$; here $r/2=1/4$. For the outside pole $b$, the Fourier expansion of $d\zeta/(\zeta-b)$ contains only strictly positive frequencies. Multiplication by (R.15), which contains only nonnegative frequencies, leaves no zero frequency. This proves the second equality in (R.14).

Let $B(a_0)$ denote the left side of the first equality in (R.14). At $a_0=2$, $d\zeta/(\zeta-2)=i\,d\theta$, and (R.15) gives $B(2)=\log2$. Compactness of the $\theta$-interval justifies differentiation under the integral. Closed-contour integration by parts gives

$$
\begin{aligned}
B'(a_0)
&=\frac1{2\pi i}\oint_\Gamma
\frac{\operatorname{Log}\zeta}{(\zeta-a_0)^2}\,d\zeta\\
&=\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta(\zeta-a_0)}\\
&=\frac1{a_0}\frac1{2\pi i}\oint_\Gamma
\left(\frac1{\zeta-a_0}-\frac1\zeta\right)d\zeta
=\frac1{a_0}.
\end{aligned}
$$

Integrating along the real segment from $2$ to $a_0$ yields $B(a_0)=\log a_0$. $\square$

**Theorem R.20 (exact count and trace-log across the wall).** For every $(x,y)\in U$, $\Gamma$ encloses $\lambda$ with winding number one, excludes $\mu$, and lies with its interior in the right half-plane. Exactly,

$$
\boxed{\ P_\Gamma(H)=P,\qquad N=1,\qquad
Z=\log\lambda=\log\left(2+\frac{y}{10}\right).\ }
\tag{R.16}
$$

Along $x=0$, the three regimes are

| location | real trace form | count | trace-log |
|---|---|---:|---|
| $y<0$ | positive definite, $\det g>0$ | $1$ | $\log(79/40)<Z<\log2$ |
| $y=0$ | rank-one positive semidefinite, $\det g=0$ | $1$ | $Z=\log2$ |
| $y>0$ | indefinite of signature $(1,1)$ | $1$ | $\log2<Z<\log(81/40)$ |

Both $P$ and $Z$ change through the wall, while $N$ stays one and the spectral gap stays open.

**Proof.** First,

$$
|\lambda-2|=\frac{|y|}{10}<\frac1{40}<\frac12,
\qquad
|\mu-2|=\left|3+\frac{y}{5}\right|>\frac{59}{20}>\frac12,
$$

and $\operatorname{Re}\gamma(\theta)\ge3/2$. Lemma R.19 therefore applies with $a_0=\lambda$ and $b=\mu$. Taking traces in (R.12), with $\operatorname{Tr}P=\operatorname{Tr}Q=1$, gives

$$
\operatorname{Tr}(\zeta I-H)^{-1}
=\frac1{\zeta-\lambda}+\frac1{\zeta-\mu}.
$$

Substitution into Definition R.14 and use of (R.13)–(R.14) prove (R.16). The table follows from Theorem R.17 and $-1/40<y/10<1/40$.

Equation (R.8) shows genuine projector motion: its $(2,1)$ entry is $iy/(1-y^3)$, nonzero for $y\ne0$. The record also moves because

$$
Z(y)-Z(0)=\log\left(1+\frac{y}{20}\right),
\qquad \frac{dZ}{dy}=\frac1{10\lambda}>0.
$$

Theorem R.18 independently proves the persistent gap. $\square$

**Proposition R.21 (finite-step excess and a distinct proxy boundary).** Fix $(0,y)$ and a displacement $(0,y+h)$ that both lie in $U$. Direct substitution into Definition R.13 gives

$$
\boxed{\ \operatorname{Re}\operatorname{Tr}
\big(P(0,y)P(0,y+h)\big)-1
=\frac{h^2(2y+h)}{(1-y^3)\big(1-(y+h)^3\big)}.\ }
\tag{R.17}
$$

Its sign is the sign of $2y+h$. At $y=0$ it is $h^3/(1-h^3)$. At $y=-1/10$, $h=1/4$, it is exactly $25000/7980973>0$, although the local form at $y=-1/10$ is positive definite.

If, in addition,

$$
\omega=\operatorname{Re}\{-i\operatorname{Tr}(P[D_x,D_y])\},
$$

then direct differentiation gives

$$
\omega(0,y)=\frac{1-2y}{(1-y^3)^2},
$$

and, with $\Omega=\omega$ in (R.1),

$$
\det\widehat Q(0,y)
=-\frac{(1+2y)^2}{4(1-y^3)^4}<0.
\tag{R.18}
$$

**Proof.** For (R.17), form the two matrices in (R.8), with $y$ and $y+h$, multiply them, and take the trace; cancellation gives the displayed numerator and denominator. The exact sample value follows by substitution. For (R.18), use $D_x=P_z+P_w$ and $D_y=i(P_z+2yP_w)$, expand $[D_x,D_y]$, multiply by $P$, and take the trace. Equation (R.10) and $\det\widehat Q=\det g-\omega^2/4$ then give the stated expression. $\square$

Thus local positivity does not imply a global finite-step cap, and the proxy boundary is distinct from $\det g=0$.

## R.5 Selected trace-log response to a source insertion

**Definition R.22 (admissible logarithmic contour).** Let $K\in M_n(\mathbb C)$ be invertible. A positively oriented, piecewise-$C^1$, simple closed contour $C$ with bounded interior $\Omega$ is admissible when no eigenvalue lies on $C$, the selected set is $J=\sigma(K)\cap\Omega$, every unselected eigenvalue lies outside $\overline\Omega$, and there are an open set $U_C\supset\overline\Omega$ and a holomorphic function $\ell$ on $U_C$ satisfying

$$
\exp\ell(z)=z,\qquad \ell'(z)=z^{-1}.
$$

In particular, $0\notin U_C$. Write $\log z=\ell(z)$ on $U_C$. For $z\in C$, put $R_z=(zI-K)^{-1}$ and define

$$
P_C=\frac1{2\pi i}\oint_C R_z\,dz,
\qquad
Z_C(K)=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}R_z\,dz.
$$

For fixed $B$, the source family is $K+tB$. For $b\in\mathbb C^n$, the rank-one response is

$$
q_C(b)=\left.\frac{d}{dt}Z_C(K+tbb^\dagger)\right|_{t=0}.
$$

The word “response” means a derivative in source strength, not in spatial position.

The contour calculations below use only closed-contour integration by parts and rational resolvent integration. Integration by parts follows by parametrizing each $C^1$ piece and cancelling endpoint terms. Partial fractions reduce rational entries to polynomials and powers $(z-a)^{-m}$. Polynomial terms and terms with $m\ge2$ have explicit primitives and integrate to zero. For $m=1$, deformation through a pole-free region to a small circle, followed by $\gamma(\theta)=a+re^{i\theta}$, gives $2\pi i$ for an enclosed pole and zero for an excluded pole. The deformation step is obtained by subdividing a pole-free homotopy into small polygonal cells; complex differentiability makes the cell integrals cancel on shared edges. These are the only general contour facts used. The explicit circle in Lemma R.19 was evaluated without them.

**Lemma R.23 (uniform resolvent expansion).** Fix $B$ and put $R_t(z)=(zI-K-tB)^{-1}$. There are $\delta,C_0>0$ such that, for $|t|<\delta$ and all $z\in C$, $R_t(z)$ exists and

$$
R_t(z)=R_z+tR_zBR_z+t^2E_t(z),
\qquad \|E_t(z)\|\le C_0.
\tag{R.19}
$$

**Proof.** The compact contour contains no eigenvalue of $K$, so $M=\max_{z\in C}\|R_z\|$ is finite. From

$$
zI-K-tB=(zI-K)(I-tR_zB)
$$

and the geometric series for $|t|M\|B\|<1$,

$$
R_t(z)=(I-tR_zB)^{-1}R_z
=R_z+tR_zBR_z+\sum_{m\ge2}t^m(R_zB)^mR_z.
$$

The last series has a uniform quadratic bound. $\square$

**Lemma R.24 (two resolvent identities).** Under Definition R.22,

$$
\frac1{2\pi i}\oint_C z^{-1}R_z\,dz=P_CK^{-1}.
\tag{R.20}
$$

Furthermore $P_C$ is an idempotent commuting with $K$. If $A=P_CK^{-1}$, then

$$
\operatorname{Ran}A=\operatorname{Ran}P_C,
\qquad \ker A=\ker P_C.
\tag{R.21}
$$

**Proof.** From $R_z(zI-K)=I$ comes $R_zK=zR_z-I$. Right multiplication by $K^{-1}$ gives

$$
z^{-1}R_z=R_zK^{-1}-z^{-1}K^{-1}.
$$

Since $z^{-1}=\ell'(z)$ on $U_C$, its integral around the closed contour is zero. Integration proves (R.20).

For commutation, $KR_z=R_zK=zR_z-I$; integrating gives $KP_C=P_CK$. For idempotency, choose a second admissible contour $C'$ surrounding $C$ without enclosing any additional eigenvalue. The resolvent identity gives

$$
R_zR_w=\frac{R_z-R_w}{w-z}.
$$

In the resulting double integral, evaluate the $R_z$ term by integrating first over $w\in C'$ and the $R_w$ term by integrating first over $z\in C$. The former gives $P_C$ because $z$ is inside $C'$; the latter vanishes because $w$ is outside $C$. Hence $P_C^2=P_C$. Both $C,C'$ can be replaced by collections of sufficiently small circles around the same selected eigenvalues if desired; the same scalar evaluations apply.

Since $K^{-1}$ also commutes with $P_C$, $A=P_CK^{-1}=K^{-1}P_C$. The inclusion $\operatorname{Ran}A\subseteq\operatorname{Ran}P_C$ is immediate. Conversely, if $y=P_Cy$, then $A(Ky)=P_Cy=y$. Also $P_C=KA$, so $Ax=0$ implies $P_Cx=0$; conversely $P_Cx=0$ implies $Ax=K^{-1}P_Cx=0$. This proves (R.21). $\square$

**Theorem R.25 (complete selected first response).** For every fixed $B\in M_n(\mathbb C)$,

$$
\boxed{\ \left.\frac{d}{dt}Z_C(K+tB)\right|_{t=0}
=\operatorname{Tr}(P_CK^{-1}B).\ }
\tag{R.22}
$$

In particular,

$$
q_C(b)=b^\dagger P_CK^{-1}b.
\tag{R.23}
$$

No diagonalizability hypothesis is needed, and degeneracies or Jordan blocks inside the selected cluster cause no exception.

**Proof.** Lemma R.23 keeps $C$ pole-free for $K+tB$ for sufficiently small $t$ and justifies differentiation under the contour integral. At $t=0$,

$$
\begin{aligned}
\left.\frac{d}{dt}Z_C(K+tB)\right|_{t=0}
&=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(R_zBR_z)\,dz\\
&=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(BR_z^2)\,dz.
\end{aligned}
$$

Since $\partial_zR_z=-R_z^2$, closed-contour integration by parts gives

$$
-\frac1{2\pi i}\oint_C\log z\,\partial_z\operatorname{Tr}(BR_z)\,dz
=\frac1{2\pi i}\oint_Cz^{-1}\operatorname{Tr}(BR_z)\,dz.
$$

Lemma R.24 and trace cyclicity now give (R.22). For $B=bb^\dagger$, $\operatorname{Tr}(Abb^\dagger)=b^\dagger Ab$, which proves (R.23). The argument differentiates no eigenvector and uses no eigenbasis. $\square$

**Proposition R.26 (full-spectrum specialization and determinant check).** If $C$ selects the whole spectrum, then $P_C=I$ and

$$
\left.\frac{d}{dt}Z_C(K+tB)\right|_{t=0}
=\operatorname{Tr}(K^{-1}B).
\tag{R.24}
$$

This agrees with the derivative of the locally smooth branch of $\log\det(K+tB)$.

**Proof.** Deform $C$, avoiding the finite spectrum, to a circle $|z|=\rho$ with $\rho>\|K\|$. On that circle,

$$
R_z=z^{-1}(I-z^{-1}K)^{-1}
=\sum_{m=0}^{\infty}K^mz^{-m-1}
$$

uniformly. Direct parametrization leaves only $m=0$, so $P_C=I$. Independently,

$$
\det(K+tB)=\det K\,\det(I+tK^{-1}B).
$$

In the permutation expansion of $\det(I+tX)$, every term other than the identity term has at least two factors of $t$: no permutation moves exactly one point. Therefore

$$
\det(I+tX)=1+t\operatorname{Tr}X+O(t^2).
$$

Taking the local logarithmic derivative with $X=K^{-1}B$ proves the determinant form of (R.24). $\square$

**Proposition R.26A (geometry, selected records and scale).** Let $P(q)$ be a rank-$k$ idempotent, $Q=I-P$, and let $K(q)=\lambda(q)P(q)+\mu(q)Q(q)$ have separated branches. For a contour selecting only $\lambda$ with an analytic logarithm,
$$
P_C=P,\qquad N_C=k,\qquad Z_C=k\log\lambda.
$$
The tangent form $g^P$ depends only on $P(q)$. Thus fixing $P$ and varying $\lambda$, or fixing $\lambda$ and varying $P$, shows that geometry and selected records do not determine one another.

With $\alpha>0$, use the scaled contour $\alpha C$ and the transported logarithm branch
$$
\ell_\alpha(z)=\ell(z/\alpha)+\log\alpha,
\qquad z\in\alpha U_C,
$$
not an independently chosen branch. Then $Z_{\alpha C}(\alpha K)=k(\log\lambda+\log\alpha)$. If $K(q)$ is also invertible, so that Theorem R.25 applies, a fixed insertion $B$ obeys
$$
dZ_{\alpha C}(\alpha K+tB)\big|_{t=0}
=\alpha^{-1}dZ_C(K+tB)\big|_{t=0}.
$$

*Proof.* The exact resolvent is $R_z=P/(z-\lambda)+Q/(z-\mu)$, and $\operatorname{Tr}P=k$; the contour evaluations give the first three records. Scaling leaves $P$ and its tangent geometry unchanged. With $w=z/\alpha$,
$$
(\alpha wI-\alpha K)^{-1}d(\alpha w)=(wI-K)^{-1}dw,
\qquad \ell_\alpha(\alpha w)=\ell(w)+\log\alpha.
$$
Thus contour substitution gives $P_{\alpha C}(\alpha K)=P_C(K)$ and
$$
Z_{\alpha C}(\alpha K)=Z_C(K)+(\log\alpha)\operatorname{Tr}P_C
=Z_C(K)+k\log\alpha.
$$
Under the additional invertibility hypothesis, $(\alpha K)^{-1}=\alpha^{-1}K^{-1}$ and Theorem R.25 give the final identity. Projector geometry alone supplies no physical energy or acceleration scale. $\square$

## R.6 Positive self-adjoint selection and source tomography

**Lemma R.27 (finite Hermitian spectral resolution).** If $K=K^\dagger$, there are distinct real $\lambda$ and orthogonal projectors $P_\lambda$ such that

$$
P_\lambda^2=P_\lambda=P_\lambda^\dagger,
\qquad P_\lambda P_\mu=0\quad(\lambda\ne\mu),
$$

$$
I=\sum_\lambda P_\lambda,
\qquad K=\sum_\lambda\lambda P_\lambda.
\tag{R.25}
$$

If $K>0$, every $\lambda$ is positive.

**Proof.** Identify $\mathbb C^n$ with $\mathbb R^{2n}$. The unit sphere is closed and bounded. A bounded sequence in a closed bounded cube has a convergent subsequence by repeated bisection; closedness preserves the limit. Applying this to a maximizing sequence shows that $x^\dagger Kx$ attains its maximum on the unit sphere at some $u$. Put $\mu=u^\dagger Ku$. Hermiticity gives $\overline\mu=(u^\dagger Ku)^\dagger=u^\dagger K^\dagger u=u^\dagger Ku=\mu$, so $\mu$ is real. The same argument applies at every induction step.

For any $v\perp u$, consider
$x_\varepsilon=(u+\varepsilon v)/\|u+\varepsilon v\|$. Hermiticity gives

$$
x_\varepsilon^\dagger Kx_\varepsilon
=\frac{\mu+2\varepsilon\operatorname{Re}(v^\dagger Ku)
+\varepsilon^2v^\dagger Kv}
{1+\varepsilon^2v^\dagger v}.
$$

The derivative at zero must vanish, so $\operatorname{Re}(v^\dagger Ku)=0$. Replacing $v$ by $iv$ also makes the imaginary part vanish. Hence $v^\dagger Ku=0$ for every $v\perp u$. Since $Ku-\mu u\perp u$, choosing $v=Ku-\mu u$ gives $Ku=\mu u$. Moreover $u^\perp$ is invariant: for $v\perp u$,

$$
u^\dagger Kv=(Ku)^\dagger v=\mu u^\dagger v=0.
$$

Restrict to $u^\perp$ and repeat; dimension decreases until an orthonormal eigenbasis is obtained. Summing $uu^\dagger$ over eigenvectors with the same eigenvalue gives (R.25). Positivity follows from $\lambda=u^\dagger Ku>0$ on each unit eigenvector when $K>0$. $\square$

**Lemma R.28 (selection in the Hermitian case).** Let $K=K^\dagger>0$ and let $C$ enclose exactly the subset $J$ of its spectrum. Then

$$
P_C=\sum_{\lambda\in J}P_\lambda,
\qquad
A:=P_CK^{-1}=\sum_{\lambda\in J}\lambda^{-1}P_\lambda.
\tag{R.26}
$$

**Proof.** Equation (R.25) and orthogonality give

$$
R_z=\sum_\lambda(z-\lambda)^{-1}P_\lambda.
$$

Integrate term by term and use the scalar contour evaluations in Definition R.22. The second identity follows from $K^{-1}=\sum_\lambda\lambda^{-1}P_\lambda$ and orthogonality. $\square$

**Theorem R.29 (positive response, silent probes, and finite tomography).** Under Lemma R.28,

$$
\boxed{\ q_C(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\ge0.\ }
\tag{R.27}
$$

Moreover,

$$
q_C(b)=0\iff P_Cb=0.
\tag{R.28}
$$

Thus a source supported entirely in $\ker P_C$ is silent, but $q_C$ is strictly positive on every nonzero vector in $\operatorname{Ran}P_C$.

In a known orthonormal basis $\{e_i\}$, all entries of $A$ are determined by calibrated response measurements:

$$
A_{ii}=q_C(e_i),
$$

$$
2\operatorname{Re}A_{ij}
=q_C(e_i+e_j)-q_C(e_i)-q_C(e_j),
$$

$$
-2\operatorname{Im}A_{ij}
=q_C(e_i+ie_j)-q_C(e_i)-q_C(e_j),\qquad i<j.
\tag{R.29}
$$

The orthogonal support projection of $A$ is exactly $P_C$.

**Proof.** Equations (R.23) and (R.26) give (R.27). Every coefficient $\lambda^{-1}$ is strictly positive, so the sum vanishes exactly when $P_\lambda b=0$ for every selected $\lambda$, equivalently $P_Cb=0$.

For polarization, $A=A^\dagger$. The off-diagonal contribution for $b=e_i+e_j$ is $A_{ij}+A_{ji}=2\operatorname{Re}A_{ij}$. For $b=e_i+ie_j$ it is

$$
iA_{ij}-iA_{ji}=i(A_{ij}-\overline{A_{ij}})
=-2\operatorname{Im}A_{ij}.
$$

Subtracting the diagonal terms gives (R.29). By (R.26), $A$ is zero on $\ker P_C$ and positive definite on $\operatorname{Ran}P_C$, so its support projection is $P_C$. $\square$

This tomography statement presupposes a known basis and access to calibrated insertions. The unperturbed scalar $Z_C$ alone does not determine the selected subspace.

## R.7 The general oblique obstruction and exact counterexamples

**Theorem R.30 (positive real response for every probe forces orthogonal selection).** Let $P$ be an idempotent commuting with an invertible $K$, and put $A=PK^{-1}$. In particular, this applies to $P=P_C$ from Lemma R.24. If

$$
\operatorname{Re}b^\dagger Ab\ge0
\qquad\text{for every }b\in\mathbb C^n,
\tag{R.30}
$$

then $P=P^\dagger$. Hence an oblique selected contour projector always has some probe with strictly negative real response.

**Proof.** Because $P$ commutes with $K$, the argument in Lemma R.24 gives $\operatorname{Ran}A=\operatorname{Ran}P$ and $\ker A=\ker P$. Let $H=(A+A^\dagger)/2$. Hypothesis (R.30) says $H\ge0$.

If $x\in\ker A$, then $x^\dagger Hx=0$. For every $y$ and real $t$,

$$
0\le(x+ty)^\dagger H(x+ty)
=2t\operatorname{Re}(y^\dagger Hx)+t^2y^\dagger Hy.
$$

The linear term must vanish; replacing $y$ by $iy$ removes its imaginary part as well. Therefore $Hx=0$. Since $Ax=0$, this gives $A^\dagger x=0$. Thus $\ker A\subseteq\ker A^\dagger$; equal dimensions give $\ker A=\ker A^\dagger$. Taking orthogonal complements,

$$
\operatorname{Ran}A=(\ker A^\dagger)^\perp=(\ker A)^\perp.
$$

Consequently $\operatorname{Ran}P=(\ker P)^\perp$. An idempotent whose range and kernel are orthogonal complements is the orthogonal projector onto its range. $\square$

Orthogonality is necessary but not sufficient for (R.30) when $K$ is general: the Hermitian part of the selected block of $K^{-1}$ must still be positive. Positive self-adjointness of $K$ is the clean sufficient hypothesis in Theorem R.29.

**Proposition R.31 (one positive scalar aggregate).** If the selected set $J$ is nonempty and all selected eigenvalues $\lambda_j$ are positive real, counted algebraically, then for every orthonormal basis $\{e_i\}$,

$$
\sum_iq_C(e_i)=\operatorname{Tr}(P_CK^{-1})
=\operatorname{Tr}_{\operatorname{Ran}P_C}K^{-1}
=\sum_j\lambda_j^{-1}>0.
\tag{R.31}
$$

Jordan blocks do not change this trace. Individual responses can nevertheless be negative or nonreal, so (R.31) is not a positive response measure.

**Proof.** The first equality is expansion of a trace in an orthonormal basis. The second follows by restricting to the invariant selected range. To evaluate that trace, put $\chi(z)=\det(zI-K)$ and write $\chi(z)=c\prod_a(z-\lambda_a)$, with one linear factor for each eigenvalue counted with algebraic multiplicity. The permutation expansion used in Proposition R.26 gives
$$
\operatorname{Tr}R_z=\frac{\chi'(z)}{\chi(z)}=\sum_a\frac1{z-\lambda_a}.
$$
Lemma R.24 and linearity of trace then give
$$
\begin{aligned}
\operatorname{Tr}(P_CK^{-1})
&=\frac1{2\pi i}\oint_C z^{-1}\frac{\chi'(z)}{\chi(z)}\,dz\\
&=\frac1{2\pi i}\sum_a\oint_C\frac{dz}{z(z-\lambda_a)}
=\sum_{\lambda_a\text{ selected}}\lambda_a^{-1}.
\end{aligned}
$$
The last step uses only the scalar contour evaluations in Definition R.22: a selected simple pole at $\lambda_a$ contributes $1/\lambda_a$ after summing residues at $0$ and $\lambda_a$, and an excluded pole contributes zero. No eigenvalue is zero because $K$ is invertible. Since the selected set is nonempty and every selected eigenvalue is positive real, this sum is strictly positive. Individual rank-one responses may nevertheless be negative or nonreal, so this scalar aggregate is not a positive response measure. $\square$

**Theorem R.32 (positive eigenvalues do not imply positive response).** For real $a\ne0$ and distinct $\lambda,\mu>0$, define

$$
S=\begin{pmatrix}1&a\\0&1\end{pmatrix},
\qquad
K=S\operatorname{diag}(\lambda,\mu)S^{-1}
=\begin{pmatrix}\lambda&a(\mu-\lambda)\\0&\mu\end{pmatrix}.
$$

Select only $\lambda$. Then

$$
P_C=S\operatorname{diag}(1,0)S^{-1}
=\begin{pmatrix}1&-a\\0&0\end{pmatrix},
\qquad
A=P_CK^{-1}=\frac1\lambda P_C.
$$

For a real probe $(x,y)^T$,

$$
q_C(x,y)=\frac{x^2-axy}{\lambda},
\qquad
\det\frac{A+A^T}{2}=-\frac{a^2}{4\lambda^2}<0.
\tag{R.32}
$$

Thus the real quadratic response is indefinite for every nonzero $a$, despite both eigenvalues being positive. In particular, $q_C(1,1)=(1-a)/\lambda<0$ when $a>1$.

**Proof.** Similarity transforms the resolvent and contour integral, giving the displayed $P_C$. Since $P_C$ selects the $\lambda$-eigenvalue and $K^{-1}$ acts as $\lambda^{-1}$ on its selected generalized eigenspace, $P_CK^{-1}=\lambda^{-1}P_C$. Direct expansion gives (R.32), and the negative determinant proves indefiniteness. $\square$

**Counterexample R.33 (an exact negative source response).** In Theorem R.32 take $a=3$, $\lambda=2$, $\mu=5$, and $b=(1,1)^T$. Then

$$
K=\begin{pmatrix}2&9\\0&5\end{pmatrix},
\qquad
P_C=\begin{pmatrix}1&-3\\0&0\end{pmatrix},
\qquad
P_CK^{-1}=\begin{pmatrix}1/2&-3/2\\0&0\end{pmatrix},
$$

and

$$
\boxed{q_C(b)=-1.}
$$

For an independent check, $K+tbb^T$ has characteristic polynomial

$$
x^2-(7+2t)x+10-2t.
$$

The root tending to $2$ is

$$
\lambda_-(t)=\frac{7+2t-\sqrt{9+36t+4t^2}}2,
$$

so $\lambda_-'(0)=-2$. The selected trace-log is $\log\lambda_-(t)$ near $t=0$, whose derivative is $\lambda_-'(0)/2=-1$. A sufficiently small contour around $2$ remains admissible because the other root tends to $5$.

This is a negative source susceptibility, not a negative thermodynamic energy. It does not contradict Theorem R.29 because $K$ is not self-adjoint and $P_C$ is oblique.

## R.8 Second source derivatives and the force distinction

**Theorem R.34 (selected Hessian, including the projector term).** Suppose $C$ remains admissible for $K+sB+tD$ near $(s,t)=(0,0)$. Then

$$
\boxed{\ d^2Z_C[B,D]
=\operatorname{Tr}\!\left(dP_C[D]K^{-1}B
-P_CK^{-1}DK^{-1}B\right),\ }
\tag{R.33}
$$

where

$$
dP_C[D]=\frac1{2\pi i}\oint_C R_zDR_z\,dz.
$$

For full selection, $P_C=I$ is constant and

$$
d\log\det K[B]=\operatorname{Tr}(K^{-1}B),
$$

$$
d^2\log\det K[B,D]
=-\operatorname{Tr}(K^{-1}DK^{-1}B).
\tag{R.34}
$$

If $K$ is real symmetric positive definite, $G=K^{-1}$, $E_i=e_ie_i^T$, $B=E_i$, and $D=E_j$, then

$$
\partial_sZ=G_{ii},
\qquad
\partial_s\partial_tZ=-G_{ij}G_{ji}=-G_{ij}^2.
\tag{R.35}
$$

**Proof.** Apply Theorem R.25 along the $D$-direction to the first-response formula in the $B$-direction. Differentiate the product $P_C(s,t)K(s,t)^{-1}B$: the resolvent product rule gives $\partial_DK^{-1}=-K^{-1}DK^{-1}$, while the projector derivative is the displayed resolvent integral. This yields (R.33). For full selection, $dP_C[D]=0$, and Proposition R.26 identifies $Z_C$ with $\log\det$. Substitution of $B=E_i,D=E_j$ and real symmetry gives (R.35). $\square$

**Proposition R.35 (a selected second response need not have the full-determinant sign).** Let

$$
K=\begin{pmatrix}2&1\\1&3\end{pmatrix},
\qquad
G=K^{-1}=\frac15\begin{pmatrix}3&-1\\-1&2\end{pmatrix},
$$

and $K(s,t)=K+sE_1+tE_2$. The full log-determinant mixed derivative at zero is

$$
-G_{12}^2=-\frac1{25}<0.
$$

If instead a small contour selects only the lower eigenvalue, the selected trace-log mixed derivative is

$$
\frac{\sqrt5-1}{50}>0.
$$

**Proof.** The full result is (R.35). The lower eigenvalue of $K(s,t)$ is

$$
\lambda(s,t)=\frac{5+s+t-\sqrt{(s-t-1)^2+4}}2.
$$

At zero put $r=\sqrt5$ and $\lambda_0=(5-r)/2$. Direct differentiation gives

$$
\lambda_s=\frac{r+1}{2r},\qquad
\lambda_t=\frac{r-1}{2r},\qquad
\lambda_{st}=\frac2{5r},\qquad
\lambda_s\lambda_t=\frac15.
$$

Therefore

$$
\partial_s\partial_t\log\lambda(0,0)
=\frac{\lambda_{st}}{\lambda_0}
-\frac{\lambda_s\lambda_t}{\lambda_0^2}
=\frac{2\lambda_0-r}{5r\lambda_0^2}
=\frac{r-1}{50},
$$

where $\lambda_0^2=5\lambda_0-5$ supplies the last simplification. The eigenvalues are separated at zero, so a small fixed contour selecting $\lambda_0$ remains admissible near zero. The changing projector term in (R.33) is exactly what prevents the full-determinant formula from being applied to this selected record. $\square$

**Proposition R.36 (conditional static-energy bridge).** Separately assume a real physical quadratic energy

$$
\mathcal E(\phi;J)=\frac12\phi^TK\phi-J^T\phi,
\qquad K=K^T>0,
$$

and put $G=K^{-1}$. Completing the square gives

$$
\mathcal E(\phi;J)
=\frac12(\phi-GJ)^TK(\phi-GJ)-\frac12J^TGJ.
$$

Hence $\phi_*=GJ$ is the unique minimizer and $\mathcal E_*(J)=-J^TGJ/2$. If $J=q_1e_i+q_2e_j$, the interaction term is

$$
V_{ij}=-q_1q_2G_{ij}.
$$

Only if a separate spatial model gives, for example, $G_{ij}=c/r$ exactly, and only if force is separately defined by $F_r=-\partial_rV_{ij}$, does one obtain

$$
F_r=-\frac{q_1q_2c}{r^2}.
$$

**Proof.** Expand the completed square and use $K>0$ for uniqueness. The remaining formulas are direct substitution and differentiation. $\square$

The variables in Theorems R.25 and R.34 are source strengths, not physical separations. A source Hessian is therefore a susceptibility, not an inverse-square force. Proposition R.36 uses additional physical energy, source-calibration, kernel, spatial-coordinate, and force-identification premises that are not consequences of a trace-log.

**Proposition R.37 (finite Gaussian normalization).** Let $K=K^T>0$ on $\mathbb R^n$ and put $G=K^{-1}$. Define
$$
\mathcal Z(J)=\int_{\mathbb R^n}\exp\!\left[-\frac12\phi^TK\phi+J^T\phi\right]d\phi.
$$
Then
$$
\log\mathcal Z(J)=\frac n2\log(2\pi)-\frac12\log\det K+\frac12J^TGJ.
$$

*Proof.* Completing the square and translating $y=\phi-GJ$ gives
$$
\mathcal Z(J)=e^{J^TGJ/2}\int_{\mathbb R^n}e^{-y^TKy/2}dy.
$$
Lemma R.27 supplies an orthogonal $O$ with $O^TKO=\operatorname{diag}(\kappa_a)$. Since $|\det O|=1$, the change $z=O^Ty$ factorizes the remaining integral as
$$
\prod_a\int_{\mathbb R}e^{-\kappa_az_a^2/2}dz_a
=\prod_a\sqrt{\frac{2\pi}{\kappa_a}}
=\frac{(2\pi)^{n/2}}{\sqrt{\det K}}.
$$
For completeness, $I=\int_{\mathbb R}e^{-z^2/2}dz$ satisfies $I^2=2\pi\int_0^\infty e^{-\rho^2/2}\rho\,d\rho=2\pi$ by polar coordinates; scaling gives each factor. Taking logarithms proves the formula. With $\mathcal E_*(J)=-J^TGJ/2$ from Proposition R.36, the source term is the negative eliminated energy, while the determinant term is distinct. $\square$

**Proposition R.38 (eliminated hidden block and the memory kernel).** In the ordered retained/hidden decomposition, let
$$
H=\begin{pmatrix}A&B_{\rm ur}\\B_{\rm ur}^\dagger&D\end{pmatrix},
\qquad A=A^\dagger,\quad D=D^\dagger,
$$
and stipulate the exact finite model equations
$$
i\dot x=Ax+B_{\rm ur}y,\qquad i\dot y=B_{\rm ur}^\dagger x+Dy.
$$
With $U(t)=e^{-itD}$ and $\mathcal K(t)=B_{\rm ur}e^{-itD}B_{\rm ur}^\dagger$,
$$
y(t)=U(t)y_0-i\int_0^tU(t-s)B_{\rm ur}^\dagger x(s)\,ds,
$$
$$
\dot x(t)=-iAx(t)-iB_{\rm ur}U(t)y_0-\int_0^t\mathcal K(t-s)x(s)\,ds.
$$
Moreover $\mathcal K(0)=B_{\rm ur}B_{\rm ur}^\dagger$, and with $P$ the retained-block projector and $B_{\rm cut}=B_{\rm ur}^\dagger=QHP$,
$$
\|[H,P]\|_F^2=2\operatorname{Tr}\mathcal K(0),
\qquad q(-i[H,P])=\operatorname{Tr}\mathcal K(0).
$$
The zero-time value does not determine $\mathcal K(t)$ for $t\ne0$.

*Proof.* Variation of constants in the hidden equation gives $y(t)$. Substitution into $i\dot x=Ax+B_{\rm ur}y$ gives the retained integro-differential equation and the displayed kernel. In block form,
$$
[H,P]=\begin{pmatrix}0&-B_{\rm ur}\\B_{\rm ur}^\dagger&0\end{pmatrix},
\qquad [H,P]^2=\begin{pmatrix}-B_{\rm ur}B_{\rm ur}^\dagger&0\\0&-B_{\rm ur}^\dagger B_{\rm ur}\end{pmatrix}.
$$
Finite trace cyclicity gives $\operatorname{Tr}(B_{\rm ur}B_{\rm ur}^\dagger)=\operatorname{Tr}(B_{\rm ur}^\dagger B_{\rm ur})=\operatorname{Tr}\mathcal K(0)$, which proves both sign and norm identities. The later kernel depends separately on $D$ and $B_{\rm ur}$, not only on their product at zero. $\square$

## R.9 Premises list and exact scope

### Proved in this section

1. Normalized complex-bilinear reciprocity, the exact two-state Riesz tangent, the complex rank-one identity, and $\det g=-[\operatorname{Im}(\overline{u_1}u_2)]^2\le0$.
2. The common-phase sufficient condition for $\det g=0$ and the full counterexample with $\det g=-1$.
3. The two-by-two Hermitian positivity criterion and the precise proxy nesting, including equality of the two determinant conditions when $\Omega=0$.
4. The explicit idempotent chart, exact wall and null tangent, absence of exceptional degeneracy throughout the chart, fixed-contour count $N=1$, and trace-log $Z=\log(2+y/10)$. All scalar circular-contour integrals used for this example are evaluated internally.
5. The finite-step excess and the distinct moving-wall proxy determinant.
6. The general selected first source derivative, its full-spectrum determinant specialization, the uniform resolvent expansion used to justify differentiation, and the geometry/selected-record scale corollary (Proposition R.26A).
7. The positive self-adjoint response, its exact silent subspace, and polarization tomography.
8. The general obstruction: nonnegative real rank-one response for every probe forces the selected idempotent to be orthogonal.
9. The exact oblique family and explicit negative response, the selected Hessian with $dP_C[D]$, the full log-determinant Hessian, and the exact opposite-sign second-derivative example.
10. The algebraic completion of the square for the separately assumed quadratic energy.
11. The finite Gaussian normalization (Proposition R.37) and the eliminated-hidden-block and zero-time memory identities (Proposition R.38).

### Assumptions attached to particular statements

1. **Reciprocity data:** $B=B^T$ is invertible; $H,V_1,V_2$ are $B$-symmetric; the two eigenvalues are distinct and simple; and the stated normalization $R_j^TBR_j=1$ exists. The exact tangent formula is either for the two-state model or for only the selected cross-resolvent summand.
2. **Moving-wall data:** the displayed chart, generator, parameter box, fixed circle, and principal logarithm are definitions of the example. No additional mathematical premise is used for its conclusions.
3. **Source-contour data:** $K$ is invertible, the fixed contour separates the selected spectrum as stated, a holomorphic logarithm exists on the specified neighborhood, and perturbations are small enough for the contour to remain pole-free. These are not consequences of invertibility alone.
4. **Positive response and tomography:** $K=K^\dagger>0$ is assumed for positivity. Tomography additionally assumes a known orthonormal basis and realizable calibrated probes for its operational interpretation.
5. **Physical energy interpretation:** the quadratic energy, physical inner product and units, source calibration, spatial Green kernel, meaning of $r$, and force identification in Proposition R.36 are additional assumptions. None is derived from matrix response theory.
6. **RESPONSE-IMPLEMENTATION:** realizable calibrated probes are required only for operational tomography; Proposition R.38 separately stipulates its exact retained/hidden equations and any physical memory realization. The polarization, variation-of-constants, and zero-time identities are proved independently of those realizations.

### What this section does not prove

- It does not prove $\det g\equiv0$ without phase alignment, a determinant formula for an unrestricted sum of transition partners, positivity from a determinant inequality alone, or a universal wall ordering along arbitrary paths.
- It does not prove that a metric degeneracy implies an exceptional point or a singular trace-log; the explicit example proves the opposite general implication is false. Nor does it classify every wall away from the displayed segment.
- It does not prove positive response from positive eigenvalues alone. Orthogonality is necessary for universal nonnegative real response, but for a general $K$ it is not sufficient.
- It does not prove that zero response means an empty selected cluster, that a selected second derivative has a universal sign, or that a source-strength Hessian is a spatial force.
- It does not construct an infinite-dimensional trace-class extension, a physical measuring device, an entropy, a horizon, a spacetime metric, an action, or a gravitational field equation. It also derives no conservation law, lensing law, particle dynamics, or observational prediction.

---

# Part III — Stress, scalar baselines, and logarithmic records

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

**Proposition 4.12A (determinant phase wrap).** For unitary $U,V$ on a $d$-dimensional space, $R=UVU^\dagger V^\dagger$ is unitary and $\det R=1$. If $-1$ is outside its spectrum, its principal eigenvalue arguments satisfy
$$
\frac1{2\pi}\sum_j\operatorname{Arg}\lambda_j(R)\in\mathbb Z.
$$
In the additional commutation example, suppose $d\geq3$ and $UV=e^{2\pi i/d}VU$. Then $R=e^{2\pi i/d}I$, the integer is one, and
$$
\frac{\|R-I\|_F^2}{d}=4\sin^2(\pi/d).
$$

*Proof.* A product of unitaries is unitary, and $\det R=(\det U)(\det V)(\det U)^{-1}(\det V)^{-1}=1$. If $\lambda_j=e^{i\theta_j}$ with $\theta_j\in(-\pi,\pi)$, then $e^{i\sum_j\theta_j}=\det R=1$, so the sum is an integer multiple of $2\pi$. In the example, $d\geq3$ puts $2\pi/d$ in $(0,2\pi/3]$, so the principal phase is $2\pi/d$ and the sum is $2\pi$. Finally $|e^{2\pi i/d}-1|^2=4\sin^2(\pi/d)$. The restriction is necessary: at $d=1$ the phase integer is zero, and at $d=2$ the spectrum contains $-1$, contrary to the standing premise. $\square$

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

---

# Part IV — Offset speed limit and the relative-entropy obstruction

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

**Theorem 0.1A (general regional Schur identity and its balanced specialization).** Let
$$
C=\begin{pmatrix}C_{xx}&c^\dagger\\c&C_B\end{pmatrix},
\qquad 0<C<I,
$$
with scalar $C_{xx}$, and define $\tau(C)=\log\det(I-C)-\log\det C$ and $\tau(C_B)$ similarly. Put
$$
s_1=C_{xx}-c^\dagger C_B^{-1}c,
\qquad s_0=1-C_{xx}-c^\dagger(I-C_B)^{-1}c.
$$
Then, without any balance assumption,
$$
\boxed{\tau(C)=\tau(C_B)+\log(s_0/s_1).}
$$
Consequently $\tau(C)=\log(s_0/s_1)$ exactly when $\det C_B=\det(I-C_B)$, equivalently $\tau(C_B)=0$.

*Proof.* Direct block multiplication gives
$$
\begin{pmatrix}1&-c^\dagger C_B^{-1}\\0&I\end{pmatrix}
\begin{pmatrix}C_{xx}&c^\dagger\\c&C_B\end{pmatrix}
=\begin{pmatrix}s_1&0\\c&C_B\end{pmatrix}.
$$
The left factor has determinant one, so $\det C=\det C_B\,s_1$. Applying the same elimination to $I-C$, with off-diagonal blocks $-c^\dagger$ and $-c$, gives $\det(I-C)=\det(I-C_B)\,s_0$. Strict interiority makes every block and Schur complement positive and invertible, so the determinant logarithms are real and the ratio is positive. Division gives $\tau(C)-\tau(C_B)=\log(s_0/s_1)$. The displayed determinant balance is exactly the condition $\tau(C_B)=0$. A number-conserving Gaussian state and its physical region interpretation are additional assumptions; the matrix identity does not use them. $\square$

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

*Proof.* Using the finite Hermitian spectral resolution proved in Lemma R.27, diagonalize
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
\Delta Z(0)=0,\qquad(\Delta Z)'(0)=\frac1{20},\qquad
\Delta Z(y)=\frac y{20}+O(y^2).
$$
Suppose (20) holds on a two-sided neighborhood of $0$. If $c=0$, choose a nonzero $y$ in that neighborhood with $|y|<20$; then $\Delta Z(y)\ne0$ while $cf(y)=0$, a contradiction. If $c\ne0$, the identity gives $f=\Delta Z/c$, so $f$ is differentiable at $0$. Theorem 4 therefore gives $f'(0)=0$. Differentiating (20) at $0$ now yields
$$
\frac1{20}=c f'(0)=0,
$$
a contradiction. Thus no such real $c$ and neighborhood exist. $\square$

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

---

# Part V — The neutrino cut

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

---

# Part VI — Einstein leading term of the trace-log action

This section treats a conditional covariant model. The form-space operator and the spacetime functional are stated explicitly as inputs. Once they are stated, all trace factors, expansion coefficients, normalization identities, and counterexamples below are proved internally. The full eleven-dimensional trace and a contour-selected trace are different functionals and are not interchanged.

## G0.1. Geometric and analytic inputs

**Definition G0.1 (curvature conventions).** Let $(M,h)$ be a smooth four-dimensional Lorentzian manifold, with Levi-Civita connection $\nabla$. Curvature is defined by

$$
[\nabla_\mu,\nabla_\nu]V^\rho
=R^\rho{}_{\sigma\mu\nu}V^\sigma,
\qquad
R_{\sigma\nu}:=R^\mu{}_{\sigma\mu\nu},
\qquad
R:=h^{\mu\nu}R_{\mu\nu}.
$$

Write

$$
\operatorname{Ric}^2:=R_{\mu\nu}R^{\mu\nu},
\qquad
\operatorname{Riem}^2:=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}.
$$

These are algebraic quadratic scalars; in Lorentzian signature their names do not imply positivity.

**Definition G0.2 (the eleven-dimensional curvature endomorphism).** At $x\in M$, set

$$
\mathcal V_x=\Lambda^0T_x^*M\oplus\Lambda^1T_x^*M
\oplus\Lambda^2T_x^*M,
\qquad \dim\mathcal V_x=1+4+6=11.
$$

Define $\mathbb R=A_0\oplus A_1\oplus A_2$ on $\mathcal V_x$ by

$$
A_0=R,
\qquad
(A_1\omega)_\mu=R_\mu{}^\nu\omega_\nu,
$$

and, on a two-form $\omega$,

$$
(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd}. \tag{G0.1}
$$

The sum in (G0.1) is over all $c,d$, with no factor $1/2$. This equation is part of the definition of the model.

**Definition G0.3 (full trace-log density and action).** For a parameter $\beta$, define

$$
\mathsf K=I-\beta\mathbb R,
\qquad
\mathcal L_\beta=-\operatorname{Tr}_{11}\log\mathsf K.
$$

Where a global operator logarithm is not prescribed, $\log(I-X)$ means its power series on the domain $\|X\|<1$. For an integration domain $\mathcal D\subseteq M$, the stipulated full-trace action is

$$
S[h]=-\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h])
=\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\mathcal L_\beta.
\tag{G0.2}
$$

For the pointwise expansion, assume $\rho(x):=\|\beta\mathbb R(x)\|<1$ in a fixed submultiplicative operator norm. For the integrated expansion, assume moreover that $\mathcal D$ has finite volume and that there are constants $B<\infty$ and $\rho_*<1$ such that $\|\mathbb R(x)\|\leq B$ and $|\beta|B\leq\rho_*$ throughout $\mathcal D$.

**Definition G0.4 (quadratic curvature densities).** Define

$$
Q:=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2,
\qquad
\mathrm{GB}:=R^2-4\operatorname{Ric}^2+\operatorname{Riem}^2.
\tag{G0.3}
$$

The second symbol is only the name of this explicitly defined pointwise polynomial. No topological assertion is built into the definition.

**Definition G0.5 (selected trace-log).** For a finite-dimensional operator $\mathsf K$ and a positively oriented admissible contour $C$, define

$$
Z_C(\mathsf K)=\frac1{2\pi i}\oint_C\log z\,
\operatorname{Tr}(zI-\mathsf K)^{-1}\,dz.
\tag{G0.4}
$$

One analytic logarithm is fixed on a neighborhood of $C$ and its interior. In Theorem G0.4, each fixed branch is analytic at $1$ and normalized by $\log 1=0$, and the full-contour comparison uses this same branch for $Z_{\mathrm{all}}$ and $\operatorname{Tr}\log\mathsf K$. Theorem G0.5 likewise uses the branch with $\log 1=0$. The contour must enclose the intended spectral cluster, no other spectrum, and no singularity of that logarithm.

## G0.2. Exact sector traces

**Lemma G0.1 (scalar and one-form sectors).**

$$
\operatorname{Tr}_0A_0=R,
\qquad \operatorname{Tr}_0A_0^2=R^2,
\qquad
\operatorname{Tr}_1A_1=R,
\qquad \operatorname{Tr}_1A_1^2=\operatorname{Ric}^2.
$$

*Proof.* The scalar identities are immediate. In the one-form sector,

$$
\operatorname{Tr}A_1=R_\mu{}^\mu=R,
\qquad
\operatorname{Tr}A_1^2=R_\mu{}^\nu R_\nu{}^\mu
=R_{\mu\nu}R^{\mu\nu},
$$

where the last step uses metric raising and symmetry of the Ricci tensor. $\square$

**Lemma G0.2 (two-form sector).**

$$
\operatorname{Tr}_2A_2=R,
\qquad
\operatorname{Tr}_2A_2^2=\operatorname{Riem}^2.
$$

*Proof.* Choose a cotangent basis $\theta^a$ and let

$$
E^{ab}=\theta^a\wedge\theta^b,
\qquad (E^{ab})_{ef}=\delta^a_e\delta^b_f-\delta^a_f\delta^b_e,
\qquad a<b.
$$

These six elements form a basis of $\Lambda^2T_x^*M$. For $c<d$, both antisymmetric component contributions in (G0.1) give

$$
(A_2E^{cd})_{ab}=2R_{ab}{}^{cd}.
$$

Thus, in the ordered-pair basis, the diagonal matrix entries needed for the trace are $2R_{ab}{}^{ab}$, and

$$
\operatorname{Tr}_2A_2
=2\sum_{a<b}R_{ab}{}^{ab}
=\sum_{a,b}R_{ab}{}^{ab}.
$$

The last equality follows from antisymmetry: reversing both pairs leaves the summand unchanged, while terms with $a=b$ vanish. Using the curvature symmetries and the Ricci convention gives

$$
\sum_{a,b}R_{ab}{}^{ab}
=h^{ac}h^{bd}R_{abcd}
=h^{ac}h^{bd}R_{cbad}
=h^{bd}R_{bd}=R.
$$

The matrix of $A_2$ in the same basis is $B_{(ab),(cd)}=2R_{ab}{}^{cd}$. Consequently,

$$
\operatorname{Tr}_2A_2^2
=4\sum_{a<b}\sum_{c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}.
\tag{G0.5}
$$

Pair symmetry gives $R_{cd}{}^{ab}=R^{ab}{}_{cd}$, so the full-index contraction is

$$
\sum_{a,b,c,d}R_{ab}{}^{cd}R_{cd}{}^{ab}
=R_{abcd}R^{abcd}=\operatorname{Riem}^2.
$$

Antisymmetry in each index pair shows that this full sum is four times the ordered-pair sum. Substitution into (G0.5) proves the second identity. $\square$

**Remark G0.1 (the two-form factor is not optional).** If (G0.1) were replaced by

$$
(A_2^{1/2}\omega)_{ab}=\tfrac12R_{ab}{}^{cd}\omega_{cd},
$$

the same calculation would give

$$
\operatorname{Tr}_2A_2^{1/2}=\frac R2,
\qquad
\operatorname{Tr}_2(A_2^{1/2})^2=\frac14\operatorname{Riem}^2.
$$

The total linear trace would then be $R+R+R/2=5R/2$, not $3R$. The unhalved contraction is therefore essential to the result, not a proof convention that can be changed silently.

## G0.3. The local expansion and its normalization

**Theorem G0.1 (full-trace expansion with a controlled remainder).** If $\rho=\|\beta\mathbb R\|<1$, then

$$
\boxed{
\mathcal L_\beta=3\beta R+\frac{\beta^2}{2}Q+\mathscr R_3,
\qquad
|\mathscr R_3|\leq
\frac{11|\beta|^3\|\mathbb R\|^3}{1-\rho}.
}
\tag{G0.6}
$$

In particular,

$$
\mathcal L_\beta
=3\beta R+\frac{\beta^2}{2}
\left(R^2+\operatorname{Ric}^2+\operatorname{Riem}^2\right)
+O(|\beta|^3\|\mathbb R\|^3).
$$

*Proof.* The convergent power series gives

$$
-\log(I-\beta\mathbb R)
=\sum_{m=1}^{\infty}\frac{\beta^m}{m}\mathbb R^m.
$$

The space is finite-dimensional, so trace commutes with the convergent sum. Lemmas G0.1 and G0.2 yield

$$
\operatorname{Tr}_{11}\mathbb R=R+R+R=3R,
\qquad
\operatorname{Tr}_{11}\mathbb R^2
=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2=Q.
$$

For every $m\geq3$,

$$
\left|\operatorname{Tr}_{11}\frac{\beta^m\mathbb R^m}{m}\right|
\leq \frac{11}{m}|\beta|^m\|\mathbb R\|^m
\leq 11\rho^m.
$$

Summing from $m=3$ gives the stated bound $11\rho^3/(1-\rho)$, which is the displayed remainder estimate. $\square$

**Corollary G0.1 (Gauss–Bonnet plus five Ricci squares).**

$$
\boxed{Q=\mathrm{GB}+5\operatorname{Ric}^2}
$$

and hence

$$
\mathcal L_\beta
=3\beta R+\frac{\beta^2}{2}
\left(\mathrm{GB}+5\operatorname{Ric}^2\right)+\mathscr R_3.
$$

*Proof.* Definition G0.4 gives $\operatorname{Riem}^2=\mathrm{GB}-R^2+4\operatorname{Ric}^2$. Substitute this into $Q=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2$. $\square$

This is only pointwise algebra. It does not assert that an integral of $\mathrm{GB}$ is constant, topological, or irrelevant under variations.

**Theorem G0.2 (Einstein–Hilbert normalization).** Under the uniform integration hypothesis of Definition G0.3, the linear coefficient in (G0.2) is $3\beta/\ell_{\mathrm P}^4$. It equals $1/(16\pi G)$ exactly when

$$
\boxed{\beta=\frac{\ell_{\mathrm P}^4}{48\pi G}.}
\tag{G0.7}
$$

If one additionally stipulates $c=\hbar=1$ and $\ell_{\mathrm P}^2=G$, this becomes

$$
\boxed{\beta=\frac{\ell_{\mathrm P}^2}{48\pi}},
\qquad
\frac{3\beta}{\ell_{\mathrm P}^4}=\frac1{16\pi G}.
\tag{G0.8}
$$

With this calibration,

$$
\begin{aligned}
S[h]={}&\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,R\\
&+\frac{\beta^2}{2\ell_{\mathrm P}^4}
\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\left(\mathrm{GB}+5\operatorname{Ric}^2\right)
+\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\mathscr R_3 .
\end{aligned}
\tag{G0.9}
$$

The last integral is $O(|\beta|^3)$ under the stated uniform bound.

*Proof.* Multiply (G0.6) by $\ell_{\mathrm P}^{-4}\sqrt{-h}$ and integrate; the uniform remainder bound licenses termwise integration and preserves the order estimate. The linear term is $(3\beta/\ell_{\mathrm P}^4)\int\sqrt{-h}\,R$. Direct substitution proves both normalization formulas. $\square$

This is coefficient matching within an assumed action. It neither predicts $G$ nor derives $\ell_{\mathrm P}$.

## G0.4. Independent constant-sectional-curvature calculation

**Definition G0.6 (constant sectional curvature).** At a point, or on a constant-sectional-curvature background, suppose

$$
R_{abcd}=\kappa(h_{ac}h_{bd}-h_{ad}h_{bc}).
\tag{G0.10}
$$

Contraction gives $R_{bd}=3\kappa h_{bd}$ and $R=12\kappa$.

**Theorem G0.3 (sector spectrum and expansion through cubic order).** On constant sectional curvature,

$$
A_0=R,
\qquad A_1=\frac R4 I_4,
\qquad A_2=\frac R6 I_6.
\tag{G0.11}
$$

Thus the eigenvalues of $\mathbb R$ are $R$ once, $R/4$ four times, and $R/6$ six times. For $|\beta R|<1$,

$$
\mathcal L_{\beta,\mathrm{cc}}
=-\log(1-\beta R)-4\log(1-\beta R/4)-6\log(1-\beta R/6),
\tag{G0.12}
$$

and

$$
\boxed{
\mathcal L_{\beta,\mathrm{cc}}
=3\beta R+\frac{17}{24}\beta^2R^2
+\frac{157}{432}\beta^3R^3+O((\beta R)^4).
}
\tag{G0.13}
$$

*Proof.* Raising two indices in (G0.10) gives

$$
R_{ab}{}^{cd}=\kappa(\delta_a^c\delta_b^d-\delta_a^d\delta_b^c).
$$

The full contraction (G0.1) therefore yields $A_2\omega=2\kappa\omega=(R/6)\omega$. Also $A_1=(R/4)I_4$ and $A_0=R$. Taking traces of the three scalar logarithms proves (G0.12).

Using $-\log(1-z)=z+z^2/2+z^3/3+O(z^4)$, the three coefficients are

$$
1+4\frac14+6\frac16=3,
$$

$$
\frac12\left(1+4\frac1{16}+6\frac1{36}\right)
=\frac{17}{24},
$$

and

$$
\frac13\left(1+4\frac1{64}+6\frac1{216}\right)
=\frac{157}{432}.
$$

Independently, (G0.10) gives

$$
\operatorname{Ric}^2=36\kappa^2=\frac{R^2}{4},
\qquad
\operatorname{Riem}^2=24\kappa^2=\frac{R^2}{6},
$$

so $Q=(1+1/4+1/6)R^2=17R^2/12$. Hence the general quadratic term $\beta^2Q/2$ also equals $17\beta^2R^2/24$. $\square$

**Example G0.1 (constant scalar curvature is insufficient).** Take the product of a two-dimensional Lorentzian constant-curvature factor with parameter $1$ and a two-dimensional Riemannian constant-curvature factor with parameter $2$. The product has Lorentzian signature, constant scalar curvature $R=2(1)+2(2)=6$, but not constant sectional curvature. In an orthonormal product frame, direct contraction gives Ricci eigenvalues $(1,1,2,2)$ and two-form eigenvalues $(2,0,0,0,0,4)$: only the internal pairs of the two factors have nonzero sectional curvature. Including the scalar block, the eleven eigenvalues of $\mathbb R$ are

$$
(6,1,1,2,2,2,0,0,0,0,4).
$$

Therefore

$$
-\operatorname{Tr}\log(I-\beta\mathbb R)
=18\beta+33\beta^2+O(\beta^3),
$$

whereas (G0.13) with $R=6$ would give $18\beta+(51/2)\beta^2+O(\beta^3)$. Thus “constant curvature” in Theorem G0.3 cannot be weakened to “constant scalar curvature.”

## G0.5. What a proper sector contour retains

**Theorem G0.4 (proper-selection deficit).** On a constant-sectional-curvature background, suppose the three values

$$
\lambda_0=1-\beta R,
\qquad \lambda_1=1-\beta R/4,
\qquad \lambda_2=1-\beta R/6
$$

are distinct and nonzero. Their multiplicities in $\mathsf K$ are respectively $1,4,6$. Let $C$ select precisely the sector eigenvalues indexed by $\mathcal S\subseteq\{0,1,2\}$. Then

$$
Z_C(\mathsf K)
=\mathbf 1_{0\in\mathcal S}\log\lambda_0
+4\mathbf 1_{1\in\mathcal S}\log\lambda_1
+6\mathbf 1_{2\in\mathcal S}\log\lambda_2,
\tag{G0.14}
$$

and, as $\beta\to0$ with admissible selections and fixed logarithm branches,

$$
\boxed{-Z_C(\mathsf K)=|\mathcal S|\beta R+O((\beta R)^2).}
\tag{G0.15}
$$

Here $|\mathcal S|$ is the number of selected sectors, not the number of eigenvalues. The full contour has $|\mathcal S|=3$. A proper sector selection has $|\mathcal S|\leq2$ and retains only $|\mathcal S|/3$ of the full linear Einstein term.

*Proof.* On the three sector blocks,

$$
\operatorname{Tr}(zI-\mathsf K)^{-1}
=\frac1{z-\lambda_0}+\frac4{z-\lambda_1}+\frac6{z-\lambda_2}.
$$

Substitute this into (G0.4). The contour hypotheses make the integral a sum of the residues at the enclosed poles, with value $\log\lambda_j$ at $\lambda_j$; this proves (G0.14). For each complete sector, the negative linear contribution is respectively $\beta R$, $4(\beta R/4)=\beta R$, and $6(\beta R/6)=\beta R$. Summing over $S$ gives (G0.15). $\square$

Consequently, the full-contour identity $Z_{\mathrm{all}}=\operatorname{Tr}\log\mathsf K$ must not be replaced by an arbitrary proper selection when deriving the coefficient $3\beta R$ or the normalization (G0.8).

## G0.6. Why the selected value alone supplies no field equation

**Theorem G0.5 (a background value does not determine a first variation).** Let $C$ be the positively oriented circle of radius $1/2$ about $1$, with the analytic logarithm on the surrounding right-half-plane disk. For any real $a$ and sufficiently small $t$, define

$$
\mathsf K_a(t)=(1-at)I_{11}.
$$

Every path has the same background operator and selected value,

$$
\mathsf K_a(0)=I_{11},
\qquad Z_C(\mathsf K_a(0))=0,
$$

but

$$
\left.\frac{d}{dt}Z_C(\mathsf K_a(t))\right|_{t=0}=-11a.
$$

*Proof.* For sufficiently small $t$, the only eigenvalue $1-at$ lies inside $C$, and no other spectrum exists. The resolvent has trace $11/(z-(1-at))$. The residue calculation gives $Z_C(\mathsf K_a(t))=11\log(1-at)$, whose derivative at zero is $-11a$. $\square$

Thus even the exact background value of $Z_C$ leaves its directional derivative arbitrary. A variational equation additionally requires the operator family $\mathsf K[h]$, its metric derivative, the integration measure, the action to be varied, and the behavior of the contour during variation. A sourced equation also requires a matter action and its metric variation.

For clarity, the following calculation varies only the explicitly truncated linear action. It is not presented as a variation of the full trace-log functional.

**Lemma G0.3 (measure and Ricci variations).** For a smooth variation of the inverse metric,

$$
\delta\sqrt{-h}=-\frac12\sqrt{-h}\,h_{\mu\nu}\delta h^{\mu\nu},
\tag{G0.16}
$$

and

$$
\delta R_{\mu\nu}
=\nabla_\rho\delta\Gamma^\rho{}_{\nu\mu}
-\nabla_\nu\delta\Gamma^\rho{}_{\rho\mu},
\qquad
h^{\mu\nu}\delta R_{\mu\nu}=\nabla_\rho V^\rho
\tag{G0.17}
$$

for the compactly supported vector field

$$
V^\rho=h^{\mu\nu}\delta\Gamma^\rho{}_{\nu\mu}
-h^{\mu\rho}\delta\Gamma^\sigma{}_{\sigma\mu}.
$$

*Proof.* For an invertible matrix $H$, the characteristic-polynomial expansion $\det(I+tX)=1+t\operatorname{Tr}X+O(t^2)$ gives

$$
\delta\det H=\det H\,\operatorname{Tr}(H^{-1}\delta H).
$$

Also $\delta h_{\mu\nu}=-h_{\mu\alpha}h_{\nu\beta}\delta h^{\alpha\beta}$. Applying these identities to $h=\det(h_{\mu\nu})$ proves (G0.16).

The difference $\delta\Gamma$ of two connections is a tensor. At a point, use coordinates in which the unvaried connection coefficients vanish. Direct differentiation of

$$
R_{\mu\nu}=\partial_\rho\Gamma^\rho{}_{\nu\mu}
-\partial_\nu\Gamma^\rho{}_{\rho\mu}
+\Gamma^\rho{}_{\rho\lambda}\Gamma^\lambda{}_{\nu\mu}
-\Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\rho\mu}
$$

gives the coordinate form of the first equation in (G0.17) at that point. Since both sides are tensors, it holds in every frame. Contracting with $h^{\mu\nu}$ and using metric compatibility gives the divergence in the second equation. $\square$

**Theorem G0.6 (conditional variation of the linear truncation).** For inverse-metric variations compactly supported in the interior of $\mathcal D$, the functional

$$
S_{(1)}[h]=\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,R
$$

obeys

$$
\boxed{
\delta S_{(1)}=\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\left(R_{\mu\nu}-\frac12Rh_{\mu\nu}\right)\delta h^{\mu\nu}.
}
\tag{G0.18}
$$

*Proof.* From $R=h^{\mu\nu}R_{\mu\nu}$,

$$
\delta R=R_{\mu\nu}\delta h^{\mu\nu}
+h^{\mu\nu}\delta R_{\mu\nu}.
$$

Combine this with (G0.16). The contracted Ricci variation is $\nabla_\rho V^\rho$ by (G0.17), and its integral against $\sqrt{-h}$ vanishes for compactly supported variations. The two remaining terms give (G0.18). $\square$

The quadratic and remainder terms in (G0.9) also have metric variations. Equation (G0.18) therefore does not prove that the full action (G0.2) implies an exact vacuum Einstein equation. Discarding a variation of the integrated $\mathrm{GB}$ term would require separate domain, topology, and boundary hypotheses and a separate proof. No matter equation follows without a matter functional.

## G0.7. Premises list

### Proved in this section

1. The dimensions $1+4+6=11$ and all first and second sector traces in Lemmas G0.1–G0.2.
2. The full-trace coefficients $\operatorname{Tr}_{11}\mathbb R=3R$ and $\operatorname{Tr}_{11}\mathbb R^2=Q$, including the norm-controlled remainder in Theorem G0.1.
3. The pointwise identity $Q=\mathrm{GB}+5\operatorname{Ric}^2$, without any topological theorem.
4. The general matching condition $\beta=\ell_{\mathrm P}^4/(48\pi G)$ and its specialization $\beta=\ell_{\mathrm P}^2/(48\pi)$ under $\ell_{\mathrm P}^2=G$.
5. The constant-sectional-curvature spectrum, the exact sector logarithm, and the coefficients $3$, $17/24$, and $157/432$.
6. The failure of the half-normalized two-form convention and the constant-scalar-curvature counterexample.
7. The selected-contour residue formula and the proper-selection ratio $|\mathcal S|/3$.
8. The underdetermination counterexample for $Z_C$, the elementary variation identities, and the variation of the explicitly truncated linear action.

### Assumed inputs, not derived in this section

1. **Geometry:** a smooth four-dimensional Lorentzian manifold, its Levi-Civita connection, curvature, volume form, and integration domain.
2. **Covariant model:** precisely the operator $\mathbb R$ in Definition G0.2, including the full two-form contraction, and the functional (G0.2) with its full trace and prefactor. Their physical origin is not derived here.
3. **Analyticity:** the specified logarithm branches, $\|\beta\mathbb R\|<1$ for the local series, and the uniform integrability hypothesis for the integrated expansion. Admissible contours are assumed wherever $Z_C$ is used.
4. **Calibration:** the constants $G$ and $\ell_{\mathrm P}$ and, for (G0.8), the identifications $c=\hbar=1$ and $\ell_{\mathrm P}^2=G$.
5. **Variations:** compact support, or an equivalent explicitly justified boundary condition, for Theorem G0.6.

## G0.8. What this section does not prove

- It does not derive the form-space operator, its normalization, or the covariant action from the finite projector theory.
- It does not derive an exact Einstein equation, a matter-coupled field equation, conservation laws, or equations for the higher-curvature terms.
- It does not prove that the integrated $\mathrm{GB}$ term is topological or has zero variation; no such deletion is used above.
- It does not predict $G$, $\ell_{\mathrm P}$, or any other physical scale.
- It does not establish tensor propagation, constraint preservation, stability, lensing, dynamics, or agreement with observation.
- It does not justify replacing the full trace by a proper contour selection; Theorem G0.4 instead quantifies the resulting loss at linear order.
- It does not infer a general quadratic curvature law from constant-curvature examples; Example G0.1 shows why the sectional hypothesis matters.

---

# Part VII — Conditional spectral-screen model

This section is an independent conditional branch. It starts with explicitly postulated screen and thermal laws, not with the finite-projector results. All dimensional constants and all response functions are defined below. Throughout, $r,M,G,c,\hbar,k_B,\omega_D$ are positive, the density exponent $p$ is real and satisfies $p\geq0$, and $O_p$ allows its implicit constant to depend on $p$ but not on the dimensionless temperature.

## G1.1. Variables and modelling premises

**Definition G1.1 (screen variables).** In a spherical exterior region, let $r$ be areal radius, $M$ the enclosed source mass, $a>0$ the magnitude of the inward test-body acceleration, and define the Newtonian comparison acceleration
$$
a_N:=\frac{GM}{r^2}.
$$

**Premise S1 (spherical exterior and inertia; assumed physics).** The source is compact and spherical, $M$ is fixed in the exterior limit under consideration, and $a$ is the acceleration in the ordinary inertial response of a test body. Other accelerations are absent. This premise also supplies the interpretation of $a_N$; it is not derived from an operator.

**Premise S2 (areal slot count; assumed physics).** The number of accessible screen slots at radius $r$ is
$$
N_A=\frac{4\pi r^2c^3}{G\hbar}.
$$

**Premise S3 (screen energy balance; assumed physics).** The screen response energy obeys
$$
Mc^2=\frac12N_Ak_BT\,f(T).
$$

**Premise S4 (acceleration–temperature relation; assumed physics).**
$$
k_BT=\frac{\hbar a}{2\pi c}.
$$

**Definition G1.2 (cutoff scales).** For a positive cutoff frequency $\omega_D$, define
$$
T_D:=\frac{\hbar\omega_D}{k_B},\qquad
a_D:=\frac{2\pi ck_BT_D}{\hbar}=2\pi c\omega_D,\qquad
t:=\frac{T}{T_D}.
$$
Premise S4 gives $t=T/T_D=a/a_D$.

**Premise S5 (continuum thermal spectrum; assumed physics).** The physical mode density is zero for $\omega<0$ and $\omega>\omega_D$; for $0\leq\omega\leq\omega_D$,
$$
\rho_p(\omega)=(p+1)N_A\frac{\omega^p}{\omega_D^{p+1}}.
$$
The response energy and dimensionless response are
$$
U(T)=\frac12\int_0^{\omega_D}\rho_p(\omega)
 \frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\qquad f_p(T):=\frac{2U(T)}{N_Ak_BT}.
$$
This is a continuum model, not a statement about a finite operator or a finite screen chart.

**Premise S6 (universal cutoff; separate assumed physics).** Whenever a source-independent acceleration scale is asserted, $\omega_D$, hence $T_D$ and $a_D$, is independent of $M$ and $r$.

**Premise S7 (circular nonrelativistic orbit; separate assumed physics).** A circular orbit of radius $r$ and speed $v$ in the exterior of Premise S1 satisfies $v^2/r=a$.

**Definition G1.3 (finite midpoint comparison spectrum).** For the separate finite-mode comparison, replace the flat continuum by $m$ equal-weight modes
$$
\omega_j=\frac{j-\tfrac12}{m}\omega_D,\qquad j=1,\ldots,m,
$$
and define
$$
f_m(t):=\frac1m\sum_{j=1}^m h(u_j),\qquad
u_j:=\frac{\hbar\omega_j}{k_BT}=\frac{j-\tfrac12}{mt},
$$
where $h(u)=u/(e^u-1)$ for $u>0$ and $h(0)=1$. The use of this finite spectrum is an additional modelling approximation, not a consequence of Premise S5.

## G1.2. The screen equation

**Theorem G1.1 (screen algebra and exact inverse-square specialization).** Premises S2–S4 imply
$$
\boxed{a\,f(T)=a_N=\frac{GM}{r^2}.}\tag{G1.1}
$$
If one additionally imposes $f\equiv1$, then $a=GM/r^2$ exactly. Under the continuum premise S5, equation (G1.1) becomes
$$
a f_p(a/a_D)=a_N.\tag{G1.2}
$$

*Proof.* Substitution gives
$$
Mc^2
=\frac12\frac{4\pi r^2c^3}{G\hbar}
 \frac{\hbar a}{2\pi c}f(T)
=\frac{r^2c^2}{G}a f(T).
$$
Cancellation proves (G1.1). The specialization $f=1$ is immediate, and (G1.2) uses $t=a/a_D$ from Definition G1.2. $\square$

The constant $G$ was inserted in Premise S2. Equation (G1.1) neither predicts $G$ nor supplies a spacetime field equation.

## G1.3. Elementary analytic lemmas

**Lemma G1.2 (thermal factor).** The continuous function
$$
h(u)=\frac{u}{e^u-1}\quad(u>0),\qquad h(0)=1
$$
has the following properties.

1. $0<h(u)\leq1$, with strict inequality for $u>0$, and $h$ is strictly decreasing.
2. Its expansion at zero is
$$
h(u)=1-\frac u2+\frac{u^2}{12}+O(u^4).\tag{G1.3}
$$
3. For every $u\geq1$,
$$
0<h(u)\leq2e^{-u/2}.\tag{G1.4}
$$
4. As $u\to\infty$, $h(u)\sim ue^{-u}$.

*Proof.* Since $e^u>1+u$ for $u>0$, $0<h(u)<1$ there. Differentiation gives
$$
h'(u)=\frac{q(u)}{(e^u-1)^2},\qquad q(u)=e^u-1-ue^u.
$$
Because $q(0)=0$ and $q'(u)=-ue^u<0$ for $u>0$, $q(u)<0$, so $h$ is strictly decreasing.

For the expansion, the analytic extension satisfies
$$
h(-u)=\frac{-u}{e^{-u}-1}=\frac{ue^u}{e^u-1}=h(u)+u.
$$
Thus $h(u)+u/2$ is even. Direct reciprocal expansion of
$$
\frac{e^u-1}{u}=1+\frac u2+\frac{u^2}{6}+\frac{u^3}{24}+O(u^4)
$$
therefore gives (G1.3); evenness excludes a cubic term after the displayed linear term.

If $u\geq1$, then $1-e^{-u}\geq1-e^{-1}>1/2$, so
$$
h(u)=\frac{ue^{-u}}{1-e^{-u}}<2ue^{-u}.
$$
Finally $u\leq e^{u/2}$, because $e^{u/2}/u$ has minimum $e/2>1$ on $u>0$. This proves (G1.4). The last assertion follows from $e^u-1\sim e^u$. $\square$

**Definition G1.4 (the two special functions used below).** For $s>1$, define
$$
\Gamma(s):=\int_0^\infty x^{s-1}e^{-x}\,dx,
\qquad
\zeta(s):=\sum_{n=1}^{\infty}n^{-s}.
$$
The first integral converges because $x^{s-1}$ is integrable near zero and $x^{s-1}e^{-x/2}$ is bounded at infinity. The series converges by comparison with $\int_1^\infty x^{-s}\,dx$. Integration by parts gives $\Gamma(2)=1$ and $\Gamma(3)=2$.

**Lemma G1.3 (internal evaluation of $\zeta(2)$).**
$$
\zeta(2)=\frac{\pi^2}{6}.
$$

*Proof.* Let
$$
S=(0,1)^2,\qquad
\Delta=\{(u,v):u>0,\ v>0,\ u+v<\pi/2\},
$$
and on $\Delta$ put
$$
x=\frac{\sin u}{\cos v},\qquad y=\frac{\sin v}{\cos u}.
$$
Since $u+v<\pi/2$, both coordinates lie in $(0,1)$. Conversely, for $(x,y)\in S$, the numbers $u,v\in(0,\pi/2)$ uniquely determined by
$$
\cos^2u=\frac{1-x^2}{1-x^2y^2},\qquad
\cos^2v=\frac{1-y^2}{1-x^2y^2}
$$
satisfy $\sin u=x\cos v$ and $\sin v=y\cos u$. These equations and $x,y<1$ imply $\sin u<\cos v$ and $\sin v<\cos u$, hence $u+v<\pi/2$. Thus the substitution is a bijection $\Delta\to S$. Its Jacobian is
$$
\frac{\partial(x,y)}{\partial(u,v)}
=\frac{\cos u}{\cos v}\frac{\cos v}{\cos u}
-\frac{\sin u\sin v}{\cos^2v}
 \frac{\sin u\sin v}{\cos^2u}
=1-x^2y^2>0.
$$
Expanding the nonnegative geometric series and integrating its finite partial sums gives
$$
\begin{aligned}
\sum_{n=0}^{\infty}\frac1{(2n+1)^2}
&=\sum_{n=0}^{\infty}\iint_S x^{2n}y^{2n}\,dx\,dy\\
&=\iint_S\frac{dx\,dy}{1-x^2y^2}
=\iint_\Delta du\,dv
=\frac12\left(\frac\pi2\right)^2=\frac{\pi^2}{8}.
\end{aligned}
$$
For $0<r<1$ let $S_r=(0,r)^2$. On $S_r$ the tail after $N$ terms of $\sum_{n\geq0}(xy)^{2n}$ is at most $r^{4N+4}/(1-r^4)$, so the geometric series may be integrated term by term:
$$
\iint_{S_r}\frac{dx\,dy}{1-x^2y^2}
=\sum_{n=0}^\infty\frac{r^{2(2n+1)}}{(2n+1)^2}.
$$
For each fixed $N$, the remaining numerical tail is bounded by $\sum_{n=N+1}^\infty(2n+1)^{-2}$, independently of $r$. Let $r\uparrow1$ and then $N\to\infty$. The finite-$N$ sums converge termwise, while both tails are uniformly small. Consequently the improper integral over $S$ equals $\sum_{n=0}^\infty(2n+1)^{-2}$. The improper change of variables is understood by applying the smooth change on each $S_r$ and its preimage, then taking the same limit; the Jacobian printed above is positive on the interior. Splitting the convergent series into odd and even indices yields
$$
\zeta(2)=\frac{\pi^2}{8}+\frac14\zeta(2),
$$
which proves the claim. $\square$

**Lemma G1.4 (thermal integral and cutoff tail).** For fixed $p\geq0$, define
$$
C_p:=\int_0^\infty\frac{u^{p+1}}{e^u-1}\,du,
\qquad
J_p(Y):=\int_0^Y\frac{u^{p+1}}{e^u-1}\,du.
$$
Then $C_p$ is finite,
$$
C_p=\Gamma(p+2)\zeta(p+2),\tag{G1.5}
$$
and, as $Y\to\infty$,
$$
0\leq C_p-J_p(Y)=O_p\!\left(Y^{p+1}e^{-Y}\right).\tag{G1.6}
$$
In particular $C_0=\pi^2/6$ and $C_1=2\zeta(3)$.

*Proof.* Near zero the integrand is asymptotic to $u^p$, and (G1.4) supplies an integrable tail, so $C_p$ is finite. For $u>0$,
$$
\frac1{e^u-1}=\sum_{n=1}^{\infty}e^{-nu}.
$$
For $N\geq1$ put
$$
R_N(u)=\frac{u^{p+1}e^{-(N+1)u}}{1-e^{-u}},
\qquad \frac{u^{p+1}}{e^u-1}=\sum_{n=1}^N u^{p+1}e^{-nu}+R_N(u).
$$
For $0<u<\delta$,
$$
0\leq R_N(u)\leq\frac{u^{p+1}}{e^u-1}\leq u^p,
\qquad \int_0^\delta R_N(u)\,du\leq\frac{\delta^{p+1}}{p+1}.
$$
For $u\geq\delta$,
$$
0\leq R_N(u)\leq e^{-N\delta}\frac{u^{p+1}e^{-u}}{1-e^{-\delta}},
$$
whose integral over $[\delta,\infty)$ is at most $C_\delta e^{-N\delta}$ with finite $C_\delta$. First choose $\delta$ small and then $N$ large; therefore $\int_0^\infty R_N(u)\,du\to0$. Thus the finite-sum identity may be passed to the limit without invoking monotone convergence. The substitution $x=nu$ gives
$$
\int_0^\infty u^{p+1}e^{-nu}\,du
=n^{-(p+2)}\Gamma(p+2),
$$
and summing over $n$ proves (G1.5).

For the tail, when $u\geq Y\geq1$,
$$
e^u-1\geq(1-e^{-1})e^u.
$$
Consequently
$$
0\leq C_p-J_p(Y)
\leq(1-e^{-1})^{-1}I_{p+1}(Y),
\qquad I_q(Y):=\int_Y^\infty u^qe^{-u}\,du.
$$
For $q=p+1$ and $Y\geq2q$, integration by parts and $1/u\leq1/Y$ give
$$
I_q(Y)=Y^qe^{-Y}+qI_{q-1}(Y)
\leq Y^qe^{-Y}+\frac qY I_q(Y)
\leq Y^qe^{-Y}+\frac12I_q(Y).
$$
Thus $I_q(Y)\leq2Y^qe^{-Y}$, proving (G1.6). The two special values use $\Gamma(2)=1$, $\Gamma(3)=2$, and Lemma G1.3. $\square$

## G1.4. Exact continuum response and its two limits

**Theorem G1.5 (response formula, monotonicity, and asymptotics).** Premise S5 implies
$$
\boxed{f_p(t)=(p+1)t^{p+1}\int_0^{1/t}
 \frac{u^{p+1}}{e^u-1}\,du}\tag{G1.7}
$$
and, equivalently,
$$
f_p(t)=(p+1)\int_0^1x^p h(x/t)\,dx.\tag{G1.8}
$$
The response is continuous, strictly increasing, and satisfies $0<f_p(t)<1$ for every finite $t>0$. Moreover,
$$
f_p(t)=1-\frac{p+1}{2(p+2)t}
+\frac{p+1}{12(p+3)t^2}+O_p(t^{-4})
\qquad(t\to\infty),\tag{G1.9}
$$
and, with $K_p:=(p+1)C_p$,
$$
\boxed{f_p(t)=K_pt^{p+1}+O_p(e^{-1/t})}
\qquad(t\downarrow0).\tag{G1.10}
$$
In particular,
$$
f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1},
\qquad
f_0(t)=\frac{\pi^2}{6}t+O(e^{-1/t}).\tag{G1.11}
$$

*Proof.* First,
$$
\int_0^{\omega_D}\rho_p(\omega)\,d\omega
=(p+1)N_A\int_0^1x^p\,dx=N_A.
$$
In the definition of $f_p$, put $u=\hbar\omega/(k_BT)$. The upper endpoint is $1/t$, and collecting the powers of $\hbar\omega_D/(k_BT)$ gives (G1.7). Alternatively, $x=\omega/\omega_D$ gives (G1.8) directly. The apparent endpoint singularity in (G1.7) is removable by Lemma G1.2.

For $x>0$, $0<h(x/t)<1$, proving $0<f_p<1$. Increasing $t$ strictly decreases $x/t$, and strict decrease of $h$ therefore strictly increases the integrand on a set of positive measure. This proves strict monotonicity; continuity follows by using (G1.4) to control large $x/t$ and uniform continuity of $h$ on bounded intervals.

For large $t$, $0\leq x/t\leq1/t$ whenever $0\leq x\leq1$. Thus (G1.3) may be inserted uniformly into (G1.8), and
$$
\begin{aligned}
f_p(t)
&=(p+1)\int_0^1x^p\left(1-\frac{x}{2t}
+\frac{x^2}{12t^2}+O(x^4t^{-4})\right)dx\\
&=1-\frac{p+1}{2(p+2)t}
+\frac{p+1}{12(p+3)t^2}+O_p(t^{-4}).
\end{aligned}
$$
For small $t$, equations (G1.7), (G1.5), and (G1.6) give
$$
\begin{aligned}
f_p(t)
&=(p+1)t^{p+1}\left[C_p
+O_p\!\left(t^{-(p+1)}e^{-1/t}\right)\right]\\
&=K_pt^{p+1}+O_p(e^{-1/t}).
\end{aligned}
$$
Lemma G1.4 supplies the special values in (G1.11). $\square$

**Theorem G1.6 (existence and uniqueness of the positive root).** Fix $p\geq0$ and $a_D$. For every $a_N>0$, equation (G1.2) has exactly one positive solution $a$. This solution is continuous in $a_N$, tends to zero as $a_N/a_D\to0$, and tends to infinity as $a_N/a_D\to\infty$.

*Proof.* Define $F(a)=af_p(a/a_D)$. Theorem G1.5 shows that $F$ is continuous and strictly increasing, being the product of two positive strictly increasing functions. Equation (G1.10) gives $F(a)\to0$ as $a\to0$, while $f_p\to1$ gives $F(a)\to\infty$ as $a\to\infty$. Hence $F$ is a bijection from $(0,\infty)$ to itself, which proves existence, uniqueness, and continuous dependence.

For the limiting assertions, if $a\geq\varepsilon>0$, strict monotonicity gives $F(a)\geq F(\varepsilon)>0$. Thus $F(a)=a_N<F(\varepsilon)$ forces $a<\varepsilon$. Conversely $f_p<1$ gives $a_N=F(a)<a$, so $a_N\to\infty$ forces $a\to\infty$. $\square$

**Definition G1.5 (flat-spectrum acceleration scale).** For $p=0$, define
$$
\boxed{a_0:=\frac{a_D}{K_0}=\frac{6a_D}{\pi^2}.}\tag{G1.12}
$$
This is a definition in terms of the postulated cutoff. Premise S6 is additionally required to regard $a_0$ as universal across sources.

## G1.5. High-acceleration branch and its additive offset

**Theorem G1.7 (relative inverse-square recovery and nonzero offset).** Let $p=0$ and let $a$ be the unique root of (G1.2). As $a_N/a_D\to\infty$,
$$
\frac a{a_N}\longrightarrow1,
\qquad
\boxed{a-a_N\longrightarrow\frac{a_D}{4}
=\frac{\pi^2a_0}{24}.}\tag{G1.13}
$$

*Proof.* Put $s=a/a_D$ and $n=a_N/a_D$, so $n=sf_0(s)$. Theorem G1.6 gives $s\to\infty$ as $n\to\infty$. Specializing (G1.9) to $p=0$ gives
$$
f_0(s)=1-\frac1{4s}+\frac1{36s^2}+O(s^{-4}),
$$
and hence
$$
n=sf_0(s)=s-\frac14+\frac1{36s}+O(s^{-3}).
$$
Therefore $s-n=1/4+O(s^{-1})$. Multiplication by $a_D$ proves the offset, and $s/n\to1$ proves relative recovery. Finally $a_D=\pi^2a_0/6$ by Definition G1.5. $\square$

Thus exact equality $a=a_N$ belongs to the separate simplification $f=1$, not to the finite-temperature flat continuum response.

## G1.6. Deep branch and circular speeds

**Theorem G1.8 (general deep asymptote).** Fix $p\geq0$, $a_D$, and the source parameters in $a_N$. As $a_N/a_D\to0$, the unique positive root satisfies
$$
\boxed{a\sim\left(\frac{a_D^{p+1}a_N}{K_p}\right)^{1/(p+2)}},
\qquad K_p=(p+1)\Gamma(p+2)\zeta(p+2).\tag{G1.14}
$$
If $a_N=GM/r^2$ with $GM$ and $a_D$ fixed and $r\to\infty$, then
$$
a\sim\left(\frac{a_D^{p+1}GM}{K_p}\right)^{1/(p+2)}
 r^{-2/(p+2)}.\tag{G1.15}
$$
Under Premise S7,
$$
v^2=ar\propto r^{p/(p+2)},\qquad
v\propto r^{p/(2(p+2))},\tag{G1.16}
$$
where the proportionality constants are fixed by (G1.15).

*Proof.* Theorem G1.6 gives $a\to0$, hence $t=a/a_D\to0$. Divide (G1.2) by $a$ and use (G1.10):
$$
\frac{a_N}{a}=f_p(t)\sim K_p\left(\frac a{a_D}\right)^{p+1}.
$$
Thus $a_N\sim K_pa^{p+2}/a_D^{p+1}$. Taking the positive power proves (G1.14), and substituting $a_N=GM/r^2$ gives (G1.15). The orbit assertions follow from $v^2=ar$. $\square$

**Corollary G1.9 (flat spectrum: exact status of the fourth-power relation).** For $p=0$, as $a_N/a_D\to0$,
$$
\boxed{a\sim\sqrt{a_0a_N}=\frac{\sqrt{GMa_0}}r.}\tag{G1.17}
$$
Under Premise S7,
$$
\boxed{\frac{v^4}{GMa_0}\longrightarrow1,}\tag{G1.18}
$$
for example as $r\to\infty$ with $GM$ and $a_D$ fixed. If, instead of the full thermal response, one separately postulates the idealized exact deep law $f(a)=a/a_0$, then
$$
a^2=a_0a_N,\qquad v^4=GMa_0
$$
hold exactly. These exact equalities do not hold for the full thermal response away from the limit.

*Proof.* For $p=0$, $K_0=\pi^2/6$ and $a_D/K_0=a_0$, so (G1.14) gives (G1.17). Since $v^4=(ar)^2$,
$$
v^4\sim a_0a_Nr^2=GMa_0.
$$
Under the idealized law, (G1.1) reads $a^2/a_0=a_N$, and multiplication by $r^2$ gives the exact orbit identity. $\square$

**Proposition G1.10 (linear density does not give flat speeds).** For $p=1$,
$$
K_1=2\Gamma(3)\zeta(3)=4\zeta(3),\qquad f_1(t)\sim4\zeta(3)t^2.
$$
Consequently, as $r\to\infty$ with the other parameters fixed,
$$
a\sim\left(\frac{a_D^2GM}{4\zeta(3)}\right)^{1/3}r^{-2/3},
$$
and Premise S7 gives $v\propto r^{1/6}$. Thus a positive normalized thermal density with a finite cutoff need not produce asymptotically flat circular speeds.

*Proof.* Substitute $p=1$ into Theorems G1.5 and G1.8 and take the square root of $v^2=ar$. $\square$

## G1.7. Finite midpoint modes and the order of limits

**Theorem G1.11 (finite-spectrum caveat).** Let $f_m$ be as in Definition G1.3 and let $f_0$ be the flat continuum response. The following hold.

1. For every fixed $m$ and $0<t\leq1/(2m)$,
$$
0<f_m(t)\leq2e^{-1/(4mt)},
\qquad
\frac{f_m(t)}t\leq\frac2t e^{-1/(4mt)}.\tag{G1.19}
$$
2. More precisely, at fixed $m$,
$$
f_m(t)\sim\frac1{2m^2t}e^{-1/(2mt)}
\qquad(t\downarrow0).\tag{G1.20}
$$
3. For every fixed $t>0$,
$$
\lim_{m\to\infty}f_m(t)=f_0(t).\tag{G1.21}
$$
4. The two orders of limits differ:
$$
\boxed{
\lim_{m\to\infty}\lim_{t\downarrow0}\frac{f_m(t)}t=0,
\qquad
\lim_{t\downarrow0}\lim_{m\to\infty}\frac{f_m(t)}t
=\frac{\pi^2}{6}.}\tag{G1.22}
$$

*Proof.* The smallest dimensionless frequency is $u_1=1/(2mt)$. If $t\leq1/(2m)$, then $u_1\geq1$. Positivity and strict decrease of $h$, followed by (G1.4), give
$$
0<f_m(t)\leq h(u_1)\leq2e^{-u_1/2}=2e^{-1/(4mt)},
$$
which is (G1.19).

For the sharper asymptotic, first suppose $m=1$. Then the sum consists only of $h(u_1)$, and $h(u_1)\sim u_1e^{-u_1}$ immediately gives (G1.20). Now suppose $m\geq2$. We have $u_j\geq u_2=3u_1$ for $j\geq2$, and hence
$$
0\leq\sum_{j=2}^m h(u_j)\leq(m-1)h(u_2).
$$
Since $u_2-u_1=2u_1\to\infty$ and $h(u)\sim ue^{-u}$,
$$
\frac{h(u_2)}{h(u_1)}
\sim\frac{u_2}{u_1}e^{-(u_2-u_1)}
=3e^{-2u_1}\to0.
$$
Thus all terms after the first are $o(h(u_1))$. Using $h(u_1)\sim u_1e^{-u_1}$ proves
$$
f_m(t)\sim\frac1m u_1e^{-u_1}
=\frac1{2m^2t}e^{-1/(2mt)}.
$$

For fixed $t>0$, define $\varphi_t(x)=h(x/t)$ for $0\leq x\leq1$. It is continuous, including at $x=0$. Formula (G1.8) with $p=0$ says $f_0(t)=\int_0^1\varphi_t(x)\,dx$, while
$$
f_m(t)=\frac1m\sum_{j=1}^m
\varphi_t\!\left(\frac{j-\tfrac12}{m}\right)
$$
is its midpoint sum. To prove convergence without assuming a quadrature error formula, let $\varepsilon>0$. Uniform continuity supplies $\delta>0$ such that $|\varphi_t(x)-\varphi_t(y)|<\varepsilon$ whenever $|x-y|<\delta$. If $1/m<\delta$, each midpoint interval satisfies
$$
\left|\int_{(j-1)/m}^{j/m}\varphi_t(x)\,dx
-\frac1m\varphi_t\!\left(\frac{j-\tfrac12}{m}\right)\right|
<\frac{\varepsilon}{m}.
$$
Summing over $j$ gives $|f_0(t)-f_m(t)|<\varepsilon$, proving (G1.21).

For each fixed $m$, the inner limit in the first expression of (G1.22) is zero by (G1.19). For each fixed $t$, the inner limit in the second expression is $f_0(t)/t$ by (G1.21), and (G1.11) makes its outer limit $\pi^2/6$. $\square$

**Corollary G1.12 (the fixed finite-spectrum deep law is not square-root).** Fix $m$, and let $y=a/a_D$ and $x=a_N/a_D$. The positive solution of $yf_m(y)=x$ satisfies, as $x\downarrow0$,
$$
\boxed{y\sim\frac1{2mL}},
\qquad L:=\log\frac1{2m^2x}.\tag{G1.23}
$$
Thus $a$ is not asymptotic to a constant multiple of $\sqrt{a_N}$. If Premise S7 also holds and $r\to\infty$ with $GM$, $m$, and $a_D$ fixed, then
$$
v^4\sim\frac{GMa_D}{4m^2xL^2}\longrightarrow\infty.\tag{G1.24}
$$

*Proof.* The function $y\mapsto yf_m(y)$ is continuous and strictly increasing from $0$ to $\infty$, by the same argument as in Theorem G1.6, so the root is unique and $y\to0$ as $x\to0$. Multiplying (G1.20) by $y$ gives
$$
x\sim\frac1{2m^2}e^{-1/(2my)}.
$$
Taking logarithms yields
$$
\frac1{2my}=\log\frac1{2m^2x}+o(1)=L+o(1).
$$
Since $L\to\infty$, this proves (G1.23). For a circular orbit, $r^2=GM/a_N$ and $a=a_Dy$, hence
$$
v^4=a^2r^2=\frac{GMa_Dy^2}{x}
\sim\frac{GMa_D}{4m^2xL^2}.
$$
Here $x=GM/(a_Dr^2)$ and $L=2\log r+O(1)$, so $xL^2\to0$, proving (G1.24). $\square$

Consequently, the strict continuum deep coefficient requires taking $m\to\infty$ at fixed $t>0$ before $t\downarrow0$, or else supplying a separately controlled zero-gap, zero-mode, or joint limiting mechanism. No such mechanism follows from the screen algebra.

## G1.8. Premises list

| Ingredient | Status in this section | Where it enters |
|---|---|---|
| Spherical compact exterior, fixed enclosed $M$, inertial meaning of $a$, and absence of other accelerations | **ASSUMED — S1** | Interpretation of all acceleration and orbit statements |
| $N_A=4\pi r^2c^3/(G\hbar)$ | **ASSUMED — S2** | Theorem G1.1; inserts $G$ and area scaling |
| $Mc^2=\tfrac12N_Ak_BTf$ | **ASSUMED — S3** | Theorem G1.1 |
| $k_BT=\hbar a/(2\pi c)$ | **ASSUMED — S4** | Theorem G1.1 and $t=a/a_D$ |
| Specified normalized continuum density and half-weight thermal response energy | **ASSUMED — S5** | Theorems G1.5–G1.8 and their corollaries |
| Source- and radius-independent cutoff | **ASSUMED only for universality — S6** | Universality of $a_0$; not needed for a fixed-model asymptote |
| Nonrelativistic circular motion $v^2/r=a$ | **ASSUMED only for orbit statements — S7** | Equations (G1.16), (G1.18), Proposition G1.10, and Corollary G1.12 |
| Equal-weight finite midpoint spectrum | **ASSUMED as the separate comparison model in Definition G1.3** | Theorem G1.11 and Corollary G1.12 |
| Screen equation and exact $f=1$ specialization | **PROVED HERE — Theorem G1.1** | All screen roots |
| Thermal-factor estimates, $\zeta(2)=\pi^2/6$, thermal-integral evaluation, and tail estimate | **PROVED HERE — Lemmas G1.2–G1.4** | All response asymptotics |
| Exact response, strict monotonicity, both limits, and positive-root uniqueness | **PROVED HERE — Theorems G1.5–G1.6** | High and deep branches |
| $a_0=6a_D/\pi^2$, high-acceleration offset, general radial exponents, and asymptotic $v^4$ relation | **PROVED HERE from the stated premises — Definition G1.5, Theorems G1.7–G1.8, Corollary G1.9** | Flat-continuum conclusions |
| Failure for $p=1$, finite-mode asymptotics, noncommuting limits, and finite-root logarithmic law | **PROVED HERE — Proposition G1.10, Theorem G1.11, Corollary G1.12** | Counterexamples and scope restrictions |
| Differentiation, integration, Taylor expansion, and one-dimensional asymptotic inversion | **Elementary mathematical operations; every non-algebraic evaluation and limit interchange used above is displayed in the proofs** | Lemmas and asymptotic theorems |

## G1.9. What this section does not prove

1. It does not construct a microscopic operator, screen, entropy, or mode spectrum realizing Premises S1–S7 or Definition G1.3. In particular, it derives neither $G$ nor a numerical value of $a_0$ or $a_D$.
2. It does not derive a spacetime metric, gravitational field equation, covariant conservation law, tensor propagation law, light-deflection or lensing law, relativistic completion, or observational test.
3. It does not make the full flat-continuum response an exact interpolation between $a=a_N$ and $a^2=a_0a_N$. The first relation requires $f=1$; the second is asymptotic for the full response. At high acceleration the actual additive correction tends to $a_D/4$, not zero.
4. It does not show that $a_0$ is universal without Premise S6, that another density exponent gives flat circular speeds, or that a fixed finite set of positive midpoint frequencies retains the continuum low-temperature coefficient.
5. It does not derive a controlled continuum or zero-gap mechanism from finite operator theory, and it does not justify exchanging the finite-mode and low-temperature limits.

The proved conclusion is therefore conditional: the explicitly postulated screen and thermal laws have a unique positive acceleration root with the stated high- and low-acceleration asymptotics. Nothing stronger about gravitation follows from this section alone.

---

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

---

# Appendix B. Reproducibility and status of computations

Exact matrix identities and counterexamples are proved in the main text.
Floating-point quadrature, numerical eigensystems, random tests, finite
differences, root solving and fitted exponents are corroboration only. A script
exit status or hash establishes reproducibility of an artifact, not mathematical
or physical truth. Physical inputs and unit conversions remain inputs even when
their arithmetic is exact.

The original 14-artifact referee suite was run with Python 3.12.14, NumPy 2.5.3,
SymPy 1.14.0, SciPy 1.18.1 and mpmath 1.3.0. Every script exited zero; every
script/output hash matched, and all 13 pre-existing stored outputs compared
byte-for-byte. The fourteenth output, `A4-reciprocity-verify.out`, is now stored
with its canonical hash. The runner is `S8-verify-all.sh`; its ledger and
expected-output hashes are in  
`S8-verification-checklist-simplify.md`.

The screen script's comparison column uses only the separately stipulated
function-to-function comparison $R(X)=X/(1-e^{-\sqrt X})$; it is neither a
galaxy data set nor a derived empirical law. Its $a_0$ value is a stipulated
physical input and its printed $\hbar$ is truncated. The resulting scale
conversions are conditional numerical substitutions, not exact physical predictions.

From the repository root, the suite is reproduced by:

```bash
bash results/zero-citation/S8-verify-all.sh "$PWD" verification-rerun
```

The later cut-section checks are reproduced separately by:

```bash
cd results/zero-citation
python3 D8-neutrino-cut-checks.py > D8-neutrino-cut-checks-rerun.out
cmp D8-neutrino-cut-checks-rerun.out D8-neutrino-cut-checks.out
```

These computations supplement, and never replace, the displayed proofs. No
observational likelihood, selection function, noise model, systematic-error
budget or experimental data set is supplied.
