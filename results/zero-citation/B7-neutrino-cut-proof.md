# Independent reconstruction of the neutrino cut

## Scope and conventions

All matrices in the general cut and speed results are finite. The inner product is conjugate-linear in its first argument, $X^*=X^\dagger$, and

$$\|X\|_F^2=\sum_{ij}|X_{ij}|^2=\operatorname{Tr}(X^*X),\qquad q(X)=\frac12\operatorname{Re}\operatorname{Tr}(X^2).$$

Finite cyclicity follows by writing $\operatorname{Tr}(XY)=\sum_{ij}X_{ij}Y_{ji}$ and interchanging the two summation indices. I use Cauchy--Schwarz only with its equality case. For completeness, if $x\ne0$, put $a=\langle x|y\rangle/\|x\|^2$ and $s=y-ax$. Then $\langle x|s\rangle=0$, so

$$\|y\|^2=|a|^2\|x\|^2+\|s\|^2\ge \frac{|\langle x|y\rangle|^2}{\|x\|^2},$$

with equality exactly when $s=0$.

## 1. The cut weight, from the residual vector

**Theorem 1.** Let $H=H^*$ and let $P=uu^*$ for a unit vector $u$, with $Q=I-P$. Define $B=QHP$ and

$$E_B=\|PHQ\|_F^2.$$

Then every quantity below equals the same nonnegative real number:

$$\|PHQ\|_F^2,\quad \|QHu\|^2,\quad \frac12\|[H,P]\|_F^2,\quad
\operatorname{Tr}(BB^*),\quad -q([H,P]),\quad q(-i[H,P]),$$

and

$$\operatorname{Var}_u(H)=\langle u|H^2|u\rangle-\langle u|Hu\rangle^2.$$

**Independent derivation.** Split $Hu$ into its kept and discarded components:

$$Hu=\alpha u+r,\qquad \alpha=\langle u|Hu\rangle\in\mathbb R,\qquad r=QHu.$$

Thus $B=ru^*$, $B^*=ur^*$, and in the orthogonal decomposition $P\mathbb C^n\oplus Q\mathbb C^n$,

$$H=\begin{pmatrix}\alpha&r^*\\r&K\end{pmatrix},\qquad
C:=[H,P]=\begin{pmatrix}0&-r^*\\r&0\end{pmatrix}.$$

The diagonal block $K$ plays no role. Direct multiplication gives

$$C^2=\begin{pmatrix}-r^*r&0\\0&-rr^*\end{pmatrix},\qquad C^*=-C.$$

Also $r^*r=\operatorname{Tr}(rr^*)=\|r\|^2$. Consequently

$$\operatorname{Tr}(C^2)=-2\|r\|^2,\qquad
\|C\|_F^2=\operatorname{Tr}(C^*C)=-\operatorname{Tr}(C^2)=2\|r\|^2.$$

Since $PHQ=B^*$ and $BB^*=rr^*$ on the discarded block, their two Frobenius/trace expressions are both $\|r\|^2$. The two signs follow without any real-part ambiguity:

$$q(C)=\frac12\operatorname{Tr}(C^2)=-\|r\|^2,\qquad
(-iC)^2=-C^2,$$

so $q(-iC)=\|r\|^2$. Finally, $B=ru^*$ gives $\|QHP\|_F^2=\|QHu\|^2$, and Hermiticity gives

$$\langle u|H^2|u\rangle=\|Hu\|^2=|\alpha|^2+\|r\|^2,
\qquad \langle u|Hu\rangle^2=\alpha^2.$$

This proves the variance equality. Moreover $E_B=0$ exactly when $r=0$, equivalently when $u$ is an eigenvector of $H$, equivalently when $[H,P]=0$. $\square$

Only the residual-vector and variance forms use rank one. For an orthogonal projector $P$ of arbitrary rank, exactly the same block calculation proves

$$\|PHQ\|_F^2=\frac12\|[H,P]\|_F^2=\operatorname{Tr}(BB^*)=-q([H,P])=q(-i[H,P]).$$

## 2. The angular coefficients and the sound-speed normalization

On $[-1,1]$ with unweighted integration, define the first three normalized angular functions directly:

$$e_0=\frac1{\sqrt2},\qquad e_1=\sqrt{\frac32}\,\mu,\qquad
e_2=\sqrt{\frac58}\,(3\mu^2-1).$$

The elementary integral $\int_{-1}^1\mu^{2j}\,d\mu=2/(2j+1)$, obtained from the antiderivative, shows that these three functions are orthonormal. Direct integration also gives

$$c_0:=\langle e_1|\mu|e_0\rangle
=\frac{\sqrt3}{2}\int_{-1}^1\mu^2\,d\mu=\frac1{\sqrt3},$$

and

$$c_1:=\langle e_2|\mu|e_1\rangle
=\frac{\sqrt{15}}4\int_{-1}^1(3\mu^4-\mu^2)\,d\mu
=\frac{\sqrt{15}}4\frac8{15}=\frac2{\sqrt{15}}.$$

Hence $c_0^2=1/3$ and $c_1^2=4/15$. In fact $\mu e_0=c_0e_1$ exactly, not merely in a three-state truncation. Therefore, for $H=k\mu$ and $P=e_0e_0^*$, Theorem 1 yields

$$E_B=k^2c_0^2=\frac{k^2}{3},\qquad \sqrt{E_B}=\frac{|k|}{\sqrt3}.$$

For $k\ge0$, defining the normalized sound speed by $c_s=1/\sqrt3$ gives $\sqrt{E_B}=kc_s$ and $E_B=c_s^2k^2$. The algebraic value is proved here; identifying this dimensionless number with a physical radiation sound speed is a model calibration, not another matrix theorem.

## 3. Non-normality as a sum over links

**Theorem 2.** On a chain indexed by $0,\ldots,n-1$, let $D$ be real diagonal and let $A$ be anti-Hermitian and tridiagonal, with

$$A_{\ell,\ell+1}=-ia_\ell,\qquad a_\ell\in\mathbb R.$$

Anti-Hermiticity gives $A_{\ell+1,\ell}=-ia_\ell$; an imaginary diagonal part of $A$ is allowed and will drop out. For $L=A+D$,

$$\frac18\|[L,L^*]\|_F^2
=\sum_{\ell=0}^{n-2}a_\ell^2(D_{\ell+1}-D_\ell)^2.$$

**Independent derivation.** Since $L^*=-A+D$,

$$[L,L^*]=[A+D,-A+D]=2[A,D].$$

For any matrix entry, $[A,D]_{ij}=A_{ij}(D_j-D_i)$. Writing $\Delta_\ell=D_{\ell+1}-D_\ell$, the upper and lower entries of the $\ell$th link are respectively

$$-ia_\ell\Delta_\ell,\qquad +ia_\ell\Delta_\ell.$$

All other entries vanish, including those coming from the diagonal of $A$. The two entries of each link have equal squared modulus, hence

$$\|[A,D]\|_F^2=2\sum_\ell a_\ell^2\Delta_\ell^2.$$

Multiplication by $\|2[A,D]\|_F^2/8$ proves the formula. $\square$

For one rate, $D_0=0$ and $D_\ell=-\kappa$ for $\ell\ge1$. Only $\Delta_0=-\kappa$ is nonzero, so the energy is $\kappa^2k^2/3$. For two rates,

$$D=(0,-\kappa_1,-\kappa_2,-\kappa_2,\ldots),$$

only $\Delta_0=-\kappa_1$ and $\Delta_1=\kappa_1-\kappa_2$ survive. With $a_\ell=kc_\ell$, the energy is therefore

$$\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.$$

On an infinite chain, the formula is a finite real identity only after assuming that the displayed sum converges and the relevant matrices have finite Frobenius norm. For the one- and two-rate profiles this is immediate because only finitely many links contribute. Without such a scope condition, a general infinite-chain reading can produce unbounded operators or infinite on both sides; the safe statement is finite-chain first, followed by a convergent-sum limit.

## 4. Kept-population speed limit and its equality case

**Theorem 3.** Let $H=H^*$, $P=uu^*$, $Q=I-P$, and let $\gamma(t)\ge0$ be a scalar. Assume $v$ is differentiable and satisfies

$$\dot v=-(iH+\gamma(t)Q)v,\qquad \|v(0)\|=1.$$

Put

$$z=\langle u|v\rangle,\quad w=Qv,\quad A=|z|^2,\quad N=\|v\|^2,\quad r=QHu,\quad E_B=\|r\|^2.$$

Then $A\le N\le1$, and at every time one has the stronger norm-resolved bound

$$\dot A^2\le4E_BA(N-A),$$

followed by

$$\boxed{\dot A^2\le4E_BA(1-A)}.$$

**Independent derivation.** Orthogonality gives $N=A+\|w\|^2$, so $\|w\|^2=N-A$. The scalar damping and Hermiticity give

$$\dot N=2\operatorname{Re}\langle v|\dot v\rangle=-2\gamma\|w\|^2\le0,$$

hence $N\le1$ and $A\le N\le1$. Since $PQ=0$, the damping term does not enter $\dot A$. Using the orthogonal splitting $v=zu+w$,

$$\langle Pv|H|Pv\rangle=A\langle u|H|u\rangle\in\mathbb R,$$

and therefore

$$\dot A=2\operatorname{Re}\langle Pv|\dot v\rangle
=2\operatorname{Re}\bigl(-i\bar z\langle r|w\rangle\bigr)
=2\operatorname{Im}\bigl(\bar z\langle r|w\rangle\bigr).$$

Here $\langle u|H|w\rangle=\langle QHu|w\rangle=\langle r|w\rangle$, and $\operatorname{Re}(-i\zeta)=\operatorname{Im}\zeta$. The modulus, Cauchy--Schwarz, and $\|w\|^2=N-A$ now give

$$|\dot A|\le2|z|\,\|r\|\,\|w\|
=2\sqrt{E_BA(N-A)}\le2\sqrt{E_BA(1-A)}.$$

Squaring completes the proof. $\square$

**Equality.** Both sides are automatically zero if $E_B=0$ or $A=0$. In the nontrivial case $E_B>0$ and $0<A<1$, equality in the final bound is equivalent to all of

1. $N=1$;
2. $w=\lambda r$ for some $\lambda\in\mathbb C$;
3. $\operatorname{Re}(\bar z\lambda)=0$;
4. $|\lambda|^2E_B=1-A$.

The second condition is Cauchy--Schwarz saturation, the third makes $\bar z\langle r|w\rangle$ purely imaginary, and the fourth combines normalization with $\|w\|^2=N-A$. Equality at $A=1$ is the same conditions with $\lambda=w=0$.

A complete equality family is $H=k\sigma_x$, $\gamma=0$, $P=e_0e_0^*$, and $v(0)=e_0$. Then

$$v(t)=\cos(kt)e_0-i\sin(kt)e_1,\qquad A=\cos^2(kt),\qquad E_B=k^2,$$

so $\dot A=-k\sin(2kt)$ and $\dot A^2-4E_BA(1-A)=0$ identically.

## 5. Exact counterexamples to removed or broadened hypotheses

These do not refute Theorems 1--3 with their stated hypotheses. They delimit what a zero-citation statement must not silently generalize.

### 5.1 Arbitrary positive operator $\Gamma$: the speed limit fails

If the damping symbol is read as an arbitrary positive operator rather than a scalar, take

$$H=0,\qquad P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
Q=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
\Gamma=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad
v(0)=\frac1{\sqrt2}\begin{pmatrix}1\\1\end{pmatrix}.$$

The eigenvalues of $\Gamma$ are $(3\pm\sqrt5)/2>0$. Also $E_B=0$ and

$$\Gamma Q=\begin{pmatrix}0&1\\0&1\end{pmatrix},\qquad
\dot v(0)=-v(0).$$

Consequently $\dot A(0)=-1$ and $\dot N(0)=-2$. Thus even the norm is initially decreasing, but the claimed inequality would read $1\le0$. The defect is that $P\Gamma Q\ne0$, so the damping term does enter $\dot A$.

**Corrected operator hypothesis.** The proof extends to an operator $\Gamma$ if $P\Gamma Q=0$ and $\operatorname{Re}\langle w|\Gamma|w\rangle\ge0$ for every $w\in\operatorname{Ran}Q$. A Hermitian block-diagonal $\Gamma=P\Gamma P+Q\Gamma Q$ with $Q\Gamma Q\ge0$ is sufficient. Declaring $\Gamma$ a nonnegative scalar is simpler and suffices for the stated model.

### 5.2 Hermiticity of $H$ cannot be dropped from the full identity chain

Take the same orthogonal $P$ and $u=e_0$, but

$$H=\begin{pmatrix}1&2\\0&3\end{pmatrix},\qquad
[H,P]=\begin{pmatrix}0&-2\\0&0\end{pmatrix}.$$

Then, in the order listed in Theorem 1, the values are

$$4,\quad0,\quad2,\quad0,\quad0,\quad0,\quad0.$$

In particular $\|PHQ\|_F^2=4$, while $\|QHu\|^2=\operatorname{Tr}(BB^*)=\operatorname{Var}_u(H)=0$. No single $E_B$ satisfies the printed chain for this non-Hermitian matrix.

### 5.3 Negative damping cannot be admitted

Let $H=\sigma_x$, $P=e_0e_0^*$, $\Gamma=-1$, and $v(0)=e_0$. The generator is

$$M=-iH+Q=\begin{pmatrix}0&-i\\-i&1\end{pmatrix}.$$

Since $(M-\tfrac12I)^2=-\tfrac34I$, evaluation of the matrix exponential at $t=2\pi/\sqrt3$ gives

$$e^{Mt}=-e^{\pi/\sqrt3}I,\qquad v(t)=-e^{\pi/\sqrt3}e_0.$$

At that time $A=e^{2\pi/\sqrt3}>1$, $Qv=0$, and $\dot A=0$, whereas $4E_BA(1-A)<0$. The inequality is false without nonnegative damping.

### 5.4 Initial normalization cannot be dropped

For $H=\sigma_x$, $\gamma=0$, and $v(0)=2e_0$, unitary evolution gives $v(t)=2\cos t\,e_0-2i\sin t\,e_1$. At $t=\pi/4$,

$$A=2,\qquad \dot A=-4,\qquad \dot A^2=16,\qquad4E_BA(1-A)=-8.$$

## 6. Premise ledger for a zero-citation presentation

| Premise or statement | Status in this fragment |
|---|---|
| Finite inner-product space, definitions of adjoint, trace, Frobenius norm, and $q$ | Defined here; finite trace cyclicity proved by sums |
| $H=H^*$ | Essential hypothesis; counterexample in Section 5.2 |
| $P$ orthogonal | Essential for $Q=I-P$, $PQ=0$, and the orthogonal norm split |
| Rank one of $P$ | Needed only for $\|QHu\|$ and the scalar variance forms; the other cut identities are proved for arbitrary rank |
| Cauchy--Schwarz with equality case | Proved in the conventions section |
| Angular functions $e_0,e_1,e_2$ and their normalization | Defined here; orthonormality checked by elementary integrals |
| $c_0^2=1/3$, $c_1^2=4/15$ | Proved here by direct integration |
| $c_s=1/\sqrt3$ | Algebraic normalization proved; its physical interpretation is an additional model calibration |
| Anti-Hermitian tridiagonal $A$ and real diagonal $D$ | Stated hypotheses; link identity proved entry by entry |
| One-rate and two-rate diagonal profiles | Stated profiles; substitution proved here |
| Infinite-chain link sum | Requires an added convergence/finite-Frobenius hypothesis; not needed for the finite or finitely-supported applications |
| Differentiable solution of the evolution equation | Required for the pointwise derivative argument |
| $\Gamma(t)=\gamma(t)$ scalar and $\gamma\ge0$, or the corrected block-operator alternative | Essential; counterexamples in Sections 5.1 and 5.3 |
| $\|v(0)\|=1$ | Essential for $N\le1$; counterexample in Section 5.4 |
| Existence/uniqueness or long-time regularity of the trajectory | Not needed: the argument is pointwise along any differentiable solution |
| External trajectory maxima, physical collapse claims, or gravitational interpretations | Not used and not established here |

No gravitational field equation, gravitational coupling, or trace-log consequence is inferred from these identities.
