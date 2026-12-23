.ultramath/smxx6ypwi/m2/proof.md
# Independent numerical fragment

## Scope and method

This fragment audits the printed definitions and numerical claims without importing or executing project verification code. The fresh implementation is `independent_audit.py`; its complete exit-0 output is `independent_audit.out`. Exact algebra is distinguished below from floating-point corroboration. No gravitational field equation is inferred from any trace-log calculation.

## 1. Moving wall and contour record

For independent complex chart coordinates in the stated box, write
\[
P=\frac{1}{1+zw}\begin{pmatrix}1&w\\z&zw\end{pmatrix},\qquad z=x+iy,\quad w=x+iy^2.
\]
The numerator is the column $(1,z)^T$ times the row $(1,w)$. Their contraction is $1+zw$, so $P^2=P$ and $\operatorname{Tr}P=1$. Differentiating this rank-one expression and taking $q(D)=\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)$ gives the symmetric differential product
\[
g=\operatorname{Re}\frac{dz\,dw}{(1+zw)^2}.
\]
On $x=0$, $dz=dx+i\,dy$, $dw=dx+2iy\,dy$, and $1+zw=1-y^3$. Consequently
\[
g(0,y)=\frac{1}{(1-y^3)^2}\begin{pmatrix}1&0\\0&-2y\end{pmatrix},
\qquad \det g(0,y)=\frac{-2y}{(1-y^3)^4}.
\]
This is positive definite for $y<0$, has one zero direction at $y=0$, and is indefinite for $y>0$. At the wall, $\partial_yP=iE_{21}\ne0$ while its square is zero.

The generator $H=(2+y/10)P+(5+y/5)(I-P)$ has eigenvalues $2+y/10$ and $5+y/5$. Throughout the chart their difference is $3+y/10>0$. The circle of radius $0.4$ about $2$ encloses only the first eigenvalue and stays in the right half-plane. Thus the selected count and principal-branch record are
\[
N=1,\qquad Z=\log(2+y/10).
\]
My independent trapezoidal resolvent integration used 32, 64, and 128 points at $y=-0.2,-0.1,0,0.1,0.2$. The worst errors over all runs were respectively $2.237\times10^{-16}$, $2.236\times10^{-16}$, and $5.551\times10^{-16}$ for projector, count, and trace-log; the maximum at 32 points was $3.340\times10^{-16}$. The computed determinant values at $y=-0.2,0,0.2$ were $+0.387451960619$, zero, and $-0.413060154087$.

The finite-displacement rational expression was also evaluated symbolically. At $y=-1/10$ and $h=1/4$,
\[
\frac{h^2(2y+h)}{(1-y^3)(1-(y+h)^3)}
=\frac{25000}{7980973}
=0.003132450141104349\ldots>0.
\]
This checks the claimed finite positive excess without a Taylor approximation.

For the fixed diagonal base with selected eigenvalues $2,3$, the definitions directly give $N=2$ and $Z=\log6=1.791759469228055\ldots$. The printed value $\kappa_*=0.6271277514757786$ was **not reproduced**: the probe matrices needed to form the two generalized Gram matrices are not included in the statement list.

## 2. Inertia checks and exact counterexamples

At $P_0=\operatorname{diag}(1,0)$, the complex-idempotent tangent condition is $D=DP_0+P_0D$. In the real basis $E_{21},iE_{21},E_{12},iE_{12}$, the Gram matrix of $q$ is
\[
G=\begin{pmatrix}
0&0&1/2&0\\
0&0&0&-1/2\\
1/2&0&0&0\\
0&-1/2&0&0
\end{pmatrix}.
\]
Its eigenvalues are $1/2,1/2,-1/2,-1/2$, hence its inertia is $(2,2,0)$. The dimension arithmetic also reproduces $2\cdot194^2=75272$, full rank-two tangent dimension $4\cdot2\cdot192=1536$, and neutral signature $(768,768)$ for that unrestricted tangent space.

### Counterexample A: negativity does not require a non-self-adjoint base

Take the exact matrices
\[
P_0=\begin{pmatrix}1&0\\0&0\end{pmatrix}=P_0^\dagger,
\qquad
D=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
Then $DP_0+P_0D=D$, so $D$ is a genuine complex-idempotent tangent, and
\[
D^2=-I,\qquad q(D)=\tfrac12\operatorname{Tr}(D^2)=-1.
\]
Thus a negative tangent direction exists even at a self-adjoint projector. Positivity follows only after imposing the extra Hermitian-tangent restriction, not merely from self-adjointness of the base.

### Counterexample B: non-self-adjointness does not force a negative restricted direction

At $y=-1/10$ in the moving chart,
\[
P=\frac1{1001}\begin{pmatrix}1000&10i\\-100i&1\end{pmatrix},
\qquad P^2=P,\quad \operatorname{Tr}P=1,\quad P^\dagger\ne P.
\]
The specified restricted metric is exactly
\[
g=\frac1{1002001}\begin{pmatrix}1000000&0\\0&200000\end{pmatrix},
\]
whose inertia is $(2,0,0)$. Therefore non-self-adjointness alone is insufficient to produce a negative direction.

The historical restricted counts $(48,0,49)$, $(29,31,0)$, $(58,0,2)$, $(28,32,0)$, $(54,0,6)$, $(96,98,0)$, $(97,97,0)$, and $(96,97,1)$ are dimensionally consistent. Their eigenvalues were **not independently reproduced**, because the generators and perturbation matrices are absent from the statements. In the ordering positive, negative, zero, $(54,0,6)$ means six zero directions and no negative directions.

## 3. Einstein coefficient

On constant curvature, the eleven form-space eigenvalues of $\mathbb R/R$ are $1$ once, $1/4$ four times, and $1/6$ six times. With $x=\beta R$, direct expansion gives
\[
\begin{aligned}
&-\log(1-x)-4\log(1-x/4)-6\log(1-x/6)\\
&\quad=x\bigl(1+4/4+6/6\bigr)
+\frac{x^2}{2}\bigl(1+4/4^2+6/6^2\bigr)+O(x^3)\\
&\quad=3x+\frac{17}{24}x^2+O(x^3).
\end{aligned}
\]
The fresh symbolic computation also returned the next coefficient $157/432$. Numerical residuals after the quadratic approximation at $x=10^{-2},10^{-3},10^{-4}$ were $3.660\times10^{-7}$, $3.637\times10^{-10}$, and $3.636\times10^{-13}$, respectively.

If $\ell_P^2=G$ and $\beta=G/(48\pi)$, then
\[
\ell_P^{-4}(3\beta R)=\frac1{G^2}\frac{3GR}{48\pi}=\frac{R}{16\pi G}.
\]
The general quadratic bookkeeping is
\[
R^2+R_{\mu\nu}R^{\mu\nu}+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}
=\mathrm{GB}+5R_{\mu\nu}R^{\mu\nu}.
\]
This is a coefficient check of an additionally postulated action. It is not a derivation of the action, its variation, or a gravitational field equation.

## 4. Neutrino cut and speed bound

In the kept/hidden decomposition, let $B=QHP$ be the lower-left block. Direct multiplication gives
\[
[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix},
\qquad
[H,P]^2=\begin{pmatrix}-B^\dagger B&0\\0&-BB^\dagger\end{pmatrix}.
\]
Equality of the two nonzero diagonal traces yields all six forms of $E_B$, including
\[
E_B=\|PHQ\|_F^2=\tfrac12\|[H,P]\|_F^2
=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).
\]
For the Legendre chain, $c_0^2=1/3$ and $c_1^2=4/15$. At $k=1.2$ the fresh six-level computation gave $E_B=k^2/3=0.48$, with all identity discrepancies below $2\times10^{-14}$. The single-rate link calculation gave $0.2352=\kappa^2k^2/3$ at $\kappa=0.7$. For $\kappa_1=0.7,\kappa_2=0.3$, the two-rate calculation gave $0.29664$, agreeing with both the link sum and the closed formula.

For the population bound, put $N=\|v\|^2$. Since $\Gamma\ge0$ and the initial norm is one,
\[
\dot N=-2\Gamma\|Qv\|^2\le0,\qquad \|Qv\|^2=N-A\le1-A.
\]
The damping term drops out of $\dot A$ because $PQ=0$, and
\[
\dot A=2\operatorname{Im}\!\left(\overline{\langle u|v\rangle}\,\langle QHu|Qv\rangle\right).
\]
Cauchy–Schwarz and $|\langle u|v\rangle|=\sqrt A$ therefore give
\[
\dot A^2\le4E_BA(1-A).
\]
Two hundred fresh random Hermitian generators satisfied the inequality; the largest ratio was $0.507073$, with maximum of lhs minus rhs $-4.856\times10^{-3}$. An 80-digit chain evaluation at $t=10^{-8}$ gave ratio $0.9999999953333332632584137$, confirming early-time saturation without subtractive cancellation. The historical random-sample maximum $0.638720$ did not transfer to this different sample and is not a universal constant.

## 5. Repaired exponent arithmetic

From the displayed decimals alone:
\[
1+1.9868/2=1.9934,\qquad
\frac{|1.9956-1.9934|}{1.9934}100=0.110364202\%,
\]
and
\[
1+1.0308/2=1.5154,\qquad
\frac{|1.5093-1.5154|}{1.5154}100=0.402533984\%.
\]
Thus the first printed deviation reproduces as $0.110\%$. The crossing table prints $0.401\%$, whereas its four displayed inputs give $0.402533984\%$. This can be explained by hidden unrounded inputs, but those inputs and the integrated-distance grids are absent. The fitted exponents $1.9956$ and $1.5093$ themselves were not independently regenerated.

## 6. Corrections and premise ledger

### Statement corrections

1. The appendix sentence attributing every negative direction to failure of projector self-adjointness is false as a general causal assertion. Counterexample A has a self-adjoint base and a negative tangent; Counterexample B has a non-self-adjoint base and positive restricted inertia. Correct statement: **Hermitian tangent slices have nonnegative $q$; unrestricted complex-idempotent tangents need not. Restricted inertia is probe-dependent, and a change of pairing does not by itself identify the cause of any negative eigenvalue.**
2. Using only the printed rounded inputs, the crossing deviation is **$0.402533984\%$**, conventionally $0.403\%$ to three decimals or $0.40\%$ to two decimals. Retaining $0.401\%$ requires supplying the unrounded values. This is a reporting discrepancy, not a failure of the stated one-percent gate.
3. No falsehood was found in the tested moving-wall formulas, the constant-curvature coefficients, or the neutrino identities and speed bound.

### Premises

- **PROVED HERE, exact algebra:** idempotency and rank of the chart; its metric and determinant; spectral separation and scalar record; the two exact inertia counterexamples; constant-curvature expansion and normalization; commutator/sign/variance identities; the population speed inequality.
- **NUMERICALLY CHECKED HERE:** contour quadrature, rational cap evaluation, all executed inertia eigensystems, the Einstein residuals, chain link sums, 200 random speed-bound tests, and high-precision early-time saturation.
- **ASSUMED, not derived here:** the contour and analytic-log framework; the imported four-dimensional action and its form-space normalization for the gravitational interpretation; the constant-curvature sector spectrum; $\ell_P^2=G$ and the chosen $\beta$; the Hermitian generator, rank-one orthogonal projector, nonnegative scalar damping, normalized initial state, and Legendre chain coefficients for the neutrino model.
- **UNVERIFIED FOR LACK OF DATA:** historical restricted inertia eigenvalues, the fixed-probe $\kappa_*$ wall, the raw integrated-distance exponent fits, and any historical random-sample extreme value.

## 7. Reproduction artifacts

Final run: exit status 0; all executed checks passed.

- `independent_audit.py` SHA-256: `8933f96620e29fa1d1b62cb6b4a16d3949478c6d8b24302ea664afe56da8ef6f`
- `independent_audit.out` SHA-256: `95a573b4a1429e9568af4aaf177e16e214c98fb58ad21ffc8f29dd456986091f`

No Lean file was created or compiled. The numerical checks complement rather than replace the exact arguments above.
