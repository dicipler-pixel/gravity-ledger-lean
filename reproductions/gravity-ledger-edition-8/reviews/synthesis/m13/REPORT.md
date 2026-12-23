# Direction L — self-containment, citation, and imported-premise audit

## Outcome

Both optional manuscripts are genuinely **zero-citation artifacts** under independent Markdown, generator-input, fresh PDF-text, and PDF-action checks. Neither is yet justified in calling itself strictly **self-contained** without qualification. The main issues are proof dependencies and disclosure, not hidden literature links. A separate literal edge-case counterexample also shows that Proposition R.31's strict positivity needs a nonempty-selection hypothesis.

The simplified edition removes the expanded edition's explicit warning about unfinished proof expansions while retaining the same shared-body proofs. Two expanded-only Part 0 items are also reduced—the full relative-entropy equality case and the explicit repeated-direct-sum identities—without breaking the cited downstream arguments. In addition, both editions (i) use a triangular Jordan block without proving triangularization, (ii) invoke standard improper-integral and monotone-integration facts without deriving them under their strict standard, and (iii) omit the explicit transported-logarithm definition and change-of-variables proof present in repaired E8.

**Recommendation:** use current citation-bearing E8 for research provenance and citation-bearing comparison. Use the expanded zero-citation file for auditing because it at least records unresolved proof-completion work. The simplified file is suitable as the shorter reading copy only after restoring an honest dependency/status note and disclosing the two Part 0 content reductions in §2; its shared body changes no substantive mathematics beyond one cross-reference. These recommendations do not promote either optional artifact.

## 1. Frozen inputs and checks actually run

All seven frozen hashes passed, including the corrected E8 generator path `build_edition8.py`. `pdfinfo` independently reported 103 and 91 pages.

| artifact | SHA-256 | bytes/pages |
|---|---|---:|
| expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | 237359 B |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 pp |
| simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | 205414 B |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 pp |
| zero-citation generator | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` | 20757 B |
| E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | 167340 B |
| E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` | 80752 B |

I ran both generator modes in an isolated source copy under this member's `.scratch/`; no central output was written. The rebuilt simplified and expanded Markdown files matched the frozen hashes byte-for-byte. `checks.out` contains the full passing log. `FAILURES.md` and `failed-checks*.out` preserve the initial path error and four harness false starts/false positives.

## 2. Expanded–simplified dependency comparison

From `# Part I —` through Appendix B, the simplified body equals the expanded body after exactly one sentence-level replacement:

- expanded Part I Lemma 4.2 attributes the rank/trace argument to Lemma 0.1;
- simplified deletes that attribution but retains the range–kernel argument inline.

The checker proves this by an exact guarded replacement, not by a similarity score. Thus no substantive proof, equation, counterexample, or premise was removed **within that shared body**. The changes are in Part 0: 45300 expanded prefix bytes versus 13388 simplified prefix bytes.

Most removed Part 0 material is outline or duplicate proof, but there are two genuine content reductions, independently confirmed against direction B's accepted structural map:

1. **Full relative-entropy equality case:** expanded lines 406–411/PDF p. 13 proves $D(\rho\Vert\sigma)=0\iff\rho=\sigma$. Simplified Part IV Theorem 3, lines 2602–2636/PDF p. 56, retains only $D(\rho\Vert\sigma)\ge0$ and $D(\rho\Vert\rho)=0$, not the converse equality characterization. The expanded argument is valid: equality makes every nonnegative summand $w_{ia}(p_i\log(p_i/s_a)-p_i+s_a)$ vanish, so $w_{ia}>0$ implies $p_i=s_a$; hence $\sigma u_i=p_i u_i$ for a basis and $\sigma=\rho$.
2. **Explicit repeated-direct-sum identities:** expanded Lemma 0.3, lines 108–112/PDF pp. 5–6, prints $N_m=mN$ and $Z_m=mZ$ for $m$ identical copies. Simplified Theorem 4.5, lines 1982–1991/PDF p. 44, retains the unit-block and scalar-scaling identities but not that repeated-copy display. The general identities $N(H\oplus H')=N(H)+N(H')$ and $Z(H\oplus H')=Z(H)+Z(H')$ follow immediately from the eigenvalue union with multiplicity and imply the repeated formulas by induction.

**Downstream/no-break distinction:** neither omission breaks a cited downstream proof. The stationarity/no-go argument uses nonnegativity and the coincident-state zero, not the full equality case; no shared proof invokes the repeated-copy formula. Appendix A.4 (simplified line 4320/PDF p. 90; expanded line 4807/PDF p. 102) still asserts direct-sum additivity, which is true but more general than the displayed unit-block special case. The simplified file is therefore **not a strictly duplicate-only reduction**, even though its stated downstream proofs remain intact.

A separate editorial reduction is also important: expanded lines 622–626/PDF p. 18 expressly say that Fubini/differentiation, spectral/Gaussian, and nonnegative termwise-integration arguments still need proof completion. Simplified §0.4, lines 153–159/PDF p. 7, replaces that warning with a general assertion that finite proofs use only printed hypotheses. Since the body is unchanged, unresolved dependencies remain. Some expanded warning items have in fact been strengthened—rectangle Fubini has a Riemann-sum argument and Lemma R.27 contains a Rayleigh/compactness proof—but the residual examples below prevent a blanket self-contained conclusion.

## 3. Zero-citation verification

The final scan covers LaTeX/Pandoc/HTML citations, bibliography environments, Markdown links, URLs, DOI/arXiv strings, numbered citations, footnotes, literature surnames/products, raw URL macros, and hidden HTML comments. Synthetic positive controls were detected; `$[0,1]$` was not misclassified. All 13 category counts are zero in both Markdown files and in fresh `pdftotext -layout` output. The generator and its eight section inputs plus integration supplement contain no scanned literature constructs.

PDF structure provides a second check:

- expanded: 119 annotations, all 119 `/GoTo` internal links;
- simplified: 100 annotations, all 100 `/GoTo` internal links;
- both: zero `/URI`, `/Launch`, `/GoToR`, `/SubmitForm`, or `/JavaScript` actions and zero embedded files.

Broad word matches for “references” are only forward, moving, or different references, not bibliography entries. E8, as a positive comparison control, has a References heading and 31 numbered bibliography entries (lines 1280–1314).

**Scope:** this establishes the absence of detected citation machinery/callouts, not bibliographic novelty. I did not search the web or verify E8's external references.

## 4. Findings requiring minimal repair or qualification

### L-01 — Simplified removes an applicable proof-completion warning

**Evidence:** expanded lines 622–626/PDF p. 18 versus simplified lines 153–159/PDF p. 7; identical bodies except the single cross-reference described above. The simplified claim is stronger than the proofs warrant, particularly beside Part IV's explicit “No unproved external mathematical theorem” assertion at line 2754/PDF p. 59 and the screen ledger at line 4271/PDF p. 88.

**Assessment:** a real status/disclosure defect. It is not a counterexample to a theorem. Restore a precise residual-library note (candidate P7), or complete the proofs and then remove the note.

### L-02 — Proposition R.31 silently imports triangular Jordan form

**Evidence:** simplified lines 1482–1493/PDF p. 34; expanded lines 1969–1980/PDF p. 46. The proof says “the trace of an inverse triangular Jordan block …” although no Jordan/Schur triangularization theorem is proved. This is a standard mathematical library dependency, not one of the declared physical premises.

**Assessment:** the stated scalar trace **equality** survives, but its proof is not self-contained as claimed. Candidate P1 replaces the argument with $\chi(z)=\det(zI-K)$, $\operatorname{Tr}R_z=\chi'(z)/\chi(z)$, Lemma R.24, and scalar residues. It requires no Jordan basis. Candidate P2 independently closes the analogous nilpotent-trace step using polynomial determinants. The separate strict-positivity edge case is L-05 below. Exact symbolic controls passed.

### L-03 — Standard analytic limit theorems remain unexpanded

1. **Part IV Lemma 1:** simplified line 2363/PDF p. 52 (expanded PDF p. 64) says an $O((1+s)^{-2})$ bound justifies differentiation under an improper integral. This is a dominated-differentiation theorem, not a proof of that theorem. It conflicts with the blanket assertion at simplified line 2754/PDF p. 59. Candidate P3 uses the existing finite contour/resolvent expansion instead.
2. **Lemma G1.3 ($\zeta(2)$):** simplified line 3961/PDF p. 81 (expanded PDF p. 93) equates the supremum of integrals of partial sums to the integral of their supremum—monotone convergence. Candidate P5 uses truncated squares, an explicit geometric tail, and a uniform numerical tail.
3. **Lemma G1.4:** simplified line 3987/PDF p. 82 (expanded PDF p. 94) invokes the same termwise-integration fact. Candidate P4 supplies an elementary $0<u<\delta$ / $u\ge\delta$ estimate with $\int R_N\to0$.
4. **Gaussian normalization:** simplified lines 1675–1694/PDF p. 37 (expanded PDF p. 49) uses polar coordinates and two-dimensional integration in one sentence. This is standard mathematics, but not fully derived under the manuscript's strictest reading. Expanded Gap 1 at least acknowledges the Gaussian proof-completion issue.
5. **Planar contour calculus:** simplified lines 204–231/PDF p. 9 (expanded PDF p. 21) compresses general homotopy, approximation, Jordan-interior, deformation, and winding facts into a sketch. The double-resolvent argument itself is present; the caveat concerns the planar input. Either delimit the admissible deformations explicitly or list this standard contour toolkit as a mathematical premise.

**P7 remains necessary even if P1–P6 are all adopted.** Those six patches address the Jordan/nilpotent steps, Part IV differentiation, the two termwise integrations, and branch transport; they do not close items 4 (Gaussian/polar integration) or 5 (general planar deformation/winding). An unqualified strict-self-containment claim therefore still needs P7, or separate proofs/explicitly delimited standard-mathematics premises for those two remaining dependencies.

These are proof-completion issues, not newly discovered numerical errors in $\zeta(2)=\pi^2/6$, the thermal formula, the Gaussian constant, or the Riesz identities. The elementary replacements in P3–P5 are proposals and have not been integrated into central sources.

### L-04 — The repaired transported-logarithm scope is missing

**Evidence:** simplified Proposition R.26A, lines 1335–1347/PDF p. 31 (expanded PDF p. 43), says only “compatibly scaled contour and branch.” Its proof computes the two-branch resolvent and the inverse scaling but never defines the scaled branch or performs the trace-log contour change of variables.

Repaired E8 Proposition 30, lines 841–861, explicitly requires

$$L_\alpha(z)=L(z/\alpha)+\log\alpha,\qquad z\in\alpha\Omega,$$

and derives $Z_{\alpha C}(\alpha K)=Z_C(K)+k\log\alpha$ using that transported branch.

**Assessment:** an underspecified mathematical premise and omitted proof step. If “compatible” already means transport, the result is unchanged; the current text does not say so. Candidate P6 restores the definition and the short proof. An exact scaling control passed.

### L-05 — Empty selection makes R.31's strict inequality false as literally written

Definition R.22 (simplified lines 1188–1200) sets $J=\sigma(K)\cap\Omega$ but never requires $J\ne\varnothing$. Proposition R.31 (lines 1482–1488/PDF p. 34; expanded PDF p. 46) then concludes $\sum_j\lambda_j^{-1}>0$ whenever all selected eigenvalues are positive real. An empty selection satisfies that premise vacuously.

**Exact counterexample:** let $K=\operatorname{diag}(2,5)$ and

$$C=\{1+\tfrac14e^{i\theta}:0\le\theta\le2\pi\},$$

with the principal logarithm on a right-half-plane neighborhood. Both eigenvalues lie outside $\overline\Omega$, zero is outside the logarithm's domain, and the other Definition R.22 conditions hold. Yet $J=\varnothing$. Both resolvent entries are holomorphic inside $C$, so $P_C=0$ and $Z_C=0$. Consequently

$$\sum_iq_C(e_i)=\operatorname{Tr}(P_CK^{-1})=0=\sum_{j\in\varnothing}\lambda_j^{-1},$$

not a strictly positive number. The equality still holds; only strict positivity fails. Add $J\ne\varnothing$ (equivalently $P_C\ne0$) to Proposition R.31. Candidate P1 now includes this one-clause repair, and `candidate-checks.out` records the counterexample control.

## 5. Named mathematical ingredients: what is and is not imported

| ingredient | direction-L assessment |
|---|---|
| Riesz projector/continuation | Double-resolvent and parameter proofs are printed in Theorems 1.5–1.6; planar contour topology remains the caveat in L-03(5). |
| Sylvester inertia | Internally proved by orthogonal decomposition and maximal definite subspaces in Lemma 3.2. No external citation needed. |
| Schur complement | Internally proved by direct block elimination in Theorem 0.1A; determinant balance is correctly separated from the offset inequality. |
| Finite Hermitian spectral resolution | Lemma R.27 supplies a compactness/Rayleigh induction and is reused explicitly by relative entropy and positive response. |
| Determinant derivative | Permutation expansion is printed in Proposition R.26; this supports the candidate R.31 repair. |
| Quantum relative entropy | Theorem 3 derives nonnegativity from the scalar logarithm inequality and two spectral decompositions; it is not silently imported. |
| Implicit-function theorem | Not needed for the screen root: Theorem G1.6 uses direct continuity, strict monotonicity, and endpoint limits. |
| Jordan/triangular trace | R.31 currently imports triangularization; P1 removes it and adds the necessary nonempty hypothesis. Lemma 1.5A also has a shorter independent repair P2. |
| Monotone/dominated integration | Used without full proof in the locations in L-03; P3–P5 remove the main instances. |
| Gaussian/polar integration | Standard library step remains only sketched; do not claim every analytic ingredient is internally derived. |
| Topological Gauss–Bonnet | **Not used.** Only $Q=\mathrm{GB}+5\operatorname{Ric}^2$ is proved algebraically, and the text expressly refuses to discard the integrated GB term. |

## 6. Physical/model premises versus mathematical dependencies

The two categories are well separated in both zero-citation files:

- **COV-ACTION / COV-CALIBRATION / COV-COMPLETION:** the form-space operator, unhalved two-form contraction, full action, measure, logarithm/contour branch, calibration, and variation/boundary data are stipulated in Part VI. No exact full field equation is claimed.
- **FIELD-ENERGY:** Proposition R.36 labels the positive quadratic energy, minimization, source calibration, spatial Green kernel, units, and force/inertia interpretation as separate physics. A source Hessian remains a susceptibility.
- **SCREEN / THERMAL:** S1–S7 explicitly postulate the exterior/inertia interpretation, area count, energy balance, acceleration–temperature law, mode density, universal cutoff (only when invoked), and circular-orbit law. The finite-mode and order-of-limits warnings remain intact.
- **CHAIN:** the damped evolution and angular-chain identification are stipulated; $1/3$ and $4/15$ are direct angular integrals. No physical sound-speed or transport derivation is claimed.
- **GAUSSIAN-REGION:** the physical state/region interpretation is separated from the matrix Schur identity.
- **DATA:** computations are labelled corroboration, not observation; no likelihood, data set, or empirical confirmation is asserted.

I found no hidden promotion of these physical assumptions to proved operator theorems in this direction. Their conditionality is a strength of both zero-citation files. It does not supply literary provenance: E8 calls the covariant action imported and identifies sources, whereas the zero-citation version recasts it as stipulated. That is acceptable only for the optional zero-citation purpose, not as a replacement research record.

## 7. Version-specific recommendation

| purpose | preferable version as reviewed | reason |
|---|---|---|
| Citation-bearing research, attribution, provenance | **current E8** | 31 bibliography entries, explicit imported-model discussion, and a research evidence contract; the zero-citation files intentionally omit that record. |
| Audit of proof dependencies and assembly decisions | **expanded, with L-02–L-05 caveats** | It retains the Part 0 dependency outline and Gap 1 disclosure. |
| Short zero-citation reading copy | **simplified only after P7 (still required after P1–P6), with the two §2 content reductions disclosed** | Same shared body in 91 rather than 103 pages, but not a strictly duplicate-only reduction and currently less honest about unresolved proof work. |
| Claim of strict self-containment | **neither as frozen** | Residual Jordan, analytic, and contour dependencies; simplified additionally suppresses the warning. |
| Lean/formal/observational authority | **none inferred from this review** | No Lean run, coverage recount, or observational test was performed here. |

## 8. Reproduction and limitations

Run from this member directory:

```bash
python3 audit_self_containment.py > checks.out 2>&1
python3 verify_candidate_repairs.py > candidate-checks.out 2>&1
```

The first script needs Python's standard library, Poppler (`pdfinfo`, `pdftotext`, `pdfdetach`), and MuPDF (`mutool`). It writes only this member's `.scratch/`. The second uses SymPy and checks exact controls for the proposed determinant/contour, nilpotent, transported-scale, noncommuting log-derivative, and geometric-tail arguments. Both final logs exit zero.

Not covered: central-file builds (forbidden writes), PDF rendering/clipping review, Lean compilation/coverage, original scientific scripts, external bibliographic verification, and a formal proof of every line. I read all parts for dependency and premise language and independently checked the targeted derivations; other mathematical statements still require the specialist directions. Candidate patches are deliberately local and unapplied.
