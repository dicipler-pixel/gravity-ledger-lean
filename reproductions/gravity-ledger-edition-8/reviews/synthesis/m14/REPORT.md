# Direction J — Lean and formal-coverage comparative audit

## Outcome

**The current E8 statement-level count of 5/38 is supported at its five stated E8 scopes: R4, R8, R9, R21 and R37. R13 remains partial. The two zero-citation manuscripts explicitly say they are not Lean formalizations, and the source inspection confirms that their much broader written scope must not inherit E8's 5/38 count.**

The expanded and simplified bodies have identical sequences of 173 labels: 34 definitions, 8 premises, 1 standing-hypothesis block and **130 result-like labels**. Of those 130, **28 have some project-specific formal link**, often only a scalar helper or prerequisite; **one, Part V Proposition 8.15, is packaged at full zero-citation statement scope across its declarations**. The other 102 have no positive project-specific link, including one R13 scope control. “No link” is a formal-coverage boundary, not a written-proof refutation.

One minor stale E8 provenance sentence was confirmed: §11, Markdown line 573 / PDF page 17, still says “There are two relevant Lean modules,” although it then discusses several separately authored supplements. The generator has the same stale output string at line 25. A one-word candidate repair to **“two inherited Lean modules”** is supplied; this same repair appears in the prior integration patch but is absent from the frozen current sources.

No mathematical defect was found in the checked Lean declarations. No central manuscript, PDF, Lean source, review file or Git object was edited.

## 1. Frozen inputs and method

Verified SHA-256 identities:

| input | observed identity |
|---|---|
| expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908`, 103 pages |
| simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50`, 91 pages |
| zero-citation generator | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| current E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| current E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |

The installed compiler is **Lean 4.35.0**, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`. The distinct project pin is **4.33.0** and was not installed or run. No historical GitHub workflow is treated as a fresh local check.

The main runner copies exact sources into this member directory, compiles fresh `.olean` files there, generates independent axiom audits, invokes `leanchecker`, scans for forbidden proof constructs and requires mathematical rejection of false controls. The auxiliary runner independently checks the original inherited `Gravity.lean` and the finite selected-trace regression. The map builder asserts the frozen manuscript hashes and identical expanded/simplified label sequences.

Reproduce with:

```bash
cd .ultramath/smxz9bl8j/m14
python3 run_lean_audit.py
python3 run_auxiliary_audits.py
python3 build_coverage_map.py
python3 check_candidate_patch.py
export LEAN_PATH="$PWD/build${LEAN_PATH:+:$LEAN_PATH}"
lean audit/StatementFidelity.lean
```

## 2. Fresh check results

### Main gate: `checks.out`, `observed.json`, `logs/`

- **14 fresh module compilations** succeeded: five production modules, `Paper.Defs`, `Paper.Gram`, six R13 modules and `RoundTripControls`.
- **13 fresh `.olean` files passed `leanchecker`**. `Paper.Defs` was compiled as a dependency but has no audited theorem requiring a separate checker run.
- **106 requested axiom reports cover 101 unique declarations**. The five R37 named theorems intentionally occur both in the production 38 and in the fuller R37 20-declaration audit. Every report is within `propext`, `Classical.choice`, `Quot.sound`.
- **38 root production named theorem declarations** were inventoried exactly: inherited 30 + R4 main 3 + R37 named 4 + R37Sharp named 1.
- Separate inventories are **2 R21 Gram declarations**, **41 R13 component/control declarations**, **20 R37 full-audit declarations**, and **5 R4 positive-control declarations**. These categories are not added as independent paper results.
- **5 false-control files containing 6 false assertions** were rejected with mathematical `unsolved goals`, not import or syntax failures.
- The source scan found no `sorry`, `admit`, `native_decide`, custom axiom declaration, unsafe declaration, `implemented_by` or `extern` in the scanned production/R13/control sources.
- The inherited `Gravity.lean` emits **7 non-error linter warnings**, retained verbatim in `logs/compile-Gravity.out`. This is a successful compile, not a warning-clean claim.

### Auxiliary gate: `auxiliary-checks.out`

- Original inherited `Gravity.lean`, SHA-256 `02fce3de1620be2b72d08bc11aeb7a399fa5713708887fea83c126c261837342`: fresh compile, **23/23 standard-only axiom reports**, and `leanchecker` all pass.
- Current `Gravity.lean`, SHA-256 `f2dee1c38c20ac01024bf3580409acc5659c2ce871620b51dd905f6ee7911765`: the diff against the original is exactly the documented module-header repair; see `gravity-header.diff`.
- `SelectedTraceRegression.lean`, SHA-256 `b0bdf5079237e1f9e9324a90e0bf17dc84224e7be30d237e67f23e57b41435f8`: fresh compile, **7/7 standard-only axiom reports**, and `leanchecker` pass. Its selected-equals-full false control is rejected mathematically. This remains an explicit $2\times2$ regression, not Theorem 13.

### Statement and failure records

`statement-fidelity.out` prints the actual elaborated types for R4, R8, R9, R21, R37, the Frobenius bridge, R13 count/derivative and the R13 scope control. `FAILED-CHECKS.md` preserves the initial over-strict harness failure, a missing-import statement-audit failure, the first map-parser assertion and the exploratory `leanchecker --help` timeout. The initial failed gate and missing-import log are retained as separate files. None was a mathematical counterexample, and no source proof was changed to obtain a pass.

## 3. Numbering and declaration architecture

Three different “38” counts must not be conflated:

1. **E8 has 38 stable paper results:** R1–R37 plus C29. Stable **R21 is printed Proposition 19**, the spectral-gradient Gram form; stable R23 is printed Proposition 21.
2. **The root production verifier has 38 named theorem declarations:** inherited 30 + three R4 declarations + four R37 declarations + one R37Sharp declaration.
3. Zero-citation Part II independently uses labels **R.1–R.38**. These are not E8 stable R IDs.

The R21 proof lives in `reproductions/gravity-ledger-edition-8/lean/Paper/Gram.lean`, outside the root production 38. The six R13 modules and the selected-trace regression are also separate evidence packages. `e8-stable-crosswalk.csv` gives the full 38-result crosswalk; `declaration-inventory.csv` gives 101 unique main-gate declarations with category and axioms.

## 4. Statement-level E8 coverage checked against zero-citation counterparts

| stable result | checked Lean coverage | zero-citation counterpart and exact comparison |
|---|---|---|
| **R4 / printed Proposition 4** | `Gravity.hermitian_round_trip`, with two helpers. Hermitian matrices, globally distinct real eigenvalues, explicit `m ≠ n`, positive gap, quotient identity and nonnegativity are all in the elaborated statement. | **No exact Hermitian-sesquilinear counterpart found.** Zero Part II Theorem R.5 is a different complex-bilinear reciprocity theorem; R4 coverage must not be transferred to it. |
| **R8 / Theorem 8** | `GravityOverlap.overlap_quadratic_limit`, exact identity, normalized difference limit, quantified remainder and C² specialization. Local constant real trace is explicit. | Zero Part I **Theorem 4.3**, expanded line 985 / simplified line 498; expanded PDF p.27 / simplified PDF p.15. Full E8 scope is covered, but the zero theorem also derives trace constancy from continuity at the base point. `R13Rank.isLocallyConstant_rank` instead assumes a globally continuous path on its domain, so it does not directly supply the exact point-continuity reduction; no declaration joins that reduction to the overlap result. The exact zero statement is therefore **partial**, not merely missing a convenient alias. `Gravity.negative_metric_cap` is only an older quantitative helper. |
| **R9 / Corollary 9** | `negative_direction_exceeds_cap` and `local_cap_requires_nonnegative` prove two-sided eventual excess and necessity of a nonnegative tangent form. | Also zero Part I **Theorem 4.3**. Full E8 scope, same zero-packaging limitation; null-case counterfamilies are not formalized. |
| **R21 / printed Proposition 19** | `GravityReview.spectralGradientGram_posSemidef` and `..._eq_sum` prove the finite unweighted real Gram PSD statement and its two-real-outer-product decomposition. | Zero Part III **Theorem 4.2**, expanded line 2354 / simplified line 1867; expanded PDF p.53 / simplified PDF p.41. E8's PSD statement is covered. The zero theorem adds positive weights, kernel, determinant and rank $\le\min(p,2m)$; those are **not packaged**. Positive weights can be handled mathematically by rescaling rows, but no such wrapper is claimed as an existing declaration. |
| **R37 / printed Proposition 36** | `kept_population_speed_limit_forward_frobenius` proves the forward half-line bound with the literal finite-dimensional Frobenius energy. Ordinary-`deriv` and residual-energy forms also exist; `twoLevel_speed_limit_saturated` proves exact saturation. | Zero Part V **Theorem 8.13**, expanded line 3551 / simplified line 3064; expanded PDF p.77 / simplified PDF p.65. The final $4E_BA(1-A)$ bound and forward norm loss are covered. The zero theorem additionally packages $0\le A\le N\le1$ and the sharper $4E_BA(N-A)$ bound; that full conjunction is **not a named theorem**, although an intermediate estimate occurs in a proof. Zero **Proposition 8.15**, expanded line 3633 / simplified line 3146; expanded PDF p.78 / simplified PDF p.66, is covered at full scope by the two-level family and supporting ODE/energy declarations. Proposition 8.14's general equality classification is not formalized. |

A useful scope detail visible in the elaborated type is that `kept_population_speed_limit_forward` uses residual energy $\|QHu\|^2$ and does **not** assume finite dimension (it does assume a complete inner-product space). The Frobenius-normalized version does assume finite dimension. This does not package the zero theorem's sharper $N-A$ statement and does not formalize any external neutrino trajectory or gravitational interpretation.

The E8 count therefore remains **5/38**, not 6/38: R13 has components but is not a completed theorem. The zero-citation count is not “5/130”; the manuscripts have different statement packaging and one exact Hermitian R4 counterpart is absent.

## 5. Exhaustive zero-citation coverage inventory

`zero-citation-coverage.csv` and `.json` list every one of the 130 result-like labels with title, expanded and simplified Markdown line numbers, formal status, declaration names and an exact scope note. The sequence and titles are identical across the two bodies. `coverage-by-part.csv` summarizes:

| body part | result-like labels | any project formal link | full zero-scope packaged | no positive project link |
|---|---:|---:|---:|---:|
| I | 19 | 8 | 0 | 11 (includes one scope control) |
| II | 33 | 14 | 0 | 19 |
| III | 25 | 2 | 0 | 23 |
| IV | 13 | 0 | 0 | 13 |
| V | 16 | 4 | 1 | 12 |
| VI | 12 | 0 | 0 | 12 |
| VII | 12 | 0 | 0 | 12 |
| **total** | **130** | **28** | **1** | **102** |

The “any link” column deliberately includes partial prerequisites and related scalar arithmetic. It is not a theorem-completion count. In particular:

- Part I Theorem 1.5 has only an R13 **scope control** showing why a weak parametrized contour candidate need not be idempotent; this is not positive Riesz coverage.
- Part I Theorem 4.3 has full E8 R8/R9 coverage but not the zero theorem's automatic-trace packaging in one declaration.
- Part II Theorem R.25 and Theorem R.34 have the R13 first $RDR$ derivative as a prerequisite, not the selected logarithmic derivative or Hessian.
- Part III Theorem 4.2 has the unweighted Gram PSD core only.
- Part IV's offset/relative-entropy results have no project-specific declaration; the formalized neutrino R37 is a different theorem.
- Part VI covariant and Part VII screen results have no project-specific Lean coverage.
- Zero-citation Part V Theorem 8.3 has only the bridge $\|PHQ\|_F^2=\|QHu\|^2$, not the full cut-identity chain.

These boundaries are consistent with both manuscripts' status line, “mathematical manuscript, not a Lean formalization.” Low formal coverage is not itself a defect in an optional prose edition.

## 6. Inherited 30 declarations: exact roles

The following table is the declaration-to-zero map for the inherited library. Full declaration names and axioms are in `declaration-inventory.csv`.

| declaration (short name) | zero-citation target and actual scope |
|---|---|
| `baseline_commutator` | Part III Theorem 4.1: one-sided ring helper with central `c`; no dagger, second shifted factor, identity matrix or Frobenius formulation. |
| `tangent_occupied_block`, `tangent_empty_block`, `tangent_split` | Part I Lemma 2.2: exact three ring identities. Same-side products, $Q_{ij}$ and trace-pairing formulas remain written. |
| `neutral_square_decomposition`, `neutral_coordinate_inverse`, `neutral_finite_sum` | Part I Theorem 2.4: scalar entry, inverse-coordinate and finite-sum algebra only; no global block coordinates, curve realization, nondegeneracy or signature theorem. |
| `hermitian_slice_nonnegative` | Part I Theorem 3.5: related scalar $a^2+b^2\ge0$ only, not the Hermitian matrix/Frobenius/kernel/rank theorem. |
| `reciprocal_determinant`, `reciprocal_not_definite` | Part II Theorem R.7: exact real polynomial determinant and $\le0$ corollary; no complex-amplitude or inertia wrapper. Also algebraic support for R.9/R.12. |
| `reciprocal_rank_zero_example` | Part II Corollary R.8: related rank-zero arithmetic only, not the general common-phase formula. |
| `proxy_second_diagonal`, `proxy_missing_diagonal_counterexample` | Part II Theorem R.10: one `a>0` implication and the omitted-diagonal arithmetic control, not full Hermitian PSD equivalence. |
| `negative_metric_cap` | Part I Theorem 4.3: quantitative strict-excess helper under an assumed remainder bound; the seven overlap declarations give the analytic result directly. |
| `second_jet_trace` | Legacy scalar helper: the twice-differentiated trace identity and constant-rank equation are real-number hypotheses. No current zero result is formalized and no differentiation/rank argument is supplied. |
| `mixing_quadratic` | E8 R15 coefficient helper only, assuming `cross=0`. Zero Part II Theorem R.5 is not a packaged general probe-mixing formalization. |
| `moving_metric_determinant`, `moving_metric_positive_side`, `moving_metric_indefinite_side` | Part II Theorem R.17: scalar determinant/sign helpers only; no chart, derivative, matrix inertia or null-tangent construction. They do not cover Proposition R.21's proxy determinant. |
| `selfadjoint_point_negative_tangent` | Part I Counterexample 3.7: checks base/tangent/$q=-1$ arithmetic, not the displayed path's idempotency or derivative. |
| `chart_idempotent`, `chart_trace_one` | Part II Lemma R.15: exact chart algebra given nonzero denominator. The box estimate, analyticity, rank/complement and contour theorems are absent. |
| `chart_overlap` | Part II Proposition R.21: generic complex chart-product trace only; no specialized real rational formula, sign, cubic or proxy statement. |
| `overlap_exact` | Part I Theorem 4.3: exact equal-real-trace finite-idempotent identity. |
| `difference_square_limit` | Part I Theorem 4.3: normalized difference-square convergence from entrywise differentiability at zero. |
| `overlap_quadratic_limit` | E8 R8 statement-level limit under local idempotency and constant real trace. |
| `overlap_remainder_bound` | Part I Theorem 4.3: explicit eventual strict quadratic-tolerance form of the little-$o$ remainder. |
| `negative_direction_exceeds_cap`, `local_cap_requires_nonnegative` | E8 R9 statement-level forward implication and cap-necessity converse. |
| `c2_overlap_limit` | Historical C² specialization; differentiability alone is already sufficient above. |

Separately, the R4 module contains `transitionAmplitude_reverse`, `hermitian_round_trip_numerator` and the full `hermitian_round_trip`. The R21 Gram supplement contains the two declarations described above. The R37 production five are the ordinary/forward residual-energy bounds, ordinary/forward Frobenius bounds and exact two-level saturation. The fuller R37 audit adds 15 supporting lemmas; these are not extra paper results.

## 7. R13 component audit and precise remaining gap

Zero Part I **Theorem 1.6**, expanded line 771 / simplified line 284; expanded PDF p.22 / simplified PDF p.10, is the finite full-trace continuation formulation. E8 Theorem 13 additionally treats bounded operators with a finite-rank selected trace and states finite-dimensional full-trace equivalence. Neither full statement should be marked formalized.

| package | declarations | checked content and zero-citation relevance |
|---|---:|---|
| `R13Rank` | 9 | Arbitrary finite continuous idempotent rank/trace continuation; supports the rank/count component of Theorem 1.6. Its global `Continuous P` premise is stronger than Lemma 4.2's continuity at zero, so it does not directly prove that point-continuity lemma. |
| `R13Contour` | 10 | Joint resolvent continuity, second-resolvent estimates, weighted Banach-algebra contour continuity and exact normalized Lipschitz bounds. Does not prove Riesz idempotence. |
| `R13FiniteContour` | 8 | Finite selected-record and full-trace continuity, plus contour rank/trace continuation **conditional on candidate idempotence**. |
| `R13Count` | 4 | $L_1=\operatorname{Tr}(P^2)$, hence $L_1=\operatorname{Tr}P=\operatorname{rank}P$ when idempotence is supplied; conditional constant selected count. |
| `R13Derivative` | 4 | First contour derivative with integrand $RDR$ and composition with a differentiable path. Not higher $C^r$ or analytic inheritance. |
| `R13ScopeControls` | 6 | A resolvent-admissible but non-closed artificial parametrization whose candidate is not idempotent. This demonstrates the missing hypothesis; it is not positive R13 coverage. |

The actual elaborated type of `selected_count_eq_rank_cast_on_Icc` includes `hidem : P * P = P` for every parameter point. The following remain unformalized:

1. candidate idempotence from the actual closed-contour/double-contour Cauchy argument;
2. full $C^r$ and real/complex analytic inheritance;
3. E8's finite selected/full-trace equivalence as a packaged theorem;
4. infinite-dimensional finite-rank selected-trace continuation and its rank/trace estimates;
5. a piecewise-contour finite-sum wrapper and a packaged weighted scalar-record Lipschitz statement matching every manuscript display.

The separate seven-declaration selected-trace regression checks only $H=\operatorname{diag}(0,2)$, $P=\operatorname{diag}(1,0)$ and $R(z)=\operatorname{diag}(z^{-1},(z-2)^{-1})$ in two dimensions. It proves the selected/full distinction and both resolvent identities but supplies none of the missing general continuation arguments.

I added no new Lean proof: a small additional algebra lemma would not materially close these analytic gaps and would risk inflating the count without resolving R13.

## 8. Confirmed minor issue and minimal candidate patch

**J-01 — stale formal-provenance scope wording, minor/editorial.**

- E8 §11, line 573, PDF p.17: `There are two relevant Lean modules.`
- E8 generator line 25: `new_gravity_scope = 'There are two relevant Lean modules. ...'`
- The section also discusses `Paper.Gram`, `GravityRoundTrip`, `R37`/`R37Sharp`, six R13 modules and `SelectedTraceRegression`.
- The prior `reviews/open-parts/m7/open_parts_integration.patch` already contains the intended `relevant` → `inherited` repair, but it is not present in the frozen current E8/generator. This is therefore a failed-to-land or reintroduced wording repair, not a newly invented style preference.

Candidate: `candidate-e8-formal-provenance.patch` changes only:

```diff
-There are two relevant Lean modules.
+There are two inherited Lean modules.
```

and makes the same one-word change to `new_gravity_scope`. The historical `old_gravity_scope` anchor intentionally remains unchanged. `candidate-patch-check.out` verifies the frozen input hashes, exactly one replacement in each file and preservation of the old anchor. The candidate was generated in memory only; the generator and PDF were **not** run. A coordinator accepting the patch must regenerate and rerun the normal identity/build gates.

No zero-citation patch is proposed: its explicit non-Lean status is accurate.

## 9. Comparative recommendation limited to formal evidence

- **For citation-bearing provenance and the strongest existing statement-level Lean evidence:** use current E8, with J-01 corrected. It has five verified E8-scope results and honestly states R13's partial boundary.
- **For the broadest self-contained written derivations:** expanded and simplified remain prose resources, not formal-verification substitutes. Expanded and simplified have identical formal-coverage mappings because their 130 result-label sequences and titles coincide; simplification does not change the Lean status of any body result in this audit.
- **Do not promote either optional zero-citation artifact as Lean-checked, and do not describe E8 as Lean-complete.** Numerical checks, written proofs and Lean declarations are different evidence classes.

## 10. Checks not performed

- The pinned Lean/Mathlib **4.33.0** workflow was not run; all fresh evidence uses local 4.35.0.
- Historical remote CI and the separate 87-theorem neutrino repository were not rebuilt or treated as current evidence.
- The prior optional aggregate `leanchecker Paper` exit-137 attempts were not repeated; smaller relevant fresh modules were checked instead.
- No numerical, observational, physical-model or source-citation verdict is inferred from this Lean audit. Those belong to the other directions.
- PDF text extraction was used only to establish exact page locations, not to make a visual/layout claim. The verified key locations are in `pdf-page-locations.out`.

## Deliverables

- `REPORT.md` — this report.
- `checks.out`, `observed.json`, `logs/` — main fresh gate and exact diagnostics.
- `auxiliary-checks.out`, `auxiliary-observed.json` — original inherited and selected-trace checks.
- `run_lean_audit.py`, `run_auxiliary_audits.py`, `build_coverage_map.py`, `check_candidate_patch.py` — independently runnable scripts.
- `statement-fidelity.out`, `audit/StatementFidelity.lean` — elaborated statement evidence.
- `zero-citation-coverage.csv`, `.json` — exhaustive 130-row map with both source line numbers.
- `e8-stable-crosswalk.csv` — all 38 E8 stable results and zero counterparts.
- `declaration-inventory.csv` — 101 main-gate declarations and axiom sets.
- `coverage-summary.json`, `coverage-by-part.csv`, `coverage-map-check.out` — machine summaries.
- `FAILED-CHECKS.md` plus retained failed logs — unsuccessful checks and resolutions.
- `candidate-e8-formal-provenance.patch`, `candidate-patch-check.out` — minimal optional repair and static verification.
- `pdf-page-locations.out`, `.json` — text-extracted page references.
- `validate_deliverables.py`, `deliverable-checks.out` — final count/hash/file consistency gate.
- `SHA256SUMS`, `sha256-check.out` — 114-entry artifact manifest and successful verification.
