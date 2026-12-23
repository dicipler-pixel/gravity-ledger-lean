# Claims inventory — The Ledger Outlives the Metric, Research Edition 8

**Complete numbered inventory: 38 results.** R1–R37 remain stable; **C29** is the existing Counterexample 29 between Corollary 28 and Proposition 30. All five previously modified written scopes are repaired. R4 and R37 now join R8/R9/R21 with statement-level Lean proofs (**5/38**); R13 has only a six-module partial component package, while R22 and R31 have written repairs without statement-level Lean proofs. “Proof” describes the paper’s own argument; a written audited proof is not automatically a Lean proof. External dependencies use m13’s E1–E41 ledger, with E10/E35 now resolved as VOTKP and E41 supplemented by fresh integrated builds.

| id | location | statement and proof strategy | proof | depends on | role |
|---|---|---|---|---|---|
| R1 | Theorem 1, §2 | Orthogonal projectors satisfy 0≤Tr(PR)≤k; equal ranks give principal-angle cosines. Proof: orthonormal range basis and singular values. | given | R6 geometry | main |
| R2 | Theorem 2, §2 | Hermitian tangents give a positive HS form and null iff zero tangent. Proof: real Hermitian combinations and Tr(D²)=‖D‖_F². | given | R1,R5 | main |
| R3 | Theorem 3, §2 | A 2D Hermitian proxy is PSD iff both diagonals and the adjusted determinant condition hold. Proof: principal minors and boundary split. | given | R1 | main |
| R4 | Proposition 4, §2 | For m≠n, Hermitian round-trip strength is an absolute square divided by a positive eigenvalue gap. Proof: conjugate entries. | given | R2 | step |
| R5 | Theorem 5, §3 | Idempotent tangents split into off-diagonal blocks with the stated real trace pairing. Proof: projector block elimination and trace cyclicity. | given | R1 | main |
| R6 | Theorem 6, §3 | The unrestricted rank-k idempotent tangent form is neutral with 2k(n-k) positive and negative directions. Proof: U/V signed-square coordinates and exponential realization. | given | R5 | main |
| R7 | Corollary 7, §3 | Restricted probe inertia can differ from full-space inertia and is basis-congruence invariant. Proof: Sylvester’s law and kernels. | given | R6 | main |
| R8 | Theorem 8, §4 | For differentiable idempotent paths with equal local real trace, normalized overlap excess tends to −g(D,D). Proof: exact difference-square identity and one-point derivative. | given | R5,R6 | main |
| R9 | Corollary 9, §4 | A negative tangent forces two-sided local overlap above k; an eventual cap requires nonnegative tangent form. Proof: sign of limiting quotient. | given | R8 | main |
| R10 | Theorem 10, §5 | Normalized complex-bilinear reciprocity holds under B-symmetry and probe symmetry. Proof: scalar transpose and normalized left/right eigenvectors. | given | spectral setup | main |
| R11 | Corollary 11, §5 | Single-partner real determinant is −[Im(conj(u1)u2)]²≤0, with phase-aligned rank-zero cases. Proof: expand real/imaginary parts and realize contour tangents. | given | R10 | main |
| R12 | Proposition 12, §6 | Regular metric walls are hypersurfaces; a regular complex discriminant-zero EP is real codimension two. Proof: regular level sets and differential independence. | given | R3,R10 | main |
| R13 | Theorem 13, §6 | A fixed admissible contour gives continuous regularity of projectors/records and constant finite selected rank. Proof: resolvent identity, compact bounds, functional calculus. | given | R1,R14 | main |
| R14 | Proposition 14, §6 | Jordan-block functional traces lose nilpotent information although f(J) can retain it; the perturbed 2D cluster has log(4−t). Proof: finite nilpotent series and branch-compatible determinant. | given | R13 | step |
| R15 | Proposition 15, §7 | Off-diagonal resolvent coefficients have (p_m−p_n)V_mn/(λ_m−λ_n), zero diagonal, with positive Hermitian/anti-Hermitian sector Grams. Proof: partial fractions and adjoint signs. | given | R13 | main |
| R16 | Theorem 16, §7 | The explicit moving rank-one chart has an analytic metric wall with no exceptional point and fixed selected count/log. Proof: exact factorization, tangent algebra and separated eigenvalues. | given | R13,R15 | main |
| R17 | Corollary 16A, §7 | Chart overlap excess is h²(2y+h)/((1−y³)(1−(y+h)³)); at y=0 it is a one-sided cubic. Proof: exact overlap substitution. | given | R16 | step |
| R18 | Corollary 16B, §7 | The moving Hermitian proxy has determinant −(1+2y)²/[4(1−y³)⁴]<0. Proof: proxy determinant formula and nonzero curvature. | given | R3,R16 | main |
| R19 | Proposition 17, §8 | A finite-order soft eigenvalue gives square-root leading order and even order under two-sided nonnegativity; transverse means simple crossing. Proof: leading expansion and parity. | given | R1,R18 | main |
| R20 | Proposition 18, §9 | Scalar shifts leave the self-commutator invariant. Proof: expand [K+cI,K†+c̄I]. Physical baseline conclusions are not implied. | given | R1 | step |
| R21 | Proposition 19, §9 | The conjugated spectral-gradient Gram form is positive semidefinite with rank≤min(p,2m). Proof: sum of complex outer products and real rank decomposition. | given | R2,R6 | main |
| R22 | Proposition 20, §9 | Almost-commuting unitaries have determinant one and integer total argument; the irreducible d-dimensional clock/shift pair gives the stated w,δ and norm bound. Proof: determinant/argument and explicit clock pair. | given | R2 | main |
| R23 | Proposition 21, §12 | Selected spectrum and projector response do not determine each other. Proof: complementary idempotent resolvent, fixed-spectrum/moving-geometry and converse examples. | given | R13,R16 | main |
| R24 | Proposition 22, §12 | A same-reference relative entropy cannot equal the moving-wall log increment up to a nonzero constant. Proof: positivity forces f′(0)=0 but ΔZ′(0)=1/20. | given | R16,R23 | main |
| R25 | Proposition 23, §13 | The imported form-space trace-log has Einstein term 3βR, with Q=GB+5Ric² and stated beta calibration. Proof: unhalved sector traces, logarithm series and GB algebra. | given | E2,E3 | main |
| R26 | Proposition 24, §14 | Postulated thermal screen gives Newtonian specialization, deep exponents and high-acceleration additive offset. Proof: integral identities, monotone inversion and asymptotic expansion. | given | E13,E14,E15 | main |
| R27 | Proposition 25, §14 | Direct sums scale count/log/metric, while finite thermal modes and continuum/deep limits do not commute. Proof: direct-sum algebra, midpoint sums and smallest-mode asymptotics. | given | R16,R26 | main |
| R28 | Theorem 26, §16 | Selected trace-log source derivative is Tr(P_C K⁻¹B). Proof: resolvent product rule and closed-contour integration by parts. | given | R13,R14 | main |
| R29 | Corollary 27, §16 | For positive self-adjoint K, the selected response is positive on the selected subspace and zero exactly on its complement. Proof: eigenprojector sum. | given | R28 | main |
| R30 | Corollary 28, §16 | Calibrated complex probes recover every entry of the selected response and its support. Proof: real/imaginary polarization. | given | R29 | main |
| C29 | Counterexample 29, §16 | The explicit oblique selected response is −1 although eigenvalues are positive. Proof: direct matrix response and lower-root derivative. | given | R28,R29 | main |
| R31 | Proposition 30, §18 | Uniform operator scaling leaves projector geometry unchanged, shifts a compatible trace-log by k log α and divides fixed-source response by α. Proof: contour substitution and compatible branch. | given | R23,R28 | main |
| R32 | Proposition 31, §22 | Full log-determinant source Hessian is −G_ij²; selected Hessian also has dP_C and is not a spatial force. Proof: Jacobi differentiation and determinant factorization. | given | R28,R33 | main |
| R33 | Proposition 32, §22 | Positive quadratic source energy eliminates to a cross coupling; assumed Green kernels give Poisson/Yukawa and Newtonian forces. Proof: complete square, then radial differentiation under physical calibration. | given | R32 | main |
| R34 | Proposition 33, §22.3 | The kept/discarded block commutator yields positive unitary and negative similarity tangents plus the zero-time memory weight. Proof: block multiplication and adjoint signs. | given | E29 | main |
| R35 | Proposition 34, §23.1 | The cut weight has seven equivalent forms, including variance and k²c0²=k²/3. Proof: rank-one decomposition and normalized Legendre recurrence. | given | R34,E27 | main |
| R36 | Proposition 35, §23.2 | The anti-Hermitian tridiagonal link sum localizes at rate jumps with exact one/two-rate closed forms. Proof: [L,L*]=2[A,D] and directed-link counting. | given | R35,E27,E28 | main |
| R37 | Proposition 36, §23.3 | For forward time and scalar nonnegative damping with unit initial norm, kept speed obeys dotA²≤4E_B A(1−A), sharply. Proof: Cauchy–Schwarz and norm-loss budget; exact two-level saturation. | given | R35 | main |

## Material unnumbered claims

Reviewers also checked the moving-chart component formulas, fixed-base/probe numerical callouts, arc-length display and exponent measurements, covariant constant-sectional/product checks, thermal table and finite-mode ratios, source-Hessian sign reversal, clock/shift normalization, evidence labels, version lineage, and Appendix D’s historical assertions. Reproduction and issue ledgers identify which have exact standalone targets and which require archived data. The initial 37-row inventory omitted C29; that was a review-inventory defect, not a numbering defect in the paper.
