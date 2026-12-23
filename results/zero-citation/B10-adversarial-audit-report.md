.ultramath/smxx6ypwi/m8/REPORT.md
# B10 adversarial audit: independent reconstruction and counterexamples

## Outcome

I found no false statement among the six principal Edition 8 claims when their printed hypotheses are retained. I found explicit counterexamples to stronger readings that drop the orthogonal/self-adjoint restriction, extend exact-half inertia to a restricted probe space, treat oblique cap regions as nested, or interpret the source Hessian as a radial force. The appendix sentence attributing every negative direction to non-self-adjointness of the **projector alone** is false as a general statement: a self-adjoint base projector can have a negative non-self-adjoint tangent.

The fresh computation in `audit.py`, recorded in `audit.out`, exited successfully. It uses exact SymPy matrices for the counterexamples and an analytic spectral-projector formula for the exponent calculation, not the existing eigenvector/finite-difference implementation.

## 1. Tangent positivity and exact-half inertia

### Independent derivation

At a rank-$k$ complex idempotent $P$, choose a similarity putting $P=\operatorname{diag}(I_k,0)$. The tangent equation $PD+DP=D$ is equivalent to
$$
D=\begin{pmatrix}0&X\\Y&0\end{pmatrix},
$$
where $X,Y$ are arbitrary complex matrices of complementary shapes. Since trace of a square is similarity invariant,
$$
q(D):=\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)
 =\operatorname{Re}\operatorname{Tr}(XY).
$$
For each paired complex coordinate write $x=a+ib$ and $y=c+id$. Then
$$
\operatorname{Re}(xy)=ac-bd
=\tfrac12(p_+^2-p_-^2-r_+^2+r_-^2),
$$
where $p_\pm=(a\pm c)/\sqrt2$, $r_\pm=(b\pm d)/\sqrt2$. Every paired coordinate contributes one positive and one negative real direction. There are $k(n-k)$ paired complex coordinates, hence
$$
(n_+,n_-,n_0)=(2k(n-k),2k(n-k),0).
$$
This proves nondegeneracy as well as neutrality.

If instead $D=D^\dagger$, then $q(D)=\tfrac12\operatorname{Tr}(D^\dagger D)\ge0$, with equality only at $D=0$. Positivity belongs to the self-adjoint tangent slice, not to the full complex-idempotent tangent space.

For $n=2,k=1$, in real coordinate order $(\operatorname{Re}X,\operatorname{Im}X,\operatorname{Re}Y,\operatorname{Im}Y)$, the computed Gram matrix and spectrum are
$$
G=\begin{pmatrix}
0&0&1/2&0\\0&0&0&-1/2\\1/2&0&0&0\\0&-1/2&0&0
\end{pmatrix},
\qquad \operatorname{spec}(G)=\{-\tfrac12,-\tfrac12,\tfrac12,\tfrac12\}.
$$

### Exact counterexamples

**C1: negative tangent at an orthogonal base projector.** Put
$$
P(0)=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
D=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad q(D)=-1.
$$
This is $P'(0)$ for the genuine idempotent family
$$
P(t)=\frac1{1-t^2}
\begin{pmatrix}1&t\\-t&-t^2\end{pmatrix},\qquad |t|<1,
$$
for which $P(t)^2=P(t)$ and $\operatorname{Tr}P(t)=1$. At $t=1/2$ and $t=-1/2$, respectively, the exact matrices are
$$
\begin{pmatrix}4/3&2/3\\-2/3&-1/3\end{pmatrix},
\qquad
\begin{pmatrix}4/3&-2/3\\2/3&-1/3\end{pmatrix}.
$$
Thus self-adjointness of the base $P(0)$ does not by itself imply positivity.

**C2: restricted spaces need not have exact-half inertia.** At the same base,
$$
D_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
D_2=\begin{pmatrix}0&i\\-i&0\end{pmatrix}
$$
span a restricted space with inertia $(2,0,0)$. The directions
$$
E_1=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
E_2=\begin{pmatrix}0&i\\0&0\end{pmatrix}
$$
span one with inertia $(0,0,2)$. The single matrix $D$ in C1 gives $(0,1,0)$. These counterexamples concern an unrestricted “exact-half” assertion, not the printed full-space theorem.

**Correction to the overbroad appendix attribution.** Negative directions are controlled by failure of the **tangent pairing** to satisfy $D=D^\dagger$, equivalently by failure of $Y=X^\dagger$ in the off-diagonal parametrization. Non-self-adjointness of $P$ alone is neither necessary nor sufficient for a negative restricted eigenvalue.

## 2. Orthogonal cap, oblique violation, and cap nesting

For orthogonal projectors $P,R$ with $\operatorname{rank}P=k$, choose an orthonormal basis $u_1,\ldots,u_k$ of $\operatorname{Ran}P$. Then
$$
\operatorname{Tr}(PR)=\sum_{a=1}^k\langle u_a,Ru_a\rangle
=\sum_{a=1}^k\|Ru_a\|^2,
$$
and every summand is in $[0,1]$. Hence $0\le\operatorname{Tr}(PR)\le k$.

For idempotents $P,Q$ with common real trace $k$, direct expansion gives
$$
\operatorname{Re}\operatorname{Tr}(PQ)
=k-\tfrac12\operatorname{Re}\operatorname{Tr}(Q-P)^2.
$$
If $P(t)$ is differentiable at zero and $D=P'(0)$, then
$$
\frac{\operatorname{Re}\operatorname{Tr}(P(0)P(t))-k}{t^2}
\longrightarrow -q(D).
$$
A negative tangent therefore forces a two-sided local excess over $k$. This uses only differentiability at the base point, not a second derivative.

**C3: the same exact family as C1 violates the cap on both sides.**
$$
\operatorname{Tr}(P(0)P(t))=\frac1{1-t^2},\qquad
\operatorname{Tr}(P(0)P(t))-1=\frac{t^2}{1-t^2}.
$$
Both displayed matrices at $t=\pm1/2$ have overlap $4/3>1$ with $P(0)$.

**C4: cap-respecting regions need not be nested.** For real $s$, define
$$
R=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
P_s=\begin{pmatrix}1+s&1+s\\-s&-s\end{pmatrix}.
$$
Then $P_s^2=P_s$, $\operatorname{Tr}P_s=1$, and $\operatorname{Tr}(RP_s)=1+s$. Taking $s=\tfrac12\sin\theta$ makes the cap-respecting parameter set $\{\theta:\sin\theta\le0\}$, alternating intervals rather than nested regions. The exact matrices at $s=\pm1/2$ are
$$
P_{1/2}=\begin{pmatrix}3/2&3/2\\-1/2&-1/2\end{pmatrix},\qquad
P_{-1/2}=\begin{pmatrix}1/2&1/2\\1/2&1/2\end{pmatrix},
$$
with overlaps $3/2$ and $1/2$. Edition 8 states no cap-nesting theorem; such a theorem would be false for oblique idempotents. The valid statement is the orthogonal cap and the local differentiable implication above.

## 3. Source Hessian versus inverse-square force

Take the exact positive-definite family, for $r>1$,
$$
K(r)=\begin{pmatrix}1&-1/r\\-1/r&1\end{pmatrix},\qquad
G(r)=K(r)^{-1}=\frac1{r^2-1}
\begin{pmatrix}r^2&r\\r&r^2\end{pmatrix}.
$$
For $Z(s,t)=\log\det(K+sE_1+tE_2)$, direct differentiation of
$$
\det(K+sE_1+tE_2)=(1+s)(1+t)-r^{-2}
$$
gives
$$
\partial_s\partial_tZ|_{0,0}=-G_{12}^2
=-\frac{r^2}{(r^2-1)^2}\sim-r^{-2}.
$$
This is **C5** if the Hessian itself is called an inverse-square force: differentiating that scalar radially gives
$$
-\partial_r\left(-\frac{r^2}{(r^2-1)^2}\right)
=-\frac{2r(r^2+1)}{(r^2-1)^3}\sim-2r^{-3},
$$
not an $r^{-2}$ law. At $r=2$, the Hessian is $-4/9$ and the displayed negative radial derivative is $-20/27$.

The distinct quadratic-energy assumption $\mathcal E=\tfrac12\phi^TK\phi-J^T\phi$ gives $\phi_*=GJ$ and $\mathcal E_*=-\tfrac12J^TGJ$. For $J=q_1e_1+q_2e_2$,
$$
V(r)=-q_1q_2G_{12}=-q_1q_2\frac{r}{r^2-1},
$$
so
$$
-\partial_rV=-q_1q_2\frac{r^2+1}{(r^2-1)^2}\sim-q_1q_2r^{-2}.
$$
Thus the corrected Edition 8 statement is right: the log-determinant mixed derivative is a source susceptibility; an inverse-square force requires a separate energy law, physical radial coordinates, source calibration, and an inertial-response rule.

## 4. Repaired exponent measurements

### Analytic route used here

For
$$
H(k)=\sin k_x\,\sigma_x+\sin k_y\,\sigma_y+
(1+\cos k_x+\cos k_y+i\gamma)\sigma_z,
$$
I used
$$
F=(\sin k_x)^2+(\sin k_y)^2+(1+\cos k_x+\cos k_y+i\gamma)^2,
\quad \lambda=\sqrt F,
\quad P=\tfrac12(I+H/\lambda),
$$
on the branch with positive real eigenvalue. Derivatives were analytic:
$$
\partial_a\lambda=\frac{\partial_aF}{2\lambda},\qquad
\partial_aP=\tfrac12\left(\frac{\partial_aH}{\lambda}
-H\frac{\partial_a\lambda}{\lambda^2}\right).
$$
The metric was $g_{ab}=\operatorname{Re}\operatorname{Tr}(P\,\partial_aP\,\partial_bP)$, symmetrized. This differs from reconstructing left/right eigenvectors and finite-differencing the projector.

The inputs were $k_0=(1.2,-1.2)$, $u=(1,1)/\sqrt2$, $\gamma=0$, and $k_0=(-2.042,-0.785)$, $u=(1,0.4)/\|(1,0.4)\|$, $\gamma=0.6$. For each, the script located the null root $t_*$, evaluated the smaller metric eigenvalue at $t_*-d$, integrated
$$
L(d)=\int_{t_*-d}^{t_*}\sqrt{|\lambda_{\min}(g(k_0+tu))|}\,dt,
$$
and fitted log–log slopes at $d=0.03,0.01,0.003,0.001$.

| case | $t_*$ | measured $n$ | measured $L$ exponent | $1+n/2$ | deviation |
|---|---:|---:|---:|---:|---:|
| Hermitian touching | $1.243606582267$ | $1.9868360664$ | $1.9956157825$ | $1.9934180332$ | $0.110250\%$ |
| non-Hermitian crossing | $-0.109345005963$ | $1.0308000179$ | $1.5093270228$ | $1.5154000089$ | $0.400751\%$ |

These reproduce $1.9868$, $1.9956$, $1.9934$ and $1.0308$, $1.5093$, $1.5154$ exactly to the printed precision. The along-path exponents also reproduce: $-0.0152582709$ and $0.0111234128$.

Independently of numerics, if $\lambda_{\min}(t_*-\tau)=c\tau^n(1+o(1))$ with $c>0$ and finite $n\ge1$, then
$$
L(d)=\frac{\sqrt c}{1+n/2}d^{1+n/2}(1+o(1)).
$$
Absolute value handles a sign-crossing eigenvalue. This proves the exponent relation. The numerical rows are finite-grid consistency checks, not exact determinations of integer vanishing orders; $n$ and $L$ still come from the same metric. They do not establish an operational clock.

## 5. Kept-population speed limit and equality

Assume $H=H^\dagger$, $P=|u\rangle\langle u|$, $Q=I-P$, $\Gamma(t)\ge0$, $\|v(0)\|=1$, and
$$
\dot v=-(iH+\Gamma Q)v.
$$
Write $z=\langle u|v\rangle$, $w=Qv$, $N=\|v\|^2$, $A=|z|^2$, $a=\langle u|H|u\rangle\in\mathbb R$, and $b=QHu$. Then $E_B=\|PHQ\|_F^2=\|b\|^2$ and
$$
\dot z=-i(az+\langle b|w\rangle).
$$
Consequently
$$
\dot A=2\operatorname{Re}(\bar z\dot z)
=2\operatorname{Im}(\bar z\langle b|w\rangle).
$$
Also $\dot N=-2\Gamma\|w\|^2\le0$, so $N\le1$ and $\|w\|^2=N-A\le1-A$. Cauchy–Schwarz yields
$$
|\dot A|\le2\sqrt A\,\|b\|\,\|w\|
\le2\sqrt{E_BA(1-A)},
$$
which is the stated squared bound. The sign identity uses $\operatorname{Re}(-ix)=\operatorname{Im}x$.

For nonzero $\dot A$ and nondegenerate factors $E_BA(1-A)>0$, equality requires all three conditions: $\bar z\langle b|w\rangle$ is purely imaginary, $b$ and $w$ are Cauchy–Schwarz collinear, and $N=1$. These conditions are also sufficient.

**Exact saturation, not a counterexample.** Take
$$
H=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
P=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
v(0)=\frac1{\sqrt2}\begin{pmatrix}1\\i\end{pmatrix},\qquad \Gamma=1.
$$
Then $E_B=1$, $A=1/2$, $\dot A(0)=1$, and
$$
\dot A^2=4E_BA(1-A)=1.
$$
In addition, 200 fresh deterministic random Hermitian trials in dimension four all satisfied the inequality; their largest ratio was $0.7073214367261583$. The random trials support but do not replace the proof.

## 6. Premise ledger for a zero-citation assembly

| Statement | Status here | Premises actually needed |
|---|---|---|
| Full tangent neutrality | **PROVED HERE** | Finite complex matrices; fixed-rank idempotent; real tangent equation; similarity invariance of trace |
| Positivity on orthogonal/self-adjoint slice | **PROVED HERE** | $D=D^\dagger$; Frobenius trace identity |
| Restricted inertia examples | **PROVED HERE** | Explicit real spans displayed above |
| Orthogonal rank cap | **PROVED HERE** | Orthogonal idempotents; finite rank |
| Exact overlap identity and local limit | **PROVED HERE** | Idempotency near zero; common real trace; entrywise differentiability at the base |
| Oblique cap violation and non-nesting | **PROVED HERE** | Only the displayed exact matrix families |
| Source mixed derivative | **PROVED HERE** | Real symmetric positive-definite $K$; small source strengths |
| Inverse-square force | **ASSUMED, CONDITIONAL ONLY** | Positive quadratic field energy, minimized static field, physical radial coordinate, source coupling/calibration, $G_{ij}\sim c/r$, inertial response |
| Exponent relation | **PROVED HERE** | Finite-order soft-eigenvalue asymptotic; absolute value across a sign change |
| Four printed exponent rows | **RECOMPUTED HERE** | Stated model, eigenbranch, input points, integration side, four fitting distances; numerical linear algebra and quadrature |
| Population speed limit | **PROVED HERE** | Hermitian $H$; rank-one orthogonal $P$; $Q=I-P$; $\Gamma\ge0$; normalized initial vector; differentiable ODE solution |
| Equality case | **PROVED HERE** | Nondegenerate factors for the three-part characterization; exact saturation displayed above |

No external theorem or literature premise is needed for the finite-matrix proofs. Numerical reproduction is not a substitute for those proofs. No gravitational field equation follows from any trace logarithm or susceptibility computed here.

## 7. Reproduction artifacts and hashes

- `audit.py`: fresh exact-matrix and analytic-projector computations.
- `audit.out`: complete successful output, ending in `ALL AUDIT CHECKS PASSED`.
- SHA-256 of `audit.py`: `338ece1c277965c39578adecd1f587f8565aba342e64fa3ef60eb69bb2098048`.
- SHA-256 of `audit.out`: `dc9e0f3275775d28bd1a907befe5896df5ef0d320b957c9ad28cb8850fdb687e`.

All exact counterexample matrices are printed above and in `audit.out`. No Lean file was needed; no result depends on a citation.
