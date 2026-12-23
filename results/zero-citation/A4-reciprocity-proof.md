# Reciprocity obstruction and the determinant/proxy nesting

## 0. Result and scope

This fragment proves normalized bilinear reciprocity, derives the exact single-partner Riesz tangent, and shows that the **complex** round-trip tensor is a rank-one square. For the real trace form it proves
\[
 \det g=-\bigl[\operatorname{Im}(\bar u_1u_2)\bigr]^2\le0.
\]
Consequently, the stronger assertion `det g is identically zero` is false without an additional phase-alignment hypothesis. An explicit two-by-two model satisfying every reciprocity premise has $\det g=-1$. The fragment also proves
\[
 \widehat Q\succeq0\quad\Longleftrightarrow\quad
 g_{11}\ge0,\quad g_{22}\ge0,\quad4\det g\ge\Omega^2,
\]
and determines exactly when $4\det g\ge\Omega^2$ is strictly nested in $\det g\ge0$.

No literature result is cited. The finite trace identities, two-state resolvent calculation, determinant expansion, and two-by-two positivity criterion are proved below.

## 1. Numbered definitions and premises

**Definition 1 (complex bilinear symmetry).** Let $B=B^T\in M_d(\mathbb C)$ be invertible. Its form is **bilinear**, not sesquilinear. A matrix $A$ is $B$-symmetric when
\[
 A^TB=BA.                                                     \tag{1}
\]
Equivalently, $BA$ is complex symmetric.

**Premise P1 (reciprocal generator and probes).** $H,V_1,V_2\in M_d(\mathbb C)$ are $B$-symmetric in the sense of (1).

**Premise P2 (a normalized simple pair).** $H$ has distinct simple eigenvalues $\lambda_m,\lambda_n$, with right eigenvectors $R_m,R_n$:
\[
 HR_j=\lambda_jR_j,\qquad R_j^TBR_j=1\qquad(j=m,n).          \tag{2}
\]
Thus non-isotropy is assumed, not inferred. Put $\ell_j=BR_j$ and $\Delta=\lambda_m-\lambda_n\ne0$.

**Definition 2 (spectral projectors and transition legs).** Put
\[
 P_j=R_j\ell_j^T,\qquad E=R_m\ell_n^T,\qquad F=R_n\ell_m^T.   \tag{3}
\]
For each probe define $M_a$ by the two equal expressions proved in Theorem 1:
\[
 M_a=\ell_m^TV_aR_n=\ell_n^TV_aR_m,\qquad u_a=M_a/\Delta.      \tag{4}
\]

**Premise P3 (exact two-state model, or an isolated single-partner summand).** For the exact resolvent calculation, the state space is $\operatorname{span}\{R_m,R_n\}$ and
\[
 H=\lambda_mP_m+\lambda_nP_n.                                 \tag{5}
\]
A positively oriented contour $\Gamma$ encloses $\lambda_m$ and excludes $\lambda_n$. In a larger system, all formulas below instead concern only the explicitly selected $(m,n)$ cross-resolvent summand; no sum over other partners is included.

**Definition 3 (single-partner tangent and round-trip forms).** Differentiating the Riesz projector at $H$ in direction $V_a$ gives, in the two-state model,
\[
 D_a=\frac1{2\pi i}\int_\Gamma R_zV_aR_z\,dz,
 \qquad R_z=(zI-H)^{-1}.                                     \tag{6}
\]
The selected complex tensor and real symmetric trace form are
\[
 \mathcal Q_{ab}=\operatorname{Tr}(P_mD_aD_b),\qquad
 g_{ab}=\frac12\operatorname{Re}\operatorname{Tr}(D_aD_b),
 \qquad a,b\in\{1,2\}.                                       \tag{7}
\]
The factor $1/2$ and real part in (7) are essential.

**Definition 4 (assembled Hermitian proxy).** For real $a,b,c,\Omega$, let
\[
 g=\begin{pmatrix}a&b\\b&c\end{pmatrix},\qquad
 \widehat Q=\begin{pmatrix}a&b+i\Omega/2\\b-i\Omega/2&c\end{pmatrix}.
 \tag{8}
\]
Here $\widehat Q$ is an independently assembled Hermitian proxy. It is not asserted to equal the generally non-Hermitian complex tensor $\mathcal Q$ in (7).

## 2. Elementary finite-dimensional identities

**Lemma 1 (left eigenvectors, orthogonality, and projector algebra).** Under P1–P2,
\[
 \ell_j^TH=\lambda_j\ell_j^T,\qquad
 \ell_m^TR_n=\ell_n^TR_m=0.                                  \tag{9}
\]
Moreover
\[
 P_j^2=P_j,\quad P_mP_n=P_nP_m=0,\quad \operatorname{Tr}P_j=1,
 \quad E^2=F^2=0,\quad EF=P_m,\quad FE=P_n.                  \tag{10}
\]

**Proof.** Bilinear symmetry gives
\[
 \ell_j^TH=R_j^TBH=R_j^TH^TB=\lambda_jR_j^TB=\lambda_j\ell_j^T.
\]
Evaluate $\ell_m^THR_n$ in these two ways to obtain $\lambda_n\ell_m^TR_n=\lambda_m\ell_m^TR_n$. Since $\lambda_m\ne\lambda_n$, the first cross-pairing vanishes; interchange $m,n$ for the second. For any rank-one matrix $xy^T$, direct expansion gives $\operatorname{Tr}(xy^T)=y^Tx$. All identities in (10) now follow from (2), (3), and (9). $\square$

**Lemma 2 (two-state resolvent).** Under P3, on the two-dimensional state space,
\[
 I=P_m+P_n,\qquad
 R_z=\frac{P_m}{z-\lambda_m}+\frac{P_n}{z-\lambda_n}.        \tag{11}
\]

**Proof.** Equation (5) and $HP_j=\lambda_jP_j$ imply $I=P_m+P_n$ by evaluating $H$ and $P_m+P_n$ on the basis $R_m,R_n$. By (10),
\[
 zI-H=(z-\lambda_m)P_m+(z-\lambda_n)P_n.
\]
Multiplication by the right side of (11), followed by $P_jP_k=0$ for $j\ne k$ and $P_j^2=P_j$, gives $P_m+P_n=I$. $\square$

I use only the elementary contour identities
\[
 \frac1{2\pi i}\int_\Gamma\frac{dz}{z-\lambda_m}=1,\qquad
 \frac1{2\pi i}\int_\Gamma\frac{dz}{z-\lambda_n}=0,\qquad
 \int_\Gamma(z-\lambda_j)^{-2}\,dz=0.                         \tag{12}
\]
The first follows by deforming $\Gamma$ to a positively oriented circle and parametrizing it; the second follows because the integrand is holomorphic inside $\Gamma$; the third follows on any closed contour because $(z-\lambda_j)^{-2}$ has local primitive $-(z-\lambda_j)^{-1}$.

## 3. Reciprocity and the exact single-partner form

**Theorem 1 (normalized bilinear reciprocity).** Under P1–P2,
\[
 \ell_m^TV_aR_n=\ell_n^TV_aR_m=:M_a,\qquad a=1,2.              \tag{13}
\]

**Proof.** Since $BV_a$ is symmetric and transposition does not change a scalar,
\[
 \ell_m^TV_aR_n=R_m^TBV_aR_n
 =R_n^T(BV_a)^TR_m=R_n^TBV_aR_m=\ell_n^TV_aR_m.
\]
The normalization $R_j^TBR_j=1$ makes $\ell_j^TR_j=1$ and hence makes the $P_j$ in (3) normalized spectral projectors. $\square$

**Theorem 2 (exact single-partner tangent).** Under P1–P3,
\[
 D_a=u_a(E+F).                                               \tag{14}
\]

**Proof.** The inverse derivative is algebraic: for $A(\epsilon)=zI-H-\epsilon V_a$,
\[
 A(\epsilon)^{-1}-A(0)^{-1}
 =\epsilon A(\epsilon)^{-1}V_aA(0)^{-1}.
\]
Divide by $\epsilon$ and let $\epsilon\to0$; the directional resolvent derivative is $R_zV_aR_z$. Insert (11) and use $P_mP_n=P_nP_m=0$. The only terms with one $P_m$ and one $P_n$ are
\[
 \frac{P_mV_aP_n+P_nV_aP_m}{(z-\lambda_m)(z-\lambda_n)}.     \tag{15}
\]
The terms with two equal projectors contain $(z-\lambda_j)^{-2}$ and integrate to zero by (12). Also
\[
 \frac1{(z-\lambda_m)(z-\lambda_n)}
 =\frac1\Delta\left(\frac1{z-\lambda_m}-\frac1{z-\lambda_n}\right),
\]
so (12) gives the integral of (15) as $(P_mV_aP_n+P_nV_aP_m)/\Delta$. Finally,
\[
 P_mV_aP_n=M_aE,\qquad P_nV_aP_m=(\ell_n^TV_aR_m)F=M_aF,
\]
where the second equality uses Theorem 1. Division by $\Delta$ proves (14). $\square$

**Theorem 3 (the complex round trip is a square; the real form need not be).** Under P1–P3,
\[
 \mathcal Q_{ab}=u_au_b,\qquad g_{ab}=\operatorname{Re}(u_au_b).
 \tag{16}
\]
Thus $\mathcal Q=uu^T$ is complex symmetric of rank at most one,
\[
 \mathcal Q_{ab}^2=\mathcal Q_{aa}\mathcal Q_{bb},\qquad
 \det\mathcal Q\equiv0.                                      \tag{17}
\]
Writing $u_a=x_a+iy_a$ with real $x_a,y_a$ gives
\[
 g=xx^T-yy^T                                                   \tag{18}
\]
and the exact identities
\[
 \det g=-(x_1y_2-y_1x_2)^2
      =-\bigl[\operatorname{Im}(\bar u_1u_2)\bigr]^2\le0.    \tag{19}
\]
If $\operatorname{Im}(\bar u_1u_2)\ne0$, then $g$ has inertia $(1,1)$. If it vanishes, $g$ has rank at most one and can still be the zero matrix.

**Proof.** From (14) and Lemma 1,
\[
 D_aD_b=u_au_b(E+F)^2=u_au_b(EF+FE)=u_au_b(P_m+P_n).
\]
Therefore $\operatorname{Tr}(D_aD_b)=2u_au_b$ and $P_mD_aD_b=u_au_bP_m$, whose trace is $u_au_b$. This proves (16), and (17) is immediate. For (18), expand $\operatorname{Re}[(x_a+iy_a)(x_b+iy_b)]$. Finally,
\[
\begin{aligned}
 \det g
 &=(x_1^2-y_1^2)(x_2^2-y_2^2)-(x_1x_2-y_1y_2)^2\\
 &=-x_1^2y_2^2+2x_1x_2y_1y_2-y_1^2x_2^2\\
 &=-(x_1y_2-y_1x_2)^2.
\end{aligned}
\]
Also $\bar u_1u_2=(x_1x_2+y_1y_2)+i(x_1y_2-y_1x_2)$. To see the inertia claim without invoking a diagonalization theorem, write a general real symmetric two-by-two quadratic form as $q(X,Y)=aX^2+2bXY+cY^2$. If $a\ne0$, then $q=a(X+bY/a)^2+(\det g/a)Y^2$; when $\det g<0$, the two coefficients have opposite signs. The case $c\ne0$ follows by interchanging coordinates. If $a=c=0$ and $\det g<0$, then $b\ne0$ and $q=2bXY$ takes opposite signs at $(1,1)$ and $(1,-1)$. These decompositions also show nondegeneracy, so the inertia is $(1,1)$. If the determinant vanishes, (18) and real linear dependence of $x$ and $y$ show rank at most one. $\square$

**Corollary 1 (when $\det g\equiv0$ really does follow).** Suppose, in addition to P1–P3, that all selected amplitudes have one common phase:
\[
 u_a=e^{i\theta}r_a,\qquad r_a\in\mathbb R,\quad a=1,2.       \tag{20}
\]
Then
\[
 g=\cos(2\theta)\,rr^T,\qquad \det g\equiv0.                  \tag{21}
\]
In particular, real amplitudes ($\theta=0$) give the genuine positive rank-one square $g=rr^T$; a common phase $\pi/2$ gives $g=-rr^T$, and $\theta=\pi/4$ gives $g=0$.

**Proof.** Substitute (20) into (16) and use $\operatorname{Re}(e^{2i\theta})=\cos(2\theta)$. $\square$

### Explicit counterexample to the unqualified claim `det g = 0`

Take $u_1=1$, $u_2=i$. Then
\[
 \mathcal Q=\begin{pmatrix}1&i\\i&-1\end{pmatrix},\qquad
 \det\mathcal Q=0,\qquad
 g=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad \det g=-1.    \tag{22}
\]
This is realized with
\[
 B=I,\quad H=\operatorname{diag}(1,0),\quad R_m=e_1,\quad R_n=e_2,
 \quad V_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
 V_2=\begin{pmatrix}0&i\\i&0\end{pmatrix}.                    \tag{23}
\]
All three matrices $H,V_1,V_2$ are complex symmetric, hence satisfy (1) with $B=I$; the eigenvalues $1,0$ are distinct and simple and $R_j^TBR_j=1$. Here $\Delta=1$, $M_1=1$, $M_2=i$. Thus (22) satisfies P1–P3 in full.

## 4. Proxy positivity and exact nesting

**Theorem 4 (two-by-two Hermitian positivity criterion).** For (8), write $\delta=\det g=ac-b^2$. Then
\[
 \det\widehat Q=\delta-\frac{\Omega^2}{4}                    \tag{24}
\]
and
\[
 \widehat Q\succeq0
 \quad\Longleftrightarrow\quad
 a\ge0,\quad c\ge0,\quad4\delta\ge\Omega^2.                   \tag{25}
\]

**Proof.** Equation (24) is direct expansion. Put $q=b+i\Omega/2$, so $|q|^2=b^2+\Omega^2/4$. If $a>0$, for every $z\in\mathbb C^2$,
\[
 z^*\widehat Qz
 =a\left|z_1+\frac qaz_2\right|^2
  +\left(c-\frac{|q|^2}{a}\right)|z_2|^2.                     \tag{26}
\]
Positivity is therefore equivalent to $c-|q|^2/a\ge0$ (necessity follows by choosing $z_1=-qz_2/a$), namely $\det\widehat Q\ge0$. This condition also forces $c\ge0$.

If $a=0$, positivity forces $q=0$: otherwise choose $z_2=1$ and $z_1=-tq/|q|$ with real $t$, giving $z^*\widehat Qz=-2t|q|+c$, which is negative for large $t$. When $a=q=0$, the form is $c|z_2|^2$, so positivity is equivalent to $c\ge0$; also $\det\widehat Q=-|q|^2$ vanishes exactly when $q=0$. Combining the two cases proves (25). $\square$

**Theorem 5 (strict nesting, with necessary qualifications).** On the space of all real triples $(g,\Omega)$ in (8), define
\[
 \mathcal P=\{\widehat Q\succeq0\},\qquad
 \mathcal L=\{4\det g\ge\Omega^2\},\qquad
 \mathcal D=\{\det g\ge0\}.
\]
Then
\[
 \mathcal P\subsetneq\mathcal L\subsetneq\mathcal D.          \tag{27}
\]
More precisely:

1. $\mathcal L\subseteq\mathcal D$ because $\Omega^2\ge0$. For every fixed $\Omega\ne0$, the inclusion is strict; for example $g=0$ lies in $\mathcal D$ but not in $\mathcal L$.
2. On the boundary $4\det g=\Omega^2$ one has $\det g=\Omega^2/4$. If $\Omega\ne0$, this boundary lies strictly inside $\det g>0$, not on $\det g=0$.
3. If $\Omega=0$ is fixed, then $\mathcal L=\mathcal D$. Hence an unqualified pointwise claim of strict nesting is false at zero curvature.
4. $\mathcal P\subseteq\mathcal L$ by Theorem 4. It is strictly smaller because $g=\operatorname{diag}(0,-1)$ and $\Omega=0$ satisfy $4\det g=\Omega^2=0$ but violate $c\ge0$. Thus the determinant inequality alone is not a positivity criterion.

**Proof.** All assertions follow from (24)–(25) and the displayed examples. $\square$

**Corollary 2 (nesting in the reciprocal single-partner sector).** Under P1–P3, put $\eta=\operatorname{Im}(\bar u_1u_2)$, so $\det g=-\eta^2$. Then
\[
 \det g\ge0\iff\eta=0,
\]
whereas
\[
 4\det g\ge\Omega^2\iff -4\eta^2\ge\Omega^2
 \iff \eta=0\ \text{and}\ \Omega=0.                           \tag{28}
\]
In particular this sector has no definite two-probe $g$, and its proxy can be positive semidefinite only when $\Omega=0$, $\eta=0$, and the diagonal entries of $g$ are nonnegative.

**Proof.** Combine (19) with Theorems 4–5. $\square$

## 5. Failed extensions and counterexamples

1. **The unqualified assertion $\det g\equiv0$ is false.** The full model (23) gives $\det g=-1$. What is identically zero is $\det\mathcal Q$ for the *complex* single-partner tensor. The real trace form has $\det g\le0$, with zero characterized by $\operatorname{Im}(\bar u_1u_2)=0$.
2. **A sum over partners is not covered.** Algebraically, replacing $uu^T$ by $u^{(1)}u^{(1)T}+u^{(2)}u^{(2)T}$ with real $u^{(1)}=(1,0)^T$ and $u^{(2)}=(0,1)^T$ gives $g=I$, determinant $+1$. Thus neither (17) nor (19) survives an unrestricted partner sum.
3. **The determinant radicand is not a diagonal-sign test.** The example $\operatorname{diag}(0,-1)$ in Theorem 5 satisfies $4\det g-\Omega^2=0$ but its proxy is not positive semidefinite.
4. **No universal wall ordering is claimed along arbitrary paths.** The exact statement is the pointwise nesting in Theorem 5. At a proxy boundary with $\Omega\ne0$, $\det g>0$; when $\Omega=0$, the two determinant conditions coincide.
5. **No gravitational field equation is proved or implied.** These are finite matrix identities about a selected transition form and an assembled proxy.

## 6. PREMISES LIST

| Label | Assumption or identity | Status here |
|---|---|---|
| P1 | $B=B^T$ invertible; $H^TB=BH$ and $V_a^TB=BV_a$ | Assumed; reciprocity proved in Theorem 1 |
| P2 | $\lambda_m\ne\lambda_n$ simple; right eigenvectors admit $R_j^TBR_j=1$ | Assumed, including non-isotropy; left-eigenvector and cross-orthogonality identities proved in Lemma 1 |
| P3 | Exact two-state resolvent model, or selection of only one $(m,n)$ cross-resolvent summand; $\Gamma$ encloses only $\lambda_m$ | Assumed as scope; tangent formula proved in Theorem 2 |
| P4 | $\mathcal Q$ and $g$ defined by (7), including factor $1/2$ and real part | Definition; (16)–(19) proved |
| P5 | $\Omega$ real and $\widehat Q$ the assembled matrix (8) | Definition; (24)–(28) proved; no identification with raw $\mathcal Q$ assumed |
| Finite trace identities | $\operatorname{Tr}(xy^T)=y^Tx$, linearity of trace | Proved/used directly by finite index expansion |
| Contour identities | The three scalar integrals in (12) | Proof sketched internally by parametrization, holomorphicity, and a primitive |
| Rank-one and real determinant formulas | (17)–(19) | Fully proved by expansion |
| Two-by-two Hermitian PSD criterion | (25) | Fully proved by (26) and the $a=0$ calculation |

**Not proved:** a rank-one or determinant obstruction for an unrestricted sum of transition partners; positivity of $\widehat Q$ from its determinant alone; universal ordering of walls on every path; or gravitational dynamics. The stronger statement $\det g\equiv0$ is affirmatively refuted under P1–P3 by (23), and is recovered only with the extra common-phase premise in Corollary 1.
