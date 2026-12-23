# Direction I — D93/D94 cross-repair audit

**Scope.** Independent comparison of the frozen expanded and simplified zero-citation manuscripts with current repaired Research Edition 8 (E8), limited to the previously repaired defects and their downstream scope. I inspected every repair row in the unified E8 ledger, checked the actual Markdown and freshly extracted PDF text, and independently derived exact/numerical controls. I did not edit any central source, PDF, Lean file, Git object, or another member's files.

## 1. Outcome

- **One definite, localized defect:** expanded front-summary Theorem 8.3 writes $\dot N=-2\gamma\lVert Qv\rVert^2$ with undefined $\gamma$, although its premise and the complete body proof use $\Gamma(t)$. This is expanded Markdown line 465, expanded PDF page 14, and source fragment `D1-paper-skeleton-paper_part.md` line 451. The simplified front summary omits this statement, and both complete body proofs are correct.
- **Two minor scope-hardening issues, not established false theorems:** both versions say “compatibly scaled contour and branch” without defining E8's transported logarithm, and Proposition R.26A invokes an inverse-based theorem for a newly introduced $K(q)$ family without restating invertibility. Definition R.22 supplies standing invertibility, and “compatible” can charitably mean transported, so these are clarity/proof-scope warnings rather than counterexamples to the printed conclusions. Minimal source patches are supplied.
- **No counterexample-level regression found in the other repaired body claims.** In particular, forward time, arc length, the deep ratio, constant sectional curvature, scalar-versus-entry zero orders, inertia causation, and distinct-eigenvalue scope are sound in the zero-citation versions.
- **Clock/shift requires a quantifier-aware verdict:** the old direct-sum counterexample does *not* falsify zero-citation Proposition 4.12A. That proposition ties the matrix dimension and the phase parameter to the same $d$; the old witness is $6\times6$ with phase parameter $d=3$, so it lies outside the stated premise. Under the actual zero-citation quantifiers, irreducibility is not needed for the asserted formulas. E8's explicit irreducible $d\times d$ wording is harmless and clearer, but its absence here is not a mathematical regression.
- **Most numerical/provenance repairs are omitted, not repeated incorrectly.** N1/N2/N3 protocols and spreads, the nineteen-wall count, Appendix D's eleven-item deposit census, governing-source dates, thin-film identification, citation callouts, and package/creator inventories are absent. Consequently the zero-citation versions cannot replace E8 for those purposes.
- **Recommendation:** retain current E8 as the authoritative repaired, citation-bearing and provenance/numerical record. For zero-citation mathematical reading, the simplified version avoids the expanded-only $\gamma$ typo and has essentially the same body; the expanded version retains fuller architecture and explicit assembly-gap warnings. Neither optional zero-citation artifact supersedes E8, and no blanket error-free or formal/observational grade is implied.

## 2. Frozen identities and structural control

All identities were recomputed locally and matched:

| Artifact | SHA-256 | Pages |
|---|---|---:|
| `single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | — |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 |
| `single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | — |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 |
| `build_single_paper.py` | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` | — |
| current `e8.md` | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | — |
| current E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` | — |
| current E8 PDF | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` | 43 |

Fresh `pdfinfo` and `pdftotext` runs independently produced 103, 91 and 43 page records. These are extraction checks, **not** a claim of rendered-page visual inspection.

From `# Part I` onward, expanded and simplified have exactly **one** non-equal diff hunk: expanded line 983 / simplified line 496 replaces the reference to front Lemma 0.1 with its direct range–kernel argument inside Lemma 4.2. The mathematical content is retained. The suffixes from `## G1.6` and from `# Appendix B` are byte-identical. Thus every body-level verdict below applies to both versions unless explicitly stated otherwise; the expanded-only front architecture accounts for the remaining differences.

## 3. Complete repair map

“OK” means the repaired claim is present and survived this scoped audit. “CLARIFY” means a valid standing reading exists but the local statement should be hardened. “OMITTED” means the old assertion is absent, so no false reintroduction was found; it does not mean the omitted evidence is reproduced.

| E8 issue(s) | Expanded / simplified location | Verdict and independent reason |
|---|---|---|
| M5-01, M5-02, I-05 — corrected Theorem 13, holomorphic domain, rank factor | Definition 1.1: E660 / S173; Definition 1.3: E678–687 / S191–200; Theorem 1.6: E771–802 / S284–315. PDF E20–22 / S8–10. | **OK in the declared finite-matrix scope.** $f$ is holomorphic near $\overline\Omega$; full finite trace is valid; the $n$ estimate is meaningful. E8's infinite-dimensional selected-rank theorem and $\ell^2$ counterexample (E8 lines 251–285, PDF 8) are not carried over. Zero-citation Gap 5 correctly refuses to smuggle in infinite trace-class calculus. |
| M1 — $m\ne n$ | Standing hypotheses R.2: E1118–1124 / S631–637. PDF E30 / S18. | **OK.** The zero-citation statement requires two distinct simple eigenvalues and explicitly sets $\Delta=\lambda_m-\lambda_n\ne0$. It does not repeat unrestricted Proposition 4. The equal-index $H=\operatorname{diag}(1,3),V=I$ denominator-zero control remains outside scope. |
| M7-I1, M7-I2 — arc-length factor and absolute value | Front Theorem 6.3: E327–336; body Lemma 4.3–Corollary 4.4.1: E2418–2457 / S1931–1970. PDF E11,55 / S43. | **OK.** The factor $\sqrt c/(m+1)$ and `(1+o(1))` are printed. The body assumes nonnegative $\lambda$; the front one-sided formula uses $\sqrt{|\lambda|}$. Exact control $\lambda=2t^2$ gives $L(d)=d^2/\sqrt2$, not literal ratio-one $d^2$. A one-sided linear zero gives $2d^{3/2}/3$. |
| M12-01 — forward time | Front Theorem 8.3: E458–474; Definition 8.12–Theorem 8.13: E3540–3608 / S3053–3121. PDF E14,77–80 / S65–68. | **OK in the body.** A forward interval, nonnegative scalar damping and unit initial norm are explicit, as is the norm-loss integration. Exact $H=\sigma_x,\Gamma=2$ control at $t=-1/2$ gives $N=e/2$ and inequality ratio $e/(4-e)=2.120810868422792\ldots$, so all-time wording would fail. Expanded front line 465 has the separate $\gamma$ typo reported above. |
| L-01 — stale Lean provenance | Status lines E5 / S5; scope E652 / S165. | **OK/OMITTED.** Both call themselves mathematical manuscripts, not Lean formalizations. No stale `Gravity.lean` header or inflated coverage claim is imported. |
| I-M9-01 — deep ratio versus exact equality | Theorem G1.8–Corollary G1.9: E4592–4635 / S4105–4148; finite-mode warning E4714–4739 / S4227–4252. PDF E96–100 / S84–88. | **OK.** The general relation is $v^4/(GMa_0)\to1$; exact equality is reserved for the separately imposed exact deep law. Exact witness $f=(a/a_0)(1+a/a_0)$ gives ratio $1/(1+x)$, hence $100/101\ne1$ at $x=1/100$, but limit 1. |
| I-M9-02 — constant sectional curvature | Definition G0.6–Example G0.1: E4016–4104 / S3529–3617. PDF E86 / S74. | **OK.** The sectional hypothesis and product counterexample are explicit. The listed eigenvalues give linear coefficient 18 and quadratic coefficient 33 at scalar $R=6$, versus $51/2$ for the constant-sectional formula. Cubic coefficient $157/432$ also checked exactly. |
| I-01 — irreducible clock/shift and normalization | Proposition 4.12A: E2699–2708 / S2212–2221; front E354. PDF E60 / S48. | **OK under the printed quantifiers.** $U,V$ are on a $d$-dimensional space and the relation uses the same $d$. Algebra gives $R=e^{2\pi i/d}I_d$, so $w=1$ and $\lVert R-I\rVert_F^2/d=4\sin^2(\pi/d)$. The old relation-only direct-sum witness has dimension $2d$, not $d$. The general E8 $\delta_n+b^2\le4$ paragraph is omitted rather than misnormalized. |
| I-02 / M2-I2 — inertia causation | Counterexample 3.7: E953–965 / S466–478. PDF E27–28 / S14–16. | **OK.** An actual idempotent path through self-adjoint $P_0=\operatorname{diag}(1,0)$ has tangent $D=[[0,1],[-1,0]]$ and $q(D)=-1$. Exact symbolic checks confirm idempotence, tangent equation and sign. No sole-cause attribution appears. |
| I-03 — Appendix D universal exponent rule | E2418–2465 / S1931–1978; entry control E2416 / S1929. PDF E54–55 / S42–43. | **OK/OMITTED.** Higher even orders, flat zeros and one-sided behavior are explicit; no universal Hermitian/gain–loss dichotomy is stated. Historical clock-fit tables and “only externally testable” language are absent. |
| I-04 / I-M10-01 — transported logarithm | Proposition R.26A: E1822–1834 / S1335–1347. PDF E43 / S31. Front summaries E112 and E259. | **CLARIFY.** “Compatibly scaled ... branch” does not define $\ell_\alpha(z)=\ell(z/\alpha)+\log\alpha$. An independently shifted admissible branch changes the asserted residual by $2\pi i k$; fresh 16,384-node quadrature for $K=\operatorname{diag}(2,3),\alpha=2,k=1$ gave residual $2\pi i$ with error $2.22\times10^{-16}$. Under the transported reading the formula passes exactly/numerically. E8 lines 841–861 (PDF 26) is the precise model. |
| I-05 | See M5 row. | **OK in finite scope; infinite repair omitted.** No ambient infinite-dimensional $n$ is used. |
| I-07 — nineteen wall-bearing among twenty | No occurrence in either manuscript. | **OMITTED.** Neither the misleading “nineteen seeded instances” nor the repaired wall-bearing count is present. No numerical wall-population claim can be inferred here. |
| I2 — curated Appendix C/D restoration | No `22088625`, Agmon, D3 census or eleven-item appendix occurs. | **OMITTED.** The zero-citation paper does not claim to be that curated deposit census. D3 Proposition 9/17 material is not represented as restored. E8 Appendix D (PDF 39–41) remains necessary for this record. |
| I5, I6 — governing versions and dated rerun attribution | No governing companion table, October table, or current-filament/source assertion occurs. | **OMITTED.** No stale dated provenance was found. This is a reduction in scope, not verification of E8's citations. |
| I7, I10 — thin-film identity and bibliography callouts | No VOTKP or bibliography occurs. | **OMITTED by zero-citation design.** No unidentified source or unused-reference claim is repeated. E8 remains the citation-bearing source. |
| M6-01 / N1 — seeded wall and targeted excess | Expanded Gap 4 line 638; simplified omits even that threshold warning. | **OMITTED with an explicit guard.** Seed `20260820`, Gram matrices, draw order, targeted excess and spreads are absent. Expanded mentions $\kappa_*=0.6271277514757786$ only to say **do not promote** it without matrices/raw data and deterministic algorithms. |
| M2-I1 — operating points and relative zero threshold | Exact inertia theory E881–965 / S394–478; no historical triples. | **OMITTED.** The numerical operating points and threshold are not supplied, but the actual negative-tangent counterexample prevents the old causal overreading. |
| N2 — source/probe floating floors | No `7.6473` or `1.0614` values or October protocol. | **OMITTED.** No fresh-reproduction attribution is made for those decimals. |
| N3 — implementation-sensitive wall spread | No `1.2094458768`, `1.7394995444`, C1–C3 protocol, or alternative spread claim. | **OMITTED.** There is no retained mismatch to hide and no independent spread reproduction claimed. |
| I-06 — scalar versus entry zero orders | E2352–2416 / S1865–1929. PDF E54 / S42. | **OK.** $\Sigma=[[t^2,t^3],[t^3,2t^4]]$ has $\det\Sigma=t^6$, nonnegative diagonal entries, off-diagonal order 3, and eigenvalue orders 2 and 4. The text correctly restricts even order to nonnegative scalars/eigenvalues. |
| I-M10-02 — inverse scope | Definition R.22: E1675 / S1188; Proposition R.26A: E1822–1834 / S1335–1347. PDF E43 / S31. | **CLARIFY.** Definition R.22 makes invertibility a standing premise, so the section reading is valid. R.26A then introduces $K(q)=\lambda P+\mu Q$ and its proof directly scales $K^{-1}$ without restating it. A singular $\mu=0$ control still has a selected resolvent/log record but no $K^{-1}$, showing why the inverse-based proof should name its premise. This is not a counterexample to the scale identity under the standing hypotheses. |
| I8 — creator inventory | No 29/60/119 or 43-latest inventory. | **OMITTED.** No reconciliation claim is made. |
| I9 — private corpus versus source ZIP | No private-corpus or nine-entry ZIP claim. | **OMITTED.** Appendix B concerns only the zero-citation verification suite; it does not describe E8's package. |

## 4. Derivations behind the findings

### 4.1 Why the branch wording matters

For a rank-$k$ selected cluster, replacing the transported logarithm by another admissible logarithm $\ell_\alpha+2\pi i$ changes the scaled record by

$$
\frac1{2\pi i}\oint_{\alpha C}2\pi i\,\operatorname{Tr}(zI-\alpha K)^{-1}\,dz
=2\pi i\,\operatorname{Tr}P_{\alpha C}(\alpha K)=2\pi i k.
$$

Thus “choose a compatible branch” must mean the transported branch, not an arbitrary new branch. The independent quadrature used $C:2+\tfrac14e^{i\theta}$, $\alpha C:4+\tfrac12e^{i\theta}$, $K=\operatorname{diag}(2,3)$, and principal logarithms on the corresponding right-half-plane neighborhoods. The transported identity had zero observed residual at the printed precision; the independently shifted branch had residual $2\pi i$.

### 4.2 Why the clock/shift verdict is not a keyword regression

Let $\omega=e^{2\pi i/d}$. The old relation-only reading permits $U_2=U\oplus U$, $V_2=V\oplus V$ on $\mathbb C^{2d}$, with $UV=\omega VU$. For $d=3$ and two copies, exact arithmetic gives $R=\omega I_6$, $w=2$, $\lVert R-I\rVert_F^2/d=6$, and $b^2=1$, hence the legacy bound sum is 7. However, zero-citation Proposition 4.12A begins with unitaries **on a $d$-dimensional space** and uses that same $d$ in $\omega$. The witness has dimension 6 but $d=3$, so it is excluded. With dimension equal to the phase parameter, $UVU^\dagger V^\dagger=\omega I_d$ follows directly, without an irreducibility assumption.

### 4.3 Why forward time is essential

For $H=\sigma_x$, $P=\operatorname{diag}(1,0)$, $\Gamma=2$, and $v(0)=(1,0)^T$, the generator is $-I+N$ with $N^2=0$. Hence

$$
v(t)=e^{-t}(I+tN)v(0),\qquad
A=e^{-2t}(1+t)^2,\qquad
N=e^{-2t}(1+2t+2t^2).
$$

At $t=-1/2$, $A=e/4$, $N=e/2>1$, $\dot A=e/2$, and

$$
\frac{\dot A^2}{4A(1-A)}=\frac e{4-e}>1.
$$

The complete body avoids this by explicitly assuming forward time. The expanded summary's $\gamma$ typo does not alter that proof, but should still be corrected.

## 5. Minimal candidate patches

[candidate-changes.diff](candidate-changes.diff) contains only four source-line replacements:

1. **Required typo fix:** `D1-paper-skeleton-paper_part.md` line 451, $\gamma\mapsto\Gamma(t)$ in $\dot N$.
2. **Recommended scope synchronization:** two expanded front-summary occurrences use the transported branch; the source-response summary says “for invertible $K$” before the derivative scaling claim.
3. **Recommended body synchronization:** `integration-supplements.md` line 24 defines $\ell_\alpha(z)=\ell(z/\alpha)+\log\alpha$ on $\alpha U_C$, rejects an independently chosen branch, and restates Definition R.22 invertibility for R.26A's response assertion.

All four preimages occurred exactly once. `patch --dry-run` and actual application to a synthetic fixture in my own scratch directory passed; five post-patch content assertions passed. The fixture was deleted. **No candidate rebuild was run**, so these are not promoted artifacts or new frozen identities. Current E8 needs no patch from this scoped audit.

## 6. Checks and failed-check record

Reproduce from this directory:

```bash
bash run_checks.sh > checks.out 2>&1
python3 validate_candidate_patches.py > candidate-changes.diff 2> candidate-validation.out
```

Final combined results:

- **58 source/identity/PDF/structure checks passed**;
- **38 independent computed exact/numerical mathematical controls passed**, plus **4 separately labelled exact derivations**;
- **5 overbroad claims intentionally tested and correctly refuted** (equal indices, literal arc ratio, all-time norm bound, relation-only clock formula, independent log branch);
- audit findings: **1 definite defect, 2 clarification warnings, 11 explicit omission classes**;
- **4 candidate preimages**, patch dry-run/application, and **5 post-patch content assertions** passed.

The frozen targets were declared before observations: exact zero residuals for algebra; $5\times10^{-12}$ for 16,384-node contour quadrature; $10^{-14}$ against the exact backward ratio $e/(4-e)$. The independent contour residual and exact counterexample values are in [checks.out](checks.out).

Three harness failures were retained rather than erased:

| Log | Failure and disposition |
|---|---|
| [checks.failed-01-decimal-target.out](checks.failed-01-decimal-target.out) | Typed an over-precise decimal for the backward ratio, differing from the exact value by about $5.66\times10^{-12}$. Replaced the decimal with evaluation of the already-declared exact target $e/(4-e)$; the manuscript was not implicated. |
| [checks.failed-02-matrix-comparison.out](checks.failed-02-matrix-comparison.out) | Harness compared a zero SymPy matrix with scalar zero. Corrected matrix-zero handling. |
| [checks.failed-03-contour-normalization.out](checks.failed-03-contour-normalization.out) | Initial quadrature omitted the $2\pi$ from $d\theta=2\pi/N$. Corrected normalization and reran; both transported and shifted-branch outcomes then matched their frozen targets. |

These failures are harness corrections, not additional manuscript defects. No original author scientific script was run.

## 7. Use-specific recommendation and limits

- **Authoritative repaired record / citations / numerical provenance / Appendix D:** current E8 is preferable. It alone carries the explicit infinite-dimensional selected-trace repair, transported-log statement, clock/shift normalization paragraph, N1/N2/N3 protocols, dated sources and curated deposit appendix.
- **Zero-citation detailed study:** expanded has fuller architecture and candid Gap 1–6 warnings, but should receive the one typo fix and the two scope clarifications before being described as cross-repair-synchronized. Its own Gap 1 and Gap 2 say some proof expansions and global renumbering remain; this audit did not remove those disclosures.
- **Zero-citation reading/navigation:** simplified is preferable on this repair axis because it avoids the expanded-only summary typo while retaining the same body mathematics except for the single inlined proof. It also omits some expanded warnings and architecture, so it is not the better provenance record.

Not done in this direction: full deterministic manuscript builds, Lean compilation/coverage analysis, rendered-page visual inspection, external citation verification, or reproduction of omitted historical N1–N4/raw Appendix D experiments. This was a complete ledger-row cross-repair review, not a new proof audit of every section. The actual uncovered status of those tasks remains with their dedicated swarm directions and coordinator.
