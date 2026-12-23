.ultramath/smxx9eo4p/m3/paper_part.md

# D3 assembly report

Prepared the finished section **“Reciprocity, moving wall, and source response”** in `paper_part.md`.

The section derives, in dependency order: normalized complex-bilinear reciprocity and the one-partner tangent; the exact real determinant formula and its phase-aligned special case; Hermitian proxy positivity and qualified strict nesting; the explicit moving wall with nonzero null tangent, persistent simple spectrum, fixed-contour count, and trace-log; finite-step excess and the separate proxy boundary; the general selected source susceptibility; positive self-adjoint response and tomography; the theorem that universal nonnegative real response forces orthogonal selection; the exact oblique negative-response family; the selected Hessian including its projector derivative; and the conditional quadratic-energy bridge.

## Premises

All mathematical conclusions are proved in the section from explicitly stated finite-dimensional, contour, and logarithmic-branch hypotheses. Positive response and tomography additionally assume $K=K^\dagger>0$; physical tomography assumes calibrated probe access. The static-energy paragraph is explicitly conditional on a separately supplied quadratic physical energy, source calibration, spatial kernel, and force definition.

## What is not proved

No unrestricted partner-sum determinant law, positivity from positive eigenvalues alone, universal selected-Hessian sign, spatial inverse-square force from a susceptibility, infinite-dimensional extension, spacetime or horizon interpretation, gravitational field equation, conservation law, lensing law, particle dynamics, or observational prediction is claimed.

## Verification

Read the assembly skeleton and the assigned A4, A5, A6, B3, and B4 proof fragments. Ran fresh SymPy calculations for the moving-wall tangent matrices, wall form, finite-step excess and exact sample value, proxy determinant, commutator weight, and selected/full second-response signs; all checks exited zero. After correcting the outside-pole Fourier expansion in Lemma R.19, reran `wall_check.py` and `B4-source_check.py`: both exited zero. The wall script passed every symbolic assertion and its 2048-node direct contour quadrature; observed contour errors were at most $1.78\times10^{-15}$. The source script confirmed the exact opposite second-response signs, the oblique response $-1$, and its selected eigenvalue derivative $-2$. The contour count and trace-log are proved analytically rather than justified by quadrature. No Lean formalization was run. No literature citations or external sources are used.
