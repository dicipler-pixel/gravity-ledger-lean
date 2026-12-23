.ultramath/smxx6xie6/m4/REPORT.md

# A4 — Reciprocity obstruction and nesting

## Deliverables

- `proof.md`: self-contained definitions, premises, proofs, counterexamples, and PREMISES LIST.
- `verify.py`: exact SymPy checks of the polynomial determinant identities, the explicit two-level model, and the proxy square completion.

## Proved

1. From $B=B^T$ invertible, $H^TB=BH$, $V_a^TB=BV_a$, distinct simple eigenvalues, and non-isotropic normalization $R_j^TBR_j=1$, proved the left-eigenvector and $B$-orthogonality identities and the reciprocal transition identity
   $\ell_m^TV_aR_n=\ell_n^TV_aR_m=M_a$.
2. In the exact two-state Riesz model (equivalently, for one explicitly isolated cross-resolvent partner summand), derived $D_a=u_a(E+F)$, $u_a=M_a/(\lambda_m-\lambda_n)$, without importing a spectral-derivative formula.
3. Proved $\mathcal Q=uu^T$, hence $\det\mathcal Q\equiv0$, while
   $$g_{ab}=\operatorname{Re}(u_au_b),\qquad
   \det g=-[\operatorname{Im}(\bar u_1u_2)]^2\le0.$$
   Proved that $\det g\equiv0$ follows after adding a common-phase hypothesis, in which case $g=\cos(2\theta)rr^T$.
4. Proved the two-dimensional proxy criterion
   $$\widehat Q\succeq0\iff g_{11}\ge0,\ g_{22}\ge0,\ 4\det g\ge\Omega^2.$$
   Proved $\{4\det g\ge\Omega^2\}\subseteq\{\det g\ge0\}$, strict for fixed $\Omega\ne0$, with boundary $\det g=\Omega^2/4>0$. At $\Omega=0$ the determinant regions coincide. The determinant condition alone does not imply proxy positivity.
5. Specialized the nesting to the reciprocal single-partner sector: $4\det g\ge\Omega^2$ forces both $\operatorname{Im}(\bar u_1u_2)=0$ and $\Omega=0$.

## Affirmative correction / failed stronger direction

The unqualified statement `det g is identically zero` is **false** under the reciprocity premises. The proof gives a fully realized example with $B=I$, $H=\operatorname{diag}(1,0)$, two complex-symmetric probes, $u=(1,i)$, $\mathcal Q=\left(\begin{smallmatrix}1&i\\i&-1\end{smallmatrix}\right)$, and $g=\operatorname{diag}(1,-1)$. Thus $\det\mathcal Q=0$ but $\det g=-1$. The identity $\det g\equiv0$ is recovered only with the extra common-phase premise.

Also disproved the extension to unrestricted partner sums: two real rank-one terms can give $g=I$, determinant $+1$.

## Verification actually run

`python3 -u verify.py` completed with exit status 0 and printed:

`PASS: determinant identities, explicit reciprocal two-level realization, and proxy completion of square`

The first attempted symbolic square-completion assertion timed out and then failed because SymPy did not simplify the `Abs` expression; it was replaced by direct numerical checks of the same algebraic identity. The determinant and explicit-model checks were retained symbolically. No Lean was used.

## Not proved

No unrestricted multi-partner determinant theorem, no positivity from the determinant radicand alone, no universal ordering along arbitrary paths, and no gravitational field equation or dynamics.
