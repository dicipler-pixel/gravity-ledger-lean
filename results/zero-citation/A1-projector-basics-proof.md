# A1 — Riesz projectors, tangent decomposition, and the positive orthogonal slice

This fragment is self-contained and uses no literature citations. The contour-specific input is the explicitly named scalar planar-integral premise **AC** below, for which a proof sketch is included; the remaining elementary analytic premises are listed in §7.

## 1. Definitions and standing hypotheses

**Definition 1 (finite operator and norm).** Let $V=\mathbb C^n$ with its standard inner product, and let $\mathcal L(V)=M_n(\mathbb C)$. For $A\in\mathcal L(V),$ write $\operatorname{Tr}A=\sum_aA_{aa}$ and $\|A\|=\sup_{\|x\|=1}\|Ax\|$ for its operator norm, and
$$\|A\|_F^2=\operatorname{Tr}(A^\dagger A)=\sum_{a,b=1}^n |A_{ab}|^2.$$
The operator norm is submultiplicative, and $|\operatorname{Tr}A|\le n\|A\|$; the last inequality follows by evaluating the diagonal in an orthonormal basis. Trace cyclicity, $\operatorname{Tr}(AB)=\operatorname{Tr}(BA)$, follows by interchanging the two finite summation indices in $\sum_{a,b}A_{ab}B_{ba}$.

**Definition 2 (resolvent and spectrum).** For $H\in\mathcal L(V)$ and $z\in\mathbb C,$ put $R_H(z)=(zI-H)^{-1}$ when the inverse exists. The spectrum $\sigma(H)$ is the set of $z$ for which this inverse does not exist, and $m_{\rm alg}(\lambda)$ is the exponent of $z-\lambda$ in $\det(zI-H)$. On the resolvent set,
$$R_H(z)H=HR_H(z),\qquad R_H(z)-R_H(w)=(w-z)R_H(z)R_H(w). \tag{1}$$
Indeed, the second identity follows by inserting $R_H(w)^{-1}-R_H(z)^{-1}=(w-z)I$ between the two resolvents.

**Definition 3 (admissible isolating contour).** An admissible contour for $H$ is a positively oriented, piecewise-$C^1$ Jordan contour $\Gamma$ of finite length, bounding a bounded open set $\Omega$, such that $\sigma(H)\cap\Gamma=\varnothing$. Its inside cluster is $\sigma_{\rm in}=\sigma(H)\cap\Omega$. For $a\notin\Gamma,$ let $\nu_\Gamma(a)$ be its winding number; thus $\nu_\Gamma(a)=1$ inside and $0$ outside.

**Definition 4 (Riesz projector and scalar record).** For an admissible $\Gamma,$ define the following matrix integral entrywise as a limit of Riemann sums:
$$P_\Gamma(H)=\frac1{2\pi i}\oint_\Gamma R_H(z)\,dz. \tag{2}$$
If $f$ is holomorphic on a neighborhood of $\overline\Omega$, also define
$$L_{f,\Gamma}(H)=\frac1{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}R_H(z)\,dz
=\operatorname{Tr}\!\left[\frac1{2\pi i}\oint_\Gamma f(z)R_H(z)\,dz\right]. \tag{3}$$
In particular $N=L_{1,\Gamma}$ and, when a holomorphic logarithm has been specified on that neighborhood, $Z=L_{\log,\Gamma}$.

**Definition 5 (differentiable family and tangent form).** Let $U\subset\mathbb R^m$ be open and let $H:U\to\mathcal L(V)$ be $C^1$ with a common admissible contour $\Gamma$. Write $P(t)=P_\Gamma(H(t))$ and $D_i(t)=\partial_iP(t)$. The specified real symmetric trace form is
$$g_{ij}(t)=\frac12\operatorname{Re}\operatorname{Tr}(D_i(t)D_j(t)). \tag{4}$$
For real $v\in\mathbb R^m,$ put $D(v)=\sum_i v_iD_i$ and $g(v,v)=\sum_{i,j}v_iv_jg_{ij}$. Then
$$g(v,v)=\frac12\operatorname{Re}\operatorname{Tr}(D(v)^2).$$
The auxiliary complex matrix is $Q_{ij}=\operatorname{Tr}(PD_iD_j)$. Theorem 1 below gives $P^2=P$; differentiating this identity yields $PD_i+D_iP=D_i$.

**Definition 6 (orthogonal-projector tangent slice).** At an orthogonal projector $P=P^\dagger=P^2$ of rank $k$, the orthogonal-projector tangent slice is the real vector space of derivatives at $P$ of $C^1$ paths through orthogonal projectors. Differentiating $P^2=P$ and $P^\dagger=P$ shows that every such derivative $D$ satisfies
$$PD+DP=D,\qquad D^\dagger=D. \tag{5}$$

**Definition 7 (matrix exponential).** Put $e^A=\sum_{a=0}^\infty A^a/a!$. The series converges absolutely because $\|A^a\|/a!\le\|A\|^a/a!$. Termwise differentiation gives $(e^{tA})'=Ae^{tA}=e^{tA}A$, and termwise adjunction gives $(e^A)^\dagger=e^{A^\dagger}$.

**Regularity hypotheses RH.** For the continuation theorem, $K\subset\mathbb R^m$ is compact and connected, $H:K\to\mathcal L(V)$ is continuous, and one fixed finite-length admissible contour $\Gamma$ remains in the resolvent set of every $H(t)$, $t\in K$. For local $C^r$ or analytic assertions, $K$ is replaced by a parameter neighborhood and $H$ has the stated regularity. For $L_f$, $f$ is holomorphic on a fixed neighborhood of $\overline\Omega$.

**ASSUMPTION AC (scalar planar-integral calculus).** If $h$ is scalar holomorphic on an open set $O$, its contour integral is unchanged by a piecewise-$C^1$ homotopy in $O$ with fixed endpoints (or a homology of closed contours in $O$), and
$$\frac1{2\pi i}\oint_\Gamma\frac{d\zeta}{\zeta-a}=\nu_\Gamma(a),\qquad a\notin\Gamma. \tag{AC}$$

*Self-contained proof sketch of AC.* Holomorphy gives $\partial_{\bar z}h=0$. Green's formula converts the integral around the boundary of a small region on which $h$ is holomorphic to an area integral of $\partial_{\bar z}h$, hence to zero. Green's formula on a rectangle is just the one-variable fundamental theorem applied in each coordinate, followed by integration in the other coordinate; subdivision and approximation give the piecewise-smooth regions used for the homotopy. For the winding identity, deform a small contour around $a$ to the circle $\zeta=a+re^{i\theta}$, $0\le\theta\le2\pi$, where direct integration gives $1$; outside the contour the integrand is holomorphic throughout the interior and the integral is zero. The arbitrary Jordan contour case follows by the same deformation argument. This premise is used only for scalar integrals; matrix integrals are entrywise.

## 2. The Riesz integral is the spectral projector

**Theorem 1 (idempotency and spectral range).** Under Definitions 2–4, $P=P_\Gamma(H)$ satisfies
$$P^2=P,\qquad HP=PH. \tag{6}$$
Thus $V=\operatorname{Ran}P\oplus\ker P$, both summands are $H$-invariant, and
$$\sigma(H|_{\operatorname{Ran}P})=\sigma_{\rm in},\qquad
\sigma(H|_{\ker P})=\sigma(H)\setminus\sigma_{\rm in}. \tag{7}$$
Moreover $\operatorname{Ran}P$ is the sum of the generalized eigenspaces for $\sigma_{\rm in}$, and
$$\operatorname{Tr}P=\operatorname{rank}P=\sum_{\lambda\in\sigma_{\rm in}}m_{\rm alg}(\lambda)=k. \tag{8}$$
In particular $N=L_{1,\Gamma}(H)=k$.

**Proof.** The resolvent is entrywise holomorphic away from $\sigma(H)$. Since the spectrum is finite and disjoint from $\Gamma$, there is a resolvent-set neighborhood of the contour. By AC we may therefore deform $\Gamma$ to two disjoint admissible contours $\Gamma^{\rm o}$ and $\Gamma^{\rm i}$, one just outside and one just inside the original contour, without changing (2). Take $z\in\Gamma^{\rm o}$ and $w\in\Gamma^{\rm i}$. Equation (1) gives
$$R(z)R(w)=\frac{R(z)-R(w)}{w-z}.$$
Consequently
$$\begin{aligned}
P^2
&=\frac1{(2\pi i)^2}\oint_{\Gamma^{\rm o}}\oint_{\Gamma^{\rm i}}
 \left(\frac{R(z)}{w-z}-\frac{R(w)}{w-z}\right)\,dw\,dz\\
&=\frac1{(2\pi i)^2}\left(0+2\pi i\oint_{\Gamma^{\rm i}}R(w)\,dw\right)=P.
\end{aligned} \tag{9}$$
Here the first term vanishes because $z$ is outside $\Gamma^{\rm i}$. In the second term, $w$ is inside $\Gamma^{\rm o}$ and
$$\oint_{\Gamma^{\rm o}}\frac{dz}{w-z}=-2\pi i.$$
Fubini's theorem for these continuous functions on compact finite contours justifies the interchange of integrals.

Since $R(z)$ commutes with $H$, so does its integral $P$. If $x=Px$, then $Hx=HPx=PHx$, so $\operatorname{Ran}P$ is invariant; similarly $P(Hx)=HPx=0$ when $Px=0$, so $\ker P$ is invariant. Idempotency gives $x=Px+(I-P)x$, $P(I-P)x=0$, and $P$ is the identity on $\operatorname{Ran}P$; hence the two subspaces form a direct sum.

To identify the spectra, fix $z\notin\Gamma$ and define
$$B_z=\frac1{2\pi i}\oint_\Gamma \frac{R(w)}{z-w}\,dw.$$
We have $HP=PH$, hence $(wI-H)P=P(wI-H)$; multiplying by $R(w)$ on both sides gives $PR(w)=R(w)P$. Thus both $H$ and $P$ commute with every $R(w)$ and therefore with $B_z$. Using $(zI-H)=(z-w)I+(wI-H)$ and $(wI-H)R(w)=I$, we obtain
$$\begin{aligned}
(zI-H)B_z
&=\frac1{2\pi i}\oint_\Gamma\left(R(w)+\frac{I}{z-w}\right)dw\\
&=P-\nu_\Gamma(z)I. \tag{10}
\end{aligned}$$
If $z$ is outside $\Gamma$, then $\nu_\Gamma(z)=0$. Since $B_z$ preserves $\operatorname{Ran}P$, equation (10) says that $B_z$ is a two-sided inverse of $zI-H$ on $\operatorname{Ran}P$. Thus no exterior point belongs to $\sigma(H|_{\operatorname{Ran}P})$. If $z$ is inside $\Gamma$, then $\nu_\Gamma(z)=1$, and (10) says that $-B_z$ is a two-sided inverse of $zI-H$ on $\ker P$. Thus no interior point belongs to $\sigma(H|_{\ker P})$. No spectral point lies on $\Gamma$, so (7) follows.

For $\lambda\in\Omega$, invertibility of $\lambda I-H$ on $\ker P$ implies invertibility of every power $(\lambda I-H)^r$ there. Therefore every generalized $\lambda$-eigenvector lies in $\operatorname{Ran}P$. The same spectral-exclusion argument shows that $\operatorname{Ran}P$ contains no other generalized eigenspace. Finally, in any basis adapted to the direct sum, $P=I_{\operatorname{Ran}P}\oplus0$, proving $\operatorname{Tr}P=\operatorname{rank}P$. The dimension of the sum of generalized eigenspaces is the sum of algebraic multiplicities. Linearity of trace in (3) gives $L_{1,\Gamma}=\operatorname{Tr}P$. $\square$

**Remark 1 (branch discipline).** The definition of $Z$ requires an actual holomorphic logarithm on the stated neighborhood; a separated spectrum alone does not define a global branch. No such branch is needed for Theorem 1 or for the tangent positivity results below.

## 3. Continuation and differentiation on a fixed contour

**Theorem 2 (finite contour continuation).** Assume RH. Then $P(t)$ and $L_{f,\Gamma}(H(t))$ are continuous. If $H$ is Lipschitz, both are Lipschitz. If $H$ is $C^r$ ($1\le r\le\infty$) or real/complex analytic in its parameters, then $P$ and $L_f$ inherit that regularity. For $C^1$ $H$,
$$D_i=\partial_iP=\frac1{2\pi i}\oint_\Gamma R(t,z)(\partial_iH(t))R(t,z)\,dz. \tag{11}$$
The integer $N(t)=\operatorname{Tr}P(t)$ is constant.

**Proof.** Write $R(t,z)$. Inversion of matrices is continuous on the open set of invertible matrices, for example by the cofactor formula with nonzero continuous determinant. Hence $(t,z)\mapsto R(t,z)$ is continuous on the compact set $K\times\Gamma$, so there is $M<\infty$ with $\|R(t,z)\|\le M$ there. The resolvent identity in the form
$$R(t,z)-R(s,z)=R(t,z)(H(t)-H(s))R(s,z) \tag{12}$$
gives
$$\|R(t,z)-R(s,z)\|\le M^2\|H(t)-H(s)\|.$$
Integration over $\Gamma$ yields
$$\|P(t)-P(s)\|\le\frac{\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|. \tag{13}$$
Similarly, with $C_f=\sup_{z\in\Gamma}|f(z)|<\infty$,
$$|L_f(t)-L_f(s)|\le\frac{nC_f\operatorname{length}\Gamma}{2\pi}M^2\|H(t)-H(s)\|. \tag{14}$$
These estimates prove continuity and the Lipschitz assertion.

For differentiable $H$, differentiating $R(t,z)(zI-H(t))=I$ gives
$$(\partial_iR)(zI-H)-R\,\partial_iH=0,$$
and multiplication on the right by $R$ proves $\partial_iR=R(\partial_iH)R$. The derivative is jointly continuous in $(t,z)$, so differentiation under the finite integral is justified by the difference-quotient definition and uniform continuity on compact parameter neighborhoods; this gives (11). Every higher derivative of $R$ is a finite sum of products of resolvents and derivatives of $H$, by induction using the product rule. The same differentiation-under-the-integral argument therefore proves $C^r$ regularity.

For analyticity, put $\Delta=H(t+\delta)-H(t)$. If $\|R(t,z)\Delta\|<1$, then
$$R(t+\delta,z)=\sum_{a=0}^\infty (R(t,z)\Delta)^aR(t,z), \tag{15}$$
by inverting $(zI-H(t))(I-R(t,z)\Delta)$. The series is locally uniform in $z\in\Gamma$ after shrinking the parameter neighborhood. If $H$ is analytic, (15) is a convergent power series in $\delta$; integrating its terms over the compact contour proves analyticity of $P$ and $L_f$. The real-analytic statement is the same power-series argument with real parameters.

Finally $N(t)=\operatorname{Tr}P(t)$ is continuous by (13), and Theorem 1 says it is an integer. A continuous integer-valued function on a connected parameter space is constant (its nonempty preimages are clopen). $\square$

## 4. Off-diagonal tangent decomposition and the real trace form

**Theorem 3 (off-diagonal decomposition).** Let $P^2=P$, put $\Pi=I-P$, and suppose $D$ satisfies $PD+DP=D$. Then
$$PDP=0,\qquad \Pi D\Pi=0,\qquad D=PD\Pi+\Pi DP. \tag{16}$$
If $D_i,D_j$ satisfy the same tangent equation and
$$X_i=PD_i\Pi,\qquad Y_i=\Pi D_iP,$$
then $D_i=X_i+Y_i$ and
$$X_iX_j=0,\qquad Y_iY_j=0,\qquad D_iD_j=X_iY_j+Y_iX_j. \tag{17}$$
Hence
$$g_{ij}=\frac12\operatorname{Re}\operatorname{Tr}(X_iY_j+Y_iX_j). \tag{18}$$
If in addition $P^\dagger=P$ and $D_i^\dagger=D_i$, then $Y_i=X_i^\dagger$ and
$$g_{ij}=\operatorname{Re}\operatorname{Tr}(X_i^\dagger X_j). \tag{19}$$

**Proof.** Left-multiplying $PD+DP=D$ by $P$ gives $PD+PDP=PD$, so $PDP=0$. Expansion using $\Pi=I-P$ gives
$$\Pi D\Pi=D-DP-PD+PDP=0.$$
Multiplying $D$ on both sides by $I=P+\Pi$ then gives the decomposition in (16). The products in (17) vanish because $\Pi P=P\Pi=0$, and expansion of $(X_i+Y_i)(X_j+Y_j)$ gives the remaining identity. Taking one-half of the real trace proves (18).

Under the extra Hermitian hypotheses,
$$X_i^\dagger=(PD_i\Pi)^\dagger=\Pi D_iP=Y_i,$$
because $P^\dagger=P$, $\Pi^\dagger=\Pi$, and $D_i^\dagger=D_i$. Also
$$\operatorname{Tr}(X_iY_j)=\operatorname{Tr}(X_iX_j^\dagger)
=\operatorname{Tr}(X_j^\dagger X_i)
=\overline{\operatorname{Tr}(X_i^\dagger X_j)},$$
where the middle equality is cyclicity and the last is $\operatorname{Tr}(A^\dagger)=\overline{\operatorname{Tr}A}$. Substitution into (18) gives (19). $\square$

**Proposition 1 (the symmetric real part of $Q$ is $g$).** With Definition 5 and the tangent equation for every $D_i$,
$$Q_{ij}=\operatorname{Tr}(X_iY_j),\qquad
Q_{ij}+Q_{ji}=\operatorname{Tr}(D_iD_j),$$
and therefore
$$\frac{\operatorname{Re}Q_{ij}+\operatorname{Re}Q_{ji}}2=g_{ij}. \tag{20}$$

**Proof.** From (17), $PD_iD_j=PX_iY_j+PY_iX_j=X_iY_j$, because $PX_i=X_i$ and $PY_i=0$. Taking traces gives the first identity. Exchanging $i,j$ and using cyclicity gives $Q_{ji}=\operatorname{Tr}(X_jY_i)=\operatorname{Tr}(Y_iX_j)$. Add the two identities and apply (17). Taking real parts and comparing with (4) proves (20). No Hermitian symmetry of the raw complex matrix $Q$ has been assumed. $\square$

## 5. Positivity on the orthogonal-projector slice

**Theorem 4 (self-adjoint tangent positivity).** Suppose the family $P(t)$ consists of orthogonal projectors throughout a parameter neighborhood, so every $D_i$ is Hermitian. For every real $v$,
$$g(v,v)=\frac12\|D(v)\|_F^2\ge0. \tag{21}$$
Moreover $g(v,v)=0$ if and only if $D(v)=0$. Thus the nullspace of the real symmetric matrix $g$ is exactly $\ker J$, where $J(v)=D(v)$, and $\operatorname{rank}g=\dim_{\mathbb R}\operatorname{Ran}J$. On $\mathbb R^m/\ker J$, or on any complement of $\ker J$, the induced form is positive definite.

**Proof.** Differentiating $P(t)^\dagger=P(t)$ gives $D_i^\dagger=D_i$. Since $v$ is real, $D(v)^\dagger=D(v)$. Therefore $\operatorname{Tr}(D(v)^2)=\operatorname{Tr}(D(v)^\dagger D(v))=\|D(v)\|_F^2$ is already real and nonnegative, proving (21). The Frobenius norm is a sum of squared moduli, so it vanishes only at the zero matrix. Consequently the quadratic form and $J$ have the same kernel. If $G$ is the matrix $(g_{ij})$, then $Gv=0$ implies $v^TGv=0$; conversely, if $v^TGv=0$, then $D(v)=0$, and for every real $w$,
$$w^TGv=\frac12\operatorname{Re}\operatorname{Tr}(D(w)D(v))=0,$$
so $Gv=0$. This proves the stated nullspace and rank claims. On the quotient, $g([v],[v])=0$ implies $[v]=0$, proving definiteness. Restricting to any complement gives an isomorphic quotient. $\square$

**Theorem 5 (the entire orthogonal slice is a positive Gram space).** Let $P=P^\dagger=P^2$ have rank $k$. Then its tangent slice in Definition 6 is exactly
$$\mathcal T_P^{\rm orth}=\{D\in\mathcal L(V):PD+DP=D,\ D^\dagger=D\}. \tag{22}$$
In an orthonormal basis with $P=I_k\oplus0$, these are precisely
$$D_X=\begin{pmatrix}0&X\\X^\dagger&0\end{pmatrix},\qquad X\in M_{k,n-k}(\mathbb C). \tag{23}$$
Every such block matrix is an actual path derivative, the real dimension of the slice is $2k(n-k)$, and
$$q(D_X):=\frac12\operatorname{Re}\operatorname{Tr}(D_X^2)=\|X\|_F^2. \tag{24}$$

**Proof.** Necessity of (22) was proved in Definition 6. The block form follows from Theorem 3 and Hermitian adjunction. Conversely, given $X$, define
$$A_X=\begin{pmatrix}0&-X\\X^\dagger&0\end{pmatrix}.$$
Then $A_X^\dagger=-A_X$, so $U(t)=e^{tA_X}$ is unitary: differentiation of $U(t)^\dagger U(t)$ gives zero and its value at zero is $I$. Hence $P(t)=U(t)PU(t)^{-1}$ is an orthogonal-projector path. Its derivative at zero is
$$[A_X,P]=A_XP-PA_X=D_X,$$
so every formal solution is integrable. The entries of $X$ provide $2k(n-k)$ independent real coordinates. Finally
$$D_X^2=\begin{pmatrix}XX^\dagger&0\\0&X^\dagger X\end{pmatrix},$$
whose trace is $2\operatorname{Tr}(XX^\dagger)=2\|X\|_F^2$ by cyclicity. This proves (24) and positivity with nullity zero. $\square$

## 6. A necessary counterexample: a Hermitian base point is not enough

**Counterexample 1.** In $M_2(\mathbb C)$ put
$$P_0=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
A=\begin{pmatrix}0&-1\\-1&0\end{pmatrix},\qquad
P(t)=e^{tA}P_0e^{-tA}.$$
Then $P(t)^2=P(t)$ and $P(0)=P_0=P_0^\dagger$, but $P(t)$ is not generally orthogonal. Since $A^2=I$,
$$e^{tA}=\cosh t\,I+\sinh t\,A,$$
and a direct multiplication gives, with $c=\cosh t$ and $s=\sinh t$,
$$P(t)=\begin{pmatrix}c^2&cs\\-cs&-s^2\end{pmatrix}. \tag{25}$$
Its trace is $c^2-s^2=1$ and its determinant is zero, independently confirming rank-one idempotency. At zero,
$$D:=P'(0)=[A,P_0]=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
P_0D+DP_0=D,\qquad D^\dagger=-D,$$
and $D^2=-I$, hence
$$\frac12\operatorname{Re}\operatorname{Tr}(D^2)=-1.$$
Thus self-adjointness of $P$ at the base point alone does not imply positivity of every complex-idempotent tangent through that point. The positive theorem uses Hermitian tangents, equivalently an orthogonal-projector path/slice.

## 7. PREMISES LIST

| Name | Statement used | Status in this fragment |
|---|---|---|
| D1–D7 | Finite matrices, spectrum/resolvent, admissible contour, contour integral, trace form, orthogonal slice, and matrix exponential as defined in §1 | Definitions, not external assumptions |
| RH | The parameter regularity, compactness, connectedness, common resolvent-free contour, and holomorphic $f$ hypotheses stated in §1 | Explicit theorem hypotheses |
| AC | Scalar holomorphic contour deformation and winding-number integral | **Named analytic assumption**; a self-contained proof sketch from Green's formula and direct circular integration is given in §1 |
| Finite inversion | Matrix inversion is continuous where $\det\ne0$ | Proved in Theorem 2 by the cofactor formula |
| Resolvent identities | Equations (1) and (12) | Proved algebraically from Definition 2 |
| Trace cyclicity and bounds | $\operatorname{Tr}(AB)=\operatorname{Tr}(BA)$ for compatible finite matrices; $|\operatorname{Tr}A|\le n\|A\|$; $\|A\|_F^2=\operatorname{Tr}(A^\dagger A)$ | Proved directly by finite sums / an orthonormal-basis calculation in Definition 1 |
| Polynomial primary decomposition | $V$ splits into generalized eigenspaces, whose dimensions are the algebraic multiplicities | Used only for the last interpretation in (8); **named algebraic premise**, with a self-contained proof sketch below |
| Differentiation and integration | Product rule, Fubini for continuous finite-contour integrals, and differentiation under an integral with jointly continuous derivative | **Named elementary analytic premises**, used in Theorems 1–2; the required estimates are supplied in the proof |

*Proof sketch for the polynomial-primary-decomposition premise.* The $n^2+1$ operators $I,H,\ldots,H^{n^2}$ are linearly dependent, so some nonzero polynomial annihilates $H$; choose a monic annihilating polynomial $\mu$ of least degree. Factor it into powers of distinct linear polynomials over $\mathbb C$ (this factorization is part of the named premise). If $fg$ annihilates $H$ and $f,g$ are coprime, polynomial Bézout gives $af+bg=1$. Then $x=af(H)x+bg(H)x$: the first summand lies in $\ker g(H)$, the second in $\ker f(H)$, and their intersection is zero because applying $af+bg$ to a common element gives zero. Thus $V=\ker f(H)\oplus\ker g(H)$. Induction gives the generalized-eigenspace splitting. On each summand, $N=H-\lambda I$ is nilpotent. A basis adapted to $0\subset\ker N\subset\ker N^2\subset\cdots$ makes $N$ strictly triangular, so $H$ has diagonal $\lambda$ on that block. Multiplicativity of determinants on the direct sum now shows that the block dimension is exactly the exponent of $z-\lambda$ in $\det(zI-H)$. No similar extra premise is needed for $\operatorname{Tr}P=\operatorname{rank}P$ itself.

## 8. What is not proved, and failed directions

1. No neutral-signature theorem for the full complex-idempotent tangent space is proved here; that is a different direction. The positive result here is specifically for the orthogonal-projector slice.
2. No positivity is claimed for an arbitrary tangent at a merely Hermitian base point. Counterexample 1 disproves that stronger statement.
3. No inertia statement is made for an arbitrary restricted real probe space. Theorem 4 identifies its zero space with $\ker J$, but additional negative directions outside the Hermitian slice are not excluded.
4. The scalar planar-integral premise AC and the polynomial-primary-decomposition premise are assumed with proof sketches rather than derived from a still more primitive axiom system. Everything specific to finite resolvents and projectors is proved from them.
5. The infinite-dimensional trace-class case is not treated. All trace formulas and the factor $n$ in (14) use finite dimension.
6. This fragment proves operator geometry only. It does not derive a gravitational field equation, identify $g$ with a spacetime metric, or assign a physical interpretation to $Z$.
