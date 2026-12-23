# A9: stress/scalar baselines and logarithmic records

## 0. Scope and status

This fragment is self-contained. It proves four things.

1. Scalar baselines are invisible to every functional whose only operator argument is the non-normality commutator.
2. The conjugated spectral-gradient form is a real positive-semidefinite Gram form. Its rank and its unconjugated bilinear cousin are handled without the two overstatements in the old headline.
3. A two-sided, nonnegative scalar soft branch of finite order has even order $2m$ and line-element magnitude asymptotic to $|t|^m$. The exponent $1/2$ is excluded in that setting, but an exactly quadratic zero and a merely “touched” null set are not general conclusions.
4. For a regional compression of an orthogonal projector, the count is an exact diagonal sum, and the entropy and fluctuation are controlled by the cross-boundary block. A constant diagonal density gives volume scaling of the count. An explicit off-diagonal decay premise gives an area law for entropy and fluctuation.

The gapless logarithmic correction, the printed numerical slopes, and any physical horizon or gravitational interpretation are **not proved here**.

## 1. Numbered definitions and premises

**Definition 1 (non-normality commutator).** For $K\in M_n(\mathbb C)$, put
$$C(K):=[K,K^\dagger]=KK^\dagger-K^\dagger K,\qquad
\Phi(K):=\tfrac12\|C(K)\|_F^2=\tfrac12\operatorname{Tr}(C(K)^\dagger C(K)).$$

**Definition 2 (spectral-gradient forms).** On a real parameter patch with coordinates $x_1,\ldots,x_p$, let $a_{ki}=\partial_i\lambda_k\in\mathbb C$ and $w_k>0$, with finitely many modes (or with absolute convergence of all displayed sums). Define
$$\Sigma_{ij}:=\sum_k w_k\operatorname{Re}(\overline{a_{ki}}a_{kj}),\qquad
B_{ij}:=\sum_k w_k\operatorname{Re}(a_{ki}a_{kj}).$$
Only $\Sigma$ is called the Gram form; $B$ is its unconjugated bilinear cousin.

**Definition 3 (finite-order soft branch and line-element magnitude).** A real scalar branch $\lambda(t)$ has finite order $r\ge1$ at $t=0$ if
$$\lambda(t)=c t^r+o(|t|^r),\qquad c\ne0.$$
When $\lambda\ge0$, its line-element magnitude is $ds:=\sqrt{\lambda(t)}\,|dt|$, and “line-element exponent” means the power of $|t|$ in $\sqrt{\lambda(t)}$.

**Definition 4 (regional projector records).** Let $\Pi=\Pi^\dagger=\Pi^2$ be an orthogonal projector on a finite or infinite one-particle lattice Hilbert space, and let $A$ be finite. Put $P:=P_A$, $Q:=I-P$, and
$$C_A:=P\Pi P\big|_{\ell^2(A)},\qquad B_A:=P\Pi Q.$$
Define
$$N_A:=\operatorname{Tr}C_A,\qquad F_A:=\operatorname{Tr}C_A(I-C_A),$$
$$S_A:=-\operatorname{Tr}\big[C_A\log C_A+(I-C_A)\log(I-C_A)\big],$$
with $0\log0:=0$. Write $h(\nu):=-\nu\log\nu-(1-\nu)\log(1-\nu)$.

**Definition 5 (boundary trace-norm scale).** For finite $A$, put
$$\kappa_A:=\sum_{x\in A}\Big(\sum_{y\notin A}|\Pi_{xy}|^2\Big)^{1/2}.$$

**Premise P1 (baseline model).** A scalar baseline enters only as $K(\Lambda)=\Delta K-\Lambda I$ (or, more generally, $K(c)=K+cI$), with $\Delta K$ independent of $\Lambda$. A “commutator-only functional” has the form $J(K)=f(C(K))$, where $f$ has no separate explicit dependence on $\Lambda$ or $K$.

**Premise P2 (two-sided lapse test).** The scalar $\lambda(t)$ is nonnegative on a two-sided neighborhood of zero and satisfies Definition 3. If a matrix-model lapse is discussed at all, it is only through the additional identification $N(t)=\sqrt{\lambda(t)}$; no spacetime identification is part of the mathematics.

**Premise P3 (volume-density premise).** For the volume statement, $\Pi_{xx}=\rho$ for every site $x$ in the regions considered. Translation invariance at fixed filling is one way to obtain this premise, but only the displayed diagonal equality is used.

**Premise P4 (conditional area premise).** For a family of cubes $A_\ell$ of side $\ell$, there is a constant $C_\partial$, independent of $\ell$, such that
$$\kappa_{A_\ell}\le C_\partial\ell^{d-1}.$$
This premise is proved below from exponential off-diagonal decay; it is not silently inferred from a spectral gap.

**Premise P5 (exponential locality, one sufficient route to P4).** On $\mathbb Z^d$, there are $C_0<\infty$ and $\xi>0$ such that
$$|\Pi_{xy}|\le C_0e^{-\|x-y\|_1/\xi}\qquad(x,y\in\mathbb Z^d).$$

No other physical or analytic premise is used in a proved implication below.

## 2. Scalar-baseline blindness

### Theorem 1 (commutator and functional invariance)

For every $K\in M_n(\mathbb C)$ and $c\in\mathbb C$,
$$C(K+cI)=C(K).$$
Consequently $\Phi(K+cI)=\Phi(K)$ and, under P1,
$$J(K(\Lambda))=f(C(\Delta K))$$
is independent of $\Lambda$.

**Proof.** Expand directly:
$$\begin{aligned}
(K+cI)(K^\dagger+\bar c I)
&=KK^\dagger+\bar cK+cK^\dagger+|c|^2I,\\
(K^\dagger+\bar c I)(K+cI)
&=K^\dagger K+\bar cK+cK^\dagger+|c|^2I.
\end{aligned}$$
Subtracting cancels every term containing $c$, proving the first identity. The other assertions are immediate substitutions. $\square$

### Scope boundary

This is an exact no-go for commutator-only dependence, not a theorem that a larger action cannot contain a cosmological constant. If $f$ is allowed a separate $\Lambda$ argument, $f(C,\Lambda)=\Lambda^2$ is an immediate counterexample to the unscoped wording. Likewise, dependence on $K$ itself, its resolvent, a state, or a metric is outside Theorem 1.

## 3. The spectral-gradient Gram form

### Theorem 2 (positive semidefiniteness and rank)

The matrix $\Sigma$ is real symmetric positive semidefinite. For every real $v\in\mathbb R^p$,
$$v^{\mathsf T}\Sigma v=\sum_k w_k\left|\sum_i a_{ki}v_i\right|^2\ge0.$$
If $m$ modes have nonzero gradients, then
$$\operatorname{rank}\Sigma\le\min(p,2m).$$
In particular, $\det\Sigma\ge0$ whenever $\Sigma$ is finite-dimensional.

**Proof.** Symmetry follows from conjugating the summand and taking real parts. For real $v$, set $z_k=\sum_i a_{ki}v_i$. Then
$$\sum_{ij}v_i v_j\operatorname{Re}(\overline{a_{ki}}a_{kj})
=\operatorname{Re}(\overline{z_k}z_k)=|z_k|^2,$$
which proves the formula and positivity. For the rank statement, regard each coordinate gradient
$$u_i:=(\sqrt{w_k}a_{ki})_{k=1}^m$$
as a vector in $\mathbb C^m$ made into a real Hilbert space with inner product $\langle u,v\rangle_{\mathbb R}:=\operatorname{Re}(u^\dagger v)$. Then $\Sigma_{ij}=\langle u_i,u_j\rangle_{\mathbb R}$. For real coefficients $c$, the identities $\sum_i c_i u_i=0$ and $\Sigma c=0$ are equivalent: the first implies the second by taking inner products, while $\Sigma c=0$ implies $0=c^{\mathsf T}\Sigma c=\|\sum_i c_i u_i\|^2$. Thus the Gram matrix and the spanning vectors have kernels of the same dimension, hence equal rank. That real span lies in a real $2m$-dimensional space and also has at most $p$ generators. $\square$

### Counterexample 1 (one complex gradient need not give rank one)

Take one mode, two real parameters, and
$$\lambda(x,y)=x+iy,\qquad a=(1,i).$$
Then $\Sigma=I_2$, whose rank is two. Thus a rank-one assertion from a single independent complex gradient is false. Theorem 2 gives only rank at most two in this case.

### Counterexample 2 (the bilinear cousin can be indefinite, but nonreality does not force this)

For the same $a=(1,i)$,
$$B=\operatorname{Re}(aa^{\mathsf T})=\begin{pmatrix}1&0\\0&-1\end{pmatrix},$$
so the unconjugated form can indeed be indefinite. But in one parameter:

- $\lambda(x)=ix$ has nonreal spectrum away from $x=0$ and $B=(-1)$, which is negative definite, not indefinite;
- $\lambda(x)=(1+i)x$ has $B=(0)$.

Hence “nonreal spectrum implies an indefinite bilinear form” is false. If all gradients are real, $\Sigma=B$.

## 4. Corrected lapse obstruction

### Theorem 3 (finite-order nonnegative zero)

Under P2, the order in Definition 3 is even, say $r=2m$, and $c>0$. Moreover,
$$\sqrt{\lambda(t)}=\sqrt c\,|t|^m(1+o(1)).$$
Thus a two-sided finite-order Gram zero cannot give line-element exponent $1/2$. The minimal nonflat order gives exponent $1$; higher integer exponents are allowed.

**Proof.** Dividing the expansion by $|t|^r$ gives
$$\lambda(t)/|t|^r=c(t/|t|)^r+o(1).$$
If $r$ is odd, the two one-sided limits have opposite nonzero signs, contradicting two-sided nonnegativity. Therefore $r$ is even. Once $r=2m$, nonnegativity forces $c>0$, and
$$\lambda(t)=c|t|^{2m}(1+o(1)).$$
Taking square roots and using $\sqrt{1+u}=1+o(1)$ as $u\to0$ proves the asymptotic. Exponent $1/2$ would require $m=1/2$, impossible for integer $m$. $\square$

### Corollary 3.1 (the precise non-extremal-coordinate exclusion)

If a proposed lapse is literally $N(t)=\sqrt{\lambda(t)}$, with $\lambda$ a two-sided nonnegative finite-order soft branch, then $N(t)$ cannot behave as a nonzero constant times $|t|^{1/2}$. It behaves as $|t|^m$ for some positive integer $m$, unless the branch is flat and has no finite-order exponent.

### Counterexamples and fences for Corollary 3.1

1. **Higher order.** $\lambda(t)=t^4$ is a PSD scalar Gram example and gives $\sqrt\lambda=t^2$, not $|t|$. Automatic “exactly double zero” wording is false.
2. **Flat order.** $\lambda(0)=0$ and $\lambda(t)=e^{-1/t^2}$ for $t\ne0$ is smooth and nonnegative but has no finite-order expansion with $c\ne0$.
3. **One-sided domains.** On $t\ge0$, $\lambda(t)=t$ is nonnegative and gives $\sqrt\lambda=t^{1/2}$. The parity argument requires a two-sided parameter neighborhood.
4. **Meaning of “touch”.** Positivity forbids a sign crossing; it does not forbid a path to pass through the zero locus. Both $\lambda(t)=t^2$ and $\lambda(t)=t^4$ vanish at a point through which the parameter path continues.
5. **No horizon identification.** The theorem concerns a power in the chosen parameter. It does not identify that parameter with a horizon radial coordinate or proper distance, and it does not turn $N$ into a spacetime lapse.

## 5. Exact regional projector algebra

### Lemma 4 (compression and cross-boundary block)

With the notation of Definition 4, $0\le C_A\le I$ and
$$C_A-C_A^2=B_AB_A^\dagger.$$
Consequently
$$N_A=\sum_{x\in A}\Pi_{xx},\qquad F_A=\|B_A\|_F^2.$$
If $\nu_j$ are the eigenvalues of $C_A$, then $0\le\nu_j\le1$, $N_A=\sum_j\nu_j$, $F_A=\sum_j\nu_j(1-\nu_j)$, and $S_A=\sum_jh(\nu_j)$.

**Proof.** Positivity and the upper bound follow from $C_A=(P\Pi P)|_A$ and $0\le\Pi\le I$. Direct insertion of $P+Q=I$ gives
$$C_A-C_A^2=P\Pi P-P\Pi P\Pi P=P\Pi Q\Pi P=B_AB_A^\dagger$$
on $\ell^2(A)$. The trace of a compression is the sum of diagonal entries, and $\operatorname{Tr}B_AB_A^\dagger=\|B_A\|_F^2$. Spectral decomposition of the Hermitian matrix $C_A$ gives the remaining formulas. $\square$

### Lemma 5 (an elementary entropy inequality)

For $0\le\nu\le1$,
$$0\le h(\nu)\le\sqrt2\,\sqrt{\nu(1-\nu)}.$$

**Proof.** For $0<t<1$, put $u=-\tfrac12\log t\ge0$. Then
$$-\log t=2u\le2\sinh u=t^{-1/2}-t^{1/2}.$$
Applying this at $t=\nu$ and $t=1-\nu$ yields
$$\begin{aligned}
h(\nu)
&\le \sqrt\nu(1-\nu)+\nu\sqrt{1-\nu}\\
&=\sqrt{\nu(1-\nu)}\big(\sqrt{1-\nu}+\sqrt\nu\big)
\le\sqrt2\,\sqrt{\nu(1-\nu)},
\end{aligned}$$
where the last step uses $(\sqrt\nu+\sqrt{1-\nu})^2\le2$. The endpoint conventions preserve the inequality. $\square$

### Theorem 6 (entropy and fluctuation are boundary-block quantities)

Let $\|B_A\|_1$ denote the trace norm (the sum of singular values). Then
$$S_A\le\sqrt2\,\|B_A\|_1,\qquad F_A\le\|B_A\|_1,$$
and
$$\|B_A\|_1\le\kappa_A.$$
Therefore P4 implies
$$S_{A_\ell}\le\sqrt2\,C_\partial\ell^{d-1},\qquad
F_{A_\ell}\le C_\partial\ell^{d-1}.$$

**Proof.** Let $s_j\ge0$ be the singular values of $B_A$. By Lemma 4, the numbers $s_j^2$ are the eigenvalues $\nu(1-\nu)$ of $C_A-C_A^2$, including zeros. Hence
$$\sum_j s_j=\sum_\nu\sqrt{\nu(1-\nu)}=\|B_A\|_1.$$
Lemma 5 then gives the entropy bound. Since $B_A$ is a product of orthogonal projections, $0\le s_j\le1$, so $s_j^2\le s_j$; summing gives $F_A\le\|B_A\|_1$.

For the row bound, write $e_x$ for the basis vector at $x\in A$ and $b_x$ for the row vector $(B_{xy})_{y\notin A}$. Then $B_A=\sum_{x\in A}e_x b_x^{\mathsf T}$. Each summand has rank at most one; its only possible nonzero singular value is $\|e_x\|_2\|b_x\|_2=\|b_x\|_2$, as follows by forming its product with its adjoint. The triangle inequality for trace norm gives
$$\|B_A\|_1\le\sum_{x\in A}\|b_x\|_2=\kappa_A.$$
Substitution of P4 completes the proof. $\square$

### Corollary 6.1 (finite-rank version)

If $\operatorname{rank}B_A=r_A$, then at most $r_A$ eigenvalues $\nu$ have $0<\nu<1$, and
$$S_A\le r_A\log2,\qquad F_A\le r_A/4.$$

**Proof.** The rank of $B_AB_A^\dagger$ equals that of $B_A$: $B_AB_A^\dagger x=0$ implies $0=x^\dagger B_AB_A^\dagger x=\|B_A^\dagger x\|^2$, so the two kernels agree. Hence at most $r_A$ values $\nu(1-\nu)$ are nonzero. Every other $\nu$ is $0$ or $1$ and contributes zero to both records. Use $h(\nu)\le\log2$ and $\nu(1-\nu)\le1/4$ on the remaining eigenvalues. $\square$

## 6. Count-volume versus trace-log-area

### Theorem 7 (exact count volume)

Under P3,
$$N_A=\rho|A|.$$
For a cube $A_\ell$ with $\ell^d$ sites,
$$N_{A_\ell}=\rho\ell^d.$$
Thus the count has exact volume scaling, independently of any entropy area law.

**Proof.** Combine Lemma 4 with P3: $\sum_{x\in A}\Pi_{xx}=\sum_{x\in A}\rho=\rho|A|$. A $d$-dimensional cubic lattice region of side $\ell$ has $\ell^d$ sites. $\square$

### Theorem 8 (exponential locality implies the area premise)

Assume P5 and let $A_\ell=\{0,\ldots,\ell-1\}^d\subset\mathbb Z^d$. Then there is $C_\partial=C_\partial(d,C_0,\xi)<\infty$ such that
$$\kappa_{A_\ell}\le C_\partial\ell^{d-1}.$$
Consequently, by Theorem 6,
$$S_{A_\ell}\le\sqrt2\,C_\partial\ell^{d-1},\qquad F_{A_\ell}\le C_\partial\ell^{d-1}.$$

**Proof.** For $x\in A_\ell$, let
$$r(x):=\operatorname{dist}_1(x,\mathbb Z^d\setminus A_\ell)
=1+\min_i\{x_i,\ell-1-x_i\}.$$
P5 gives
$$\sum_{y\notin A_\ell}|\Pi_{xy}|^2
\le C_0^2\sum_{\|z\|_1\ge r(x)}e^{-2\|z\|_1/\xi}
=:C_0^2T(r(x)).$$
Let $b_\ell(r):=\#\{x\in A_\ell:r(x)=r\}$. For fixed $r$, the minimizing coordinate value can occur on at most $2d$ inward face layers, each containing at most $\ell^{d-1}$ points; hence
$$b_\ell(r)\le2d\ell^{d-1}.$$
It follows that
$$\kappa_{A_\ell}\le C_0\sum_{r\ge1}b_\ell(r)\sqrt{T(r)}
\le2dC_0\ell^{d-1}\sum_{r\ge1}\sqrt{T(r)}.$$
It remains to prove that the last sum is finite. The number of lattice points on an $\ell^1$ sphere is
$$N_d(0)=1,\qquad N_d(k)=\sum_{j=1}^{\min(d,k)}\binom dj2^j\binom{k-1}{j-1}\quad(k\ge1),$$
by choosing the nonzero coordinates, their signs, and a composition of $k$ into positive magnitudes. Thus $N_d(k)$ is polynomial of degree at most $d-1$. With $q=e^{-2/\xi}<1$, there are constants $C_d,C_{d,q}$ such that
$$\begin{aligned}
T(r)&=\sum_{k\ge r}N_d(k)q^k
\le C_d\sum_{n\ge0}(1+r+n)^{d-1}q^{r+n}\\
&\le C_d(1+r)^{d-1}q^r\sum_{n\ge0}(1+n)^{d-1}q^n
\le C_{d,q}(1+r)^{d-1}q^r.
\end{aligned}$$
Therefore $\sqrt{T(r)}$ is bounded by a polynomial times $e^{-r/\xi}$, whose sum over $r$ is finite. Defining $C_\partial$ to be $2dC_0$ times that finite sum proves the claim. $\square$

### Corollary 8.1 (finite-range projector, explicit rank constant)

If instead $\Pi_{xy}=0$ whenever $\|x-y\|_1>R$, then rows of $B_{A_\ell}$ vanish outside the inner boundary shell of thickness $R$. That shell has at most $2dR\ell^{d-1}$ sites, so
$$S_{A_\ell}\le(2dR\log2)\ell^{d-1},\qquad F_{A_\ell}\le\tfrac{dR}{2}\ell^{d-1}.$$

**Proof.** Apply Corollary 6.1 with $r_{A_\ell}\le2dR\ell^{d-1}$. $\square$

### Theorem 9 (exact conditional criterion for a logarithmic area correction)

For any family of regions, let
$$M_A:=\#\{\nu:0<\nu<1\}.$$
Then $S_A\le M_A\log2$. If $M_{A_\ell}\le C\ell^{d-1}\log\ell$, then $S_{A_\ell}$ has the corresponding logarithmic-area upper bound. Conversely, if at least $m_{A_\ell}$ eigenvalues lie in $[\delta,1-\delta]$ for some fixed $0<\delta\le1/2$, then
$$S_{A_\ell}\ge m_{A_\ell}h(\delta).$$

**Proof.** Every intermediate eigenvalue contributes at most $\log2$, while $0$ and $1$ contribute zero. For the lower bound, $h'(\nu)=\log((1-\nu)/\nu)$ and $h(\nu)=h(1-\nu)$, so $h$ increases on $[0,1/2]$, decreases on $[1/2,1]$, and is symmetric about $1/2$. Therefore $h(\nu)\ge h(\delta)$ throughout $[\delta,1-\delta]$. $\square$

Theorem 9 isolates the extra spectral input needed for a gapless logarithmic correction. It does not manufacture that input.

## 7. Failed directions and counterexamples

1. **Volume count alone does not imply a nonzero area record.** The orthogonal projector $\Pi=I$ satisfies P3 with $\rho=1$ and gives $N_A=|A|$, but $C_A=I$, $B_A=0$, and $S_A=F_A=0$. Similarly $\Pi=0$ gives all three records zero.
2. **A spectral gap was not used as a synonym for locality.** The proved area implication starts from P4 or P5. Deriving P5 from a gap of a particular Hamiltonian requires a separate operator-dependent argument and is not claimed.
3. **The gapless logarithmic law does not follow from the finite algebra.** Theorems 6–8 give area upper bounds under locality. Theorem 9 shows exactly what eigenvalue-count information would yield a logarithm, but no such count is derived here.
4. **The old automatic rank-one and exactly-quadratic statements fail.** Counterexample 1 and the examples after Corollary 3.1 are explicit counterexamples.
5. **No broad physical no-go follows.** Theorem 1 does not exclude a cosmological constant in a functional with other arguments, and Theorem 3 does not exclude a square-root lapse on a one-sided parameter domain or after a different parameter identification.

## 8. PREMISES LIST

| Premise/input | Status in this fragment | Where used |
|---|---|---|
| Finite complex matrices; $K(c)=K+cI$ | Definition/algebraic hypothesis | Theorem 1, proved |
| $f$ has no explicit $\Lambda$ or $K$ argument | Essential scoping assumption | Theorem 1 functional conclusion |
| Complex gradients and positive weights; convergent sums | Definition/hypothesis | Theorem 2, PSD and rank proved |
| Two-sided nonnegative scalar branch with nonzero finite-order expansion | Essential regularity hypothesis | Theorem 3, even order and exponent proved |
| $\Pi$ is an orthogonal projector and $A$ is finite | Definition/hypothesis | Lemmas 4–6, proved algebraically |
| $\Pi_{xx}=\rho$ | Assumed; not derived | Theorem 7 volume law |
| $\kappa_{A_\ell}\le C_\partial\ell^{d-1}$ | Conditional area premise | Theorem 6 area bounds |
| Exponential off-diagonal decay P5 | Assumed sufficient condition, not derived from a gap | Theorem 8 proves P4 from it |
| Finite propagation range | Alternative assumed sufficient condition | Corollary 8.1 proves area bounds |
| Intermediate-eigenvalue counts | Explicit conditional hypothesis only | Theorem 9 logarithmic bounds |

All analytical steps used in the proofs—Gram positivity, Taylor parity, projection algebra, the entropy inequality, singular-value bookkeeping, and the exponential lattice-tail summation—are proved above. No external theorem or citation is used.

## 9. Explicitly not proved

- No value or physical necessity of a cosmological constant.
- No universal sign structure for the unconjugated bilinear form.
- No exactly quadratic zero, no finite exponent for a flat zero, and no one-sided square-root exclusion.
- No identification of a Gram zero with a horizon or of $\sqrt\lambda$ with a physical lapse.
- No derivation of exponential projector decay from a Hamiltonian spectral gap.
- No nonzero lower bound or asymptotic area coefficient; the locality arguments prove area upper bounds.
- No gapless $\ell^{d-1}\log\ell$ theorem for a specific hopping model, and none of the printed numerical slopes, residuals, or fit percentages.
- No gravitational field equation, force law, entropy identification, or spacetime dynamics.
