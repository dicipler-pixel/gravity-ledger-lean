# Reciprocity, moving wall, and source response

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

On and inside $\Gamma$,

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

**Proof.** Identify $\mathbb C^n$ with $\mathbb R^{2n}$. The unit sphere is closed and bounded. A bounded sequence in a closed bounded cube has a convergent subsequence by repeated bisection; closedness preserves the limit. Applying this to a maximizing sequence shows that $x^\dagger Kx$ attains its maximum on the unit sphere at some $u$. Put $\mu=u^\dagger Ku$.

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
