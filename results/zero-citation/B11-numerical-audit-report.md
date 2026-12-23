.ultramath/smxx6ypwi/m2/REPORT.md
# B11 independent numerical audit

## Outcome

A fresh script, using no project verification code, completed with exit status 0. It reproduced the moving-wall determinant signs and contour records, the exact local tangent inertia examples, the Einstein constant-curvature coefficients and normalization, and the neutrino cut/link/speed-limit checks. Full derivations, statuses, and the premise ledger are in `proof.md`; raw output is in `independent_audit.out`.

## Reproduced

- Moving wall at $y=-0.2,-0.1,0,0.1,0.2$: determinant signs and nullity agree. Independent 32/64/128-point resolvent integration gives $N=1$ and $Z=\log(2+y/10)$; worst error over all contour checks was below $5.6\times10^{-16}$.
- Exact finite-step excess: $25000/7980973=0.003132450141104349\ldots$.
- Full two-dimensional rank-one tangent example: Gram eigenvalues $\pm1/2$, each twice, hence inertia $(2,2,0)$. Dimension checks give $75272$, $1536$, and $(768,768)$.
- Einstein check: $3\beta R+17\beta^2R^2/24+157\beta^3R^3/432+O((\beta R)^4)$, and $\ell_P^{-4}(3\beta R)=R/(16\pi G)$ under the stated normalization.
- Neutrino chain at $k=1.2$: $E_B=k^2/3=0.48$ and all commutator/sign/variance identities agree to machine precision. The link values are $0.2352$ and $0.29664$. All 200 fresh random speed tests pass; high-precision early-time ratio is $0.9999999953333332632584137$.

## Counterexamples

1. $P=\left(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\right)$ is self-adjoint, yet $D=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ satisfies $D=DP+PD$ and $D^2=-I$, so $q(D)=-1$. Negative tangent directions therefore do not require a non-self-adjoint base.
2. $P=\frac1{1001}\left(\begin{smallmatrix}1000&10i\\-100i&1\end{smallmatrix}\right)$ is a non-self-adjoint idempotent, but its specified restricted metric is $\frac1{1002001}\operatorname{diag}(1000000,200000)$, with inertia $(2,0,0)$. Non-self-adjointness alone does not force negativity.

These falsify the appendix's general causal attribution of negative directions to failure of projector self-adjointness. The corrected statement restricts positivity to Hermitian tangent slices and treats restricted inertia as probe-dependent.

## Numbers not reproduced

- Historical restricted inertia eigenvalue counts: source generators and probe matrices are absent; only dimensional consistency was checked.
- Fixed-probe $\kappa_*=0.6271277514757786$: probe matrices are absent. The fixed-base record itself is exactly $N=2$, $Z=\log6$.
- Raw clock fits $1.9956$ and $1.5093$: integrated-distance grids are absent. From the printed rounded values, the deviations are $0.110364202\%$ and $0.402533984\%$; the latter is printed as $0.401\%$, so that last digit needs unrounded data or correction to approximately $0.40\%$.
- The historical random maximum $0.638720$ does not transfer to the fresh sample, whose maximum is $0.507073$; this is sample dependence, not a bound violation.

## Files and hashes

- `proof.md`: independent fragment and premise list.
- `independent_audit.py`: fresh audit implementation; SHA-256 `8933f96620e29fa1d1b62cb6b4a16d3949478c6d8b24302ea664afe56da8ef6f`.
- `independent_audit.out`: complete exit-0 output; SHA-256 `95a573b4a1429e9568af4aaf177e16e214c98fb58ad21ffc8f29dd456986091f`.

No Lean compilation was performed. No field equation is claimed from a trace-log identity.
