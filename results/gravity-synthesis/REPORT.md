# Comparative review: zero-citation expanded/simplified versus Research Edition 8

**Status:** all 16 directions of swarm `smxz9bl8j` were independently judged and accepted, and the swarm ended solved. The coordinated repairs are applied and rebuilt. Final zero-citation referee, numerical, citation, structural, and all-page checks pass; E8 passes 191/191 closeout checks and the 38-declaration production Lean gate. E8 statement-level coverage remains **5/38 with R13 partial**. The optional zero-citation manuscripts remain local study artifacts, not replacements for the citation-bearing paper. No commit, push, merge, deposit, or PR change was made.

## 1. Scope and verdict boundaries

This review compares three exact inputs:

1. the fully expanded zero-citation manuscript;
2. the simplified zero-citation manuscript;
3. the fully repaired, citation-bearing Research Edition 8 (E8).

It covers source identity, generator architecture, expanded/simplified structural completeness, written proofs in Parts 0–VII, D93/D94 repair propagation, citation/self-containment, operational and premise ledgers, numerical reproduction, Lean statement coverage, both frozen PDFs, and the final repaired PDFs.

The controlling user requirement is that full mathematical derivations should be shown **with citations retained**. E8 therefore remains the primary research record. The zero-citation editions are optional local artifacts. Neither they nor this report is promoted into a deposit, a new primary manuscript, an observational validation, or a complete formalization.

Not covered as completed evidence: bibliographic novelty, a fresh verification of every external citation, the missing raw scientific protocols, the approximately-120-point rotation grid, the 0.87 trajectory census, raw GR trajectories/restart arrays, or the separate 87-theorem repository. Local Lean/Mathlib 4.35.0 is not the project-pinned 4.33.0 workflow.

## 2. Exact identities

### 2.1 Frozen review inputs

| Artifact | Bytes / structure | SHA-256 |
|---|---:|---|
| Expanded Markdown | 237,359 B; 4,855 lines | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| Expanded PDF | 459,565 B; 103 pp | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| Simplified Markdown | 205,414 B; 4,368 lines | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| Simplified PDF | 407,583 B; 91 pp | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| Zero-citation generator | 20,757 B | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| E8 Markdown before this comparison | 167,340 B; 1,316 lines | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| E8 generator before this comparison | 80,752 B | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |
| E8 PDF before this comparison | 779,347 B; 43 pp | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` |

These originals are preserved under `reproductions/gravity-ledger-edition-8/reviews/synthesis/frozen-zero-citation/` and `frozen-edition8/`.

### 2.2 Final repaired artifacts

| Artifact | Bytes / structure | SHA-256 |
|---|---:|---|
| `results/zero-citation/single-paper.md` | 212,557 B; 4,440 lines | `a9304aabeaeb683a5ba3d2d89ec65d77ab4245e20cb8c694d02ca7f81a4fa222` |
| `results/zero-citation/single-paper-expanded.md` | 245,071 B; 4,931 lines | `4d9f8ab9d2cb7c476d46f0890f9f6a647260408cc74cc346a7ab9a36e636f62d` |
| `results/zero-citation/build_single_paper.py` | 21,967 B | `420d2ae0a2fedf8446fa09fc6e65319722a783f56d84a3d54f976eca85697a9a` |
| Simplified PDF | 418,430 B; **93 pp** | `5cbd4dc8faab02a5fab1f9ffdb9292866e6950c03345ca9685678f07cfd73e75` |
| Expanded PDF | 471,625 B; **105 pp** | `f4f0c5258d74609d98a301c4220969fab380fd4daabc8bd84b62c5ff0e3943ad` |
| Simplified PDF text | 303,715 B | `f95d00a6d3abc81deb8699e3297ae51fa8ca61481ac022375a4a6824e5fba58f` |
| Expanded PDF text | 347,568 B | `abedfd4b7443b8934318e698975c3477d7c3702e1042eb51926584ee8ede0350` |
| Simplified manifest | 1,156 B | `1017fd177700c7364019f3ff1880b255a1fb478c02f9101c14c93fbb9978378a` |
| Expanded manifest | 1,165 B | `c9c641a85f1f939b5abad0c13967b1607f801ceda2cac99e1146c5e9e00c5e26` |
| `results/edition8/e8.md` | 167,341 B; 1,316 lines | `922f016185decca9b02f8573d065bd7c0918a36ea36486128c5d5809ac685b5f` |
| `results/edition8/build_edition8.py` | 80,753 B | `a83f4806ccdb04821e2572979866446e3183e68d7d5b1471038c55306c10f0a8` |
| E8 HTML | 636,941 B | `14f193bfe877cabe51a09bcebdefe371e5f6098f0acb44ae0a5348707075b4b0` |
| E8 PDF | 779,339 B; **43 pp** | `7f55969a130af11b4ca54966353aaee7c7d766f2c59acf3f3dc81e0264ec01da` |
| E8 PDF text | 181,065 B | `ad7f71db7718f739cd7c9a89cfe0ac4a818bc77e35e51c48b06f8520962bde94` |
| E8 source ZIP | 301,808 B; nine members | `33794c7150afd7df9a9fbc71cfdc78822899edfaab7c8dcc9700877ba9cf5c44` |
| E8 deposit handover | 8,557 B | `5f497642b38b840c4f6d48ff12ad711c49d8fe6936fbd4d454cd217bfb449453` |
| Zero-citation `FINAL-STATUS.md` | current status | `c8d27e624a3676d27e2ce3f058f96206dd127c6a8c73c606c3afdb2192cfb8e6` |

The added derivations, rather than forced pagination, account for the 91→93 and 103→105 page changes. PDF binaries are identified by these hashes but are not claimed deterministically reproducible.

## 3. A–P coverage and acceptance matrix

All report packages, scripts, failed checks, and verdicts are under `reproductions/gravity-ledger-edition-8/reviews/synthesis/`.

| Direction | Member | Scope and principal fresh evidence | Verdict |
|---|---|---|---|
| A | m3 | Identity/provenance/package; 232/232 checks; isolated deterministic builds and ZIP-prerequisite test | Accepted |
| B | m4 | Expanded/simplified line, statement, equation, dependency and navigation map | Accepted |
| C | m8 | Part 0/Part I proofs; 61/61 checks plus source/PDF navigation | Accepted |
| D | m5 | Part II proofs; revised 47/47 checks including empty R.31 selection | Accepted after correction |
| E | m12 | Regional/offset/entropy; 3,088/3,088 assertions and integrability counterexample | Accepted |
| F | m10 | Neutrino cut; 21 passes, one intentional failing control, exact trajectory repair | Accepted |
| G | m7 | Covariant coefficients and conditional screen; sector traces, calibration, limits and log-branch counterexample | Accepted |
| H | m1 | Operational/computational appendices and premises; S8/D8, scale and operational algebra | Accepted |
| I | m9 | D93/D94 cross-repair map; 58 source, 38 computed, four exact derivations, five intentional refutations | Accepted |
| J | m14 | Lean/coverage; 14 local compilations, 13 checker passes, 101 unique declaration axiom records, 130-label map | Accepted |
| K | m11 | Numerical reproduction; independent 79/79 plus S8/D8/final audits and retained F05 | Accepted |
| L | m13 | Citation/self-containment; zero literature constructs, exact R.31 counterexample, candidate proof controls | Accepted after correction |
| M | m2 | Expanded PDF; all 103 pages rendered, 119 headings/links, 36 expected outcomes | Accepted |
| N | m15 | Simplified PDF; all 91 pages rendered, 100 headings/links, candidate overflow repairs | Accepted |
| O | m16 | Independent adversarial review; 41 mathematical and 22 source/PDF-text checks | Accepted |
| P | m6 | Synthesis/validator; 111/111 artifact checks, 16 reports and 33 normalized findings, two negative controls | Accepted |

Submissions were not equated with acceptance. L and D each received one correction verdict before final acceptance. P's own pending gate was closed only by the coordinator verdict.

## 4. Structural inventory and mapping

### 4.1 Frozen expanded–simplified relation

From `# Part I — Operators and tangent geometry` through Appendix B, each frozen file has 4,200 lines. Exactly one line differs:

- expanded line 983 invokes the earlier Part-0 Lemma 0.1;
- simplified line 496 inlines the same range–kernel argument.

The other 4,199 lines are byte-identical: **173 body declarations, 546 display blocks, and 104 tagged equations**. All 141 simplified prose equation-tag occurrences and parsed named-statement references resolve.

Frozen Part-0 differences are not purely duplicate removal:

- the expanded outline proves the full relative-entropy equality case;
- expanded Lemma 0.3 explicitly gives repeated-copy $N_m=mN$ and $Z_m=mZ$;
- expanded retains a detailed roadmap, DRIVE warning, and assembly dispositions;
- simplified removes these, replaces them with forward signposts, and drops an applicable proof-completion disclosure.

Neither of the first two omissions broke a downstream proof. The stationarity/no-go uses nonnegativity and the coincident-state zero, not the full equality characterization. General direct-sum additivity follows from the eigenvalue union but was not displayed in the simplified body.

### 4.2 Part map

| Part | Frozen expanded lines / PDF start | Frozen simplified lines / PDF start | Frozen relation |
|---|---:|---:|---|
| Part I | 656 / 20 | 169 / 8 | One proof-reference replacement |
| Part II | 1084 / 30 | 597 / 18 | Byte-identical |
| Part III | 2246 / 51 | 1759 / 39 | Byte-identical |
| Part IV | 2752 / 62 | 2265 / 50 | Byte-identical |
| Part V | 3255 / 71 | 2768 / 59 | Byte-identical |
| Part VI | 3728 / 81 | 3241 / 69 | Byte-identical |
| Part VII | 4277 / 90 | 3790 / 78 | Byte-identical |
| Appendix A | 4772 / 101 | 4285 / 89 | Byte-identical |
| Appendix B | 4823 / 103 | 4336 / 91 | Byte-identical |

E8 has a different 24-section research architecture, 31 bibliography entries, explicit provenance/numerical evidence, and formal-coverage discussion. The zero-citation editions are not citation-stripped copies of E8.

### 4.3 Final structural state

The final simplified file has 4,440 lines (+72); expanded has 4,931 (+76). The shared-body source remains aligned except for the intentional Lemma-4.2 presentation difference. The final E audit still finds 173 declarations and 104 unique equation tags, with no missing prefixed targets.

The simplified file is now 12 pages shorter than expanded. Expanded still retains the fuller assembly/dependency roadmap and audit trail. The restored equality/direct-sum results and explicit residual disclosure remove the original content/honesty objections to simplified reading, but do not make the editions architecturally identical.

## 5. Confirmed findings and applied repairs

“Applied” means edited at durable source/generator level and regenerated, not merely proposed in a review.

| ID | Finding and evidence | Final disposition |
|---|---|---|
| G-001 | An arbitrary analytic logarithm branch shifts $Z_C(I_{11})$ to $22\pi i$ and adds a false constant to one sector | Applied: analytic-at-1 branches with $\log1=0$ and the same full-contour branch are required |
| F-001 | Example 8.19 uses $Qu=0$, giving ODE residual norm squared 4 | Applied: $Qu\mapsto QHu$, restoring the exact trajectory and intended counterexample values |
| L-005 / D-01 | Empty admissible selection gives $P_C=Z_C=0$ and an empty sum zero, so R.31's strict $>0$ fails | Applied: require $J$ nonempty; determinant/residue proof replaces the imported triangular-Jordan step |
| E-001 | $\lambda(t)=t^2(1+t\mathbf 1_E(t))$ has the required second-order asymptotic but nonmeasurable square root on every approach interval | Applied: local Lebesgue integrability in both Corollary 4.4.1 statements and the expanded summary |
| O-001 / C-001 | With no exponent domain, $n=-4$ makes the integrated length divergent | Applied jointly with E-001: $n>0$ plus integrability, not positivity alone |
| B-001 | Simplified loses the full $D(\rho\Vert\sigma)=0\iff\rho=\sigma$ proof | Applied: equality characterization restored using the scalar inequalities and basis argument |
| C-002 + B-002 | Independent selected clusters refute unqualified selected-record direct-sum additivity | Applied: full-spectrum or compatible union selections; general display and repeated-copy induction restored |
| L-001 | Simplified removes an applicable residual proof-completion warning | Applied: explicit residual library disclosure and qualified subtitle in both variants |
| F-002 / I/O | Expanded summary uses undefined $\gamma$ | Applied: $\Gamma(t)$, matching the body |
| I-001 / H-001 / L-004 | “Compatibly scaled branch” does not define transport; inverse-based proof needs invertibility | Applied: transported branch, contour substitution, and explicit inverse premise |
| L-002 / C-004 | Nilpotent trace step imports eigenvalue/triangularization theory | Applied: finite polynomial-determinant proof |
| L-003 | Improper differentiation and monotone-termwise integration remain unexpanded | Applied: finite-contour derivative and explicit geometric/tail estimates |
| O-003 / C-005 | Premise registers overclaim metalogical non-implication | Applied: manuscript non-derivation, explicitly not a model-theoretic independence theorem |
| C-003 | Expanded roadmap labels do not name actual Part I targets | Applied: labels now identify the actual definitions/lemmas/theorems |
| O-004 | Expanded editorial note retains pre-assembly tense | Applied: present-tense local-numbering description |
| H-002–H-004 | Late supplements absent from recaps; response-implementation premises and screen labels incomplete | Applied: recaps, RESPONSE-IMPLEMENTATION entry, and conditional comparison/conversion labels |
| M-001/M-002/N-001/N-002 | Expanded p19 and shared expanded-p103/simplified-p91 margin overflows | Applied: N's hard-break variant; M's equivalent alternative is archived, not stacked |
| J-001 | E8 says “two relevant Lean modules” despite separately authored supplements | Applied to E8 and generator: “two inherited Lean modules”; full document rebuild |
| A-001 | Unified-review README points to superseded §9 identities | Applied: §10 |
| P-001 | Three old review narratives say three formal results while its table/final record says five | Applied: five, without changing R13 partial or 33/38 unformalized |
| A-002 | Nine-member E8 ZIP alone lacks the generator-required Edition 7 export | Documented in handover; nine-member inventory retained rather than silently changed |
| A-003 | Zero-citation generator scope and PDF recipe were not recorded | Added exact visual recipe to `FINAL-STATUS.md`; binary determinism still disclaimed |
| K-002 | G harness assumes the pre-hardening citation-scanner anchor | Applied version-aware assertion; all negative controls pass |

Coordinator-only integration corrections are also recorded: L's proposed `\Log` was changed to renderable `\log`; the relative-entropy wording now names the implicit scalar inequalities explicitly; D8 requires the new direct-sum wording and rejects the old wording; D8's expected source-character count changed from 28,808 to 29,089 with every numerical line unchanged.

## 6. D93/D94 regression matrix

“Present” means the repaired content is actually in the optional artifact. “Omitted” is not a false theorem and is not a reproduction of E8's evidence.

| Repair axis | Expanded / simplified before integration | Final assessment |
|---|---|---|
| Theorem 13, holomorphic domain, rank factor | Finite-matrix formulation present; infinite-dimensional E8 repair absent | Finite scope checked; E8 remains authoritative for selected infinite-dimensional repair |
| $m\ne n$ | Distinct simple eigenvalues and $\Delta\ne0$ explicit | No regression |
| Arc-length factor/absolute value | Factor present; summary lacks $n>0$; both lack integrability | **Repaired locally**; exponent/coefficient unchanged |
| Forward time | Detailed body correctly assumes forward interval and norm loss | No body regression; expanded $\gamma$ typo repaired |
| Stale Lean provenance | Both disclaim Lean formalization | No inflated coverage introduced |
| Deep ratio | General relation asymptotic; exact equality reserved for idealized law | No regression |
| Constant sectional curvature | Sectional hypothesis and product counterexample present; coefficients checked | No regression |
| Clock/shift irreducibility | Proposition ties matrix dimension and phase parameter to the same $d$ | Old two-copy $6\times6$, phase-$d=3$ witness is outside premise; not a regression |
| Inertia causation | Actual idempotent negative-tangent path present; no sole-cause attribution | No regression |
| Transported logarithm | Under-specified in both | **Repaired with explicit transport and proof** |
| Nineteen-wall census | Absent | Omitted, not reproduced; use E8 |
| Curated Appendix D / D3 restorations | Absent | Omitted; use E8 |
| Governing versions and dated reruns | Absent | Omitted; no fresh attribution invented |
| VOTKP and bibliography callouts | Absent by zero-citation design | E8 required for citation/provenance |
| N1 seeded wall protocol | Mostly absent; expanded only has a do-not-promote threshold warning | Not independently reproduced by these artifacts |
| N2 source/probe floors | Absent | Quoted history remains in E8, not transferred |
| N3 method-sensitive spread | Absent | F05 remains retained in E8 numerical record |
| Scalar versus entry zero orders | $\Sigma$ example has determinant order 6, eigenvalue orders 2/4, entry order 3 | No regression |
| Inverse scope | Standing definition supplies it, local proof does not restate it | **Clarified and enforced for response clause** |
| Creator inventory | Absent | Omitted, not reconciled here |
| Private corpus versus source ZIP | Absent | Omitted; E8 handover carries the actual nine-member boundary |

## 7. Self-containment and premise ledger

L found zero detected literature constructs in both Markdown files, all nine generator text inputs, and fresh PDF text. Expanded has 119 internal GoTo annotations; simplified has 100. Neither has external URI/Launch/GoToR/SubmitForm/JavaScript actions or embedded files. Synthetic citation controls were detected, and $[0,1]$ was not misclassified.

This establishes the absence of detected citation machinery, **not bibliographic novelty and not strict logical self-containment**. The final subtitle is therefore “A citation-free derivation with explicit mathematical and physical premises.” Two residual standard-mathematics dependencies remain explicit:

1. Gaussian normalization uses nonnegative two-dimensional integration and polar change of variables;
2. the contour toolkit uses general planar deformation and winding facts.

Jordan-basis, improper-differentiation, and the two termwise-integration dependencies were closed by local proofs. Physical inputs remain separately registered: COV-ACTION/CALIBRATION/COMPLETION, FIELD-ENERGY, SCREEN, THERMAL, CHAIN, GAUSSIAN-REGION, RESPONSE-IMPLEMENTATION, DATA, and expanded-only DRIVE. No hidden promotion of those premises to proved operator theorems was found.

## 8. Fresh execution evidence

Environment: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1, mpmath 1.3.0; Pandoc 3.12; XeTeX/TeX Live 2025. Lean reports 4.35.0; `lean-toolchain` pins 4.33.0.

### 8.1 Deterministic generation and packaging

- Both zero-citation Markdown variants and both manifests were regenerated twice after integration and matched byte-for-byte.
- Current E8 regenerates byte-identically from `.scratch/e8/e7_figs.md`.
- The nine-member E8 ZIP alone is not a generator checkout: it omits that exact 119,799-byte file, whose SHA-256 is `df29576637b29b8c413a759deacd6c2864c04fc7955e63920db042684f0b2dd4`. Adding it in an isolated test restored generation. The handover now states this rather than silently changing the archive inventory.
- The historical 8/8 zero-citation audit is not treated as a complete review of the final frozen variants: the original 199,490-byte draft is absent, one old concurrency record says `G0_G1_identical=False`, and expanded-only Part 0 lacked the later end-to-end review.

### 8.2 Numerical and audit checks

- Referee G: all 14 S8 scripts exited 0; all 14 stored-output comparisons passed. D8 passed with the updated 29,089-character source record. Citation-injection controls rejected as intended.
- Final audits A–F and H: 9/9 process runs exited 0. E: 173 declarations, 104 unique equation tags, zero missing prefixed targets.
- Independent numerical implementation: **79/79**, with a deterministic repeat and a deliberate deep-equality mutation failing as designed.
- Part-specific independent checks: C 61/61; D 47/47; E 3,088/3,088; F 21 passes plus one intentional failure; I 58 source plus 38 computed controls; K 79/79; P 111/111 identity checks.
- E8 bridge and exponent outputs are byte-identical to their stored independent outputs. The principal historical numerical inventory remains **152/153**; F05's right-eigenvector spread $1.73949954440644\times10^{-9}$ versus contour spread $1.20944587678196\times10^{-9}$ remains visible.
- Original-author scientific simulations were not used as substitutes for independent verification. Permitted deterministic referee/audit reruns are distinguished from newly coded independent implementations.

### 8.3 Lean and E8 closeout

- `python3 scripts/verify.py`: **38 named production theorem declarations**, only `Classical.choice`, `Quot.sound`, and `propext`, four false controls rejected mathematically.
- Targeted `leanchecker` runs passed for `Gravity`, `GravityOverlap`, `GravityRoundTrip`, `R37`, and `R37Sharp`.
- J's independent local 4.35.0 gate additionally reports 14 module compilations, 13 checker passes, and 101 unique declarations with standard-only axioms. The pinned 4.33.0 workflow was not locally reproduced.
- E8 closeout: **191/191**. Its report validator separately passes all 38 claims/Lean rows, five exact statement-level results, retained numerical limits, and final artifact identities.

## 9. Formal coverage

E8 has five statement-level results at their exact scopes: **R4, R8, R9, R21, R37**. R13 has a six-module, 41-declaration partial package, not a statement-level proof. R22 and R31 have written repairs only. Thus **33/38 E8 results remain without statement-level Lean proofs**. The 38 production declarations and the 38 stable paper results are separate inventories.

The zero-citation bodies have 130 result-like labels. J finds 28 with some project-specific formal link, often only a scalar helper or prerequisite. Only Part V Proposition 8.15 is packaged at full zero-citation statement scope across its declarations; 102 labels have no positive project-specific link. This is not a $5/130$ count and not evidence that the written proofs are false.

No new Lean proof was added during this comparison. E8's one-word provenance edit changed no declaration or proof.

## 10. PDF review

### 10.1 Frozen PDFs

M rendered all 103 expanded pages; N rendered all 91 simplified pages and all 103 expanded pages for comparison. Fonts, page geometry, text extraction, tables, links, and navigation were checked, with contact sheets and high-resolution crops retained.

Two genuine margin defects were found:

- expanded p19's numerical threshold, 14.995 pt beyond the nominal right text edge;
- expanded p103 and simplified p91's long reproducibility filename, 51.349 pt beyond the nominal edge.

Neither was physically clipped. Both are repaired in the final source. M and N offered working alternatives; N's hard breaks were applied once.

### 10.2 Final PDFs

The coordinator independently rendered all **93 simplified** and **105 expanded** pages at 120 dpi and inspected all 13 contact sheets, including every changed part and appendix.

- Zero `Overfull` diagnostics.
- No blank pages, physical-edge ink, or extraction replacement/NUL characters.
- Maximum word-box x-coordinate: **542.138574 pt**, with no word box beyond the 545 pt review threshold.
- Eleven fonts per PDF, embedded/subsetted with Unicode maps.
- Simplified: 100 headings, 100 valid links, 100 printed TOC entries with matching destinations.
- Expanded: 119 headings, 120 valid links, 119 printed TOC entries with matching destinations. The additional link is the second line of the wrapped subtitle pointing to the same destination.
- Every printed footer matches its physical page.

The final E8 PDF remains 43 pages with both figures. A before/after render of page 17 was inspected: only “relevant”→“inherited” changed, without layout damage.

The verified zero-citation visual recipe is:

```bash
pandoc INPUT.md --toc --toc-depth=3 --pdf-engine=xelatex \
  -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true -o OUTPUT.pdf
```

On frozen inputs this gives byte-identical extracted text and zero different RGB pixels per page. On final inputs it produces the checked 93/105-page artifacts. Creation timestamps and font-subset prefixes prevent a stable-binary claim. The PDFs are untagged, so this is not PDF/UA or screen-reader certification.

## 11. Applied file and documentation changes

Seventeen zero-citation source/output paths changed during the coordinated source integration, followed by replacement of the two PDFs and two extracted-text files. These include all eight D-section sources touched by at least one accepted repair, the integration supplement, generator, D8 checker/expected output, G referee driver, both Markdown files, and both manifests.

Also updated:

- `results/zero-citation/FINAL-STATUS.md` and `INTEGRATION-NOTES.md`;
- `results/edition8/e8.md` and its generator;
- E8 HTML, PDF, extracted text, nine-member source ZIP, errata, change log, and handover;
- unified-review README, REPORT, and its final-artifact validator expectations;
- `results/NOTEPAD.md` entry D95 and the review archive.

No Lean theorem statement or proof was edited. PR #1 remains open and unmerged; its earlier green CI runs 50830296851 and 50830542520 are historical evidence for commit `58903461673da1a05e81384188dc8b053924eb5c`, not a new CI run of this local work.

## 12. Purpose-specific recommendations

| Purpose | Recommendation | Reason and condition |
|---|---|---|
| Citation-bearing research, attribution, provenance, numerical evidence, and Lean map | **Current E8** | It is the only authoritative research record with citations, protocols, Appendix D, and exact formal-coverage boundaries |
| Maximum optional mathematical content and assembly/audit tracing | **Repaired expanded** | It retains the detailed roadmap, front proofs, dispositions, and fullest audit trail; residual dependencies remain disclosed |
| Ordinary sequential mathematical reading | **Repaired simplified** | Same shared proof pipeline with fewer duplicate summaries and 12 fewer pages; expanded remains preferable for audit archaeology |
| Strict bibliographic or logical self-containment | **Neither as an unqualified claim** | Zero detected citations is not novelty or complete internalization of every standard mathematical/library fact |
| Complete formal verification | **None** | E8 is 5/38 with R13 partial; the optional artifacts have a separate sparse formal map |
| Observational, unified-field-equation, or institutional-grade endorsement | **None** | Conditional physical models and missing raw/empirical evidence preclude those claims |

## 13. Remaining limitations and nonclaims

1. N4 is narrowed, not closed. The rotation grid, 0.87 census, raw GR trajectories/restart arrays, and separate 87-theorem repository remain unrerun/unbuilt.
2. E8 is not Lean-complete: 33/38 results lack statement-level proofs, and R13's main analytic obligations remain open.
3. Local 4.35.0 gates do not reproduce the pinned 4.33.0 workflow. Earlier PR CI is not a new run of this local revision.
4. F05 and other intentionally retained failures are not converted to passes. New checks do not change the historical 152/153 denominator.
5. Gaussian/polar integration and general planar contour calculus remain registered standard-mathematics dependencies. The final subtitle does not claim strict self-containment.
6. The E8 ZIP alone lacks its generator prerequisite. Zero-citation PDFs have a verified visual recipe, but no stable-binary recipe. A lone PDF/Markdown file is not the full S8/D8 verification bundle.
7. PDFs are untagged. Contact-sheet/raster/navigation checks are not accessibility certification.
8. External-citation fidelity, novelty, observational validity, universal $G$, $a_0$, $\Lambda$, a unified covariant field equation, and institutional grading are not established.

## 14. Artifact and command index

- Final status and exact rendering commands: `results/zero-citation/FINAL-STATUS.md`.
- Accepted review packages and frozen originals: `reproductions/gravity-ledger-edition-8/reviews/synthesis/`.
- Coordinator diffs/scripts: `reproductions/gravity-ledger-edition-8/reviews/synthesis/coordinator/`.
- Final all-page rasters, contact sheets, page maps, navigation, and summary: `reproductions/gravity-ledger-edition-8/reviews/synthesis/final-visual/`.
- Final execution logs: `results/gravity-synthesis/checks/`.
- Final machine-readable identity manifest: `results/gravity-synthesis/integration-manifest.json`.
- Historical decision record: `results/NOTEPAD.md` D95.

Principal final commands:

```bash
python3 results/zero-citation/build_single_paper.py
python3 results/zero-citation/build_single_paper.py --expanded
python3 results/zero-citation/final-audit/G/referee_audit.py "$PWD" .scratch/final-zero-g
python3 scripts/verify.py
python3 reproductions/gravity-ledger-edition-8/reviews/open-parts/m7/closeout_audit.py \
  --root "$PWD" --work .scratch/final-e8/closeout --phase post \
  --status reproductions/gravity-ledger-edition-8/reviews/open-parts/m7/closeout_status.json
```

This report is a comparison and repair record, not a claim that any manuscript is error-free, formally complete, observationally validated, or institutionally graded.
