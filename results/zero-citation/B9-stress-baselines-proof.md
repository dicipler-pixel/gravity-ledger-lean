# B9: independent stress, scalar-baseline, and trace-record derivation

## Scope and method

Only the definitions and statements were taken from Edition 8. The arguments below were rebuilt from matrix adjoints, vector Gram products, Taylor factorisation, and finite traces. They extend the printed arguments by treating an arbitrary functional of the commutator, by giving exact rank and indefiniteness examples, by separating matrix-entry zeros from quadratic-form zeros, and by deriving the generic volume term of a raw trace-log. No proof display from the manuscript is reused.

Throughout, $K\in M_n(\mathbb C)$, $K^\dagger$ is its conjugate transpose, and $[X,Y]=XY-YX$.

## 1. Scalar baselines and the non-normality commutator

Define
$$C(K):=[K,K^\dagger]=KK^\dagger-K^\dagger K.$$
For every $z\in\mathbb C$, direct expansion gives
$$
\begin{aligned}
C(K+zI)
&=(K+zI)(K^\dagger+\bar zI)-(K^\dagger+\bar zI)(K+zI)\\
&=KK^\dagger-K^\dagger K
 +\bar zK-\bar zK+zK^\dagger-zK^\dagger+|z|^2I-|z|^2I\\
&=C(K).
\end{aligned}
$$
This uses no normality, invertibility, or spectral hypothesis.

**General blindness corollary (proved here).** Let $F$ be any function whatsoever on $M_n(\mathbb C)$. Then
$$F(C(K+zI))=F(C(K))\qquad(z\in\mathbb C).$$
Thus, if a parameter $\Lambda$ enters only through $K_\Lambda=K_0+s(\Lambda)I$, every functional depending on $K_\Lambda$ solely through $C(K_\Lambda)$ is independent of $\Lambda$. No regularity of $F$ and no linearity of $s$ are needed. In particular, this proves the claimed blindness for the squared Frobenius norm and for every other commutator-only diagnostic.

This is not a theorem about an action that also depends directly on $K$, its trace, a projector, a metric, or $\Lambda$. For example,
$$\operatorname{Tr}(K+zI)=\operatorname{Tr}K+nz,$$
so allowing the trace of $K$ immediately breaks shift blindness.

The scalar nature of the insertion is also essential. For real $\lambda$, put
$$
K_\lambda=\begin{pmatrix}\lambda&1\\0&0\end{pmatrix}
 =K_0+\lambda\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$
An exact multiplication gives
$$
C(K_\lambda)=\begin{pmatrix}1&-\lambda\\-\lambda&-1\end{pmatrix},
\qquad
\frac12\|C(K_\lambda)\|_F^2=1+\lambda^2.
$$
Hence a non-scalar baseline insertion can be visible to the same commutator diagnostic.

**Corrected zero-citation statement.** No functional solely of $[K,K^\dagger]$ detects a parameter that enters $K$ exclusively as a scalar multiple of $I$. This algebraic statement alone does not determine how a cosmological constant can enter a physical model.

## 2. Spectral-gradient Gram geometry

Let $A=(a_{ni})\in M_{m\times r}(\mathbb C)$, with $a_{ni}=\partial_i\lambda_n$ where these derivatives are assumed to exist. Define
$$\Sigma_{ij}=\operatorname{Re}\sum_n\overline{a_{ni}}a_{nj},
\qquad\text{so that}\qquad \Sigma=\operatorname{Re}(A^\dagger A).$$
For $v\in\mathbb R^r$,
$$
v^T\Sigma v
 =\operatorname{Re}(v^\dagger A^\dagger Av)
 =\|Av\|^2\geq0.
$$
Consequently $\Sigma$ is real symmetric positive semidefinite, and its real kernel is exactly $\{v\in\mathbb R^r:Av=0\}$. This proof is independent of Hermiticity of the matrix whose eigenvalues are being differentiated.

### 2.1 A paired complex spectrum need not give real rank one

Take the two smooth complex eigenvalue functions
$$\lambda_+(x,y)=x+iy,\qquad \lambda_-(x,y)=-(x+iy).$$
Their gradient rows are $a_+=(1,i)$ and $a_-=(-1,-i)$. Therefore
$$
A^\dagger A=2\begin{pmatrix}1&i\\-i&1\end{pmatrix},
\qquad
\Sigma=\begin{pmatrix}2&0\\0&2\end{pmatrix}.
$$
So $\lambda_-=-\lambda_+$ is compatible with real rank two. Rank one requires an additional real alignment of the real and imaginary gradient parts, not merely spectral pairing.

### 2.2 Removing conjugation really can destroy positivity

For the same $A$, the unconjugated real form is
$$
T:=\operatorname{Re}(A^T A)
 =2\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
$$
It has inertia one positive, one negative, no zeros; explicitly $(0,1)T(0,1)^T=-2$. Thus the unconjugated form is not positive semidefinite in general. Conversely, real gradients give $T=\Sigma=A^TA\geq0$, so indefiniteness is possible, not compulsory.

### 2.3 Precise zero-order lemma

**Lemma (proved here).** Suppose $q:(-\varepsilon,\varepsilon)\to[0,\infty)$ is smooth, $q(0)=0$, and zero is a zero of finite order $p$. Then $p$ is even and the first nonzero Taylor coefficient is strictly positive.

Indeed, finite order means $q(t)=t^ph(t)$ with $h$ continuous near zero and $h(0)\ne0$. If $p$ were odd, $t^p$ would change sign at zero while $h(t)$ kept the sign of $h(0)$, forcing $q(t)<0$ on one side. This is a contradiction.

For every fixed real $v$, the Gram quadratic form
$$q_v(t)=v^T\Sigma(t)v=\|A(t)v\|^2$$
satisfies the lemma whenever it is two-sided smooth and has a finite-order zero. The same statement applies to each diagonal entry $\Sigma_{ii}$, and to $\det\Sigma$ when it is smooth and has a finite-order zero. It does not apply to an identically zero function, which has no finite order, or to a flat zero of infinite order. The order can be four, six, or any other even integer: in one dimension $A(t)=(t^m)$ gives $\Sigma(t)=q(t)=t^{2m}$.

The phrase “the Gram form has even-order zeros” is false if read entry-by-entry. Take two real gradient rows $a_1(t)=(t,t^2)$ and $a_2(t)=(0,t^2)$. Then
$$
\Sigma(t)=A(t)^TA(t)
 =\begin{pmatrix}t^2&t^3\\t^3&2t^4\end{pmatrix},
 \qquad \det\Sigma(t)=t^6.
$$
It is positive semidefinite on a two-sided neighbourhood, but $\Sigma_{12}=t^3$ has an odd-order zero. The valid assertion concerns nonnegative scalar quadratic forms (and the leading nonzero order of the whole Gram matrix), not every matrix entry.

### 2.4 What this proves about a lapse

Assume all of the following:

* the squared lapse on a two-sided smooth path is exactly $N^2(t)=q_v(t)$, or differs from it by a smooth factor nonzero at the wall;
* $q_v$ has a finite-order zero at $t=0$;
* “non-extremal” means a simple zero $N^2(t)\sim ct$ with $c\ne0$.

The lemma excludes that simple zero. In the double-zero example $N^2=t^2$, the positive lapse is $N=|t|$, which is not two-sided differentiable at the wall. This is the precise content of “no non-extremal lapse from a Gram-form geometry.”

The unqualified headline is false. On the one-sided domain $t\geq0$, take $A(t)=(\sqrt t)$ and hence $\Sigma(t)=N^2(t)=(t)$. This is a positive Gram form with a simple zero. It does not contradict the lemma: $A$ is not differentiable at zero and has no two-sided smooth extension there. A physical lapse identification, the two-sided hypothesis, and finite order are therefore indispensable premises.

## 3. Count volume versus trace-log area

For a finite positive matrix $H$ and a full-spectrum selection, define
$$N(H)=\operatorname{Tr}I=n,\qquad Z(H)=\operatorname{Tr}\log H=\log\det H=\sum_{j=1}^n\log\lambda_j.$$
The second equality uses positive eigenvalues and the principal logarithm. Two exact operations show that count and trace-log carry different information:

* $N(H\oplus I_r)=N(H)+r$ but $Z(H\oplus I_r)=Z(H)$: adding unit modes changes count without changing trace-log.
* For $s>0$, $N(sH)=N(H)$ but $Z(sH)=Z(H)+n\log s$: scaling eigenvalues changes trace-log without changing count.

There is consequently no universal implication from a count asymptote to a trace-log asymptote.

A conditional continuum calculation makes the missing area-law premise explicit. Suppose modes are indexed by $k\in\mathbb Z^d$, the selected momenta are $k/\ell\in\Omega$, and the lattice-point asymptote is assumed. Then
$$
N_\ell=\#\{k:k/\ell\in\Omega\}
 =\ell^d\operatorname{vol}(\Omega)+o(\ell^d).
$$
If, in addition, eigenvalues obey $\lambda_{\ell,k}=\rho(k/\ell)$ and the Riemann sums for $\log\rho$ converge, then
$$
Z_\ell=\sum_{k/\ell\in\Omega}\log\rho(k/\ell)
 =\ell^d\int_\Omega\log\rho(u)\,du+o(\ell^d).
$$
Thus a raw trace-log generically has a volume term. A gapped positive smooth $\rho$ makes this Riemann-sum argument particularly direct. An area law requires the volume coefficient to vanish or be subtracted, together with further spectral asymptotics controlling the remaining terms; it does not follow from the trace formula.

An exact finite family already defeats the universal headline. In spatial dimension $d$, let $H_\ell=2I_{\ell^d}$. Then
$$N_\ell=\ell^d,\qquad Z_\ell=\ell^d\log2.$$
For example, at $\ell=2,d=2$, $H_2=2I_4$ has count four and trace-log $4\log2$, not an area-scaled value. The reported numerical lattice fits may still be correct for their particular subtracted observable and model, but “count is volume, trace-log is area” is not a general theorem from the stated finite definitions.

**Corrected zero-citation statement.** Under explicit lattice-point and spectral Riemann-sum hypotheses, count has a volume leading term and raw trace-log has the displayed integral asymptote. An area law for a specified subtracted trace-log observable is a separate, model-dependent asymptotic claim. Numerical slopes must be stated as numerical evidence for that specified model, not as a consequence of Propositions 18–20.

## 4. Premise ledger

### Proved here without additional hypotheses

* The exact scalar-shift identity $C(K+zI)=C(K)$ and invariance of every commutator-only functional.
* The exact non-scalar insertion matrix and its varying commutator norm.
* Positivity and the kernel formula for the conjugated finite spectral-gradient Gram form.
* Rank two for the paired gradients $(1,i)$ and $-(1,i)$, and indefiniteness of their unconjugated form.
* Even order for every two-sided smooth, nonnegative scalar with a finite-order zero.
* The exact two-mode Gram matrix with an odd-order off-diagonal entry.
* Finite count/trace-log identities, the unit-mode and scaling examples, and the exact $2I_{\ell^d}$ family.

### Proved here conditionally

* The volume asymptotes for $N_\ell$ and $Z_\ell$, conditional on the explicitly displayed lattice-point and Riemann-sum hypotheses.
* Exclusion of a simple-zero squared lapse, conditional on its identification with a fixed-direction Gram quadratic form, two-sided smoothness, finite order, and a nonvanishing extra lapse factor.

### Assumed, not supplied by the finite algebra

* For a cosmological-constant exclusion: that $\Lambda$ enters only by a scalar identity shift and the functional has no other $K$- or $\Lambda$-dependence.
* For spectral gradients: existence of the required derivatives and a finite mode sum.
* For a lapse theorem: the physical map from $\Sigma$ to $N^2$, the two-sided parameter domain, finite-order degeneracy, and the definition of non-extremality.
* For numerical volume/area claims: the precise operator, region and subtraction definitions, spectrum positivity and log branch, boundary conditions, ultraviolet regime, lattice/continuum asymptotics, and the raw data behind the fits.

## 5. Edition 8 corrections for this direction

* Proposition 18 is correct; Appendix D item 5 is too broad unless “solely of the commutator” and “scalar identity insertion only” are restored. It cannot rule out other physical couplings of $\Lambda$.
* Proposition 19's positivity is correct. Its final zero-order sentence must refer to fixed-direction nonnegative quadratic forms, not arbitrary entries; the displayed $\Sigma_{12}=t^3$ is an exact counterexample to an entrywise reading.
* Appendix D item 6 is too broad as printed. The valid no-simple-zero lapse statement needs the two-sided, finite-order, and lapse-identification hypotheses above; the one-sided $\Sigma(t)=(t)$ is a counterexample otherwise.
* Appendix D item 4's headline is not universally true for raw count and trace-log. The exact family $H_\ell=2I_{\ell^d}$ gives both a count and a trace-log volume law. Retain the printed slopes only as model-specific numerical statements with their subtraction and fitting definitions supplied.
