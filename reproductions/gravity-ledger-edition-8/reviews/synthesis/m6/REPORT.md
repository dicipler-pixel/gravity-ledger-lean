# Direction P — comparative synthesis and validator

Review: `smxz9bl8j`, member `m6`. Scope is the report schema, evidence-consistency checks, recommendation rubric, and artifact validator. No central source, manuscript, PDF, Lean file, Git object, or other member's file was changed.

## 1. Outcome

- An independent read-only validator passed **111/111** artifact checks on 26 current inputs. It verifies SHA-256, bytes, LF-line counts, PDF pages, both zero-citation manifests and their sources, and fresh PDF-text extraction. It is not a build, mathematical, Lean, or visual certificate.
- The frozen Markdown/PDF/generator identities in the task all match. The current E8 PDF independently measures **43 pages**, 779,347 bytes, SHA-256 `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30`.
- Both zero-citation manifests name the same eight D-source hashes and integration-supplement hash. This proves a common source pipeline, not substantive simplification parity; B's dependency audit is the controlling evidence for the latter.
- Fresh `pdftotext -layout` output is byte-identical to all three stored text extracts. Text identity alone does not establish rendered-page quality; M/N supply the actual all-page raster evidence.
- All **16 A–P report entries and 33 normalized findings** are represented in `findings.json`. All 15 external directions A–O are judge-accepted; P is necessarily pending self-review. The separate `--accepted` gate exposes this rather than equating submission with acceptance.
- **P-001 (editorial):** the old unified E8 review has three stale current-status Lean counts at lines 115, 162, and 208. Its table and final closeout correctly credit five statement-level results. A three-line candidate patch passes on an isolated copy; no central file was patched.
- Direction A establishes that the nine-member E8 ZIP omits generator-required `.scratch/e8/e7_figs.md`, and that no zero-citation PDF recipe was checked into the primary records. Later M/N independently recovered an 11 pt Pandoc/XeLaTeX recipe with page-identical, text-identical and zero-RGB-pixel rebuilds. Thus visual PDF reproduction is now available, but the recipe remains outside the primary package and binary PDF determinism is not claimed.

The central `results/gravity-synthesis/REPORT.md` was absent when checked. This report does not create it.

## 2. Exact principal identities

All paths below are relative to the project root. `Lines` is the LF-byte count used by the generators. Supporting extracts, manifests, HTML, ZIP, and old-status input identities are frozen in `artifact_identities.json`.

| Artifact | Path | Bytes | Lines/pages | SHA-256 |
|---|---|---:|---:|---|
| Expanded Markdown | `results/zero-citation/single-paper-expanded.md` | 237359 | 4855 lines | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| Expanded PDF | `results/zero-citation/single-paper-expanded.pdf` | 459565 | 103 pages | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| Simplified Markdown | `results/zero-citation/single-paper.md` | 205414 | 4368 lines | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| Simplified PDF | `results/zero-citation/single-paper.pdf` | 407583 | 91 pages | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| Zero-citation generator | `results/zero-citation/build_single_paper.py` | 20757 | 399 lines | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| Current E8 Markdown | `results/edition8/e8.md` | 167340 | 1316 lines | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| E8 generator | `results/edition8/build_edition8.py` | 80752 | 542 lines | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |
| Current E8 PDF | `results/edition8/Gravity_Paper_Edition_8.pdf` | 779347 | 43 pages | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` |
| Old unified E8 review | `reproductions/gravity-ledger-edition-8/REPORT.md` | 62008 | 413 lines | `dab8fcc8977bbe77ce849eb8a0ba72354e5028fdd2441b734d2bc72c5f62f71f` |

Local `lean --version` reports 4.35.0; `lean-toolchain` pins `leanprover/lean4:v4.33.0`. These are distinct environments and must not be merged in the final evidence table.

## 3. Confirmed consistency defect and minimal candidate

**P-001 — minor editorial consistency defect in the old unified review, not in the E8 theorem statements.**

At `reproductions/gravity-ledger-edition-8/REPORT.md`:

1. Line 115 says the three credited statement-level results are R8/R9/R21, while the updated table at lines 122, 126, 127, 139, and 156 marks R4/R8/R9/R21/R37 proved.
2. Line 162 again says “three credited results.”
3. Line 208 says “three formal results.”

The targeted original check has **5/8 passes and exactly these three failures**. The summary, $33/38$ unformalized boundary, R13-partial status, and local-4.35.0 versus pinned-4.33.0 statement pass unchanged. `candidate-e8-review-consistency.patch` changes only those three sentences. It dry-runs against the exact old review, applies to an isolated copy, and yields **8/8** targeted passes. This does **not** alter the manuscripts, the $5/38$ coverage count, or R13's partial status.

## 4. Cross-direction synthesis

### Structure and simplification

B's accepted map is decisive: both bodies contain 4,200 lines from Part I onward, with only expanded line 983 versus simplified line 496 changed from a front Lemma-0.1 reference to the same direct range–kernel argument. The other 4,199 body lines, 173 declarations and 546 displays align; all 141 simplified prose equation-tag occurrences and named references resolve. Part 0 loses 487 lines. **Simplified preserves all cited downstream proofs but is not strictly duplicate-only.** It loses the full relative-entropy equality characterization (B-001), explicit repeated-copy identities (B-002), and an applicable proof-completion disclosure (L-001). C-002 further shows that the appendix's unqualified selected-record direct-sum language needs full-spectrum or compatible selections.

### Unique mathematical findings requiring coordinated repair

The following are deduplicated across reports; “candidate” never means centrally applied.

| Finding | Affected frozen text | Exact issue and minimal disposition |
|---|---|---|
| G-001 | Expanded and simplified, Parts VI–VII | Definition G0.5 admits $\ell=\operatorname{Log}z+2\pi i$, yielding $Z_C(I_{11})=22\pi i$ and a $-2\pi i$ constant in one-sector G0.15. Require analytic-at-1 branches with $\log1=0$ and use the same branch in the full-contour comparison. |
| F-001 | Both, Example 8.19 | $Qu=0$ makes the printed path fail the ODE with residual norm squared 4. Change only $Qu$ to $QHu$; the true trajectory and all intended scalar values are restored. |
| L-005 | Both, Proposition R.31 | Empty admissible selection gives $P_C=Z_C=0$ and empty sum 0, contradicting strict $>0$. Require $J$ nonempty; the trace equality survives. D independently added the same control after judge correction. |
| E-001 | Both, Corollary 4.4.1 | Pointwise finite-order asymptotics do not make $\sqrt\lambda$ measurable/integrable. A dyadic nonmeasurable construction makes the integral undefined. Add one-sided local Lebesgue integrability; exponent and later algebra are unchanged. |
| O-001 / C-001 | Expanded only, Theorem 6.3 summary | With no order domain, $n=-4$ gives $L(d)=\int_0^d\tau^{-2}d\tau=+\infty$. E separately shows that positivity alone does not ensure integrability. Use E's combined D1 candidate requiring $n>0$ **and** one-sided local Lebesgue integrability; simplified omits the summary and the detailed body has a separate E-001 patch. |
| B-001 | Simplified only | Expanded alone proves $D(\rho\Vert\sigma)=0\iff\rho=\sigma$. Restore the termwise/basis equality proof for full content parity; downstream no-go needs only nonnegativity/stationarity and is intact. |
| C-002 + B-002 | Both Appendix A.4; simplified signpost | Independent selections can give $N_1+N_2=2$, $Z_1+Z_2=\log3$ but direct-sum selection $N=1$, $Z=\log4$. Qualify by full-spectrum/union-compatible selections, restore the general full-spectrum display if desired, and make the simplified pointer match the final restored scope. |
| L-001 | Simplified only | The shorter disposition removes expanded's residual proof-completion warning while keeping the same dependencies. Restore an honest mathematical-library note or close/delimit those dependencies before claiming strict self-containment. |

Lower-severity but real repairs are F-002 (expanded-only $\gamma\mapsto\Gamma$, independently found by F/I/O), I-001 (transported-log and inverse scope, independently H/I/L), L-002/L-003 (Jordan/analytic/contour library dependencies), O-003 (manuscript non-derivation rather than metalogical independence), C-003/O-004 (expanded roadmap/status), H-002–H-004 (recaps/register/evidence labels), J-001 (E8 “two relevant”→“two inherited” modules), A-001/P-001 (old-review navigation/counts), and M-001/M-002 (margin overflows). A-002/A-003/A-004, H-005, I-002 and K-002 are package, historical-evidence, numerical-protocol or coverage limitations rather than new theorem counterexamples.

### What survived independent review

- C found the guarded Part I operator/Riesz/tangent/inertia/overlap body sound; D found no other substantive Part II defect after incorporating the R.31 empty-selection correction; E's regional/offset/entropy deductions otherwise survived 3,088/3,088 assertions.
- F's cut/link/forward-time/equality/saturation core is valid; G's remaining sector-coefficient and conditional-screen calculations passed independent tensor, symbolic, quadrature and root checks; O found no new counterexample to the guarded shared main-body theorems.
- L verifies genuine zero literature constructs in Markdown, generator inputs and PDF text/actions. This does not establish bibliographic novelty or strict logical self-containment; conditional physical premises remain explicit and separate from mathematical-library dependencies.
- J confirms E8 $5/38$ statement-level coverage (R4/R8/R9/R21/R37), R13 partial, 14 local 4.35.0 compilations, 13 checker passes and only standard axioms. Its separate 130-label zero-citation map has 28 positive links, only Proposition 8.15 fully packaged at zero scope, and 102 labels without a positive link; this is not $5/130$.
- K reproduces S8/D8 and its independent 79/79 suite, retaining F05 and all intentional failures. The fixed-base inventory remains 23/24 and the historical principal total 152/153; missing raw scientific protocols remain missing.
- M/N rendered every expanded and simplified page. The only identified margin defects are expanded p19 and shared expanded-p103/simplified-p91, with no physical clipping. Their recovered 11 pt recipe gives exact text/raster reproduction, not stable binary PDF hashes or accessibility certification.

### Repair integration constraints

Do not stack overlapping candidate patches blindly. D1 is touched by exponent, damping, logical-separation, roadmap/status, transported-branch, register and layout repairs; shared body supplements touch several more. For the expanded exponent summary, use E's combined $n>0$-plus-integrability candidate rather than O/C's positivity-only hunk. B's direct-sum restoration must include C's selection guard. M and N offer alternative working layout patches; choose one coherent source variant. L's determinant proof must include the separate nonempty-$J$ clause. After coordinator selection, regenerate both modes and PDFs, update manifests and hashes, rerun numerical/Lean/citation/navigation/all-page gates, and inspect every changed page. All normalized `resolved-by-candidate` statuses remain **unapplied candidates** in this swarm record.

The resulting choice is not “E8 or a repaired zero-citation replacement.” Use **current E8 for citation-bearing research, numerical/provenance and formal evidence**. Use **expanded for maximum optional mathematical content and assembly/audit archaeology**, with its expanded-only and shared defects disclosed. Use **simplified for shorter reading only with B/L's content/disclosure losses understood and the shared repairs applied or clearly retained as errata**. As frozen, neither zero-citation version is strictly self-contained or error-free; simplified avoids several expanded-only defects but is not full expanded parity.

## 5. Required coordinator report schema

The final coordinator report should contain the following sections in this order, with exact artifact hashes on every finding rather than an undated “current” label.

1. **Scope and verdict boundaries.** Name all three manuscripts, the old supporting audits, Kimi-only review, and what was not checked. Separate written mathematics, conditional physics, formal coverage, numerical agreement, and presentation.
2. **Current identity table.** Include Markdown, PDFs, both generators, manifests/extracts actually used, bytes/lines/pages, and SHA-256. State whether the central synthesis existed at run time.
3. **A–P coverage matrix.** One row per direction: member, report path, checks path, status, exact covered sections/pages/modules/scripts, and exact uncovered checks. A submitted report is not automatically a passed check.
4. **Inventory and structural map.** Map expanded ↔ simplified ↔ E8 sections, statements, equations, premises, counterexamples, appendices, and PDF pages. Identify source copies and old-audit target hashes.
5. **Simplification delta and dependency verdict.** List every removal/change. Classify it as duplicate/front proof, navigation, notation, substantive removal, or unresolved. For each substantive dependency, cite the downstream consumer and direction B's evidence.
6. **Mathematical/source-fidelity audit.** Organize Parts 0–V, operational appendices, and adversarial findings by stable result ID. Include derivations/counterexamples, exact locations, severity, affected versions, and minimal candidate patches.
7. **D93/D94 regression matrix.** One row per repaired defect, including Theorem 13, arc length, forward time, $m\ne n$, constant sectional curvature, clock/shift, transported log/inverse scope, scalar-versus-entry zero orders, deep ratio, inertia causation, N1/N2/N3, and Appendix D. Mark expanded/simplified/E8 independently; “not present” is not “regressed.”
8. **Self-containment and premise ledger.** Separate zero literature callouts and hidden citation machinery from unproved mathematical library assumptions and imported conditional physics. Do not equate zero citations with bibliographic provenance or logical self-containment.
9. **Fresh execution evidence.** Give commands, environment, frozen targets/tolerances, exact pass/fail counts, and logs for isolated builds, numerical scripts, and Lean modules. Preserve intentional failures and failed negative controls. Keep Markdown rebuild, PDF rebuild, ZIP-alone rebuild, and pinned-toolchain reproduction as different claims.
10. **Formal coverage.** State exactly $5/38$ statement-level E8 results (R4/R8/R9/R21/R37), R13 partial components only, and $33/38$ without statement-level proofs. Distinguish 38 production declarations from 38 paper results. Give the separate 130-label zero-citation map with exact statement-level/partial/helper/none statuses; do not transfer E8 coverage automatically to either zero-citation version or count a scope-control as a positive theorem proof.
11. **PDF review.** List pages rendered and actually inspected, sampling and flagged-page coverage, fonts/margins/clipping/equations/tables/TOC/navigation, and image/log evidence for expanded and simplified separately. Fresh text extraction is only auxiliary evidence.
12. **Consolidated findings and repairs.** Deduplicate by stable finding ID; record target hashes, locations, severity, status, evidence, candidate patch, downstream impact, and remaining disagreement. Historical old-audit status must not silently become current status.
13. **Purpose-specific recommendations.** Apply the rubric below and state conditions that would change each recommendation. Do not promote optional zero-citation artifacts.
14. **Remaining limitations and nonclaims.** Include missing raw data/protocols, numerical mismatches, source-access gaps, unrun pinned Lean 4.33.0, incomplete visual or mathematical coverage, conditional models, and package-recipe limits. No blanket error-free, Lean-complete, observational, or institutional-grade claim.
15. **Artifact and command index.** Link every accepted report, exact `checks.out`, runnable script/data/patch, and final identity manifest. Record central-source immutability or any coordinator-applied patch separately.

## 6. Validator and consistency rules

`findings.schema.json` defines normalized direction reports and findings. `findings.json` is the live normalized evidence set; `validate_findings.py` checks it. The rules are:

- Every direction A–P has at most one report entry. `--complete` requires all 16 submitted entries and existing report/check files whose current SHA-256 values match the normalized entry; partial reports must name uncovered work. P's own `checks.out` is the sole self-reference exception: its final hash is recorded separately in `checks.sha256` after the run rather than required during the partially written log. `review_state` independently records pending/accepted/rejected, and `--accepted` additionally requires judge acceptance in every direction.
- Every finding has a unique direction-prefixed ID, member, severity, kind, status, claim, limitations, at least one exact location, and at least one evidence record. `related` links independent reports of one defect; `supersedes` is reserved for actual replacement findings and is cycle-checked.
- Every target and candidate-patch target carries a full SHA-256 from `artifact_identities.json`; stale or unknown IDs fail. Location line/page bounds and local evidence paths are checked.
- Candidate patches must remain in their contributing member's swarm directory (`contributed_by`, defaulting to the finding member), which permits an explicitly attributed coordinated repair without copying files. Candidate-resolved status requires a patch. Superseded IDs must exist and may not form cycles.
- Schema consistency does not prove the claim. A mathematical finding still needs a derivation/counterexample; numerical claims need targets/tolerances and fresh runs; Lean claims need compilation and standard-axiom evidence; visual claims need rendered-page inspection.
- `validate_artifacts.py` checks only identity/manifest/text invariants. `check_review_consistency.py` checks only the targeted E8-review status wording. Neither supplies the missing A–O scientific verdicts.

## 7. Recommendation rubric

### Hard gates

Do not average away a hard-gate failure.

1. **Identity gate:** the recommendation must name the exact hashes reviewed. A finding against another hash is historical until rechecked.
2. **Correctness gate:** an unresolved fatal/major defect affecting the intended use prevents an unqualified recommendation. Minor/editorial defects and limitations must be disclosed, not converted into mathematical failures automatically.
3. **Structural gate:** simplified may be preferred over expanded for reading only if direction B shows that no substantive proof, definition, premise, counterexample, or downstream equation was lost.
4. **Evidence gate:** numerical, Lean, and visual labels require their own fresh evidence. Deterministic Markdown output does not imply PDF, package, proof, or observational validity.
5. **Scope gate:** conditional physical models remain conditional. Zero citations does not imply source provenance, and citation-bearing does not imply that every external statement was obtained or verified.

For optional scoring within one purpose, use 0 = contradicted/failed, 1 = materially incomplete, 2 = adequate written evidence, 3 = independently checked at the stated scope, and N/A = not relevant. Record evidence for each score; never combine N/A as zero or compare a total across different purposes.

### Purpose table

| Purpose | Evidence-weighted choice | Conditions and required caveat |
|---|---|---|
| Citation-bearing research reading, external source audit, or scholarly reference | **Current repaired E8** | It is the citation-bearing repaired edition. Retain the $5/38$/R13-partial and conditional-physics limits. Its current ZIP alone is not generator-self-contained unless the exact missing Edition 7 export is supplied; direction A's one-file candidate must be reviewed before any package repair. |
| Full internal proof audit and dependency tracing | **Expanded, with errata** | It alone retains the full relative-entropy equality proof, repeated-copy display, detailed roadmap and Gap disclosures, but needs O-001/F-002/C-003/O-004 as well as shared G/F/L/E repairs. “Zero citation” is not logical self-containment or bibliographic provenance; do not promote it to the canonical research edition. |
| Streamlined sequential reading | **Simplified only with qualifications or after local repairs** | It avoids the expanded-only exponent/gamma/roadmap defects and N finds cleaner navigation, but B-001/B-002/L-001 are genuine content/disclosure losses and shared G/F/L/E defects remain. It is not strict expanded parity; use expanded when maximum content matters more than brevity. |
| Formal theorem verification | **None as a complete manuscript** | Use claim-specific maps, not manuscript-wide inheritance. E8 has five statement-level paper results and R13 partial. Direction J's accepted fresh map inventories 130 zero-citation result-like labels in each version: Proposition 8.15 is statement-level at its zero-citation scope, Theorem 8.13 is strong partial, Theorem 4.3 is partial, and R13 remains partial; most labels have no project-specific declaration. Local 4.35.0 evidence is not a pinned 4.33.0 rerun. |
| Numerical reproduction | **Choose by exact scripts/data, not manuscript length** | Preserve F05/152–153 historical scope and all intentional failures where applicable. Require fresh K evidence for zero-citation claims and A's build/package distinctions. No raw-data or observational claim follows. |
| Standalone source/archive reproduction | **Use explicit bundles and recipes; no single self-contained winner** | E8 Markdown regenerates deterministically with its external base export, but the current ZIP alone fails without that file. Zero-citation Markdown regenerates exactly, and M/N now supply a verified visual PDF recipe, but that recipe and the S8/D8 verification bundle are not in the primary manifests. Binary PDF determinism and E8 HTML/PDF recipes remain unestablished. |
| Observational, unified-field-equation, or institutional-grade endorsement | **None** | The available artifacts and checks do not establish these claims. |

Accordingly, a concise final recommendation should be **E8 for citation-bearing research use; expanded for maximum optional content/audit history with errata; simplified for shorter reading only with its content/disclosure omissions and shared errata explicit**. It should never be a blanket statement that one version is mathematically, visually, or formally complete.

## 8. Files and current limits

- `artifact_identities.json`: exact current principal/supporting identities and PDF/manifest pairings.
- `validate_artifacts.py`: read-only 111-check validator.
- `findings.schema.json`, `findings.json`, `validate_findings.py`: normalized synthesis interface and consistency gate.
- `check_review_consistency.py`, `candidate-e8-review-consistency.patch`: P-001 reproduction and isolated minimal candidate.
- `run_checks.sh`, `checks.out`, `checks.sha256`: complete command log, including expected failures and the original open editorial defect, plus the final self-log identity.

Direction P has not independently rerun every manuscript build or numerical suite, compiled Lean, rendered every page, or re-proved every section; those are A–O's accepted or pending records, normalized here rather than falsely claimed as P's own executions. `findings.json` contains all 16 report entries and 33 findings with exact evidence hashes. The completeness gate checks submission/coverage; the separate acceptance gate records judge verdicts at run time. No central synthesis file was written.
