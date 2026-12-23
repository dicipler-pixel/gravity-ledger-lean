# Direction H — operational/computational appendices and premise ledger

## Outcome

The Appendix B reproduction claims are accurate in the frozen environment: the permitted S8 run completed **14/14** scripts with every pinned script/output hash accepted and all 13 stored-output comparisons passing; the separate D8 output was byte-identical to its stored target. The optional DRIVE omission in the simplified edition is justified: neither zero-citation version contains the promised operational proof, whereas E8 retains a clearly conditional operational appendix.

I found **one shared minor mathematical scope regression**, several **documentary ledger omissions**, and **two computational-label clarifications**. These do not amount to a fatal physical overclaim, but they prevent a blanket “fully repaired” statement for either zero-citation version. The most important repair is to restore E8's transported-logarithm convention and explicit inverse scope in Proposition R.26A. Exact, unapplied source repairs are in `candidate-fixes.md`.

## 1. Frozen identities and actual inspection

The following were rehashed, not copied from an old audit:

| Artifact | SHA-256 | Verified structure |
|---|---|---|
| `single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | 237,359 bytes; 4,855 lines |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 pages; 459,565 bytes |
| `single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | 205,414 bytes; 4,368 lines |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 pages; 407,583 bytes |
| `build_single_paper.py` | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` | frozen generator identity only; not rerun here |
| current `edition8/e8.md` | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | 167,340 bytes; 1,316 lines |
| `build_edition8.py` | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` | frozen generator identity only |
| E8 PDF | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` | 43 pages; 779,347 bytes |

Fresh `pdftotext -layout` extraction matched all three stored text files byte-for-byte. This supplied the page references below. I did **not** perform rendered-page visual inspection; clipping, fonts and margins belong to directions M/N.

## 2. Expanded–simplified–E8 mapping

### Zero-citation structure

- Appendices A and B are **exactly byte-identical** between expanded and simplified. Their shared text tail, beginning at `# Appendix A.`, has SHA-256 `a2510f22e30471f9feb0398bff5daf50c862aa61120dfd85a119e7466f1d52c1`.
- The bodies beginning at Part I each contain 4,200 lines. A fresh opcode comparison found exactly one replacement: expanded line 983 invokes the duplicate front Lemma 0.1, while simplified line 496 proves the same point directly. No other body change was found. Thus the shared findings below are not version-selection artifacts.
- Expanded Part 0 retains the extra 487 lines of theorem outline and assembly dispositions. Its §11 (lines 572–576, PDF p. 16), DRIVE register entry (line 617), and Gap 3 (lines 632–634, PDF p. 19) explicitly call the operational material under-specified. Simplified lines 153–159 (PDF p. 7) instead record its omission and remove DRIVE from the register.

### E8 operational material

E8 Appendix A, lines 1181–1202 / PDF p. 36, actually states the two-band second-order quasienergy formula and conjugate-arm phase identity. The expanded zero-citation manuscript contains only a retain/delete instruction, not that derivation. Therefore the simplified edition has **not lost an operational proof that was present in expanded**.

My independent SymPy check verified:

1. in a three-state Sambe truncation, the implicit characteristic polynomial gives exactly
   $$c=\frac{AB}{4}\left(\frac1{\Delta-\omega}+\frac1{\Delta+\omega}\right)$$
   at order $\epsilon^2$;
2. $|A+C|^2-|A-C|^2=4\operatorname{Re}(A\bar C)$, and substitution of $C=e^{i\phi}\bar B$, $AB=\Delta^2Q$ gives E8's phase display.

This is exact coefficient algebra only. It does not prove full Floquet convergence, isolation/conditioning, laboratory realization, or the historical propagation suite. E8 itself says that suite was not rerun. See `audit_operational.py` and `check-artifacts/audit_operational.out`.

## 3. Findings

### H1 — R.26A lost part of E8 Proposition 30's repaired scope

**Severity:** minor mathematical branch/proof-scope regression, shared by both zero-citation versions.

**Locations:** simplified lines 1341–1347 / PDF p. 31; expanded lines 1828–1834 / PDF p. 43; source `integration-supplements.md` lines 24–30. The expanded front Lemma 0.3 also says only “compatibly scaled contour and branch” at line 112. Repaired comparator: E8 lines 841–861 / PDF p. 26.

Two issues occur together:

1. **Transported branch not defined.** “Compatibly scaled” does not specify which analytic logarithm is used after scaling. For scalar $K=-1$, $\alpha=2$, $k=1$, choose $L(-1)=i\pi$ and the independently valid scaled branch $\widetilde L(-2)=\log2-i\pi$. Then
   $$Z_{\alpha C}-Z_C-k\log\alpha=-2\pi i,$$
   not zero. With E8's transport $L_\alpha(z)=L(z/\alpha)+\log\alpha$, the residual is exactly zero.
2. **Inverse scope is not standalone.** The proposition introduces $K=\lambda P+\mu Q$ with separated branches, then uses $K^{-1}$ and Theorem R.25. Its literal case $K=\operatorname{diag}(1,0)$, $\lambda=1$, $\mu=0$ makes that proof step undefined. With $B=\operatorname{diag}(2,3)$, direct substitution nevertheless gives source derivatives $2$ and $2/\alpha$, so the **scaling conclusion remains true by another proof**. This is not a claim that the scaling identity is false.

The minimal repair is to print the transported branch and say “if $K$ is also invertible” for the response clause, matching repaired E8. Alternatively, prove the response scaling directly by contour substitution without an inverse. The exact branch and singular controls, including the successful transported repair, are in `audit_scale.py` and `check-artifacts/audit_scale.out`.

### H2 — Late supplements are absent from local “proved here” recaps

**Severity:** documentary completeness; the actual body proofs are present.

| Supplement | Body location, simplified / expanded | Local recap omission |
|---|---|---|
| Lemma 1.5A, nilpotent traces | lines 276 / 763; PDF pp. 10 / 22 | Part I proved list at line 563 / 1050 (pp. 16 / 29) names neither nilpotent traces nor 1.5A |
| Proposition R.26A, scale | lines 1335 / 1822; pp. 31 / 43 | R.9 item 6 omits the scale corollary; simplified master proved-result list also omits it |
| Propositions R.37–R.38, Gaussian/memory | lines 1675–1724 / 2162–2211; pp. 37 / 49 | R.9 proved list has only quadratic-energy elimination at item 10 |
| Proposition 4.12A, determinant phase | lines 2212 / 2699; pp. 48 / 60 | §4.8 proved list omits the phase supplement |
| Theorem 0.1A, general Schur identity | lines 2315 / 2802; pp. 51 / 63 | Part IV §7 proved list omits the Schur supplement |

The pattern is architectural: `build_single_paper.py` inserts these modules immediately before the recaps but leaves the source recaps unchanged. Small source-level additions are listed in `candidate-fixes.md`; no wholesale rewrite is needed.

### H3 — Response-implementation premises need one register entry

**Severity:** minor global/local ledger completeness; local statements are already honest.

- R.38 expressly says “stipulate the exact finite model equations” at simplified line 1701 / expanded 2188 and gives the retained/hidden Hamiltonian dynamics. It is absent from the global modelling register and R.9's assumptions list.
- R.9 item 4 says operational tomography requires a known orthonormal basis and realizable calibrated probes (simplified line 1746 / expanded 2233). This operational implementation premise is also absent from the global register.

The algebraic polarization, variation-of-constants, and zero-time identities do not secretly use physical realization. A single `RESPONSE-IMPLEMENTATION` entry covering calibrated-probe access and the stipulated memory equations is sufficient. `candidate-fixes.md` includes the numbering-compatible generator change needed to preserve simplified DRIVE removal.

### H4 — Screen artifact labels are weaker than the linked audit ledger

**Severity:** minor evidence-label clarification, not a numerical discrepancy.

- `screen_check.py` lines 29–45 prints a `RAR` comparison, but neither zero-citation manuscript defines that label or comparison. The code defines $R(X)=X/(1-e^{-\sqrt X})$. The linked S8 checklist correctly calls it a **separately stipulated function-to-function comparison**, not a derived law or galaxy data set.
- Script line 53 says “Exact constants and scale conversions,” while the same script uses stipulated $a_0$ and a finite decimal $\hbar$. S8 checklist lines 81–83 correctly marks $a_0$ as a physical input, $\hbar$ as truncated, and the results as conditional numerical substitutions.

Appendix B already warns that physical inputs and unit conversions remain inputs. Adding two sentences identifying the comparison function and the conditional conversion would close the reader-facing gap without touching the self-hashing script. Editing the script would unnecessarily cascade through its printed self-hash, output hash, runner and checklist.

### H5 — Computational distribution is repository-dependent

**Severity:** packaging limitation, not a failed reproduction.

The manuscript build manifests list the eight section sources and integration supplement, not the S8 runner, its checklist, D8 script, or stored D8 output. Those files are present in the repository and all reproduction commands worked. A standalone PDF or Markdown file is therefore **not** a self-contained computational bundle. Distribute the relevant `results/zero-citation/` artifacts (or a separately frozen verification bundle) with the manuscript. No claim is made that the build manifest was intended to be such a verification manifest.

## 4. Premise-register coverage

The principal global entries were checked against their binding local statements:

| Global entry | Binding local location in simplified (expanded is +487 lines through the shared body) | Assessment |
|---|---|---|
| COV-ACTION / CALIBRATION / COMPLETION | G0.1 and G0.7, especially lines 3730–3776 | Action, branches, measure, calibration and remaining variation/completion requirements are explicitly conditional; GB is not silently discarded |
| FIELD-ENERGY | Proposition R.36, lines 1645–1673; R.9 lines 1741–1748 | Static energy, kernel, spatial and force identifications remain assumptions; a source Hessian is not called a force |
| SCREEN / THERMAL | S1–S7 and Definition G1.3, lines 3794–3851; G1.8 lines 4254–4265 | Universal cutoff, orbit, continuum spectrum and separate finite-midpoint model are distinguished |
| CHAIN | §8.7 lines 3212–3233 | Angular coefficients are proved; chain identification, damping profiles and physical calibration are assumptions |
| GAUSSIAN-REGION | Theorem 0.1A lines 2315–2337; Part IV §7 lines 2745–2752 | Matrix Schur algebra is separate from physical Gaussian-state and regional interpretations |
| DATA | Appendix A.6/B lines 4328–4368 | No observational likelihood, data set or confirmation is claimed; computations are corroboration |
| DRIVE | Expanded-only lines 572–576, 617, 632–634 | Explicitly under-specified and optional; correctly omitted from simplified |
| RESPONSE-IMPLEMENTATION | R.37–R.38 and R.9 item 4 | **Missing global/local recap entry; see H3** |

I found no hidden use of numerical output as a premise in these registers. The broad decimal/scientific-notation scan found no retained unsupported numerical result. Expanded line 638 contains $\kappa_*=0.6271277514757786$ only inside the explicit “Do not promote” assembly instruction; simplified has no such hit. Other decimal candidates were cross-references. My first scanner incorrectly treated that quarantined threshold as promoted evidence and failed; both the failing version and log are retained.

## 5. Fresh computational results

### Environment and S8

The actual environment exactly matches Appendix B: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1 and mpmath 1.3.0. With `PYTHONHASHSEED=0` and single-thread BLAS variables:

- **14/14** S8 scripts exited zero;
- every runner-pinned script hash and output hash was accepted;
- the 13 stored-output `cmp` operations passed, and A4 matched its canonical expected-output hash;
- 14 fresh outputs were produced under `check-artifacts/s8-rerun/`;
- final sentinel: `ALL 14 SCRIPTS EXITED 0; ALL SCRIPT/OUTPUT HASHES MATCHED.`

The complete log is `check-artifacts/s8-checks.out`; raw outputs are retained. This verifies deterministic artifact reproduction, not the independent truth of every mathematical assertion in those scripts.

### D8

D8 exited zero with empty stderr and matched `D8-neutrino-cut-checks.out` byte-for-byte. Script SHA-256 is `afa235d906b15865039572b670b2155738b4d7d53d78c9f344aef83c27ec7d8f`; both stored and fresh output SHA-256 are `c360c14c8e0c7a257e659ad56cc19365909643669893f1334c7bcdf0b807566c`. Its printed checks include the $1/3$ and $4/15$ angular coefficients, exact rate substitutions/saturation arithmetic, and the cut-source textual scan. It scans the D8 source, not the whole assembled manuscript.

### Deliberately preserved failed check

`audit_ledger-v1.py` exits 1 because it treats the expanded Gap-4 quarantine of $\kappa_*$ as an unpromoted numerical claim. The corrected scanner distinguishes quarantine from evidence and exits zero. The original failing log is `check-artifacts/audit_ledger-initial-failure.out`; `checks.out` records the expected status 1 before continuing.

## 6. Purpose-specific recommendation

- **For a zero-citation reader:** use the **simplified** edition. Its computational/premise appendices are unchanged, its DRIVE removal is justified, and the shared body differs only at the deliberate duplicate-proof reference checked here. Apply H1 before calling its scale proposition fully repaired; H2–H4 are small documentation improvements. Whole-Part-0 dependency completeness remains direction B's separate verdict.
- **For assembly/dependency archaeology:** the **expanded** edition is useful because it preserves the outline and dispositions. Its own Gap 1–4 text and DRIVE instructions make it less suitable as the polished final reader. Do not rewrite it merely to conceal that intentional role.
- **For the operational response model, citations and provenance:** use **E8**. It is the only version containing the operational formula and source context, and its Proposition 30 has the explicit repaired branch/inverse language. Its §21 (PDF p. 29) labels the 19-program table as carried forward, not a fresh E8 run.
- **For computation:** use the full repository verification artifacts in the pinned environment, not a lone PDF/Markdown file. Treat hashes as reproducibility evidence only.

This is not a recommendation to promote the optional zero-citation artifacts over E8.

## 7. Coverage and explicit limits

**Covered:** both zero-citation Appendices A–B; expanded and simplified Part-0 master ledgers and dispositions; every local premise/scope list; all five integration supplements; E8 §§19 and 21, Appendices A–B and Proposition 30; the 14 S8 scripts through the canonical runner; D8; fresh PDF text/page mapping; independent exact operational and R.26A controls.

**Not covered or not rerun:** full mathematical proof correctness of Parts 0–VII (assigned to other directions); deterministic manuscript builds (direction A); rendered-page visual review (M/N); Lean or axiom audits (J); E8 Appendix D's historical numerical protocols; E8's inherited 19 scientific programs; original author scientific scripts; historical Floquet propagation/quadrature; observational analyses. No Lean, manuscript build, original author scientific program, or observational analysis was run in this direction.

## 8. Reproduction and deliverables

Run from this directory:

```bash
bash run_checks.sh > checks.out 2>&1
```

The final run ended with `RUN_CHECKS_EXIT_STATUS=0`; `checks.out` SHA-256 is `ea9809e38ebdf8416bf22a9b2c58af2174e70e038cd8c2001477eab9247c901c`. The zero status means the audit commands completed, not that their `FINDING` records disappeared.

Files:

- `checks.out` — exact consolidated final log;
- `run_checks.sh` — non-destructive independent runner;
- `audit_ledger.py` / `.out` — frozen identity, structural, ledger and numerical-label scan;
- `audit_scale.py` / `.out` — exact independent-branch, transported-repair and singular controls;
- `audit_operational.py` / `.out` — exact Sambe coefficient and conjugate-arm algebra;
- `page_map.py` and `check-artifacts/page_map.out` — verified PDF page references;
- `candidate-fixes.md` — exact unapplied minimal source repairs;
- `check-artifacts/` — fresh PDF text, S8/D8 outputs and preserved expected-failure log.

No central manuscript, generator, PDF, Lean file, Git object, other member directory, or sibling project was modified.
