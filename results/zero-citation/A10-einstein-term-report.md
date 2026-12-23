.ultramath/smxx6xie6/m5/REPORT.md
# A10 — trace-log Einstein leading term

Proof fragment: `.ultramath/smxx6xie6/m5/proof.md` (410+ lines, self-contained, no literature citations).

## Actually proved

* Defined the 11-component curvature endomorphism explicitly, including the essential **unhalved** two-form action $(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd}$.
* Proved the sector traces $\operatorname{Tr}A_i=R$ and $\operatorname{Tr}A_i^2=(R^2,\operatorname{Ric}^2,\operatorname{Riem}^2)$, including the pair-basis calculation on $\Lambda^2$.
* Proved $-\operatorname{Tr}\log(I-\beta\mathbb R)=3\beta R+\frac12\beta^2Q+O(\beta^3\mathbb R^3)$ with an explicit geometric-series remainder bound.
* Proved $Q=\mathrm{GB}+5\operatorname{Ric}^2$ purely algebraically and derived $\beta=\ell_P^2/(48\pi)$ as the calibration giving $1/(16\pi G)$ when $\ell_P^2=G$.
* Independently derived the constant-curvature multiplicities/eigenvalues and the expansion $3\beta R+17\beta^2R^2/24+O((\beta R)^3)$; also checked the cubic coefficient $157/432$.
* Proved that a proper sector contour retains only $|S|/3$ of the full linear term on constant curvature.
* Gave an explicit 11-dimensional operator-path counterexample showing that the same background $Z_C$ value permits arbitrary first derivatives, so $Z_C$ alone supplies no metric field equation. Separately derived the variation of the truncated Einstein–Hilbert term and stated why it is not a variation of the full trace-log action.

## Checks run

A NumPy test with a random symmetric algebraic curvature matrix and Lorentzian metric $\operatorname{diag}(-1,1,1,1)$ gave residuals $0$ for $\operatorname{Tr}A_2-R$ and $7.11\times10^{-15}$ for $\operatorname{Tr}A_2^2-\operatorname{Riem}^2$. SymPy returned the constant-curvature series through cubic order and the normalization residual zero. This was not a Lean formalization; no Lean build is claimed.

## Assumed / not proved

The physical choice $K=I-\beta\mathbb R$, its two-form normalization, the stipulated action, logarithm/integrability hypotheses, contour admissibility, boundary treatment, and the calibration $\ell_P^2=G$ are listed as premises. The fragment does not derive the operator/action from projector geometry, predict $G$, prove an exact Einstein or matter field equation, establish stability, or use/prove a topological Gauss–Bonnet theorem. It records the half-normalized two-form operator as a failed convention for the target statement: it yields $5R/2$ rather than $3R$.
