# The Ledger Outlives the Metric — full reproduction and review

**Version:** Research Edition 8, 17 December 2026; major-fix and open-parts closeout revisions 22 December 2026 (working manuscript), reviewed and repaired 22 December 2026  
**Author:** Jeromie Beasley  
**Review:** 16 original reviewers, an 8-direction major-fix swarm and a 16-direction open-parts swarm, all Kimi K3.1 Pro, plus independent coordinator checks; no Google agents

> **38 results inventoried, 5 statement-level Lean proofs (R4, R8, R9, R21, R37), all using only `propext`, `Classical.choice`, `Quot.sound`; 0 refuted; all 3 baseline majors and all 21 baseline minors repaired; all 4 suspected issues resolved. No modified-scope written statement remains open. The original principal numerical inventory remains 152/153, with F05 retained. N4 is substantially narrowed but not closed; 33/38 results lack statement-level Lean proofs.**

R4 and R37 now join R8/R9/R21 at exact statement level. R13's selected-trace written repair has a six-module/41-declaration component package, but not a full contour theorem; R22 and R31 have written repairs without statement-level Lean proofs. All five previously modified written scopes (R4, R13, R22, R31, R37) are repaired. The 33 results without statement-level formalization are coverage boundaries, not refutations. Counterexample 29 remains correctly inventoried as C29.

## 1. Paper and scope

- **Source:** the frozen baseline `results/edition8/e8.md` and `Gravity_Paper_Edition_8.pdf` were copied byte-identically to `source/`. The live manuscript and generator were subsequently repaired on 22 December; their final identities are recorded in §10; §9 preserves the earlier major-fix-stage identities. The frozen baseline files were not altered.
- **Frozen baseline Markdown SHA-256:** `b2bae822ce44161c506b7694e3a4a5eb2b755121def30567150c47f93c04d512`
- **Frozen baseline PDF SHA-256:** `7b645895df9ca1fba3d1f620dc29c2807fca8ad62f5cb893edf7a3831cce2fbf` (36 pages, 702,872 bytes)
- **Source record:** `source/SOURCE.md`, obtained for this review on 22 December 2026.
- **Covered:** all 38 numbered result-like headings, including Corollary 28 → Counterexample 29 → Proposition 30; material unnumbered assertions; references and companion sources; numerical claims; the separate 30-declaration Lean library; and a new Proposition 19 Lean proof.
- **Not covered as proved:** historical raw experiments without data/protocols, unretrieved literature, the separate 87-theorem neutrino repository, the pinned Lean/Mathlib 4.33.0 workflow, or any unified covariant gravitational field equation. These are not silently treated as failures or as verified.
- **Method:** twelve section audits, citation/external-evidence audit, independent numerical reproduction, existing-library statement audit, adversarial whole-paper review and new Lean spot formalization, followed by eight major-fix directions and sixteen open-parts directions. Every member report was independently judged; all numerical packages used by the coordinator were rerun. Authors' Python scripts were not executed for the independent review; numerical checks were independently implemented. The manuscript's own two bridge/exponent scripts were run separately as manuscript checks.

## 2. Main results and proof strategy

The complete 38-row statement/dependency inventory is in [claims.md](claims.md). Its proof column describes the manuscript's own argument, not a Lean guarantee.

| Results | Main argument checked |
|---|---|
| R1–R4 | Orthogonal range bases and principal angles; Hermitian HS norm; principal minors and diagonal boundary split; conjugate off-diagonal entries with $m\ne n$. |
| R5–R7 | Projector block elimination; U/V signed-square coordinates and exponential realization; Sylvester congruence and restricted-kernel inertia. |
| R8–R9 | Exact difference-square identity, one-point derivative and sign of the limiting quotient; integer rank plus continuity supplies local trace constancy. |
| R10–R12 | Complex scalar transpose and normalized spectral data; real/imaginary determinant expansion; regular-level-set and discriminant differential arguments. |
| R13–R14 | Selected-finite-rank contour traces, compact resolvent estimates and regularity; finite nilpotent series and branch-compatible determinant. The baseline full-resolvent extension was repaired (M5-01/M5-02/I-05). |
| R15–R18 | Partial fractions and adjoint signs; exact moving-chart factorization/tangent/overlap/proxy computations; separated selected spectrum and fixed Riesz record. |
| R19–R22 | Leading finite-order expansion and parity; scalar commutator cancellation; sums of complex outer products; determinant/argument and explicit clock/shift normalization. |
| R23–R24 | Complementary idempotent resolvent and two non-determination examples; same-reference entropy positivity forces zero derivative while the wall-log derivative is nonzero. |
| R25–R27 | Unhalved form-space traces, Gauss–Bonnet algebra and beta normalization; thermal integral/root/asymptotic analysis; direct sums, midpoint spectra and order-of-limits. |
| R28–R30, C29 | Resolvent integration by parts; positive eigenprojector response; real/imaginary tomography; explicit oblique negative-response counterexample. |
| R31–R33 | Compatible contour scaling; Jacobi/Hessian and selected-projector differentiation; completed source-energy square and conditional Green-kernel force. |
| R34–R37 | Block commutator signs and variance/Legendre identities; directed link sums; forward norm-loss budget and exact two-level saturation. |

## 3. Issues

The detailed evidence and repairs are in [issues.md](issues.md). The table below is the consolidated, deduplicated baseline-and-repair ledger; all 24 confirmed rows are closed and all four suspected rows are resolved; N4 remains a separate reproducibility limitation. **R-INV-01** (the initial 37-row review inventory omitting C29) is tracked separately as a major review-completeness defect, already repaired here, and is not counted as a manuscript defect.

## Confirmed issues

| id | location | kind | severity | status | evidence | Lean name / repair |
|---|---|---|---|---|---|---|
| M5-01 | Theorem 13 and §1 full-resolvent $L_f$ | error / unstated assumption | major | **repaired 22 Dec**; baseline infinite-dimensional defect | $\ell^2$ operator $H=\operatorname{diag}(0,2,2,\ldots)$ has rank-one selected projector but non-trace-class full resolvent, so $L_1$ is undefined. | Repaired: §1 and Theorem 13 use selected $\operatorname{Tr}(PR)$, retain finite full-trace equivalence and include the $\ell^2$ counterexample. Theorem 13 remains unformalized. |
| M5-02 | Theorem 13 analytic-$f$ domain | ambiguity | minor | **repaired 22 Dec** | $f=1/(z-1)$ is analytic on the open unit disk but has no contour integral/bound at $z=1$. | Repaired: $f$ is required holomorphic on a neighborhood of the contour together with its interior. |
| M7-I1 | §8.1 arc-length display | notation / error | minor | **repaired 22 Dec** | $\lambda=2t^2$ gives $L(d)=d^2/\sqrt2$, not literal $L(d)\sim d^2$ with ratio 1. | Repaired: the display includes $\sqrt{|c_-|}/(1+n/2)$ and $(1+o(1))$. Exponent and numerical table unchanged. |
| M7-I2 | §8.1 $\sqrt{\lambda_{\min}}$ | unstated assumption | minor | **repaired 22 Dec** | $\lambda(t)=t$ is negative on every left approach interval; real square root fails. Implementation uses absolute value. | Repaired: the integrand is $\sqrt{|\lambda_{\min}|}$ with a one-sided nonzero-leading-coefficient hypothesis. |
| M12-01 | Proposition 36, “at every $t$” | quantifier error | minor | **repaired 22 Dec** | Exact $H=\sigma_x,\Gamma=2$ solution at $t=-1/2$ has $N=e/2>1$ and inequality ratio 2.12081. | Repaired: Proposition 36 and its norm-loss proof use $t\ge0$; R37 also has statement-level Lean coverage. |
| M1 | Proposition 4 indices | ambiguity | minor | **repaired 22 Dec** | $H=\operatorname{diag}(1,3),V=I,m=n$ gives numerator 1 and denominator 0. | Repaired: Proposition 4 requires $m\ne n$ and `Gravity.hermitian_round_trip` proves that exact scope. |
| L-01 | `Gravity.lean` header | stale editorial scope | minor | **repaired 22 Dec** | Header calls C² overlap written-only although `GravityOverlap.c2_overlap_limit` formalizes it. `LIMITATIONS.md` already notes the stale header. | Repaired: header-only docstring correction with original/corrected hashes and declaration-tail identity; no theorem change. |
| I-M9-01 | §14 deep orbit sentence | overstatement / ambiguity | minor | **repaired 22 Dec** | $f=(a/a_0)(1+\varepsilon(a))$, $\varepsilon\to0$ nonzero, gives $v^4/(GMa_0)=1/(1+\varepsilon)\to1$, not exact equality. | Repaired: the deep law gives $v^4/(GMa_0)\to1$; exact equality is reserved for exact $f=a/a_0$. |
| I-M9-02 | §13 “constant-curvature check” | terminology / scope | minor | **repaired 22 Dec** | Product with $\kappa_1=1,\kappa_2=2$ has constant scalar $R=6$ but quadratic coefficient 33, not constant-sectional $51/2$. | Repaired: §13 and Appendix C specify constant sectional curvature. |
| I-01 | Proposition 20 clock/shift special case | missing hypothesis | minor | **repaired 22 Dec** | Two direct-sum copies at $d=3$ satisfy the printed relation but have $w=2,\delta=6,\delta+b^2=7>4$. | Repaired: special formulas require the irreducible $d\times d$ pair; general $\delta_n+b^2\le4$ is retained. |
| I-02 / M2-I2 | Appendix D item 7 inertia attribution | scope error | minor | **repaired 22 Dec** | §3 rejects sole-cause attribution; self-adjoint $P_0=\operatorname{diag}(1,0)$ has an actual tangent with $q=-1$. | Repaired: sole-cause attribution withdrawn; actual self-adjoint-base negative tangent and historical [N]/fresh scopes are explicit. |
| I-03 | Appendix D item 1 exponent rule | overgeneralization | major | **repaired 22 Dec** | Hermitian $\operatorname{diag}(t^4,1)$ is PSD with order 4 and line-element order 2, not universal orders 2 and 1. D3 also contains a second falsifier. | Repaired: historical fits are model/path-specific; higher-order, odd and flat-zero controls are explicit, and the sole-external-test claim is withdrawn. |
| I-04 / I-M10-01 | Proposition 30 logarithm scaling | missing branch convention | minor | **repaired 22 Dec** | Replacing the scaled branch by $\Log z+2\pi i$ changes $Z_{\alpha C}-Z_C-k\log\alpha$ by $2\pi ik$; numerical residual $2\pi i$ checked. | Repaired: transported logarithm $L_\alpha(z)=L(z/\alpha)+\log\alpha$ gives $Z_{\alpha C}=Z_C+k\log\alpha$. |
| I-05 | Theorem 13 infinite-dimensional proof estimate | proof-scope gap | minor | **repaired 22 Dec** | Proof uses finite matrix-size factor $n$, which has no meaning in infinite dimensions. | Repaired: the selected-rank trace-norm estimate uses $k$, with separate projection and resolvent terms; no ambient infinite-dimensional $n$ remains. |
| I-07 | §7.3 “nineteen seeded instances” vs §21 “19 of 20” | ambiguity | minor | **repaired 22 Dec** | Counts agree only if §7.3 means the wall-bearing subset, but that selection is unstated. | Repaired: §7.3 identifies nineteen wall-bearing instances among twenty seeds; §21 retains the negative outcome. |
| I2 | Appendix C/D nine-result restoration | editorial completeness | major | **repaired 22 Dec** | D3 Proposition 9 (probe degeneracy) and Proposition 17 (spectral asymmetry needs a branch) are also absent from E8. | Repaired: a curated non-exhaustive eleven-item index restores D3 Propositions 9 and 17 with hypotheses, evidence scope and references [29]–[31]. |
| I5 | §20 “current source” and §17.1 “current filament revision” | stale provenance | minor | **repaired 22 Dec** | Local census identifies newer IQGT, Connection Energy, Horizon and Filament records. | Repaired: governing versions are dated; four later records are named without transferring unaudited newer content. |
| I6 | §21 October rerun table vs Edition 8 | evidence attribution | minor | **repaired 22 Dec** | Table is headed fresh result on 4 October 2026 while Edition 8 is dated December and says “for this revision.” | Repaired: October table is carried forward; November/December check evidence is separately dated. |
| I7 | §18 “elemental thin-film work” | citation completeness | minor | **repaired 22 Dec** | No title, record, number or link identifies the source. VOTKP is plausible but not established as intended. | Repaired: VOTKP v2.9 [10] is identified by the Edition 6 lineage and matching public PDF checksum. |
| I10 | References [10], [18]–[24] | bibliography traceability | minor | **repaired 22 Dec** | [10] has no body use. The other seven have identifiable title/author uses but no numeric callouts. | Repaired: unused [10] replaced by VOTKP; [18]–[24] receive real callouts and all references 1–31 are called. |
| M6-01 / N1 | §7.1 seeded wall and targeted excess | reproducibility gap | minor | **repaired 22 Dec** | $B_i=S_i=0$ satisfies printed adjoint hypotheses but gives no wall. Seed 20260820/draw order in corpus recovers values exactly. | Repaired: complete seed/draw protocol, Gram matrices, contour/steps and soft orientation are self-contained; zero-family control retained. |
| M2-I1 | §3 inertia callouts | reproducibility gap | minor | **repaired 22 Dec** | E8 omits the operating point and relative zero threshold for nullity 1; D3 supplies $(1.40,.50,0)$, $(1.40,.60,.40)$ and $10^{-10}$. | Repaired: D3 W/X operating points and relative zero rule are explicit; fresh inertia witnesses include threshold-sensitive nullity. |
| N2 | §21 source/probe floating floors | reproducibility gap | minor | **repaired 22 Dec** | Exact $7.6473\times10^{-11}$ and $1.0614\times10^{-16}$ lack one specified matrix, contour, step, ensemble and norm. | Repaired as protocol/provenance scope: the Edition 6 comparison protocol is self-contained; October runtime protocol remains unavailable and decimals historical. |
| N3 | §7.1 finite-difference wall spread | numerical sensitivity | minor | **repaired 22 Dec** | Right-eigenvector projectors give $1.7394995444\times10^{-9}$; fresh 512-node contour gives $1.2094458768\times10^{-9}$. Both meet $10^{-6}$ gate and sign checks. | Repaired: actual C1–C3 gates, both retained binary64 spreads and a non-subtractive $O(h^2)$ witness are documented; F05 and 152/153 remain. |

## Suspected issues in the frozen baseline (all resolved)

| id | location | kind | severity | resolution and evidence |
|---|---|---|---|---|
| I-06 | “Gram form has even-order zeros” | ambiguity | minor | **Resolved 22 Dec.** scalar nonnegative finite-order zeros are even; arbitrary entries need not be. PSD $\Sigma=[[t^2,t^3],[t^3,2t^4]]$ gives off-diagonal order 3 and eigenvalue orders 2,4. |
| I-M10-02 | Proposition 30 fixed-source derivative | ambiguity | minor | **Resolved 22 Dec.** Proposition 30 explicitly imports Theorem 26 invertibility only for the fixed-source response; singular selected-record controls remain valid. |
| I8 | §20 29/60/119 creator inventory | metadata ambiguity | minor | **Resolved 22 Dec.** October has 29 chains/60 records/119 files; December has 43 latest records = 29+14, with 8 changed and 21 unchanged latest records. |
| I9 | “Source package” vs supplied nine-entry E8 ZIP | packaging ambiguity | minor | **Resolved 22 Dec.** private corpus and nine-entry ZIP are distinct; exact members/omissions are printed and no missing private manifest is claimed. |



## 4. Reproduction

All targets and tolerances were declared before observed values. “Pass” means agreement on the stated target only, not validation of a physical model or an unrun historical experiment. Coordinator rerun outputs are in `repro/`; full member packages are in `reviews/`.

| Item | Method and evidence | Expected / tolerance | Observed | Verdict |
|---|---|---|---|---|
| Finite contour continuation and Jordan record | Independent fixed-contour quadrature and exact Jordan arithmetic (`reviews/m5/repro/`) | $P=I_2,N=2,Z=\log(4-t)$, errors $<5\times10^{-10}$ | Max projector/count/log errors $1.56/3.11/2.67\times10^{-15}$ | Pass |
| Infinite-dimensional trace extension | Exact $\ell^2$ counterexample and finite truncations | Rank-one selected projection but full resolvent trace must exist | Full resolvent is not trace-class for any contour point; $L_1$ undefined | **Baseline M5-01 confirmed; live source repaired; m6 selected-trace checks pass** |
| §12 selected spectrum and entropy | Two-term oblique resolvent, contour integrals and exact entropy series (`reviews/m8/repro/`) | Contour errors $<10^{-12}$; $f''(0)=1/49000$ | Max projector/count/log errors $8.88\times10^{-16}/1.12\times10^{-16}/3.33\times10^{-16}$; exact series matches | Pass |
| Overlap R8–R9 | Exact oblique polynomial/hyperbolic paths and null/one-sided controls (`reviews/m3/repro/`) | Exact residual 0; strict two-sided sign | All six groups pass; excess $t^2$ and $\sinh^2t$ verified | Pass |
| Reciprocity and determinant R10–R12 | Fully realized complex-symmetric matrices and exact codimension controls (`reviews/m4/repro/`) | $\det g=-[\Im(\bar u_1u_2)]^2$, nonpositive | Realized $\det g=-1$; 512 integer cases and all regularity controls pass | Pass |
| Arc-length/exponent measurements | Analytic projector/root/integration, not authors' implementation (`reviews/m7/repro/`, `m14/repro/exponent_check.py`) | Both exponent deviations $<1\%$ | **0.110250% and 0.400751%**; roots $1.243606582266$ and $-0.109345005963$ | Pass; M7-I1/I2 repaired in the live display |
| Moving chart and proxy | Exact trace/tangent/overlap/proxy algebra plus fresh resolvents (`reviews/m6/repro/`) | $\kappa_*=0.6271277514757786$; FD spread target $1.21\times10^{-9}$ | $\kappa_*=0.6271277514757786369$; spread $1.209445876782\times10^{-9}$ | Pass with M6-01/N1 documentation limit |
| FD spread implementation sensitivity | Right-eigenvector vs fresh 512-node contour projectors (`reviews/m14/repro/fixed_base_check.py`) | Predeclared exact rounded comparison | Alternative gives $1.7394995444\times10^{-9}$; manuscript protocol gives $1.2094458768\times10^{-9}$ | **N3 mismatch confirmed; both meet $10^{-6}$ gate** |
| Tangent/restricted inertia | New Gauss–Legendre/double-contour implementation (`reviews/m2/repro/`) | Eight full/potential inertia rows and tolerance ladder | All rows match; 160-node repeat stable; Hermitian control $(48,0,49)$ | Pass with M2-I1 documentation limit |
| Covariant trace and beta normalization | Exact tensor contractions, unhalved two-form action, product counterexample (`reviews/m9/repro/`) | $3\beta R+17\beta^2R^2/24$; $\beta=\ell_P^2/(48\pi)$ under $\ell_P^2=G$ | Exact coefficients and normalization pass; product gives 33 vs $51/2$ at $R=6$ | Pass with I-M9-02 terminology issue |
| Thermal screen/RAR | Fresh adaptive quadrature and Brent roots (`reviews/m9/repro/`) | Six rows and 801-point grid | All six rounded rows pass; minimum $-0.0795386042206$ dex at $X=0.371535229097$, ratio $0.832647909$ | Pass |
| Finite-mode limits | Independent finite-midpoint and continuum evaluation | Ratios $0.20623,0.98734,0.20623$ | $0.206226280424,0.987334852045,0.206226280424$ | Pass |
| Source derivative/tomography | Direct matrix/contour computations and independent spectral examples (`reviews/m10/repro/`) | C29 $q=-1$; positive tomography exact; scale identities | 44/44 checks pass; C29 log derivative $-1$; tomography support error $3.83\times10^{-16}$ | Pass |
| Source Hessian/energy bridge | Symbolic determinant, selected projector, completed square and force differentiation (`reviews/m11/repro/`) | Full $-1/25$, selected $(\sqrt5-1)/50$, correct Poisson/Yukawa signs | All exact and numerical checks pass | Pass |
| Coupling cut/link sums | Rectangular blocks, Legendre chain and direct rate matrices (`reviews/m12/repro/`) | $E_B=k^2/3$ and one/two-rate formulas | All seven forms agree; energies $0.2760333333333334$ and $0.3481400000000001$ | Pass |
| Kept population | Direct exponentials, 512 random states and exact saturation (`reviews/m12/repro/`) | Forward ratio $\le1$; literal all-time statement tested | Forward checks and sharpness pass; exact backward counterexample ratio $2.1208108684$ | Forward pass; **M12-01 confirmed** |
| Clock/shift normalization | Exact direct-sum clock pair (`reviews/m16/repro/cross_checks.py`) | Printed relation-only reading vs irreducible $d\times d$ pair | Two-copy $d=3$ gives $w=2,\delta=6,\delta+b^2=7>4$ | **I-01 confirmed; general wrap argument unaffected** |
| Main numerical suite | Independently coded 111 checks (`reviews/m14/repro/numeric_checks.py`) | Frozen expected values/tolerances | **111/111 pass** | Pass |
| Analytic exponent suite | Independent 18 checks (`reviews/m14/repro/exponent_check.py`) | Both primary $1\%$ gates | **18/18 pass** | Pass |
| Fixed-base corpus suite | Independent 24 checks plus follow-up (`reviews/m14/repro/fixed_base_check.py`) | 24 comparisons incl. protocol-specific spread | **23/24 pass**; only N3 alternative-method spread mismatch | Partial; manuscript protocol independently reproduced |
| **Total principal numerical inventory** | Union of m14's three predeclared suites | 153 comparisons | **152/153 agree** | See N3 and §8 for missing raw targets |
| Major-repair witnesses | Independent m6 exact algebra, diagonal resolvent truncations, contour quadrature, parity and finite branch controls (`reviews/major-fixes/m6/`) | 127 new checks and 15 source checks | **127/127 and 15/15 pass** | No historical PDE or infinite elliptic-eta reproduction claimed |

## 5. Lean status

Local compilation used installed Lean/Mathlib **4.35.0**, not the project’s pinned 4.33.0 workflow. The five credited statement-level results are R4, R8, R9, R21 and R37. Helpers are not silently promoted to full paper theorems. “Not proved in Lean” is a coverage statement, not a claim that the written proof is false.

| id | paper label | Lean names / coverage | statement fidelity | proof | proof fidelity |
|---|---|---|---|---|---|
| R1 | Theorem 1 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R2 | Theorem 2 | `selfadjoint_point_negative_tangent` only | Related counterexample, not full theorem | Not proved in Lean | Written proof reviewed; do not overcredit |
| R3 | Theorem 3 | `proxy_second_diagonal`, `proxy_missing_diagonal_counterexample` | Helpers only, not full PSD equivalence | Not proved in Lean | Written proof reviewed |
| R4 | Proposition 4 | `Gravity.hermitian_round_trip` (+ `transitionAmplitude_reverse`, `hermitian_round_trip_numerator`) | Exact repaired off-diagonal scope with $m\ne n$ | **Proved**, standard axioms only | Follows the repaired paper |
| R5 | Theorem 5 | `tangent_occupied_block`, `tangent_empty_block`, `tangent_split` | Exact ring identities only, not full trace/manifold statement | Not proved in Lean | Written proof reviewed |
| R6 | Theorem 6 | `neutral_square_decomposition`, `neutral_coordinate_inverse`, `neutral_finite_sum` | Coordinate helpers only, not global signature | Not proved in Lean | Written proof reviewed |
| R7 | Corollary 7 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R8 | Theorem 8 | `GravityOverlap.overlap_exact`, `difference_square_limit`, `overlap_quadratic_limit`, `overlap_remainder_bound`; `c2_overlap_limit` specialization | Exact | **Proved**, standard axioms only | Follows the paper |
| R9 | Corollary 9 | `GravityOverlap.negative_direction_exceeds_cap`, `local_cap_requires_nonnegative` | Exact | **Proved**, standard axioms only | Follows the paper |
| R10 | Theorem 10 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R11 | Corollary 11 | `reciprocal_determinant`, `reciprocal_not_definite`, `reciprocal_rank_zero_example` | Polynomial identity and arithmetic only, not full spectral realization | Not proved in Lean | Written proof reviewed |
| R12 | Proposition 12 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R13 | Theorem 13 | Six-module R13 component package (41 declarations) plus finite `SelectedTraceRegression` | **Written statement repaired; partial formal components only** | **Full theorem not proved**: Cauchy idempotence, full C^r/analytic inheritance, full-trace equivalence and infinite-dimensional continuation missing | Rank/trace, resolvent/contour bounds, selected count and first derivative checked; not a completed R13 |
| R14 | Proposition 14 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R15 | Proposition 15 | `mixing_quadratic` | Coefficient helper with `cross=0` assumed, not full proposition | Not proved in Lean | Written proof reviewed |
| R16 | Theorem 16 | `moving_metric_*`, `chart_idempotent`, `chart_trace_one`, `chart_overlap` | Chart/ring algebra only, no derivatives/contour record | Not proved in Lean | Written proof reviewed |
| R17 | Corollary 16A | `chart_overlap` only | Prerequisite only; no real overlap/sign/cubic specialization | Not proved in Lean | Written proof reviewed |
| R18 | Corollary 16B | No proxy declaration (`moving_metric_*` is R16 only) | Not formalized | Not proved in Lean | Written proof reviewed |
| R19 | Proposition 17 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R20 | Proposition 18 | `baseline_commutator` only | One-sided ring helper, no dagger/Frobenius/second factor | Not proved in Lean | Written proof reviewed |
| R21 | Proposition 19 | `GravityReview.spectralGradientGram_posSemidef` (+ `..._eq_sum`) | Exact algebra, generalized to arbitrary finite coefficients | **Proved**, standard axioms only | Follows the paper |
| R22 | Proposition 20 | No statement-level declaration | **Written statement repaired (I-01): irreducible $d\times d$ special case and general $n$-dimensional normalization** | Not formalized | Direct-sum counterexample retained; R22 remains open formally |
| R23 | Proposition 21 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R24 | Proposition 22 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R25 | Proposition 23 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R26 | Proposition 24 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R27 | Proposition 25 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R28 | Theorem 26 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R29 | Corollary 27 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R30 | Corollary 28 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| C29 | Counterexample 29 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R31 | Proposition 30 | No statement-level declaration | **Written statement repaired (I-04 / I-M10-01, I-M10-02): transported logarithm branch and explicit inverse scope** | Not formalized | Contour-substitution proof and singular controls checked |
| R32 | Proposition 31 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R33 | Proposition 32 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R34 | Proposition 33 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R35 | Proposition 34 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R36 | Proposition 35 | No corresponding declaration | Not formalized | Not proved in Lean | Written proof reviewed; no formal-coverage overclaim |
| R37 | Proposition 36 | `GravityReview.kept_population_speed_limit_forward_frobenius` (+ ordinary derivative form and `twoLevel_speed_limit_saturated`) | Exact repaired forward scope, including one-sided $t=0$ and Frobenius normalization | **Proved**, standard axioms only | Follows the repaired paper; exact two-level sharpness included |

**Audit result:** all 30 existing theorem names plus the two new Proposition 19 theorem names have exact `#print axioms` records in `lean/audit.txt` (32/32). Every dependency is within `propext`, `Classical.choice`, `Quot.sound`; no `sorryAx`, custom axiom, `native_decide` or compiler-trust dependency occurs. The original four false controls were also independently rebuilt and rejected mathematically in m15, with positive Lean negations in `reviews/m15/repro/FalseControlMath.lean`. The final m7 repair regression repeated the exact-module builds, all 32 axiom reports, targeted `Gravity`/`GravityOverlap`/`Paper.Gram` checker runs and all false controls; it added seven standard-axiom finite selected-trace declarations and a targeted checker pass without changing R13 coverage. The open-parts integrated production build now includes `GravityRoundTrip`, `R37` and `R37Sharp`: **38 named theorem declarations**, all standard-only, with all five targeted `leanchecker` runs and all four original false controls passing/rejecting as required. Separate fuller audits cover R4 controls, 20 R37 declarations and 41 R13 component declarations. The original 32-record `lean/audit.txt` is retained unchanged as historical evidence.

## 6. External assumptions

The m13 ledger contains **E1–E41**. FULL/ABSTRACT+AUDIT/AUDIT/NOT OBTAINED describe the evidence actually available, not a proof verdict. **No external Lean axiom is declared** for the five credited results, so no result rests on a source checked only against the paper’s statement. Every row below also has `Lean name/statement: no external axiom declared`; this is omitted from the table for readability.

| id | reference / dependence | check | used by | small-case test or boundary |
|---|---|---|---|---|
| E1 | Dorau–Much horizon relative entropy | AUDIT (local full-text dossier) | R24/R25 context; no custom axiom | No new computation; cautious scope |
| E2 | Bianconi covariant entropic action | AUDIT | R25 | Exact tensor/beta normalization independently checked |
| E3 | Pereira form-space spectrum and poles | ABSTRACT+AUDIT | R25 | Coefficients/mass/residue statements checked |
| E4 | Montag–Ozawa complex QGTs | NOT OBTAINED | Background only | No source check; no issue inferred |
| E5 | Hu–Ostrovskaya–Estrecho LR/RR tensors | ABSTRACT+AUDIT | Background only | Proposed reconstruction, not performed experiment |
| E6 | Oancea–Mieling–Palumbo sub-bundle | NOT OBTAINED | Background only | No source check |
| E7 | Jaramillo–Macedo–Al Sheikh pseudospectra | NOT OBTAINED | Background only | Finite-discretization warning remains independent |
| E8 | Exel–Loring unitary index mechanism | NOT OBTAINED | R22 attribution only | Manuscript’s determinant/argument proof checked directly |
| E9 | Axisymmetric horizon relative entropy | ABSTRACT+AUDIT | Background only | Narrow existence claim supported; v1/v2 distinction recorded |
| E10 | VOTKP v2.9 thin-film negative controls | FULL local primary + public record/PDF checksum | §18 | Computed-not-measured film curves and failed film/Snell controls; research edition 0.8 not conflated |
| E11 | Jacobson horizon thermodynamics | NOT OBTAINED | Background/context | No primary-source certification |
| E12 | Landauer erasure heat accounting | NOT OBTAINED | Background/context | No primary-source certification |
| E13 | Verlinde entropic-screen family | NOT OBTAINED | R26 postulates only | No derivation attributed to the citation |
| E14 | Rostami et al. Debye field equations | FULL local primary equations | R26 | Eq. 100 gives $|C_A\epsilon|^2$; $\sqrt M$ scaling checked |
| E15 | RAR fit function and residual width | FULL by m9; NOT by m13 | R26 function comparison only | Fit-function table reproduced; galaxy data not fitted |
| E16 | Pereira strict-principal FLRW follow-up | ABSTRACT+AUDIT | R25 stability gate | Not re-derived; external stability evidence only |
| E17 | Verlinde de Sitter elastic response | NOT OBTAINED | R26 context | No source check |
| E18 | Light positive response/silent subspace | FULL local primary | R28–R30 | Determinant lemma and tomography independently checked |
| E19 | IQGT orthogonal-projector positivity | CITED VERSION NOT OBTAINED; LATER FULL | R2 and §17 controls | Positive statement consistent; exact older correction history unchecked |
| E20 | What Transport Keeps | FULL local primary | §17 separation | Source/content match; no numeric callout in E8 |
| E21 | Offset protected-block Schur ratio | FULL local primary | R23/§18 offset | Independent positive Schur example error $1.11\times10^{-16}$ |
| E22 | Spectral Stress eigenline/cluster distinction | FULL local primary | §17 controls | Cluster survival statement checked |
| E23 | Non-Normality Is Connection Energy | CITED v7 NOT OBTAINED; LATER FULL | §17 link identity | Later identity matches; exact v7 wording unchecked |
| E24 | Bianconi thermodynamic follow-up | ABSTRACT+AUDIT | §19 context | Conditional premise scope only |
| E25 | Cluster baryonic-share estimate | ABSTRACT+AUDIT | §19 context | Assumption/sample qualifications retained |
| E26 | Cluster-lensing discrepancy | ABSTRACT | §19 context | Broad statement only; full text not read |
| E27 | Neutrino v10 cut/collapse/threshold claims | FULL local primary | R35–R37 and §23.4 | Cut/link identities checked; collapse simulations not rerun |
| E28 | neutrinos-leave-lean 87 theorems | SECONDARY ONLY | R36 theorem-name evidence | Repository not obtained/built; no formal certification |
| E29 | UPG zero-time memory weight | FULL local primary | R34 | Block identity checked numerically |
| E30 | Foundations isospectral relaxation | FULL local source passage | §17.1 context | Countercontrols remain separate; no area inference |
| E31 | Horizon cluster/coordinate controls | CITED v2 NOT OBTAINED; LATER TEXT AVAILABLE | §17.1 controls | Independent Bures algebra; exact v2 transfer unchecked |
| E32 | Square Case quotient strata | FULL local primary | §17.1 geometry | Oriented cover/strata statements checked |
| E33 | Filament rev4 constant-range zero response | FULL rev4; rev5 not obtained | §17.1 control | Revision-4 statement matches; “current” label stale |
| E34 | Dirac Time horizon/clock controls | FULL local primary | §17.1 controls | Positive-projector/open-gap and clock controls checked |
| E35 | VOTKP lineage corroboration | FULL local D4 lineage + v2.9 primary text | §18 negative controls | Edition 6 names VOTKP as the material measurement check; citation identity resolved |
| E36 | D1 driven two-band/conjugate-arm protocol | AUDIT + INDEPENDENT ALGEBRA | Appendix A | Both phase identities checked; simulations not rerun |
| E37 | D2 version-table identity | METADATA ONLY | §20 lineage | No scientific/page comparison claimed |
| E38 | D3 62-page deposit | FULL local PDF/text and MD5 | Appendix D | Propositions 9 and 17 directly found absent from E8 |
| E39 | D4 Edition 6 backbone | FULL local PDF/text and MD5 | Public mathematical backbone | Current E8—not D4—has corrected $\sqrt M$ scaling |
| E40 | Four-record Zenodo lineage/census | LOCAL API AUDIT + FILE IDENTITY | §20 and Appendix B | D3/D4 bytes/pages checked; no fresh network query |
| E41 | Gravity Lean hashes/workflows and closeout supplements | LOCAL SOURCE + REPORTED CI + FRESH LOCAL BUILD | §11 and Lean audit | Inherited hashes preserved; header-only local correction and R4/R37/R13 supplements separately audited; pin not rerun locally |

The primary dependency of the finite proofs is therefore explicit: the five formal results use no E axiom, while conditional physical models remain separately identified in §5. Full local companion statements are evidence for citations, not substitutes for formalization.

## 7. Commands and versions

- **Manuscript hashes:** as in §1; exact copies in `source/`.
- **Project pin:** `leanprover/lean4:v4.33.0`; Mathlib manifest revision `db584cd6d46c92f209a44c0f1c829460d327499d`.
- **Actually run:** Lean **4.35.0**, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`; installed Mathlib also 4.35.0. No pinned 4.33.0 run is claimed.
- **Existing source hashes:** `Gravity.lean` `02fce3de1620be2b72d08bc11aeb7a399fa5713708887fea83c126c261837342`; `GravityOverlap.lean` `33a24ad028d0e89646e5172673132e57c36cfb191e1eae8279f15b1c8de2c40f`.
- **Build method:** direct Lean against the prebuilt `LEAN_PATH`; no Lake writes to read-only `/opt/mathlib`, no installation and no author Python verifier execution.

From `reproductions/gravity-ledger-edition-8/lean/`:

```bash
rm -rf .build
mkdir -p .build/Paper
export LEAN_PATH=".build${LEAN_PATH:+:$LEAN_PATH}"
lean -R . -o .build/Gravity.olean Gravity.lean                 # exit 0
lean -R . -o .build/GravityOverlap.olean GravityOverlap.lean   # exit 0
lean -R . -o .build/Paper/Defs.olean Paper/Defs.lean           # exit 0
lean -R . -o .build/Paper/Gram.olean Paper/Gram.lean           # exit 0
lean -R . -o .build/Paper/External.olean Paper/External.lean   # exit 0
lean -R . Paper/Audit.lean > audit.txt 2>&1                    # exit 0
leanchecker Gravity                                            # exit 0
leanchecker GravityOverlap                                     # exit 0
```

The exact log is `repro/final_lean_build.out`; the 32-report audit is `lean/audit.txt`, SHA-256 `e9ab59e9ddcb9adf4b62b304039eaa543f303bf4a39d851484cbf0608f45e56f`. An independent parser then verified all 32 expected names and only the three permitted standard axioms. A source scan found no `sorry`, `admit`, `native_decide` or custom `axiom` outside `Paper/External.lean`; that file intentionally declares no axioms.

The m15 independent audit additionally ran both original source files, fresh local `.olean` builds and fresh `leanchecker` runs, all with identical observed JSON and standard axiom inventories. Its four original false controls each returned 1 with an unsolved mathematical `False` goal after imports resolved; its independent `FalseControlMath.lean` returned 0. This distinguishes mathematical rejection from unbuilt-infrastructure failure.

Coordinator numerical reruns used the independently written scripts under `reviews/m*/repro/`, with outputs copied to `repro/`. `COORDINATOR.md` records all 16 accepted reviews and exact rerun comparisons, including expected nonzero exits for the m9 tight-rounding and m14 alternative-method diagnostics. No external search, package installation, token, commit, push or deposit was used.

## 8. Not done

### Results not formalized

**33 of 38 results have no statement-level Lean formalization:** R1–R3, R5–R7, R10–R20, R22–R36 and C29. R4, R8, R9, R21 and R37 have exact repaired statement-level proofs. R13 has partial components but no full theorem; R22 and R31 have written repairs without statement-level Lean proofs. This is a coverage boundary, not evidence that their written proofs fail.

### Checks skipped or incomplete

- The pinned Lean/Mathlib **4.33.0** build was not run locally; installed 4.35.0 was used. Historical GitHub CI success is not re-queried or treated as a fresh statement-fidelity audit.
- Historical raw Appendix D lattice/area fits, restricted inertia/rotation/instrumentation tables, external neutrino collapse/rate-law outputs and unspecified floating-floor protocols were not independently reproduced (**N4**). They remain unchecked, not declared false.
- The separate **87-theorem neutrino Lean repository** was not obtained or built; only the companion citation’s names/record were checked.
- Full primary content was unavailable for the references marked NOT OBTAINED in §6. Other entries distinguish full text from abstract/dossier or secondary evidence. No citation defect is inferred merely from non-obtaining a source.
- The irreducible clock/shift generalization, selected-trace infinite-dimensional repair and transported-branch variant remain unformalized. R4 and R37 are now formalized at their repaired scopes. R13 remains partial; its seven-declaration selected-trace regression is only an explicit finite $2\times2$ example and is distinct from the six-module component package.
- The live manuscript, generator, Lean build configuration and closeout supplements were edited and rebuilt on 22 December; frozen review sources, PR #1, Git history and the sibling project were not edited. All 24 confirmed issues and four suspected issues are repaired/resolved. N4 and formal-coverage limits remain as listed.
- Authors' Python scripts were deliberately not executed; independent reimplementations were used instead. This is why historical author-code comparisons are marked independent rather than author-code reruns.

### Who reviewed what

All reviewers were **Kimi K3.1 Pro**, maximum reasoning, in swarm `smxyl4ar4`; no Google/Gemini agents were used. The coordinator independently judged reports, reran numerical checks, rebuilt the unified Lean audit and reconciled duplicates.

| Member | Coverage |
|---|---|
| m1 | R1–R4 positivity, proxy and round trip; M1 off-diagonal quantifier |
| m2 | R5–R7 tangent decomposition, signature and restricted inertia |
| m3 | R8–R9 exact overlap and local cap violation |
| m4 | R10–R12 reciprocity, determinant and regular codimensions |
| m5 | R13–R14 contour continuation and Jordan trace; M5 infinite-dimensional counterexample |
| m6 | R15–R18 moving chart, proxy and finite-step overlap; M6 reproducibility |
| m7 | R19–R22 line element, baseline, Gram and unitary wrap; M7 display issues |
| m8 | R23–R24 selected spectrum independence and same-reference entropy no-go |
| m9 | R25–R27 covariant action, thermal screen and finite modes |
| m10 | R28–R30, C29 source derivative/tomography/oblique response and scaling |
| m11 | R32–R33 source Hessian and conditional energy bridge |
| m12 | R34–R37 cut weight, links and forward kept-population speed limit |
| m13 | E1–E41 citations, external evidence, editorial/version completeness |
| m14 | Paper-wide independent numerical reproduction and N1–N4 limits |
| m15 | Existing 30-theorem library, axioms, false controls and statement coverage |
| m16 | Adversarial whole-paper review, C29, cross-section issues and new Proposition 19 Lean proof |

The unified conclusion is deliberately limited: **the finite core is mathematically strong, with no fatal contradiction found. All 24 confirmed issues are repaired and all four suspected issues are resolved. R4 and R37 join R8/R9/R21 at statement level (5/38); R13 remains partial and R22/R31 remain unformalized. The original numerical inventory remains 152/153, while substantial fresh Appendix D and neutrino arithmetic narrows but does not close N4.**

## 9. Major-fix stage closeout — historical record before the open-parts pass

### Applied repairs and independent review record

Repair swarm `smxyndk3w` used Kimi K3.1 Pro at maximum reasoning. Seven directions were submitted and accepted: selected trace (m1), exponent scope and §8.1 (m2), D3 Proposition 9 (m3), D3 Proposition 17 (m4), numerical regression (m6), Lean regression (m7), and the conservative quality rubric (m8). The build/consistency direction m5 ended without a submitted report and is not counted as accepted. Its integration materials were nevertheless reviewed, and both the member and coordinator independently ran the final live 48/48 integration gate; see `reviews/major-fixes/m5/COORDINATOR-NOTE.md`.

| Issue IDs | Applied repair |
|---|---|
| M5-01 | §1 and Theorem 13 now use selected finite-rank $\operatorname{Tr}(PR(z))$, retain finite-matrix full-trace equivalence, and include the explicit $H=\operatorname{diag}(0,2,2,\ldots)$ full-resolvent counterexample. |
| M5-02 | $f$ is holomorphic on a neighborhood of the contour together with its interior. |
| I-05 | The continuation proof uses a selected-rank $k$ trace-norm estimate, separately controlling projection and resolvent motion; no ambient infinite-dimensional matrix size $n$ remains. |
| I-03 | Appendix D item 1 is historical/model/path-specific, admits higher-order and flat zeros, withdraws the universal Hermitian/gain–loss rules and the sole-external-test claim. |
| M7-I1 | §8.1 includes the leading factor $\sqrt{|c_-|}/(1+n/2)$ and $(1+o(1))$. |
| M7-I2 | §8.1 uses $\sqrt{|\lambda_{\min}|}$ with a one-sided finite-order hypothesis. |
| I2 | Appendix D is explicitly a curated, non-exhaustive eleven-item index; D3 Propositions 9 and 17 are restored with their hypotheses and evidence scopes, and D3 [24]–[26] are remapped to E8 [29]–[31]. |

No existing Lean theorem statement was changed. The finite selected-trace regression is not a formal proof of Theorem 13. The frozen baseline in `source/` remains byte-identical to the reviewed pre-repair manuscript.

### Major-fix-stage manuscript and artifact identities (superseded by §10)

| File | Bytes | SHA-256 |
|---|---:|---|
| `results/edition8/e8.md` | 149156 | `06e3af48d9335d2ea8db586487e58d21965070ab9d5f0428f057cecdaef28921` |
| `results/edition8/build_edition8.py` | 44149 | `406f9de5e061e90da1ee528a16ef59af1d395790562e08a062a9c68e8a6baa32` |
| `results/edition8/Gravity_Paper_Edition_8.html` | 560761 | `62ad9c7f3da443fcd9f62b3c7f1d51b34dd7a26aee75e70f4f06ac4eacb95a9d` |
| `results/edition8/Gravity_Paper_Edition_8.pdf` | 752072 | `bd93ee56debf091029f6178d2525ec95f88d53062e97d1e3dab65014f73a16ce` |
| `results/edition8/e8_pdf.txt` | 162389 | `0b3f3e48281ca459900a0de862db46d04d9c5b9f1bd11a9a345917e45639d0fe` |
| `results/edition8/Gravity_Paper_Edition_8_source.zip` | 278559 | `c6c2e1a03918a34bc218803783751813dfa4f636220e45f2f764606897a76d0e` |

The PDF has **40 pages** and includes both figures. The source ZIP has exactly nine members, passes CRC, and every member equals its live namesake. `EDITION-8-CHANGES.md`, `E8-ERRATA.md`, the description and `DEPOSIT-HANDOVER.md` were updated consistently. The handover records instructions only: **nothing was uploaded or deposited**.

### Checks actually run after repair

- Generator output equals the delivered Markdown byte-for-byte. The full integration gate in `repro/integration-full.out` passes **48/48**: 38 global declarations, eleven curated appendix items, continuous references 1–31 with [29]–[31] callouts, retained prior qualifications, byte-identical HTML regeneration, **45/45** internal anchors, PDF text regeneration, 40-page metadata, ZIP identity and handover hashes.
- `check_bridge.py` exits 0 with output byte-identical to `check_bridge.out`: `ALL CHECKS PASSED`. `independent_exponent.py` exits 0 with output byte-identical to its archived output; deviations remain **0.110250%** and **0.400751%** at the stated 1% tolerance.
- m6 final run: **127/127** new repair checks and **15/15** source checks. m14 final run: **111/111**, **18/18**, **23/24**, hence **152/153** overall, plus **11/11** archive comparisons. The sole F05 alternative-method spread is still $1.73949954440644\times10^{-9}$ against the manuscript contour protocol's $1.20944587678196\times10^{-9}$; F06 passes and both satisfy the substantive $10^{-6}$ gate.
- m9's deliberately tight absolute check still exits 1 with its three rounding failures; the separate rounding audit passes all **6/6** printed rows. These outcomes were preserved, not hidden or reclassified as manuscript theorem failures.
- Final Lean 4.35.0 regression: exact original `Gravity.lean` and `GravityOverlap.lean`, Proposition 19 modules, **32/32** standard-only axiom reports, targeted `leanchecker` passes for `Gravity`, `GravityOverlap`, `Paper.Gram` and `SelectedTraceRegression`, all four original false controls rejected mathematically, positive negations compiled, and seven standard-only finite selected-trace declarations. Overall status: **PASS**. The optional full `leanchecker Paper` attempt was killed with exit 137 and is not counted as a pass. The pinned 4.33.0 workflow was not rerun locally.

Logs are under `repro/`; accepted repair packages are under `reviews/major-fixes/`.

### Quality / “Palomar” assessment

**No institutional Palomar standard was established by the local sources, so no blanket “Palomar-grade Edition 8” claim is defensible.** Using the accepted local gate rubric—proof correctness, hypothesis precision, independent reproducibility, claim-level citations and physical scope—the following narrowly scoped designations are supported after the applied repairs and final checks:

- **PG-F, formally checked theorem scope:** R8/R9 (Theorem 8 and Corollary 9) and R21 (Proposition 19 in the review supplement), at their exact finite statement scopes. They have statement-level Lean proofs, standard-only axiom reports and successful local 4.35.0 targeted kernel checks. R21 does not formalize spectral differentiability or physical stress; R8/R9 do not formalize every rank-continuity or numerical sentence around them.
- **PG-W, independently audited written-proof scope:** the repaired selected-trace continuation in §6; §7.2; §8's finite-order proposition and repaired §8.1 display; §12; §16; and the algebraic parts of §§22.1 and 22.3. These are written-proof/reproduction designations, not new Lean coverage and not novelty claims.
- **PG-M, conditional model calculations:** the postulated screen calculations in §14 and the energy-law/Green-kernel construction in §22.2, only with every extra physical premise attached. They are not observational validation. The imported covariant setting in §13 remains citation-limited rather than receiving a blanket model grade.

Historical Appendix D outputs, incomplete standalone protocols, unresolved citations and source-version questions do not inherit these labels. Nor do the separate 87-theorem neutrino repository, the pinned local toolchain, a unified covariant field equation, or empirical galaxy/lensing/cosmology validation.

### Remaining limitations — not closed by this task

At the three-major-fix stage, seventeen confirmed minor issues remained: **M12-01** (forward time), **M1** ($m\ne n$), **L-01** (stale Lean header), **I-M9-01** (deep-orbit asymptotic versus exact equality), **I-M9-02** (constant sectional curvature), **I-01** (irreducible clock/shift dimension), **I-02 / M2-I2** (sole-cause inertia attribution), **I-04 / I-M10-01** (transported logarithm branch), **I-07** (nineteen wall-bearing among twenty), **I5** (stale source labels), **I6** (October/December evidence attribution), **I7** (unidentified thin-film work), **I10** (bibliographic callouts), **M6-01 / N1** (seed/probe protocol), **M2-I1** (operating point and threshold), **N2** (floating-floor protocols), and **N3** (implementation-sensitive spread). Four suspected issues—**I-06**, **I-M10-02**, **I8**, **I9**—remain suspected rather than confirmed. **N4** historical raw grids/fits/tables and external neutrino outputs remain unrerun and are not declared false.

At that stage, the three requested major repairs were complete and verified. Section 10 records the subsequent open-parts closeout, in which all 17 remaining minors and all four suspected issues were addressed without erasing N4 or formal-coverage limits.

## 10. Open-parts closeout — final integrated record, 22 December 2026

### Final ledger status

Swarm `smxz023i9` ended solved with **16/16 accepted directions**, including the independent integration/adversarial reviewer. Its validator and the coordinator's final integrated run both pass **191/191 checks**.

OPEN-PARTS-COUNTS confirmed_repaired=17 confirmed_remaining=0 suspected_resolved=4 suspected_remaining=0

All **17 confirmed minors** that remained after §9 have source-ready accepted repairs and independent coordinator verification. All **four suspected issues** are resolved. Together with the three majors and four related minors from the major-fix stage, this closes **24 confirmed defects and four suspected issues**. This is not a declaration that the paper is finished: N4 and statement-level formal coverage remain incomplete, and physical models remain conditional.

| Scope | Final outcome and exact evidence |
|---|---|
| M12-01, M1, I-M9-02, I-07 | Forward time, $m\ne n$, constant sectional curvature and nineteen wall-bearing among twenty; 63 checks. The downstream $a\ne b$ guard is included. |
| I-M9-01, I-01 | Deep ratio limit versus exact law; irreducible $d\times d$ clock/shift and general $\delta_n$ normalization; exact direct-sum controls. |
| I-04 / I-M10-01, I-M10-02 | Transported logarithm branch and explicit inverse scope; 30 checks including the independent-branch $2\pi i$ and singular controls. |
| I-02 / M2-I2, I-06 | Sole-cause inertia attribution withdrawn; scalar/entrywise zero orders distinguished by a PSD Gram example; 46 checks. |
| L-01 | Header-only C² provenance correction with declaration-tail identity and fresh 30-declaration audit, targeted kernel checks and false controls. |
| I5, I6, I8, I9 | Dated governing sources and October/November/December evidence; October 29/60/119 reconciled to December 43 as $29+14$, with eight changed and 21 unchanged latest records; private corpus distinguished from the nine-entry ZIP; 120 checks. |
| I7, I10 | VOTKP v2.9 identified by the D4 lineage and matching public PDF checksum; unused [10] replaced, real [18]–[24] callouts added; 49 checks. |
| M6-01 / N1 | Full seed/draw protocol, Gram matrices, contour/steps and soft orientation; 37 numerical, five orientation and 32 patch checks, including 60-digit cubic scaling. |
| M2-I1, N2 | D3 operating points and relative zero threshold; fresh inertia witnesses. Edition 6 source/probe protocol is a comparison only: October runtime protocol remains unavailable and its decimals historical. |
| N3 | Both retained binary64 spreads and signed offsets, actual C1–C3 gates, and a non-subtractive $O(h^2)$ witness; 24/24 numerical and 21/21 integration checks. F05 and 152/153 are unchanged. |

The suspected outcomes are: I-06 resolved by the scalar/eigenvalue/entry distinction; I-M10-02 resolved by importing Theorem 26 invertibility only for the response clause; I8 resolved by the dated chain reconciliation; and I9 resolved by exact package membership without inventing a private manifest.

### Formal coverage after integration

| Result | Final status |
|---|---|
| R4 / Proposition 4 | **Statement-level proof** with `Gravity.hermitian_round_trip`, exact $m\ne n$ scope. Three main and five positive-control declarations are standard-only; both targeted module kernel checks pass. |
| R37 / Proposition 36 | **Statement-level forward proof** with `kept_population_speed_limit_forward_frobenius` and ordinary derivative forms, exact Frobenius bridge and `twoLevel_speed_limit_saturated`. Twenty declarations are standard-only; both targeted kernel checks pass. |
| R13 / Theorem 13 | **Partial only.** Six modules prove 41 component/helper/control declarations for finite idempotent rank/trace, resolvent/contour estimates, selected-record continuity/count and first derivative. closed-contour Cauchy idempotence, full C^r/analytic inheritance, full-trace equivalence and infinite-dimensional selected-trace continuation are not proved. |
| R22, R31 | Written repairs accepted; no statement-level Lean coverage. |
| R8, R9, R21 | Existing exact statement-level coverage retained. |

The integrated production build now covers `Gravity`, `GravityOverlap`, `GravityRoundTrip`, `R37` and `R37Sharp`. `scripts/verify.py` reports **OK: 38 theorems**, with only `Classical.choice`, `Quot.sound` and `propext`, and all four original false controls rejected. All five targeted `leanchecker` runs pass. The fuller R4, R37 and R13 audits remain separate evidence; the historical 32-record `lean/audit.txt` is unchanged. Local Lean/Mathlib 4.35.0 was used, not a local reproduction of pin 4.33.0. `PROVENANCE.md` and `LIMITATIONS.md` distinguish inherited sources, the header-only local correction and separately authored supplements.

### Fresh numerical and historical-evidence closeout

- **Appendix D:** **238/248** primary frozen comparators, including **149/149** Newton/area and **23/23** restricted-inertia checks, plus **2/2** printed-rounding controls. Clock roots and exponents, all three Newton boxes/fits, all area/count tables, restricted inertia, rotation slope $0.999877989030$ and no-wall result, substantive instrumentation and G5 suppression are independently reproduced. Ten exact comparator failures remain visible: two overly tight clock comparisons and eight conditioning-floor comparisons. Two adversarial inverse-row biorthogonality gates also fail. Exact Chebyshev floor digits are implementation-sensitive, not universal constants.
- **External neutrino:** **71/71** main and **28/28** independent decimal checks reproduce stage-correct rates $R_1=1.1102107016965947$, $R_2=1.1019781493907063$, $R_3=1.1013213259144004$, level-3 ranges and all eight collapse-pair verdicts from printed inputs. This is downstream arithmetic, not a GR simulation. The 0.87 trajectory census, raw restart states/trajectories and the separate 87-theorem repository remain unrerun.
- **Original principal inventory:** unchanged at **152/153**. The sole F05 spread mismatch is retained, as are the three intentional m9 tight-rounding failures and N4's remaining missing data. New checks add evidence; they do not rewrite the old denominator or turn it into 153/153.

### Final manuscript and artifact identities

| File | Bytes | SHA-256 |
|---|---:|---|
| `results/edition8/e8.md` | 167341 | `922f016185decca9b02f8573d065bd7c0918a36ea36486128c5d5809ac685b5f` |
| `results/edition8/build_edition8.py` | 80753 | `a83f4806ccdb04821e2572979866446e3183e68d7d5b1471038c55306c10f0a8` |
| `results/edition8/Gravity_Paper_Edition_8.html` | 636941 | `14f193bfe877cabe51a09bcebdefe371e5f6098f0acb44ae0a5348707075b4b0` |
| `results/edition8/Gravity_Paper_Edition_8.pdf` | 779339 | `7f55969a130af11b4ca54966353aaee7c7d766f2c59acf3f3dc81e0264ec01da` |
| `results/edition8/e8_pdf.txt` | 181065 | `ad7f71db7718f739cd7c9a89cfe0ac4a818bc77e35e51c48b06f8520962bde94` |
| `results/edition8/Gravity_Paper_Edition_8_source.zip` | 301808 | `33794c7150afd7df9a9fbc71cfdc78822899edfaab7c8dcc9700877ba9cf5c44` |

The PDF has **43 pages** and both figures. Generator/Markdown output is byte-identical, HTML regeneration is byte-identical, PDF text regeneration is byte-identical, and all **45/45** internal anchors resolve. The source ZIP has exactly nine members and passes CRC/member identity checks. The repaired theorem, protocol, Appendix D and bibliography pages were visually checked; the Gram matrices were split and the exponent-output path shortened to remove two actual margin overflows.

`EDITION-8-CHANGES.md`, `E8-ERRATA.md`, the description and `DEPOSIT-HANDOVER.md` carry the same final identities. Nothing was committed, pushed, merged or deposited.

### Remaining hard limits

1. The roughly-120-point extended rotation search lacks a complete printed grid and remains unrerun.
2. Raw GR trajectories/restart arrays, the 0.87 census and the separate 87-theorem repository remain unrerun/unbuilt.
3. Exact Chebyshev and other floating-point conditioning floors are not portable across historical logs and fresh eigensystem implementations; those mismatches are retained rather than relabelled successes.
4. R13 and R22 remain unformalized at statement level, and **33/38** results have no statement-level Lean proof. R13's component package does not change that boundary.
5. The pinned 4.33.0 workflow was not run locally; integrated evidence is local 4.35.0 plus the previously reported CI evidence, not a new pinned reproduction.
6. Conditional gravitational models, imported covariant settings, incomplete source-version closure and physical calibration do not inherit theorem-local Lean or numerical certificates. No empirical validation, unified covariant field equation, universal $G$, $a_0$ or $\Lambda$ is supplied.

### Updated quality assessment

The open-parts work strengthens theorem-local evidence without changing the grading rule. **No institutional or blanket “Palomar-grade Edition 8” claim is made.** Under the accepted local shorthand:

- **PG-F:** R4 and R37 now join R8/R9/R21 at exact formal theorem scope, with local 4.35.0 builds, targeted kernel checks and standard-only axioms. R13 is not PG-F as a whole; only its named component theorems have formal evidence.
- **PG-W:** the repaired finite written-proof clusters, including Proposition 30 and the other open-statement repairs, retain their scoped written-research status. Numerical protocol repairs strengthen, but do not replace, proof coverage.
- **PG-M:** conditional models remain conditional. Fresh Appendix D and printed-input arithmetic improves reproducibility; it is not laboratory, galaxy, lensing, cosmological or unified-covariant validation.

All 24 confirmed defects and four suspected issues are closed as written/editorial repairs. N4, formal-coverage, pinned-toolchain and physical-model limits remain explicit, so this is still not an error-free or institutionally graded manuscript.

## 11. Comparative synthesis — zero-citation expanded/simplified versus E8, 22 December 2026

Swarm `smxz9bl8j` closed solved with **16/16 accepted directions**. The full comparison, exact frozen/final identities, repair map, and purpose-specific recommendations are in `results/gravity-synthesis/REPORT.md`. The optional zero-citation artifacts remain local mathematical study versions; E8 remains the authoritative citation-bearing edition.

Final optional-artifact identities:
- Simplified Markdown: 4,440 lines / 212,557 bytes, SHA-256 `a9304aabeaeb683a5ba3d2d89ec65d77ab4245e20cb8c694d02ca7f81a4fa222`; PDF **93 pages**, SHA-256 `5cbd4dc8faab02a5fab1f9ffdb9292866e6950c03345ca9685678f07cfd73e75`.
- Expanded Markdown: 4,931 lines / 245,071 bytes, SHA-256 `4d9f8ab9d2cb7c476d46f0890f9f6a647260408cc74cc346a7ab9a36e636f62d`; PDF **105 pages**, SHA-256 `f4f0c5258d74609d98a301c4220969fab380fd4daabc8bd84b62c5ff0e3943ad`.

Applied repairs include covariant log-branch normalization, transported-log/inverse scope, the Example 8.19 trajectory, positive order plus Lebesgue integrability, nonempty R.31 selection, determinant-residue and nilpotent proofs, relative-entropy equality, compatible direct-sum scope, residual self-containment disclosure, recaps/registers, and both margin overflows. The simplified file is the shorter reading copy; expanded remains the fuller audit trail. Neither is promoted over E8 or called strictly self-contained, Lean-complete, or observational.

E8 itself received only the §11 wording repair **“two relevant” → “two inherited” Lean modules**. Its final artifact identities are in §10. The old unified-review README now points to §10, and the three stale narratives in §§5–6 now credit five statement-level results consistently with the table. R13 remains partial and 33/38 results remain unformalized.

Final gates: deterministic Markdown/manifest builds; referee G with 14/14 S8 outputs and D8; all nine final-audit runs; independent 79/79 numerical checks; E8 closeout **191/191**; production **38 theorem declarations** with standard-only axioms and four false controls rejected; all five targeted `leanchecker` runs. Fresh all-page checks cover 93 simplified and 105 expanded pages with zero `Overfull` diagnostics and valid TOC destinations. F05, N4, the 152/153 principal inventory, pinned-toolchain, residual mathematical-library, package, and conditional-physics limits remain explicit. No commit, push, merge, deposit, or PR change was made.
