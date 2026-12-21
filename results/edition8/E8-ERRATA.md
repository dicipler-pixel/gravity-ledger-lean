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
