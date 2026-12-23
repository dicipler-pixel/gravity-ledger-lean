# A self-contained analytic moving-wall proof

## 1. Numbered definitions and premises

**D1 (domain).** Let $U=(-1/4,1/4)^2\subset\mathbb R^2$. All matrices are $2\times2$ complex matrices. Put
$$
z=x+iy,\qquad w=x+iy^2,\qquad a=1+zw.
$$
The principal logarithm $\Log$ is used only on the open right half-plane, where it is holomorphic and restricts to the real logarithm on $(0,\infty)$.

**D2 (chart).** Define
$$
P=\frac1a\begin{pmatrix}1&w\\z&zw\end{pmatrix},\qquad Q=I-P.
$$
These are complex idempotents, not assumed orthogonal.

**D3 (trace form).** With $P_i=\partial_iP$, define
$$
g_{ij}=\frac12\operatorname{Re}\operatorname{Tr}(P_iP_j),\qquad i,j\in\{x,y\}.
$$

**D4 (generator).** Define
$$
\lambda=2+\frac y{10},\qquad \mu=5+\frac y5,\qquad H=\lambda P+\mu Q.
$$
“No exceptional degeneracy” is used in the strong sense that $H$ has two distinct eigenvalues and is diagonalizable. This excludes both coalescence and defectiveness, without relying on a terminological convention.

**D5 (contour records).** Let $\Gamma$ be the positively oriented circle $\gamma(\theta)=2+\tfrac12e^{i\theta}$, $0\leq\theta\leq2\pi$. Define
$$
P_\Gamma(H)=\frac1{2\pi i}\oint_\Gamma(\zeta I-H)^{-1}d\zeta,
$$
$$
N=\frac1{2\pi i}\oint_\Gamma\operatorname{Tr}(\zeta I-H)^{-1}d\zeta,\qquad
Z=\frac1{2\pi i}\oint_\Gamma\Log\zeta\,\operatorname{Tr}(\zeta I-H)^{-1}d\zeta.
$$

**P1 (only analytic input; proved below).** The scalar circular-contour integrals used in D5 are evaluated directly by parametrization and convergent series. No external theorem, numerical quadrature, positivity premise, or physical premise is assumed.

## 2. Chart regularity and idempotency

**Lemma 1.** Throughout $U$, $a\ne0$, and $P,Q$ are complementary analytic rank-one idempotents.

**Proof.** The triangle inequality gives $|z|<1/2$, $|w|<1/4+1/16=5/16$, and $|zw|<5/32<1$. Thus $a\ne0$. Put $u=(1,z)^T$, $v=(1,w)^T$, and $M=uv^T$. Since $v^Tu=a$, $M^2=aM$. Hence $P=M/a$ satisfies $P^2=P$, while
$$
\operatorname{Tr}P=(1+zw)/a=1.
$$
Also $M=uv^T$ is nonzero of rank one, so $P$ has rank one. Finally $Q^2=Q$, $PQ=QP=0$, $P+Q=I$, and $\operatorname{Tr}Q=1$. $\square$

**Terminological control.** On $y=0$,
$$
P(x,0)=\frac1{1+x^2}\begin{pmatrix}1&x\\x&x^2\end{pmatrix}
$$
is Hermitian. On $x=0$,
$$
P(0,y)=\frac1{1-y^3}\begin{pmatrix}1&iy^2\\iy&-y^3\end{pmatrix}. \tag{1}
$$
For $0<|y|<1/4$ this is not Hermitian: Hermiticity would require $iy=\overline{iy^2}=-iy^2$, i.e. $y=-y^2$. The signature change below is therefore an oblique-idempotent phenomenon, not one on an orthogonal-projector tangent slice.

## 3. Exact metric and wall

**Lemma 2.** Treating $z,w$ as independent variables in the differentiation calculation,
$$
P_z=\frac A{a^2},\qquad P_w=\frac B{a^2},
$$
where
$$
A=\begin{pmatrix}-w&-w^2\\1&w\end{pmatrix},\qquad
B=\begin{pmatrix}-z&1\\-z^2&z\end{pmatrix}.
$$
Then
$$
A^2=B^2=0,\qquad \operatorname{Tr}(AB)=\operatorname{Tr}(BA)=a^2,
$$
so
$$
\operatorname{Tr}(P_z^2)=\operatorname{Tr}(P_w^2)=0,\qquad
\operatorname{Tr}(P_zP_w)=\operatorname{Tr}(P_wP_z)=a^{-2}. \tag{2}
$$
On $x=0$,
$$
g(0,y)=\frac1{(1-y^3)^2}\begin{pmatrix}1&0\\0&-2y\end{pmatrix},
\qquad \det g(0,y)=\frac{-2y}{(1-y^3)^4}. \tag{3}
$$

**Proof.** Direct differentiation gives $P_z,P_w$; for example $\partial_z(z/a)=1/a-zw/a^2=a^{-2}$. Direct multiplication gives $A^2=B^2=0$. The diagonal entries of $AB$ are $zw+z^2w^2$ and $1+zw$, whose sum is $a^2$. Trace cyclicity proves (2).

For a real tangent vector $\xi=(\xi_x,\xi_y)$ define
$$
\zeta_\xi=dz(\xi)=\xi_x+i\xi_y,\qquad \omega_\xi=dw(\xi)=\xi_x+2iy\,\xi_y.
$$
Its directional derivative is $D_\xi P=P_z\zeta_\xi+P_w\omega_\xi$. By (2),
$$
\frac12\operatorname{Tr}(D_\xi P\,D_\eta P)
=\frac{\zeta_\xi\omega_\eta+\omega_\xi\zeta_\eta}{2a^2}. \tag{4}
$$
This is the precise symmetric-bilinear meaning of $\operatorname{Re}(dz\,dw/a^2)$; no factor of two is implicit.

On $x=0$, $a=1-y^3$ is real and positive. For coordinate vectors, $(\zeta_x,\omega_x)=(1,1)$ and $(\zeta_y,\omega_y)=(i,2iy)$. Substitution into (4) gives the complex coefficients $a^{-2}$, $3iy/(2a^2)$, and $-2y/a^2$ for $xx$, $xy$, and $yy$. Taking real parts proves (3). $\square$

**Theorem 1.** Along $x=0$, $g$ is positive definite for $y<0$, rank-one positive semidefinite for $y=0$, and indefinite with signature $(1,1)$ for $y>0$. Its determinant has sign opposite to $y$ and vanishes on this segment only at $y=0$. At the wall,
$$
P_y(0,0)=\begin{pmatrix}0&0\\i&0\end{pmatrix}\ne0,
\qquad P_y(0,0)^2=0. \tag{5}
$$
Thus the null direction is not a frozen projector direction.

**Proof.** Since $1-y^3>0$, (3) proves the signature and determinant claims. At $z=w=0$, $P_z=A=E_{21}$ and $\partial_yw=2iy=0$, so $P_y=iP_z=iE_{21}$. Also $g(0,0)=\operatorname{diag}(1,0)$, whose kernel is exactly $\operatorname{span}\{\partial_y\}$. Finally $\partial_y\det g(0,y)|_{y=0}=-2$, so the crossing on this line is transverse. $\square$

## 4. No exceptional point anywhere in the chart

**Theorem 2.** For every $(x,y)\in U$, $H$ has simple real spectrum $\{\lambda,\mu\}$, is diagonalizable, and has spectral projectors $P,Q$. There is no exceptional degeneracy on either side of the wall or at it.

**Proof.** Since $v=Pv+Qv$ and applying $P,Q$ shows the ranges have zero intersection, $\mathbb C^2=\operatorname{ran}P\oplus\operatorname{ran}Q$. These summands are one-dimensional, and $H$ acts on them by $\lambda,\mu$. Moreover
$$
\mu-\lambda=3+y/10>3-1/40>0.
$$
For $\zeta\notin\{\lambda,\mu\}$, direct multiplication using $P^2=P$, $Q^2=Q$, and $PQ=QP=0$ proves
$$
(\zeta I-H)^{-1}=\frac{P}{\zeta-\lambda}+\frac{Q}{\zeta-\mu}. \tag{6}
$$
Thus there are no other eigenvalues. The two ranges are one-dimensional eigenspaces, so $H$ is diagonalizable and both algebraic multiplicities are one. $\square$

## 5. Exact fixed-contour count and trace-log

The next lemma proves the contour facts instead of citing a residue theorem.

**Lemma 3 (P1).** If $a_0>0$, $|a_0-2|<1/2$, and $b>0$, $|b-2|>1/2$, then
$$
\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta-a_0}=1,\qquad
\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta-b}=0, \tag{7}
$$
$$
\frac1{2\pi i}\oint_\Gamma\frac{\Log\zeta}{\zeta-a_0}d\zeta=\Log a_0,\qquad
\frac1{2\pi i}\oint_\Gamma\frac{\Log\zeta}{\zeta-b}d\zeta=0. \tag{8}
$$
Also $(2\pi i)^{-1}\oint_\Gamma\zeta^{-1}d\zeta=0$.

**Proof.** Put $r=1/2$ and $\zeta=2+re^{i\theta}$. Every series below converges uniformly in $\theta$ because its ratio is strictly less than one; the finite geometric sum and tail bound justify convergence and termwise integration.

For $t=a_0-2$, $|t/r|<1$ and
$$
\frac{d\zeta}{\zeta-a_0}
=\frac{i\,d\theta}{1-(t/r)e^{-i\theta}}
=i\sum_{n=0}^\infty(t/r)^ne^{-in\theta}d\theta.
$$
Only $n=0$ survives integration, giving $2\pi i$. For $s=b-2$, $|r/s|<1$ and
$$
\frac{d\zeta}{\zeta-b}=\frac{ir}{s}\sum_{n=0}^\infty(-r/s)^ne^{i(n+1)\theta}d\theta,
$$
whose integral is zero. The same outside-pole calculation applies to $0$. This proves (7) and the final claim.

On and inside $\Gamma$,
$$
\Log\zeta=\Log2+\Log(1+(r/2)e^{i\theta})
=\Log2+\sum_{m=1}^\infty\frac{(-1)^{m+1}}m(r/2)^me^{im\theta}. \tag{9}
$$
This series follows by integrating the geometric series for $u/(1+u)$; here $r/2=1/4$. The Fourier expansion of $1/(\zeta-b)$ has only nonnegative frequencies. Multiplying it by (9) and by $d\zeta=ire^{i\theta}d\theta$ leaves only strictly positive frequencies, proving the second equality in (8).

Call the left side of the first equality in (8) $B(a_0)$. At $a_0=2$, $d\zeta/(\zeta-2)=i\,d\theta$, so (9) gives $B(2)=\Log2$. Differentiation under the compact $\theta$-integral is justified by uniform continuity of the integrand and its derivative. Integration by parts around the closed contour gives
$$
\begin{aligned}
B'(a_0)
&=\frac1{2\pi i}\oint_\Gamma\frac{\Log\zeta}{(\zeta-a_0)^2}d\zeta
=\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta(\zeta-a_0)}\\
&=\frac1{a_0}\frac1{2\pi i}\oint_\Gamma\left(\frac1{\zeta-a_0}-\frac1\zeta\right)d\zeta
=\frac1{a_0}.
\end{aligned}
$$
Integrating along the real segment from $2$ to $a_0$ gives $B(a_0)=\Log a_0$. $\square$

**Theorem 3.** For every $(x,y)\in U$, $\Gamma$ encloses $\lambda$ with winding number one, excludes $\mu$, and lies with its interior in the right half-plane. Exactly,
$$
P_\Gamma(H)=P,\qquad N=1,\qquad Z=\log\lambda=\log(2+y/10). \tag{10}
$$
Along $x=0$:

| location | metric | count | selected eigenvalue | trace-log |
|---|---|---:|---:|---:|
| $y<0$ | positive definite, $\det g>0$ | $1$ | $79/40<\lambda<2$ | $\log(79/40)<Z<\log2$ |
| $y=0$ | rank-one positive semidefinite, $\det g=0$ | $1$ | $\lambda=2$ | $Z=\log2$ |
| $y>0$ | indefinite, $\det g<0$ | $1$ | $2<\lambda<81/40$ | $\log2<Z<\log(81/40)$ |

Both $P$ and $Z$ genuinely change through the wall; $N$ stays one and the spectral gap stays open.

**Proof.** First,
$$
|\lambda-2|=|y|/10<1/40<1/2,\qquad
|\mu-2|=|3+y/5|>59/20>1/2,
$$
and $\Re\gamma(\theta)\geq3/2$. Thus Lemma 3 applies with $a_0=\lambda$ and $b=\mu$. Taking traces in (6), using $\operatorname{Tr}P=\operatorname{Tr}Q=1$, gives
$$
\operatorname{Tr}(\zeta I-H)^{-1}=1/(\zeta-\lambda)+1/(\zeta-\mu).
$$
Substitution of (6) and this trace identity into D5, followed by (7)–(8), proves (10). The table follows from Theorem 1 and $-1/40<y/10<1/40$.

For genuine projector motion, the $(2,1)$ entry in (1) is $iy/(1-y^3)$, nonzero when $y\ne0$, whereas $P(0,0)=E_{11}$. For record motion,
$$
Z(y)-Z(0)=\log(1+y/20),\qquad dZ/dy=1/(10\lambda)>0.
$$
Theorem 2 independently proved the persistent gap. $\square$

## 6. Premises list

| Premise or identity | Status |
|---|---|
| D1–D5: chart, trace form, generator, contour, principal branch | Stated definitions |
| $a\ne0$, idempotency, rank and complementary decomposition | Proved in Lemma 1 |
| Tangent identities and formulas (2)–(3) | Proved in Lemma 2 |
| Signature crossing and nonzero null tangent | Proved in Theorem 1 |
| Simple spectrum and no exceptional point throughout $U$ | Proved in Theorem 2 |
| Scalar contour evaluations | Proved in Lemma 3; no residue theorem assumed |
| $P_\Gamma=P$, $N=1$, $Z=\log(2+y/10)$ | Proved in Theorem 3 |

There are **no unproved mathematical premises**. Geometric/logarithmic series, uniform convergence, differentiation under the integral, and closed-contour integration by parts are justified at their points of use.

## 7. Failed directions and statements not proved

1. **Orthogonal-projector strengthening: false for this chart.** Away from $y=0$ the idempotents are generally oblique (§2). This is not a signature change on a manifold of orthogonal projectors.
2. **No global wall classification.** Formula (3) classifies the determinant only on $x=0$, $|y|<1/4$, not every zero away from that segment.
3. **No causal relation between $Z$ and $g$.** The proof calculates both; it does not claim that either determines the other or that a spectral gap implies positivity.
4. **No physical or gravitational identification.** No entropy, horizon, spacetime metric, action, or gravitational field equation follows from this chart or its trace-log.
5. **No numerical contour quadrature is needed.** The count and record are exact; quadrature would test an implementation, not prove a premise.
