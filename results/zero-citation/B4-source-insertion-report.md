.ultramath/smxx6ypwi/m10/REPORT.md
# B4 independent source-response audit

## Established

- Reconstructed the selected trace-log derivative directly from the resolvent: for $A=P_CK^{-1}$, the insertion $bb^\dagger$ has response $q_C(b)=b^\dagger Ab$. The argument permits selected degeneracies and Jordan blocks.
- Reproved positive self-adjoint response, the exact silent subspace $\ker P_C$, and all three source-tomography polarization formulas.
- Proved a stronger general obstruction: if $\operatorname{Re}b^\dagger Ab\ge0$ for every probe, then the spectral projector $P_C$ is orthogonal. Hence every oblique spectral selection admits a probe with negative real response. The proof uses $\operatorname{Ran}A=\operatorname{Ran}P_C$, $\ker A=\ker P_C$, and positivity of $(A+A^\dagger)/2$.
- Proved the surviving aggregate identity $\sum_iq_C(e_i)=\operatorname{Tr}A=\sum_j\lambda_j^{-1}$ when selected eigenvalues are positive real. This trace positivity is not pointwise positivity or a response measure.
- Derived the selected second derivative, including the indispensable $dP_C[D]$ term, and the full log-determinant Hessian. Recomputed the exact selected coefficient $(\sqrt5-1)/50>0$ and full coefficient $-1/25<0$ for $K=((2,1),(1,3))$ by two independent exact routes.
- Reconstructed the conditional quadratic-energy elimination. It yields inverse-square radial scaling only after separately assuming a physical energy, calibrated sources, $G_{ij}\sim c/r$, and force as a radial energy derivative. No gravitational field equation is inferred from a trace-log.

## Exact counterexamples

General family, with $a\ne0$ and distinct positive $\lambda,\mu$:

$$K=\begin{pmatrix}\lambda&a(\mu-\lambda)\\0&\mu\end{pmatrix},\quad P_C=\begin{pmatrix}1&-a\\0&0\end{pmatrix},\quad A=\begin{pmatrix}1/\lambda&-a/\lambda\\0&0\end{pmatrix}.$$

For real $b=(x,y)^T$, $q_C(b)=(x^2-axy)/\lambda$, and $\det((A+A^T)/2)=-a^2/(4\lambda^2)<0$. Thus the real response is indefinite for every nonzero obliquity.

The printed instance reproduces exactly:

$$K=\begin{pmatrix}2&9\\0&5\end{pmatrix},\quad P_C=\begin{pmatrix}1&-3\\0&0\end{pmatrix},\quad A=\begin{pmatrix}1/2&-3/2\\0&0\end{pmatrix},\quad b=\begin{pmatrix}1\\1\end{pmatrix},$$

with $q_C(b)=-1$ and selected eigenvalue derivative $-2$. I also found the independent exact instance

$$K=\begin{pmatrix}3&8\\0&7\end{pmatrix},\quad P_C=\begin{pmatrix}1&-2\\0&0\end{pmatrix},\quad A=\begin{pmatrix}1/3&-2/3\\0&0\end{pmatrix},\quad b=\begin{pmatrix}1\\1\end{pmatrix},$$

with $q_C(b)=-1/3$ and selected eigenvalue derivative $-1$.

## Premises

The complete proved/assumed ledger, with self-contained proof sketches for the analytic prerequisites, is in `proof.md`, Section 8. Analytic assumptions are contour admissibility, invertibility, and a holomorphic logarithm. Physical tomography additionally assumes a known inner product, realizable calibrated insertions, and probe completeness. Force recovery additionally assumes the quadratic static energy and spatial kernel/force identifications.

## Edition 8 correctness

I found no false statement in the B4 statements as printed. The source coefficient and oblique example reproduce. Stronger variants would be false: positive eigenvalues alone do not give positive response; a selected Hessian cannot omit the projector derivative; a source Hessian is not a spatial inverse-square force. Edition 8 already states these qualifications.

## Files and verification

- `proof.md`: self-contained derivations, counterexamples, corrected stronger statements, and premise ledger.
- `source_check.py`: fresh symbolic and numerical checks.
- `source_check.out`: exit-zero output; finite-difference coefficient $0.02472135621212$, absolute error $3.3378751117252303\times10^{-9}$ against the exact value.
- Script SHA-256: `4db7cbe9ad36ade6d5d9fba0fc0cc324a1343284d0b8af86a6182a6e38e0c83d`.
- Output SHA-256: `b841f33afc23ed565ec12ac5939d819e5fe8069c2b587abc1d68d6acfd29cc26`.

No Lean file was needed; these are explicit finite-matrix and contour calculations. No external source or citation was used.
