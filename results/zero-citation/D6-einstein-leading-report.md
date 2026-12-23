.ultramath/smxx9eo4p/m2/REPORT.md
# D6 completion report — Einstein leading term of the trace-log action

## Deliverable

- `.ultramath/smxx9eo4p/m2/paper_part.md` is a finished, dependency-ordered manuscript section, numbered G0.1–G0.8, with definitions, lemmas, theorems, proofs, a premises list, and an explicit list of unproved claims.
- The manuscript text contains no numbered or literature citations and does not rely on a bibliography.

## Proved in the section

- The unhalved two-form definition and the sector traces $\operatorname{Tr}A_i=R$, $\operatorname{Tr}A_i^2=(R^2,\operatorname{Ric}^2,\operatorname{Riem}^2)$, including the ordered-pair basis calculation.
- $-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)=3\beta R+\beta^2Q/2+\mathscr R_3$ with an explicit geometric-series remainder bound.
- $Q=\mathrm{GB}+5\operatorname{Ric}^2$ by pointwise algebra only.
- $\beta=\ell_{\mathrm P}^4/(48\pi G)$, and $\beta=\ell_{\mathrm P}^2/(48\pi)$ under $\ell_{\mathrm P}^2=G$.
- Constant-sectional sector eigenvalues and $3\beta R+17\beta^2R^2/24+157\beta^3R^3/432+O((\beta R)^4)$.
- The proper-sector-contour formula $-Z_C=|S|\beta R+O((\beta R)^2)$ and the $|S|/3$ deficit.
- The half-normalization control ($5R/2$), a constant-scalar-curvature counterexample, and an operator-path proof that a background $Z_C$ value does not determine its derivative.
- The measure/Ricci variation identities and the variation of only the truncated linear action.

## Assumed and not proved

The geometry, covariant operator/action, analytic branches and convergence, integration bounds, calibration, and variation boundary conditions are listed as premises. The section does not derive the covariant model from projector theory, predict $G$, delete the integrated Gauss–Bonnet term, derive an exact vacuum or sourced field equation, or establish conservation, propagation, stability, lensing, dynamics, or observations.

## Verification

A fresh SymPy run checked the coefficients $3,17/24,157/432$, normalization with the stipulated scale identification, every sector subset's linear weight, and the constant-scalar product counterexample. Text checks found balanced display delimiters, no numeric citation pattern, and all required formulas. The initial check script had an incorrect normalization assertion because it omitted $\ell_{\mathrm P}^2=G$; the corrected script passed. No Lean build was run, and no Lean formalization is claimed.
