# Integration supplements from the accepted fragments

These short modules restore results named in Part 0 whose detailed statements
were removed with the old outline. The build script inserts each marked module
at its dependency point.

<!-- SUPPLEMENT:JORDAN -->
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
<!-- END -->

<!-- SUPPLEMENT:SCALE -->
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
<!-- END -->

<!-- SUPPLEMENT:GAUSSIAN_MEMORY -->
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
<!-- END -->

<!-- SUPPLEMENT:PHASE -->
**Proposition 4.12A (determinant phase wrap).** For unitary $U,V$ on a $d$-dimensional space, $R=UVU^\dagger V^\dagger$ is unitary and $\det R=1$. If $-1$ is outside its spectrum, its principal eigenvalue arguments satisfy
$$
\frac1{2\pi}\sum_j\operatorname{Arg}\lambda_j(R)\in\mathbb Z.
$$
In the additional commutation example, suppose $d\geq3$ and $UV=e^{2\pi i/d}VU$. Then $R=e^{2\pi i/d}I$, the integer is one, and
$$
\frac{\|R-I\|_F^2}{d}=4\sin^2(\pi/d).
$$

*Proof.* A product of unitaries is unitary, and $\det R=(\det U)(\det V)(\det U)^{-1}(\det V)^{-1}=1$. If $\lambda_j=e^{i\theta_j}$ with $\theta_j\in(-\pi,\pi)$, then $e^{i\sum_j\theta_j}=\det R=1$, so the sum is an integer multiple of $2\pi$. In the example, $d\geq3$ puts $2\pi/d$ in $(0,2\pi/3]$, so the principal phase is $2\pi/d$ and the sum is $2\pi$. Finally $|e^{2\pi i/d}-1|^2=4\sin^2(\pi/d)$. The restriction is necessary: at $d=1$ the phase integer is zero, and at $d=2$ the spectrum contains $-1$, contrary to the standing premise. $\square$
<!-- END -->

<!-- SUPPLEMENT:SCHUR -->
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
<!-- END -->
