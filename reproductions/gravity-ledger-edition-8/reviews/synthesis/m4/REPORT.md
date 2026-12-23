# Direction B — expanded/simplified structural completeness

## Verdict

**The simplified manuscript preserves the complete shared body and I found no broken downstream proof dependency or dangling navigation target. It is not, however, a strictly duplicate-only reduction of the expanded manuscript.** Two mathematical items in expanded Part 0 are not fully retained:

1. the full quantum relative-entropy equality case; and
2. the explicit repeated-direct-sum identities $N_m=mN$, $Z_m=mZ$.

Neither omission breaks the cited downstream stationarity/no-go or count/trace-log proofs. The first is a genuine loss of a substantive theorem/proof; the second is a smaller example/identity loss, while both shared bodies state general direct-sum additivity in Appendix A.4 without displaying the general identity. Minimal candidate patches are supplied, not applied.

The simplified file also replaces the expanded six-item assembly-gap checklist with a shorter editorial disposition. That is an audit-trail reduction, not a change to the mathematical body.

## Frozen inputs and independence

Verified directly:

| artifact | SHA-256 | size/lines |
|---|---|---|
| `results/zero-citation/single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | 237,359 bytes; 4,855 lines |
| `results/zero-citation/single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | 205,414 bytes; 4,368 lines |
| `results/edition8/e8.md` | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | 167,340 bytes; 1,316 lines |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 extracted pages |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 extracted pages |

I independently parsed the frozen Markdown, diffed every line, inventoried every display equation and numbered/bold statement, mapped all 45 entries of the expanded outline, and checked references. I used old audits only to check whether a finding was already covered, not as evidence for the conclusions.

## Exact structural delta

The marker `# Part I — Operators and tangent geometry` is expanded line 656 and simplified line 169. From that marker onward each file has **4,200 lines**. Exactly one line differs:

- expanded line 983, Part I Lemma 4.2: starts the proof with “Lemma 0.1, proved directly …”;
- simplified line 496: starts “The range–kernel decomposition …” directly.

The other **4,199 body lines are identical**. All 173 body declarations (definitions, lemmas, theorems, propositions, corollaries, examples, remarks, premises and standing hypotheses) and all 546 body display equations are unchanged. There are 104 tagged body equations in each version.

Inventory convention: “statement” below includes all those declaration kinds, not just theorems. Proof counts are explicit `Proof.` markers.

| inventory | expanded | simplified | difference |
|---|---:|---:|---:|
| statements | 225 | 177 | $-48$ |
| display-equation blocks | 629 | 553 | $-76$ |
| explicit proof markers | 113 | 109 | $-4$ |
| tagged equations | 104 | 104 | 0 |
| body lines | 4,200 | 4,200 | 0 |

Part 0 accounts for 487 removed lines:

| change | expanded location | simplified location | line effect and assessment |
|---|---|---|---|
| edition subtitle | line 2 | line 2 | no line change; editorial |
| Lemmas 0.1–0.3 replaced by forward signposts | 82–113 | 82–89 | $-24$; three front proofs removed |
| logical-separation Theorem 0.4 heading | 114 | 90 | statement/proof retained, number removed |
| detailed dependency outline replaced by manuscript order | 120–576 | 96–110 | $-442$; 44 outlined declarations plus optional Section 11 mapped individually |
| unused DRIVE premise removed; DATA renumbered | 617–618 | 151 | $-1$; justified because neither body contains the optional drive model |
| six assembly gaps replaced by editorial disposition | 620–646 | 153–159 | $-20$; editorial/audit-trail compression |

Global Definitions 0.1–0.4, the logical-separation statement/proof, master ledger sections A–B, DATA and all other physical premises, and §0.5 are retained. No simplified reference to deleted Lemma 0.1, 0.2, 0.3, Theorem 0.4, DRIVE, or Gap 1–6 remains.

The complete unified diff is [expanded-to-simplified.diff](expanded-to-simplified.diff). The 45-entry outline-to-body mapping is [front-outline-map.tsv](front-outline-map.tsv); exact statement/equation locations and hashes are in [structure-inventory.tsv](structure-inventory.tsv). Every removed display is individually indexed in [removed-equations.tsv](removed-equations.tsv): 76 rows, including the navigation-only dependency diagram. Only the orthogonal-cap trace display has a byte-identical body display; the others use reformulated notation or expanded body derivations under their mapped entries, except for the explicitly disclosed Theorem 7.4 equality-case loss.

## Part and PDF navigation map

Body PDF starts below were obtained by fresh `pdftotext -layout` extraction. The earlier page hit for each heading is its TOC entry, also checked by the script.

| part | expanded Markdown | simplified Markdown | expanded PDF body | simplified PDF body | relation |
|---|---|---|---:|---:|---|
| Part 0 | 17–655 | 17–168 | 4 | 3 | itemized front changes |
| Part I | 656–1083 | 169–596 | 20 | 8 | one proof sentence only |
| Part II | 1084–2245 | 597–1758 | 30 | 18 | byte-identical |
| Part III | 2246–2751 | 1759–2264 | 51 | 39 | byte-identical |
| Part IV | 2752–3254 | 2265–2767 | 62 | 50 | byte-identical |
| Part V | 3255–3727 | 2768–3240 | 71 | 59 | byte-identical |
| Part VI | 3728–4276 | 3241–3789 | 81 | 69 | byte-identical |
| Part VII | 4277–4771 | 3790–4284 | 90 | 78 | byte-identical |
| Appendix A | 4772–4822 | 4285–4335 | 101 | 89 | byte-identical |
| Appendix B | 4823–4855 | 4336–4368 | 103 | 91 | byte-identical |

All parsed named-statement references resolve. All **141** parenthesized equation-tag occurrences in simplified prose resolve to a tagged display in the correct part. There are no duplicate statement labels or equation tags within a part; the repeated Premise S1 names are in separate local parts. The simplified Part 0 pointers to Part I Lemmas 4.2/4.1, Part III Theorem 4.5/Example 4.8, and Part II Lemma R.27 all land on real declarations.

The high-level correspondence to E8, explicitly **not** a claim of theorem equivalence, is recorded in [part-map.tsv](part-map.tsv). E8 has a different 24-section research-paper architecture, citations/evidence labels and formal-coverage discussion. The zero-citation versions have seven proof-heavy parts and two appendices; they are not merely citation-stripped copies of E8. In particular, E8 §12 Proposition 22 and §18 discuss the same-reference obstruction and Schur residual but do not reproduce every offset/equality derivation in zero-citation Part IV.

## Finding B1 — substantive relative-entropy parity loss

**Expanded:** Part 0 outline Theorem 7.4, lines 406–411, PDF page 13. After proving nonnegativity it states:

> If equality holds, every summand vanishes … Since the $u_i$ form a basis, $\sigma=\rho$ … This proves the full equality case rather than assuming it.

**Simplified/shared body:** Part IV Theorem 3, simplified lines 2602–2636, PDF page 56 (expanded lines 3089–3123, PDF page 68). It states $D(\rho\Vert\sigma)\ge0$ and directly $D(\rho\Vert\rho)=0$, but never states or proves the converse $D(\rho\Vert\sigma)=0\Rightarrow\rho=\sigma$. The local premises list likewise promises nonnegativity, not the full equality characterization.

This is a real non-duplicate omission. It is **not** a downstream break: Theorems 4 and 5 use nonnegativity and coincident-state stationarity, not the full equality characterization. Thus simplified preserves its stated no-go argument but not all mathematical content of expanded.

A minimal proof follows from material already in the shared body. Equation (17) is a sum of nonnegative terms
$$w_{ia}\left(p_i\log\frac{p_i}{s_a}-p_i+s_a\right).$$
If $D=0$, each term vanishes. Lemma 3's equality condition gives $p_i=s_a$ whenever $w_{ia}>0$. Therefore
$$\sigma u_i=\sum_a s_a|v_a\rangle\langle v_a|u_i\rangle
=p_i\sum_a|v_a\rangle\langle v_a|u_i\rangle=p_i u_i=\rho u_i.$$
Since $\{u_i\}$ is a basis, $\sigma=\rho$; the converse is immediate. [candidate-relative-entropy-equality.patch](candidate-relative-entropy-equality.patch) adds exactly this statement and argument.

## Finding B2 — repeated-copy identity and Appendix A.4

**Expanded:** Lemma 0.3, lines 108–112, PDF page 5, explicitly gives a direct sum of $m$ identical copies with $N_m=mN$ and $Z_m=mZ$.

**Simplified:** Part III Theorem 4.5, lines 1982–1991, PDF page 44, retains
$$N(H\oplus I_r)=N(H)+r,\qquad Z(H\oplus I_r)=Z(H)$$
and the scaling identities, but not the repeated-copy display. Example 4.8 retains exact volume scaling. The forward signpost's “direct-sum … identities” therefore refers to the unit-block special case, not every identity printed in expanded Lemma 0.3.

No shared proof cites the deleted repeated-copy formula. However, both versions' Appendix A.4 (simplified line 4320/PDF 90; expanded line 4807/PDF 102) asserts “Both records are additive under direct sums,” which is more general than the displayed unit-block identity. The assertion is true and elementary, but a general display makes the dependency explicit.

[candidate-direct-sum-additivity.patch](candidate-direct-sum-additivity.patch) prepends
$$N(H\oplus H')=N(H)+N(H'),\qquad Z(H\oplus H')=Z(H)+Z(H'),$$
proves it by the eigenvalue union with multiplicity, and obtains the repeated-copy formulas by induction. This is a small shared-body strengthening; it is not required to rescue an erroneous main theorem.

## Editorial compression and navigation trade-off

Expanded §0.4 Gap 1–Gap 6 is at lines 620–646, PDF pages 18–19; simplified §0.4 is lines 153–159, PDF page 7. The simplified disposition covers the omitted drive, unsupported numerical claims, physical premises and no-citation policy. The master ledger separately retains infinite-dimensional scope warnings. It does **not** retain the expanded item-by-item elementary-proof-completion checklist. I did not decide whether every old Gap 1 task had already been discharged, so I do not label that warning stale or reclassify it as a new mathematical gap.

For navigation, expanded provides a theorem-by-theorem roadmap and provisional-to-body conceptual map; simplified provides only the correct high-level reading order and forward signposts. Simplified's local references are valid, but readers must navigate the body labels rather than the deleted detailed outline.

## Checks run

- `python3 compare_structure.py --out-dir .` → [checks.out](checks.out). Hashes, exact diff, inventories, reference resolution and parity assertions passed. The script uses only the Python standard library and reads central sources.
- `python3 pdf_text_locations.py` → [pdf-text-locations.out](pdf-text-locations.out). Fresh text extraction confirmed PDF identities, page counts, part starts and finding locations. This is **not** a visual/clipping review.
- Both candidate patches passed dry-run application and sequential application to an own-directory copy. Final patched copy: 4,378 lines, balanced display delimiters, SHA-256 `fe101f9c0ee2e8964980005934e50caf9ed34734ee5a4a037360f7d78ab68749`; central frozen hash remained unchanged. Full failures and reruns are preserved in [patch-checks.out](patch-checks.out): one initial hand-written patch was malformed and was regenerated, and one smoke test used a mistaken expected line count before the independent 4,378-line check passed.
- Machine-readable totals are in [structure-summary.json](structure-summary.json). Two validator-development failures (a part-prefix parser bug and the initially unmapped dependency-order display) and their successful rerun are recorded in [development-checks.out](development-checks.out).

No central Markdown, PDF, generator, Lean file, Git object or other member's file was modified. The candidate patches target the simplified output for review only. Because these manuscripts are generated, any accepted repair must be transferred to the appropriate unique source/generator location and rebuilt by the coordinator, not maintained solely as an output edit.

## Scoped recommendation and uncovered checks

- **Shortest reading of the same main proof body:** simplified is structurally sound and has working navigation, subject to the two disclosed content reductions.
- **Maximum zero-citation mathematical content and assembly/dependency audit trail:** expanded is preferable as frozen; in particular it alone retains the full relative-entropy equality-case proof.
- **Strict expanded/simplified parity:** use expanded or apply accepted minimal repairs; do not describe simplified as merely deleting duplicates without qualification.
- **Citation-bearing provenance, literature context and E8 evidence/formal-coverage discussion:** current E8 is the appropriate version; this structural audit does not compare its mathematical correctness against the zero-citation body.

I did not rerun deterministic builds, the numerical suite or Lean modules; those belong to directions A/J/K. I did not perform full rendered-page visual inspection (M/N), a fresh proof-by-proof mathematical audit (C–G/O), or a theorem-level 38-result E8 coverage map (J). PDF page numbers here are fresh text-extraction locations only. Accordingly, this report makes no blanket error-free, visual-clearance, Lean-completeness or observational claim.
