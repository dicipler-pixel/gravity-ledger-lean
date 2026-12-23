# Edition 8 — errata and restoration candidates from the 18 Dec 2026 version hunt

Found by swarm `smxtaighr` (H2 m9; H3 m10) and verified by the coordinator.

## Errors in Edition 8 to fix before deposit

1. **Appendix D, last paragraph** (e8.md line 1138): "at $a=0.40$ six negatives survive Hermitising."
   D3 Appendix Z prints the Hermitised inertia as `(54, 0, 6)`, and `inert(g)` prints
   (positive, negative, zero) — the 60-dimensional count sums to 60. So six **zero** directions
   survive, **zero negatives**. E8 §3 already has the correct scientific caution; Appendix D
   contradicts it. (H2)
2. **§20** (e8.md line 809): "The present **Research Edition 7 is a new working manuscript**" — should
   identify Edition 8 and keep Edition 7 in the historical role. (H3)
3. **Orphaned references [25] and [26]** (Zhang et al.; Famaey–Pizzuti–Saltas): E6 §19 had the cluster
   caveat sentence that cited them; E8 removed the sentence but kept the two bibliography entries.
   Restore the caveat sentence (with its assumptions) or delete the entries. (H3)
4. **Lean-evidence paragraph** (§§11, 21) repeats E7's "no new local Lean build" account and does not
   mention the 18 Oct 2026 Lean-only review (`results/versions/gravity.md`). (H3)

## Restoration candidates from E6 / D3 (good work absent from E8)

- **D3 Proposition 9** (probe/parity degeneracy, D3 pp. 13–14) and **D3 Proposition 17** (eta /
  Agmon-angle spectral asymmetry, p. 16): the two numbered D3 results with no E8 counterpart
  (Appendix D lists nine; these are a tenth and eleventh). (H2)
- **E6 provenance map** (E6 §20 pp. 26–28, 25-family claim-transfer map), **E6 "bounded next theorem"
  admission/kill checklist** (§22 pp. 28–29), **E6 result-by-result verification matrices**, and
  **seven legacy E6 figures**. (H3)
- **D3 appendix evidence** (16 script/output pairs, 17 named gates): six gate identifiers survive in
  E8, eleven do not; all raw tables are absent from the PDF. Full extract in
  `results/edition8/H2-d3-output-evidence.txt`. (H2)
- D3-only empirical results and open problems (see `results/edition8/H2-D3-vs-E8.md` §5 and
  `results/reading-notes/09-D3-appendices.md`).

## Do NOT restore (superseded or known defective in D3/E6/E7)

- E6 Theorem 8 / Corollary 9 `$C^2$` wording; E6 Theorem 26's weaker domain; E7 Theorem 13's missing
  trace hypothesis; the E6 PDF's unsquared Rostami coefficient; D3 "unchanged at every rotation",
  "3.019 in every case", the 120-point rotation claim, "Gauss-map 1.9905/0.9953" (no gate), and the
  other P0–P2 items in `REPAIR-LIST.md`.

## Applied — 21 December 2026

All four errors above were fixed in `e8.md` and identically in the generator `build_edition8.py`
(the generator was re-run: `python3 results/edition8/build_edition8.py .scratch/e8/e7_figs.md results/edition8/e8.md`),
and the PDF, HTML and text extraction were rebuilt:

1. **Appendix D caution** now reads: "at $a=0.40$ the Hermitised inertia is $(54,0,6)$ — six zero
   directions and zero negatives — while the pairing inertia becomes $(28,32,0)$." (§1)
2. **§20** now reads "The present **Research Edition 8 is a new working manuscript**, not a published
   Zenodo version; Edition 7 (4 October 2026) is the working manuscript from which it was built." (§2)
3. **§19** restores the Edition 6 cluster caveat with its assumptions: "A 2026 cluster mass study
   estimates a large baryonic share under its stellar-remnant assumptions [25], while a separate
   cluster-lensing analysis retains a discrepancy [26]; they are different samples and assumptions,
   not a solved universal cluster test." (§3)
4. **§§11 and 21** now record the 18 October 2026 Lean-only review (`Gravity_Lean_Codex_Review_20261018.zip`):
   warning-as-error source checks and build, independent `leanchecker` replay, exact 30-name inventory,
   axiom union restricted to `Classical.choice`, `Quot.sound` and `propext`, four mathematical
   false-control rejections and eight verifier regression tests; same `GravityOverlap.lean` hash and a
   `Gravity.lean` removing five warning causes with theorem statements and hypotheses unchanged; logs
   read, not rebuilt; numerical gates not rerun. (§4)

A short "Errata applied before deposit (21 December 2026)" paragraph was added to Appendix C.

Rebuilt artefacts (`results/edition8/`): `e8.md` 133,117 B sha256 `b2bae822…c04d512`;
`Gravity_Paper_Edition_8.html` 489,371 B sha256 `ef8dcfb8…068e5e4`; `Gravity_Paper_Edition_8.pdf`
702,872 B, 36 pp, sha256 `7b645895…1cce2fbf`; `e8_pdf.txt` (`pdftotext -layout`) 145,553 B.
`check_bridge.py` exit 0, output byte-identical to `check_bridge.out`; 45/45 HTML anchors resolve.
Originals are kept in `.scratch/e8/errata_backup_20261221/`. The restoration candidates above and the
other H2 P0 suggestions (App. D items 1 and 8 qualifications; §5 isospectral sentence) were not part
of this errata list and were not applied.

## Applied — 22 December 2026 major-fix repair

The three confirmed major defects and their directly related contour/proof issues are repaired in both `e8.md` and
`build_edition8.py`; the generator's output is byte-identical to the delivered Markdown.

1. **M5-01, M5-02 and I-05 — Theorem 13.** The full-resolvent parenthetical is replaced by a selected
   finite-rank trace, with bounded-operator and contour-boundary hypotheses, a rank-$k$ trace-norm estimate and
   the $\ell^2$ counterexample $H=\operatorname{diag}(0,2,2,\ldots)$. The finite-matrix theorem and its
   full-trace equivalence remain.
2. **I-03 — Appendix D item 1.** The universal Hermitian/gain–loss rules and “only externally testable
   prediction” claim are withdrawn. Historical values are model/path-specific; quartic, odd and flat-zero controls
   delimit the finite-order statement. The related M7-I1/I2 display issues in §8.1 are also corrected by using
   $\sqrt{|\lambda_{\min}|}$ and the explicit leading constant. No numerical table entry changes.
3. **I2 — curated restoration.** Appendix D now calls itself a non-exhaustive curated list of eleven items.
   Item 10 restores D3 Proposition 9 with the opposite-parity hypotheses, rank pre-check and actual 0.4/0.3 widths;
   item 11 restores D3 Proposition 17 with separate curl/eta and elliptic determinant hypotheses and `[C]` scope.
   D3 references [24]–[26] are appended as Edition 8 [29]–[31]. No new global proposition or Lean theorem is
   invented.
4. **Fresh Lean provenance.** The exact original-hash modules and Proposition 19 declarations were compiled with
   installed Lean 4.35.0. All 32 axiom reports use only `propext`, `Classical.choice` and `Quot.sound`; targeted
   fresh `leanchecker` runs passed for `Gravity`, `GravityOverlap`, `Paper.Gram` and the finite selected-trace
   regression, and all four original false controls were rejected. The selected-trace regression is finite and is
   not Theorem 13. A full `leanchecker Paper` run was killed (exit 137), and the pinned 4.33.0 workflow was not
   rerun locally. The 18 October review and the 21 December errata remain historical facts.

**Numerical regression.** The copied independent m14 suites give 111/111, 18/18 and 23/24 comparisons (152/153
overall); the known F05 cross-method mismatch is retained. Independent repair witnesses pass for selected-trace
divergence/identity, exponent orders, parity and finite branch algebra. Historical Appendix D and elliptic eta
computations were not rerun. The generator/Markdown comparison, 45/45 internal HTML anchors, MathML conversion,
PDF extraction and nine-member ZIP checks pass. Only Pandoc's pre-existing `--mathml` deprecation warning remains.

**Rebuilt artefacts (40 PDF pages).**
- `e8.md`: 149156 bytes; SHA-256 `06e3af48d9335d2ea8db586487e58d21965070ab9d5f0428f057cecdaef28921`.
- `build_edition8.py`: 44149 bytes; SHA-256 `406f9de5e061e90da1ee528a16ef59af1d395790562e08a062a9c68e8a6baa32`.
- `Gravity_Paper_Edition_8.html`: 560761 bytes; SHA-256 `62ad9c7f3da443fcd9f62b3c7f1d51b34dd7a26aee75e70f4f06ac4eacb95a9d`.
- `Gravity_Paper_Edition_8.pdf`: 752072 bytes; SHA-256 `bd93ee56debf091029f6178d2525ec95f88d53062e97d1e3dab65014f73a16ce`.
- `e8_pdf.txt`: 162389 bytes; SHA-256 `0b3f3e48281ca459900a0de862db46d04d9c5b9f1bd11a9a345917e45639d0fe`.

The source ZIP's current hash is recorded only in `DEPOSIT-HANDOVER.md`, which is not a ZIP member, avoiding a
self-referential archive hash. Unrelated minor and suspected review issues are not declared resolved by this
three-major-fix repair.


## Applied — 22 December 2026 open-parts closeout

All 17 confirmed minors that remained after the three-major-fix repair are now repaired in both live sources, and
all four suspected issues have evidence-bounded resolutions. The complete direction-by-direction reports and fresh
checks are archived in `reproductions/gravity-ledger-edition-8/reviews/open-parts/`.

1. **Statement/provenance repairs.** Forward time, $m
e n$, constant sectional curvature, irreducible clock/shift,
   transported logarithm branch and explicit derivative invertibility are stated. Appendix D's sole-cause inertia
   interpretation is withdrawn, scalar versus entrywise zero orders are distinguished, and the nineteen wall-bearing
   instances among twenty are named. The stale `Gravity.lean` C² header is corrected without changing any
   declaration or proof; original and corrected source hashes are both recorded.
2. **Citation and metadata repairs.** VOTKP v2.9 is identified by the Edition 6 lineage and matching public PDF
   checksum. The unused Ozawa–Schomerus entry is removed and [10] is reused for VOTKP; [18]–[24] receive real
   callouts, leaving continuous references 1–31. Governing versions and October/November/December evidence are
   dated. The October 29/60/119 inventory and December 43 latest-record count are reconciled exactly. The private
   corpus and nine-entry ZIP are distinct.
3. **Protocol repairs.** The full seed/draw protocol, Gram matrices, contour/step/norm details and targeted soft
   orientation are printed. Restricted inertia uses its D3 operating points and relative threshold $10^{-10}$. The
   Edition 6 source/probe checker is a comparison protocol only; no October runtime protocol is inferred. Both FD
   spreads and F05 remain on record, with a fresh non-subtractive $O(h^2)$ witness.
4. **Formal supplements.** R4 and R37 join R8/R9/R21 at statement level (**5/38**). R13's six-module/41-declaration
   package is explicitly partial, and R22 is not formalized. The integrated root build audits 38 named theorem
   declarations, standard-only axioms and four false controls, with all five targeted `leanchecker` runs passing.
   The separate R4 main/control, R37 and R13 audits also pass. Local 4.35.0 remains distinct from pin 4.33.0.
5. **Fresh numerical evidence, not blanket N4 closure.** Appendix D gives 238/248 primary comparators, including
   149/149 Newton/area and 23/23 inertia checks. Two clock comparisons fail only an overly tight tolerance and pass
   the separate printed-rounding audit. Eight Chebyshev exact-floor mismatches and two adversarial inverse-row
   biorthogonality failures are retained. External-neutrino printed-input arithmetic gives 71/71 and 28/28 checks.
   The 0.87 census, raw GR simulations/restart arrays, roughly-120-point rotation search and separate 87-theorem
   build remain unrerun. The original principal total remains 152/153.

**Current artifacts (43 PDF pages).**
- `e8.md`: 167340 bytes; SHA-256 `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c`.
- `build_edition8.py`: 80752 bytes; SHA-256 `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2`.
- `Gravity_Paper_Edition_8.html`: 636940 bytes; SHA-256 `8c4f38e7b0365fa1778fadc918e0ccc650141f1a10742076bb107cdc5b301e39`.
- `Gravity_Paper_Edition_8.pdf`: 779347 bytes; SHA-256 `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30`.
- `e8_pdf.txt`: 181064 bytes; SHA-256 `0bd7e779937c772772652cf68aae89834b95f463af5a5738bdfb308c7c0890bf`.

The nine-member source ZIP is rebuilt after these records are final; its current hash is recorded only in
`DEPOSIT-HANDOVER.md`. All 45 internal HTML anchors resolve, generator/Markdown and PDF-text rebuilds match, and the
source ZIP passes CRC/member identity checks. No commit, push, merge or deposit was made. No blanket error-free,
whole-manuscript formalization, empirical-validation or institutional Palomar claim is made.

## Applied — 22 December 2026 comparative-synthesis follow-up

The independent zero-citation comparison found one failed-to-land provenance wording repair in E8 itself:
§11 now says **“There are two inherited Lean modules”**, rather than “two relevant Lean modules”, in both
`e8.md` and the generator's `new_gravity_scope`. The historical `old_gravity_scope` replacement anchor is
intentionally unchanged. No theorem statement, proof, citation, numerical value or Lean source changed.

**Current artifacts (43 PDF pages).**
- `e8.md`: 167341 bytes; SHA-256 `922f016185decca9b02f8573d065bd7c0918a36ea36486128c5d5809ac685b5f`.
- `build_edition8.py`: 80753 bytes; SHA-256 `a83f4806ccdb04821e2572979866446e3183e68d7d5b1471038c55306c10f0a8`.
- `Gravity_Paper_Edition_8.html`: 636941 bytes; SHA-256 `14f193bfe877cabe51a09bcebdefe371e5f6098f0acb44ae0a5348707075b4b0`.
- `Gravity_Paper_Edition_8.pdf`: 779339 bytes; SHA-256 `7f55969a130af11b4ca54966353aaee7c7d766f2c59acf3f3dc81e0264ec01da`.
- `e8_pdf.txt`: 181065 bytes; SHA-256 `ad7f71db7718f739cd7c9a89cfe0ac4a818bc77e35e51c48b06f8520962bde94`.

The PDF was rebuilt from a directory containing `e8.md`, `fig1.png` and `fig2.png`, so both figures are present
and the only PDF-text change is `relevant` to `inherited` on page 17. HTML regeneration and all 45 internal
anchor checks pass. The source ZIP is rebuilt after these records are final; its current hash is recorded only
in `DEPOSIT-HANDOVER.md`. No commit, push, merge or deposit was made.
