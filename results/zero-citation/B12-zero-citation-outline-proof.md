.ultramath/smxx6ypwi/m12/proof.md

# Zero-citation assembly skeleton and independent proof routes

## 0. Status rules and reading order

This is an assembly document, not a claim that the conditional physical models have been derived from the finite operator theory. No proof display from Edition 8 is reused. The routes below start from the definitions and, in particular, use a similarity-normalized tangent calculation, a direct trace identity for overlap, a second-resolvent integral for source response, and a norm calculation for the kept-population bound.

**PROVED HERE** means that the final paper must include the indicated proof in full; the sketch below supplies its mathematical steps. **ASSUMED** means an explicit additional premise, not a consequence of earlier sections. **COMPUTED HERE** means exact arithmetic or a fresh script and output must be included. **REMOVE** means that the words are too broad to survive as a theorem.

Dependency order:

`D0 → F0 → F1 → F2 → F3 → F4 → F5 → F6 → F7 → F8 → F9 → G0 → G1 → G2 → appendices`.

The physical branches beginning at `G0` and `G1` are independent of one another. Neither is a consequence of the finite wall theorem.

## 1. D0: definitions, conventions, and global premise register

### D0.1 Finite operator objects — PROVED HERE

Work in $M_n(\mathbb C)$ unless a section explicitly says otherwise. Define adjoint, Hermitian and anti-Hermitian matrices, unitary matrices, Frobenius norm, idempotents, and orthogonal projectors. An inertia triple always means

$$(n_+,n_-,n_0).$$

Thus $(54,0,6)$ means fifty-four positive, zero negative, and six zero eigenvalues. Define $q(X)=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2)$ and $g(D,E)=\tfrac12\operatorname{Re}\operatorname{Tr}(DE)$.

A fixed positively oriented finite contour $\Gamma$ isolates a spectral cluster. Define

$$P(H)=\frac1{2\pi i}\oint_\Gamma(zI-H)^{-1}\,dz,\qquad
L_f(H)=\frac1{2\pi i}\oint_\Gamma f(z)\operatorname{Tr}(zI-H)^{-1}\,dz,$$

with $f$ analytic on a neighborhood of the contour and its enclosed spectrum. Put $N=L_1$ and $Z=L_{\log}$ for a specified analytic logarithm. In infinite dimension, bounded operators, a finite-rank enclosed projection, and trace existence are **ASSUMED**; the finite paper needs none of these extensions.

For a real parameter $q$, put $D_i=\partial_iP$, $g_{ij}=g(D_i,D_j)$, and

$$Q_{ij}=\operatorname{Tr}(PD_iD_j),\qquad
\omega=\operatorname{Re}\{-i\operatorname{Tr}(P[D_1,D_2])\},$$

$$\widehat Q=\begin{pmatrix}g_{11}&g_{12}+i\omega/2\\
 g_{12}-i\omega/2&g_{22}\end{pmatrix}.$$

The word “metric” always means this specified form, not a spacetime metric. The raw $Q$, the Hermitian proxy $\widehat Q$, and an orthogonal-projector Gram form are distinct objects.

### D0.2 Physical premises that must appear before any gravitational interpretation

* **ASSUMED COV-ACTION:** a four-dimensional Lorentzian manifold, an explicitly normalized curvature endomorphism on $\Lambda^0\oplus\Lambda^1\oplus\Lambda^2$, a full spacetime action, a measure, and an analytic branch. These objects must be defined in the paper itself.
* **ASSUMED SCREEN:** the screen count, energy relation, acceleration–temperature relation, and test-particle inertial response stated in G1.1.
* **ASSUMED THERMAL:** a physical mode density, cutoff, response-energy law, and the relevant continuum or finite-mode spectrum stated in G1.3.
* **ASSUMED FIELD-ENERGY:** the positive quadratic static energy and physical Green kernel stated in F8.4.
* **ASSUMED CHAIN:** the explicit Legendre-chain coefficients and damping law stated in F9.2. The interpretation of its parameters as physical wavenumber, rates, or sound speed is separate from the matrix algebra.
* **ASSUMED GAUSSIAN-REGION:** the number-conserving Gaussian regional covariance and invertibility hypotheses used in G2.1.
* **ASSUMED DATA:** every retained numerical table must have its raw input, deterministic algorithm, tolerances, code, and output inside the paper or its zero-citation computational appendix. Otherwise delete the number.

A trace-log, an indefinite two-parameter form, a screen equation, and a static scalar energy do not jointly imply a gravitational field equation. Matter coupling, full metric variation, conservation, lensing, and tensor propagation remain unproved and cannot be silently promoted to consequences.

## 2. F0: elementary matrix lemmas

### F0.1 Orthogonal-projector cap — PROVED HERE

For orthogonal projectors $P,R$ with $\operatorname{rank}P=k$,

$$0\leq\operatorname{Tr}(PR)\leq k.$$

*Proof route.* On $\operatorname{Ran}P$, $PRP$ is positive and $PRP\leq P$ because $R\leq I$. Its trace is $\operatorname{Tr}(PR)$. If both ranks are $k$, orthonormal bases give $\operatorname{Tr}(PR)=\|U^*V\|_F^2=\sum_a\sigma_a(U^*V)^2$; the singular values are the cosines of the principal angles. No oblique cap is asserted.

### F0.2 Hermitian two-by-two positivity — PROVED HERE

For real $a,b,c,\omega$,

$$\begin{pmatrix}a&b+i\omega/2\\b-i\omega/2&c\end{pmatrix}\succeq0
\iff a\geq0,\ c\geq0,\ 4(ac-b^2)\geq\omega^2.$$

*Proof route.* Positivity of diagonal entries and the determinant is necessary after conjugating by coordinate vectors and $(1,z)^T$; positivity of the characteristic polynomial coefficients and Hermiticity are sufficient. The matrix $\operatorname{diag}(0,-1)$ is the exact counterexample to any criterion that checks only the determinant.

### F0.3 Scalar convexity and relative entropy — PROVED HERE

For full-rank density matrices, prove $D(\rho\Vert\sigma)\geq0$ internally. Let $f(x)=x\log x$. In the eigenbasis of $\sigma=\sum_j y_j|j\rangle\langle j|$, insert an eigenresolution $\rho=\sum_i x_iU|i\rangle\langle i|U^*$ and use

$$f(x)-f(y)-f'(y)(x-y)\geq0.$$

Summing with weights $|U_{ij}|^2$ gives the trace form of the scalar inequality and hence

$$\operatorname{Tr}\{f(\rho)-f(\sigma)-f'(\sigma)(\rho-\sigma)\}\geq0.$$

Since $\operatorname{Tr}\rho=\operatorname{Tr}\sigma=1$, this is $D(\rho\Vert\sigma)\geq0$. This route needs no external entropy theorem.

## 3. F1: tangent geometry and positivity

### F1.1 Off-diagonal tangent decomposition — PROVED HERE

From $P^2=P$ and $PD+DP=D$, obtain $PDP=0$ and $(I-P)D(I-P)=0$. Therefore

$$D=X+Y,\qquad X=PD(I-P),\quad Y=(I-P)DP.$$

Same-side products vanish and

$$g(D_i,D_j)=\tfrac12\operatorname{Re}\operatorname{Tr}(X_iY_j+Y_iX_j).$$

This follows F0 only in its use of trace cyclicity.

### F1.2 Full complex-idempotent tangent signature — PROVED HERE

Choose an invertible $S$ with $SPS^{-1}=\operatorname{diag}(I_k,0)$. Every tangent has the form

$$D=\begin{pmatrix}0&X\\Y&0\end{pmatrix},\qquad X,Y\in M_{k,n-k}(\mathbb C)$$

with transposed shapes understood. The real tangent dimension is $4k(n-k)$. Since $q(D)=\operatorname{Re}\operatorname{Tr}(XY)$, the real subspaces

$$E_+=\{(X,Y)=(U,U^\dagger)\},\qquad E_-=\{(X,Y)=(U,-U^\dagger)\}$$

each have real dimension $2k(n-k)$. They are respectively positive and negative because $q|_{E_\pm}=\pm\|U\|_F^2$. They span the tangent space, so the signature is

$$(n_+,n_-,n_0)=(2k(n-k),2k(n-k),0).$$

For a probe space $E$ with derivative map $J:E\to T_PM$, the measured form is $J^*q$. Sylvester's law, proved by symmetric Gaussian elimination, gives basis invariance of its inertia. No exact-half claim is made for a restriction.

### F1.3 Orthogonal-family positivity and its precise scope — PROVED HERE

If every $P(t)$ is orthogonal and the tangent is self-adjoint,

$$g(v,v)=\tfrac12\left\|\sum_i v_iD_i\right\|_F^2\geq0.$$

Vanishing implies the derivative itself vanishes. Self-adjointness of the base alone is insufficient; see counterexample C1 below. This distinction must replace every causal statement that attributes all restricted negative directions merely to a non-Hermitian base projector.

### F1.4 Hermitian round trip — PROVED HERE

For a Hermitian generator, eigenvectors belonging to distinct real eigenvalues are orthogonal. The second-order spectral projector coefficient is a sum of terms $\langle m|V|n\rangle\langle n|V|m\rangle/(\lambda_m-\lambda_n)^2=|\langle m|V|n\rangle|^2/(\lambda_m-\lambda_n)^2\geq0$. This proves positivity only for the stated Hermitian, nondegenerate transition construction.

## 4. F2: overlap and reciprocity

### F2.1 Exact equal-trace overlap identity — PROVED HERE

Let $P_0,P_t$ be idempotents with $\operatorname{Re}\operatorname{Tr}P_0=\operatorname{Re}\operatorname{Tr}P_t=k$. Put $\Delta=P_t-P_0$. Idempotency and trace cyclicity alone give

$$\operatorname{Tr}\Delta^2=2k-2\operatorname{Tr}(P_0P_t),$$

hence

$$\operatorname{Re}\operatorname{Tr}(P_0P_t)=k-\tfrac12\operatorname{Re}\operatorname{Tr}\Delta^2.$$

If $P_t$ is differentiable at zero and $D=P'(0)$, then $\Delta=tD+o(t)$. Differentiability of the entries gives $\operatorname{Tr}\Delta^2=t^2\operatorname{Tr}D^2+o(t^2)$; no second derivative is needed. Therefore the normalized excess tends to $-q(D)$. If $q(D)<0$, the overlap exceeds $k$ on both sides for all sufficiently small nonzero $t$. Conversely a local upper cap forces every tangent value of $q$ to be nonnegative.

Continuity plus idempotency makes the trace locally the constant integer $k$, so the separate real-trace hypothesis may be retained for convenience or derived in a preceding lemma. This route differs from a second-order Taylor argument: it uses the exact difference-square identity throughout.

### F2.2 Bilinear reciprocity and one-partner determinant — PROVED HERE

Assume $B=B^T$ is invertible, $H^TB=BH$, and $V_a^TB=BV_a$. For simple distinct eigenpairs, normalize $R_j^TBR_j=1$ and set $\ell_j=BR_j$. Substitution and transpose symmetry prove

$$\ell_m^TV_aR_n=\ell_n^TV_aR_m=:M_a.$$

With $u_a=M_a/(\lambda_m-\lambda_n)$ and $g_{ab}=\operatorname{Re}(u_au_b)$,

$$\det g=-[\operatorname{Im}(\overline{u_1}u_2)]^2\leq0.$$

This is a two-probe, one-transition statement. It does not govern sums over transitions, larger probe spaces, or phase-related paired amplitudes.

## 5. F3: functional calculus and the exact wall

### F3.1 Resolvent continuation — PROVED HERE

On a compact parameter interval, suppose a fixed contour stays in the resolvent set. Compactness gives a uniform bound $\|(zI-H(t))^{-1}\|\leq M$. The resolvent identity

$$R(t)-R(s)=-R(t)(H(t)-H(s))R(s)$$

transfers continuity, Lipschitz regularity, $C^r$ regularity, or analyticity from $H$ to the contour integrals. Trace and contour integration preserve these conclusions. The enclosed algebraic count is the constant integer $\operatorname{Tr}P(t)$.

For $J=\lambda I+N$, $N^m=0$, finite expansion gives

$$f(J)=\sum_{r=0}^{m-1}\frac{f^{(r)}(\lambda)}{r!}N^r,\qquad \operatorname{Tr}f(J)=mf(\lambda).$$

Thus nilpotent Jordan structure can alter eigenvectors and conditioning without changing this trace.

### F3.2 Regular wall and exceptional locus — PROVED HERE

The implicit function theorem makes a zero of $\det g$ with nonzero differential a real hypersurface. For a complex discriminant $\Delta(x,y)$, independent real differentials of $\operatorname{Re}\Delta$ and $\operatorname{Im}\Delta$ make its zero set codimension two. These are transversality statements, not an implication that every wall avoids an exceptional point.

### F3.3 Exact probe mixing — PROVED HERE

At a diagonal base with occupancy indicators $p_m$, differentiate the resolvent contour formula to obtain

$$(D_V)_{mn}=\frac{p_m-p_n}{\lambda_m-\lambda_n}V_{mn}\quad(m\ne n),\qquad(D_V)_{mm}=0.$$

Decompose $D_i=A_i+\kappa C_i$ into Hermitian and anti-Hermitian parts. Expansion gives $g(\kappa)=G_H-\kappa^2G_A$, with both coefficient matrices positive semidefinite by F1.3. The cross term vanishes by adjoint and trace cyclicity.

### F3.4 Moving wall without an exceptional point — PROVED HERE; COMPUTED HERE

On $|x|,|y|<1/4$, define

$$z=x+iy,\quad w=x+iy^2,\quad
P=\frac1{1+zw}\begin{pmatrix}1&w\\z&zw\end{pmatrix}.$$

Direct multiplication proves $P^2=P$ and $\operatorname{Tr}P=1$. Computing $P_x,P_y$ at $x=0$ yields

$$g(0,y)=\frac1{(1-y^3)^2}\begin{pmatrix}1&0\\0&-2y\end{pmatrix},\qquad
\det g(0,y)=\frac{-2y}{(1-y^3)^4}.$$

Define $H=(2+y/10)P+(5+y/5)(I-P)$. Its two complementary spectral values differ by $3+y/10>0$ in the box. A fixed circle about $2$ of radius $0.4$ encloses only $2+y/10$, and

$$N=1,\qquad Z=\log(2+y/10).$$

Thus the spectral gap, contour, and trace-log remain regular while $g$ changes signature. This proves non-implication in one direction; it does not construct a spacetime wall.

### F3.5 Finite-step excess and proxy — PROVED HERE; COMPUTED HERE

Substitution into F2.1 gives, at base $(0,y)$ and displacement $(0,y+h)$,

$$\operatorname{Re}\operatorname{Tr}(P(0,y)P(0,y+h))-1
=\frac{h^2(2y+h)}{(1-y^3)(1-(y+h)^3)}.$$

The sign is exactly the sign of $2y+h$. At $y=0$ the leading term is cubic, $h^3/(1-h^3)$. At $y=-1/10$, $h=1/4$, the exact excess is $25000/7980973>0$, although the local form is positive definite. Hence local positivity gives neither a global cap nor cap nesting.

Direct differentiation also gives

$$\omega(0,y)=\frac{1-2y}{(1-y^3)^2},\qquad
\det\widehat Q(0,y)=-\frac{(1+2y)^2}{4(1-y^3)^4}<0.$$

The proxy boundary is therefore distinct from $\det g=0$.

### F3.6 Finite-order line elements — PROVED HERE

If $\lambda(t)=ct^m+o(|t|^m)$, then $\sqrt{|\lambda(t)|}=\sqrt{|c|}|t|^{m/2}(1+o(1))$. Two-sided nonnegativity forces the first nonzero order to be even and its coefficient positive. No assertion is made for flat zeros, multiple colliding branches, or a physical clock interpretation.

If $L(d)=\int_{t_*-d}^{t_*}\sqrt{\lambda(t)}\,dt$ and $\lambda$ has order $n$, then $L(d)\sim Cd^{1+n/2}$. The numerical exponents $1.9956$ against $1.9934$ and $1.5093$ against $1.5154$ are **COMPUTED HERE** only if the script, grid, fit interval, and raw metric data are printed. The old square-root-of-the-same-eigenvalue fit is circular and must be removed.

## 6. F4: stress, wrapping, independence, entropy, and scale

### F4.1 Baseline blindness — PROVED HERE

For every scalar $c$,

$$[K+cI,(K+cI)^\dagger]=[K,K^\dagger].$$

Consequently every functional whose entire input is this commutator is invariant under a scalar baseline shift. Replace “no functional can carry $\Lambda$” by this exact statement; a constant functional is a trivial counterexample to the broader wording.

### F4.2 Spectral-gradient Gram form — PROVED HERE

For $a_{ni}=\partial_i\lambda_n$, $\Sigma_{ij}=\operatorname{Re}\sum_n\overline{a_{ni}}a_{nj}$ is a real Gram form, hence positive semidefinite. If a scalar real analytic Gram eigenvalue has a finite-order zero, F3.6 restricts that order. The headline “no non-extremal lapse” is not a theorem until a lapse, a spacetime parameter, and regularity are specified; see C5.

### F4.3 Determinant phase and integer wrap — PROVED HERE

For $R=UVU^\dagger V^\dagger$ with unitary $U,V$, $\det R=1$. If $-1$ is outside its spectrum, principal arguments give

$$\frac1{2\pi}\sum_j\operatorname{Arg}\lambda_j(R)\in\mathbb Z.$$

If $UV=e^{2\pi i/d}VU$, then $R=e^{2\pi i/d}I$, the integer is $1$, and $\|R-I\|_F^2/d=4\sin^2(\pi/d)$.

### F4.4 Geometry and selected spectrum are independent — PROVED HERE

For $H(q)=\lambda(q)P(q)+\mu(q)(I-P(q))$ with separated scalar branches, the Riesz projector is $P(q)$, $N=k$, $Z=k\log\lambda$, and $g$ depends only on $P$. Vary $\lambda$ with $P$ fixed, or vary $P$ with $\lambda$ fixed. Neither $g$ nor $Z$ determines the other.

### F4.5 Same-reference entropy obstruction — PROVED HERE

For differentiable full-rank $\rho(y)$ and fixed reference $\rho(0)$, F0.3 gives nonnegativity and a minimum at $y=0$. Differentiating the trace expression gives first derivative $\operatorname{Tr}\{\rho'(0)(\log\rho(0)-\log\rho(0))\}=0$. In the moving chart,

$$Z(y)-Z(0)=\log(1+y/20)=y/20+O(y^2).$$

No nonzero constant multiple of this same-reference relative entropy equals that increment on a two-sided neighborhood. This does not rule out a differently referenced or otherwise constructed physical entropy.

### F4.6 Uniform scale — PROVED HERE

For constant $\alpha>0$ and compatibly rescaled contour and logarithm,

$$P_{\alpha\Gamma}(\alpha K)=P_\Gamma(K),\quad g^P(\alpha K)=g^P(K),\quad
Z_{\alpha\Gamma}(\alpha K)=Z_\Gamma(K)+k\log\alpha.$$

For fixed source insertion $B$, the response derivative scales by $\alpha^{-1}$. Projector geometry alone therefore does not fix an energy or acceleration scale.

## 7. F5: source insertion and the force distinction

### F5.1 Selected trace-log derivative — PROVED HERE

Keep the contour admissible for $K+tB$. Differentiating under the contour integral gives

$$\frac{d}{dt}Z_C(K+tB)\bigg|_0
=\operatorname{Tr}\left(B\frac1{2\pi i}\oint_C\log z\,(zI-K)^{-2}dz\right)
=\operatorname{Tr}(P_CK^{-1}B).$$

The middle identity uses $d(zI-K)^{-1}/dK[B]=(zI-K)^{-1}B(zI-K)^{-1}$ and integration by parts. It requires no diagonalizability and survives internal Jordan blocks. For $B=bb^\dagger$, the response is $b^\dagger P_CK^{-1}b$.

### F5.2 Positive selected response and tomography — PROVED HERE

If $K=K^\dagger>0$, write $P_C=\sum_{\lambda\in J}P_\lambda$. Then

$$q_C(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\geq0,$$

with nullspace exactly $\ker P_C$. For $A=P_CK^{-1}$, polarization gives

$$A_{ii}=q_C(e_i),\quad
2\operatorname{Re}A_{ij}=q_C(e_i+e_j)-q_C(e_i)-q_C(e_j),$$

$$-2\operatorname{Im}A_{ij}=q_C(e_i+ie_j)-q_C(e_i)-q_C(e_j).$$

This is finite positive-operator tomography, not a construction of a physical measuring instrument.

### F5.3 Oblique nonpositivity — PROVED HERE; exact counterexample C2

No positivity claim survives when only positive eigenvalues of a nonnormal $K$ are assumed. C2 gives an exact negative response. Any general positive-measure statement must add Hermiticity, an appropriate physical state, or an equivalent premise.

### F5.4 Full Hessian and selected second derivative — PROVED HERE

Differentiate $\log\det$ twice:

$$d\log\det K[B]=\operatorname{Tr}(K^{-1}B),\qquad
d^2\log\det K[B,C]=-\operatorname{Tr}(K^{-1}CK^{-1}B).$$

For real symmetric positive definite $K$, $G=K^{-1}$, and diagonal matrix units $E_i=e_ie_i^T$,

$$\partial_sZ=G_{ii},\qquad \partial_s\partial_tZ=-G_{ij}G_{ji}=-G_{ij}^2.$$

For a selected cluster,

$$d^2Z_C[B,C]=\operatorname{Tr}\{dP_C[C]K^{-1}B-P_CK^{-1}CK^{-1}B\};$$

the projector term cannot be dropped without an additional premise. A Hessian in source strengths is not a derivative in physical separation.

### F5.5 Static energy bridge — PROVED HERE algebra; ASSUMED FIELD-ENERGY physics

Assume $\mathcal E(\phi;J)=\tfrac12\phi^TK\phi-J^T\phi$ with $K=K^T>0$. Completing the square gives

$$\phi_*=K^{-1}J,\qquad \mathcal E_*=-\tfrac12J^TK^{-1}J.$$

For $J=q_1e_i+q_2e_j$, the cross term is $-q_1q_2G_{ij}$. Separately **ASSUME** the isolated massless three-dimensional Poisson kernel $G(r)=1/(4\pi r)$. A self-contained distribution proof uses spherical symmetry away from zero and integrates $-\Delta G$ over a ball, applying the divergence theorem to obtain flux $1$. Then

$$V(r)=-\frac{q_1q_2}{4\pi r},\qquad F_r=-V'(r)=-\frac{q_1q_2}{4\pi r^2}.$$

Newtonian identification additionally requires universal mass coupling, energy units, spatial meaning of $r$, and the inertial mass law. None follows from F5.4.

## 8. F6: coupling weight and kept population

### F6.1 One global block convention — PROVED HERE

Let $P=P^\dagger=P^2$ and define $B=QHP$, where $Q=I-P$. In the ordered decomposition $\operatorname{Ran}P\oplus\operatorname{Ran}Q$,

$$H=\begin{pmatrix}A&B^\dagger\\B&D\end{pmatrix},\quad
P=\begin{pmatrix}I&0\\0&0\end{pmatrix},\quad
[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix}.$$

Its square is $\operatorname{diag}(-B^\dagger B,-BB^\dagger)$. Hence

$$q([H,P])=-\operatorname{Tr}(BB^\dagger),\qquad q(-i[H,P])=+\operatorname{Tr}(BB^\dagger).$$

For rank-one $P=|u\rangle\langle u|$,

$$E_B:=\|PHQ\|_F^2=\|QHu\|^2=\tfrac12\|[H,P]\|_F^2
=\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).$$

The last equality follows from $H^2$ sandwiched in $u$ and $\langle u|H|u\rangle^2$. This convention supersedes the conflicting isolated block notation in Edition 8; see C3.

### F6.2 Link sum — PROVED HERE algebra; ASSUMED CHAIN coefficients

For $L=A+D$, with $A$ anti-Hermitian tridiagonal, $D$ Hermitian diagonal, and $A_{\ell,\ell+1}=-ia_\ell$,

$$[L,L^*]=2[A,D],\qquad \tfrac18\|[L,L^*]\|_F^2
=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2.$$

Each bond contributes its upper and lower entry, cancelling the factor two. **ASSUMED CHAIN** sets $a_\ell=kc_\ell$ and supplies $c_0^2=1/3$, $c_1^2=4/15$. Then $D=-\kappa Q$ gives $\kappa^2k^2/3$, and $D=\operatorname{diag}(0,-\kappa_1,-\kappa_2,\ldots)$ gives

$$\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2.$$

With the additional definition $c_s^2=1/3$, $E_B=k^2/3=c_s^2k^2$. This is a chain calculation, not a gravitational coupling.

### F6.3 Kept-population speed limit — PROVED HERE

Let $\dot v=-(iH+\Gamma(t)Q)v$, $\Gamma\geq0$, $\|v(0)\|=1$, $P=|u\rangle\langle u|$, and $A=\langle v|Pv\rangle$. Put $N=\|v\|^2$. Then $N\leq1$ because $\dot N=-2\Gamma\|Qv\|^2\leq0$, and

$$\|Qv\|^2=N-A\leq1-A.$$

With $\alpha=\langle u|v\rangle$,

$$\dot A=2\operatorname{Im}\{\overline{\alpha}\langle u|Hv\rangle\}.$$

The diagonal kept contribution $\langle u|H|u\rangle A$ is real, so Cauchy–Schwarz gives

$$|\dot A|\leq2\sqrt A\,\|PHQ\|\,\|Qv\|\leq2\sqrt{E_BA(1-A)},$$

and therefore $\dot A^2\leq4E_BA(1-A)$. Equality in the final estimate requires $N=1$, $\|Qv\|^2=1-A$, alignment of $Qv$ with $QH^*u$ up to phase, and the phase that saturates the imaginary-part bound. At $A=0$ or $1$, interpret the usual ratio by a limit. The plus sign in $2\operatorname{Im}$ and the conjugate on $\alpha$ are essential.

## 9. G0: conditional covariant branch

### G0.1 Sector trace expansion — ASSUMED COV-ACTION; PROVED HERE coefficient algebra

The final paper must explicitly define the curvature blocks and their two-form normalization. Once defined, use

$$-\log(I-X)=X+\tfrac12X^2+O(X^3).$$

The required sector traces are

$$\operatorname{Tr}_{\Lambda^0}\mathbb R=R,\quad
\operatorname{Tr}_{\Lambda^1}\mathbb R=R,\quad
\operatorname{Tr}_{\Lambda^2}\mathbb R=R,$$

and their squared traces are respectively $R^2$, $R_{\mu\nu}R^{\mu\nu}$, and $R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$. Prove these by orthonormal-frame contractions rather than importing them. Then

$$-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)
=3\beta R+\tfrac12\beta^2(R^2+R_{\mu\nu}R^{\mu\nu}
+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma})+O(\beta^3\mathbb R^3).$$

### G0.2 Four-dimensional quadratic identity — PROVED HERE

Define $\mathrm{GB}=R^2-4R_{\mu\nu}R^{\mu\nu}+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}$. The displayed quadratic sum is then exactly $\mathrm{GB}+5R_{\mu\nu}R^{\mu\nu}$; this rearrangement needs no external result. If the paper discards GB as topological, it must separately state its compact-manifold and boundary hypotheses and prove or explicitly assume that variation.

### G0.3 Constant-curvature control and normalization — PROVED HERE

On constant curvature, the stipulated sector eigenvalues are $R$ once, $R/4$ four times, and $R/6$ six times. Direct expansion gives

$$-\log(1-\beta R)-4\log(1-\beta R/4)-6\log(1-\beta R/6)
=3\beta R+\frac{17}{24}\beta^2R^2+O((\beta R)^3).$$

Setting $\ell_P^2=G$ and $\beta=\ell_P^2/(48\pi)$ matches the linear coefficient to $1/(16\pi G)$. This is coefficient matching inside the **ASSUMED COV-ACTION**, not a prediction of $G$. A full field equation would additionally require variation, matter terms, boundary terms, and control of all higher-curvature and propagation sectors.

## 10. G1: conditional screen branch

### G1.1 Newtonian and deep scaling — ASSUMED SCREEN; PROVED HERE algebra

Assume, for a spherical screen,

$$N_A=\frac{4\pi r^2c^3}{G\hbar},\qquad Mc^2=\tfrac12N_Ak_BTf(T),\qquad
k_BT=\frac{\hbar a}{2\pi c}.$$

Substitution proves $af(a)=a_N:=GM/r^2$. The choice $f=1$ and the usual inertial response give $a=a_N$. If instead $f(a)\sim a/a_0$, then $a\sim\sqrt{a_0a_N}$. **ASSUME** circular motion $v^2/r=a$ outside a compact source to obtain $v^4\sim GMa_0$. No lensing law or covariant equation follows.

### G1.2 Thermal response — ASSUMED THERMAL; PROVED HERE analysis

Postulate $\rho_p(\omega)=(p+1)N_A\omega^p/\omega_D^{p+1}$ on $[0,\omega_D]$ and

$$U=\tfrac12\int_0^{\omega_D}\rho_p(\omega)\frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\qquad f_p=\frac{2U}{N_Ak_BT}.$$

With $t=T/T_D=a/a_D$, $T_D=\hbar\omega_D/k_B$, $a_D=2\pi ck_BT_D/\hbar$, substitution gives

$$f_p(t)=(p+1)t^{p+1}\int_0^{1/t}\frac{u^{p+1}}{e^u-1}\,du.$$

Dominated estimates give $f_p\to1$ as $t\to\infty$, and positive geometric-series expansion gives

$$f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1}\quad(t\to0).$$

For $p=0$, $f_0\sim(\pi^2/6)t$, so $a_0=6a_D/\pi^2$. The value $\zeta(2)=\pi^2/6$ can be proved internally by expanding $x$ in a sine series on $(-\pi,\pi)$ and applying Parseval's identity; both are short calculations to include. For $p=1$, the low response is quadratic and does not produce asymptotically flat circular speeds from G1.1.

For $p=0$, expanding the finite upper endpoint gives $f_0(t)=1-1/(4t)+O(t^{-2})$, hence the high-acceleration offset $a-a_N\to a_D/4=\pi^2a_0/24$.

### G1.3 Finite-mode order of limits — PROVED HERE

For equal-weight midpoint frequencies,

$$f_m(t)=m^{-1}\sum_{j=1}^m\frac{u_j}{e^{u_j}-1},\qquad u_j=\frac{j-1/2}{mt}.$$

For fixed $m$, the positive minimum frequency makes $f_m(t)/t\to0$ exponentially. For fixed $t>0$, the Riemann sum converges to the continuum flat response, whose ratio tends to $\pi^2/6$. Thus the strict deep scaling needs a controlled continuum, zero-mode, or growing-spectrum limit. Likewise direct sums give $N_m=mN$, $Z_m=mZ$, $g_m=mg$; area scaling requires a separate law $m=m(A)$.

## 11. G2: boundary, operational, and numerical appendices

### G2.1 Gaussian log-odds — ASSUMED GAUSSIAN-REGION; PROVED HERE Schur algebra

For $0<C_A<I$, define $K_A=\log(I-C_A)-\log C_A$ and $\tau_A=\operatorname{Tr}K_A=\log\det(I-C_A)-\log\det C_A$. Under the stated interior determinant balance and invertibility, apply the determinant Schur-complement identity to $C_A$ and $I-C_A$. This gives

$$\tau_A=\log(s_0/s_1),\quad
s_1=C_{xx}-c^\dagger C_B^{-1}c,\quad
s_0=1-C_{xx}-c^\dagger(I-C_B)^{-1}c.$$

This proves an algebraic boundary-residual form, not a cosmological constant or a unique preparation history.

The separate inequality $\dot\tau^2\leq4gS$ cannot be placed in the dependency tree from the definitions printed in Edition 8: no compatible dynamics for $\tau$, definition of $g$, and entropy functional $S$ are jointly stated there. Until a complete statement and proof are supplied, label the entire speed-limit module **ASSUMED / INCOMPLETE**, not a consequence of G2.1.

### G2.2 Operational second-order response — ASSUMED perturbative model; PROVED HERE coefficient algebra

State the simple nonresonant two-band Hamiltonian, isolated gap $\Delta$, weak periodic drive, and convergence/conditioning assumptions explicitly. Ordinary second-order perturbation theory, proved by expanding the two resolvents, yields the coefficient

$$\delta E_+^{(2)}=\frac{\epsilon^2}{4}AB\left(\frac1{\Delta-\omega}+\frac1{\Delta+\omega}\right).$$

For a supplied conjugate arm $C=e^{i\phi}\overline B$ and $Q=AB/\Delta^2$, direct expansion gives

$$|A+C|^2-|A-C|^2=4\operatorname{Re}(e^{-i\phi}AB)
=4|\Delta|^2\operatorname{Re}[e^{i(\arg\Delta^2-\phi)}Q].$$

The phase-matching and physical availability of the arm are **ASSUMED**. This is not an exact finite-amplitude evolution law or a laboratory observation.

### G2.3 Numerical evidence — COMPUTED HERE or REMOVE

The following are not general theorems: sampled inertia triples, the wall scan and residuals, rotation slopes, instrument floors, lattice kernels, count-volume/trace-log-area slopes, and collapse thresholds. Include raw arrays and deterministic scripts or delete them. In particular:

* keep $(48,0,49)$, $(29,31,0)$, $(58,0,2)$, $(54,0,6)$, and $(28,32,0)$ only with the inertia convention and exact sampled matrices;
* do not infer that Hermitisation proves the cause of every negative direction;
* do not describe the rotation scan as covering roughly one hundred twenty points when its printed computation covers twenty;
* the old exponent gate is circular; the repaired integrated-length gate still reads the eigenvalue order from the same metric;
* count-volume and trace-log-area behavior is model- and scaling-specific, not a consequence of the contour definitions;
* no simulation is an observational test.

## 12. Exact counterexamples and corrected statements

### C1. A self-adjoint base does not imply tangent positivity

For $|t|<1/2$, take

$$P(t)=\frac1{1-2t^2}\begin{pmatrix}1&-2t\\t&-2t^2\end{pmatrix}.$$

Then $P(t)^2=P(t)$, $\operatorname{Tr}P(t)=1$, and $P(0)=\operatorname{diag}(1,0)$ is orthogonal. Yet

$$D=P'(0)=\begin{pmatrix}0&-2\\1&0\end{pmatrix},\qquad D^2=-2I,\qquad q(D)=-2.$$

This refutes any statement that negativity requires the base projector itself to be non-self-adjoint. The false general wording is corrected by F1.2 and F1.3: non-self-adjoint tangents suffice, and restrictions must be checked separately.

### C2. Positive eigenvalues do not make an oblique source response positive

Take

$$S=\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
K=S\operatorname{diag}(2,5)S^{-1}=\begin{pmatrix}2&9\\0&5\end{pmatrix},\quad
P_C=\begin{pmatrix}1&-3\\0&0\end{pmatrix}.$$

Then

$$K^{-1}=\begin{pmatrix}1/2&-9/10\\0&1/5\end{pmatrix},\qquad
P_CK^{-1}=\begin{pmatrix}1/2&-3/2\\0&0\end{pmatrix}.$$

For $b=(1,1)^T$, $b^\dagger P_CK^{-1}b=-1$, although the selected eigenvalues are positive. Hermitian positivity of $K$, not positivity of its eigenvalues alone, is the required extra hypothesis.

### C3. Mixed block conventions give the wrong commutator

Use $P=\operatorname{diag}(1,0)$ and the Hermitian matrix

$$H=\begin{pmatrix}0&i\\-i&0\end{pmatrix}.$$

Direct multiplication gives

$$[H,P]=\begin{pmatrix}0&-i\\-i&0\end{pmatrix}.$$

If $B$ denotes the upper-right entry $i$, the formula $\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix}$ instead gives the negative of this matrix. If $B=QHP=-i$, the formula is correct. Therefore Edition 8's isolated upper-right-$B$ display and its later $QHP$ convention must not be concatenated. The corrected global statement is F6.1, with square $\operatorname{diag}(-B^\dagger B,-BB^\dagger)$.

### C4. Literal baseline-headline wording is false

Let $K=\operatorname{diag}(1,2)$ and let $F([K,K^\dagger])=7$ for every input. This functional carries the value $7$ while depending only on the commutator. The valid assertion is baseline invariance under $K\mapsto K+cI$, not the nonexistence of constant or otherwise assigned functionals.

### C5. A Gram form alone does not define a lapse

For a one-parameter real analytic example, take a single spectral gradient $a(t)=t$. Then $\Sigma(t)=t^2$ is a positive Gram form and $\sqrt{\Sigma(t)}=|t|$. This proves only the finite-order statement in F4.2. Calling this a “non-extremal lapse” requires an additional spacetime metric and radial/proper-distance identification. Conversely a flat smooth zero need not have any finite order. Replace the appendix headline by those exact limitations.

### C6. No universal area law follows from a trace-log

Take $K=\operatorname{diag}(2,3)$ with full-spectrum selection. Then $N=2$ and $Z=\log6$, with no region or boundary defined. Taking $m$ identical copies multiplies both $N$ and $Z$ by $m$. Any count-volume versus trace-log-area distinction therefore needs the explicit spatial operator, region rule, spectrum, and thermodynamic limit; it is not a theorem about arbitrary selected trace-logs.

## 13. Final premise ledger and remaining external dependencies

### Discharged internally by the proposed proofs

Finite projector cap; tangent decomposition and full neutral signature; restricted-inertia caveat; exact overlap and local excess; two-probe reciprocity; finite resolvent continuation; Jordan traces; exact moving wall and finite-step excess; finite-order line-element scaling; baseline invariance; Gram positivity; integer wrap; geometry/spectrum independence; same-reference entropy stationarity; scale transformation; selected source derivative, positive tomography, and oblique failure; full source Hessian; static-energy elimination; cut, link, and speed identities; sector coefficient algebra; constant-curvature coefficient; thermal substitution and order-of-limits statements; Schur-complement log-odds.

### Still explicitly assumed

1. **COV-ACTION:** the physical manifold, form-space operator, action, branch, variation, measure, and units. The coefficient is proved only after these are stipulated.
2. **COV-COMPLETION:** matter source, full equations, boundary variation, conservation, lensing, and stable tensor/constraint propagation. No present argument discharges this premise; it is the main open physical step.
3. **SCREEN and THERMAL:** area-to-count law, energy-to-mass law, temperature-to-acceleration law, mode density, cutoff, continuum limit, and circular-orbit interpretation. These insert $G$ and $a_D$ rather than derive them.
4. **FIELD-ENERGY:** quadratic physical energy, Green kernel, source calibration, universal mass coupling, and inertial response.
5. **CHAIN:** angular-chain coefficients, damping model, and physical parameter dictionary. Only the matrix identities are internal.
6. **GAUSSIAN-REGION:** physical state, region split, invertibility, and any gravitational variation. The separate offset speed law is additionally incomplete as printed.
7. **DATA:** raw numerical experiments and observational inputs. Code can verify a computation but cannot supply a missing physical identification.

After the elementary proofs sketched above are written out, no mathematical statement in the finite core needs an external citation. Gauss–Bonnet boundary variation, Fourier/Parseval evaluation of $\zeta(2)$, and the Poisson-kernel distribution calculation are the three classical ingredients that must either be included in full or remain explicitly named assumptions. No gravitational field equation may be inferred from a trace-log expansion alone.
