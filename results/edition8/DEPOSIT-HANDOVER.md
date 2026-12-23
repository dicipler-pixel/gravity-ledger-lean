# Edition 8 deposit — handover (everything you need to do it yourself)

22 December 2026. The three major repairs, complete open-parts closeout and comparative-synthesis wording repair are applied and the files are rebuilt
(see all dated sections of `E8-ERRATA.md`). The 21 December errata remain in force. Nothing below has been uploaded anywhere.

## 1. Files to attach

All in `results/edition8/`:

| file | bytes | sha256 |
|---|---:|---|
| `Gravity_Paper_Edition_8.pdf` | 779339 | `7f55969a130af11b4ca54966353aaee7c7d766f2c59acf3f3dc81e0264ec01da` |
| `Gravity_Paper_Edition_8.html` | 636941 | `14f193bfe877cabe51a09bcebdefe371e5f6098f0acb44ae0a5348707075b4b0` |
| `Gravity_Paper_Edition_8_source.zip` | 301808 | `33794c7150afd7df9a9fbc71cfdc78822899edfaab7c8dcc9700877ba9cf5c44` |

(`Gravity_Paper_Edition_8_source.zip` is new — it holds `e8.md`, `build_edition8.py`,
`check_bridge.py/.out`, `fig1.png`, `fig2.png`, `EDITION-8-CHANGES.md`, `E8-ERRATA.md` and the
description file. It is optional; the PDF and HTML are the paper.)

The nine-member ZIP is a source supplement, not a self-contained generator checkout. The bundled
`build_edition8.py` also requires `.scratch/e8/e7_figs.md` (119,799 bytes; SHA-256
`df29576637b29b8c413a759deacd6c2864c04fc7955e63920db042684f0b2dd4`), which is retained in the
repository but is not a ZIP member. The generator produces Markdown only; the exact HTML/PDF
rendering recipes are not included in the ZIP. From the repository root, a scratch-output
regeneration check is:

```bash
python3 results/edition8/build_edition8.py \
  .scratch/e8/e7_figs.md .scratch/e8/e8-regenerated.md
cmp .scratch/e8/e8-regenerated.md results/edition8/e8.md
```

## 2. Zenodo route A — new version of the paper record (keeps concept DOI 10.5281/zenodo.22023237)

1. Open record **22959910** (Edition 6) on zenodo.org → **New version**.
2. Delete the three inherited files (Edition 6 PDF/HTML/ZIP), then upload the three files of §1.
3. Replace the **Description** with the HTML block in §4 below.
4. Set **Publication date** = `2026-12-22`. Leave Title/Keywords/License/Resource type as inherited
   (or use the Edition 8 title: *The Ledger Outlives the Metric: Finite projector walls, source
   response, and the assumptions behind gravitational recovery*).
5. **Publish**. The new record takes the next number in the same concept; 22959910 becomes the
   previous version.

### Optional but planned: fix the two old descriptions

* **22088625** (the 62-page deposit): replace the sentence
  `We identify the operator-side object that licenses two recent programmes deriving gravity from relative entropy, and we measure where that license expires and what survives its expiration.`
  with
  `We identify a trace-log functional whose full-contour limit coincides with the Lagrangian of two recent programmes deriving gravity from relative entropy, and we measure where the coincidence fails and what survives its failure.`
  and replace `63 pages` with `62 pages`.
* **22959910** (Edition 6, 30 pages): same sentence replacement, and `63 pages` → `30 pages`.

In the Zenodo web UI: record → Edit → change description → Save → Publish.

## 3. Zenodo route B — GitHub release (own Software record; separate concept DOI)

Zenodo archives a repository only on a GitHub *release*, and the repository must first be enabled
at zenodo.org → account → GitHub (zenodo.org/account/settings/vcs/github/). The release produces a
**Software** record (a zip of the repo at the tag) under a new concept DOI — it does **not** add a
version to 22023237.

1. Put the paper in the repo (e.g. copy `Gravity_Paper_Edition_8.pdf` and `.html` into `paper/`),
   and add a `.zenodo.json` at the repo root (template in §5).
2. Commit and push.
3. GitHub → Releases → *Draft a new release* → tag e.g. `v8.0.0` (or `edition-8`; a release creates
   the tag) → title *The Ledger Outlives the Metric — Research Edition 8* → notes: paste the
   description text from §4 → Publish release.
4. Wait for Zenodo to ingest it; the record's DOI appears in the Zenodo GitHub page.

## 4. Description HTML (paste as the Zenodo Description)

```html
<p><strong>The Ledger Outlives the Metric: Finite projector walls, source response, and the assumptions behind gravitational recovery</strong></p>
<p><em>Research Edition 8 · 22 December 2026 · 43 pages, 2 figures · supersedes Edition 6 (Zenodo record 22959910)</em></p>
<p>A finite operator can preserve an isolated spectral subspace and an analytic spectral record while a specified real trace form on its projector tangents loses positivity. We give the full finite proofs, distinguish orthogonal-projector geometry from complex-idempotent geometry, and exhibit a moving rank-one projector whose trace form crosses a wall without an exceptional point. An exact equal-trace identity strengthens the overlap theorem: differentiability at the base point, rather than a second derivative, suffices for a negative tangent direction to force two-sided local overlap above the orthogonal rank cap. The corresponding seven-declaration Lean development is recovered from its verified GitHub revision. Source insertions give a second layer of information: a selected trace-log derivative can recover a positive spectral subspace under calibrated, positive self-adjoint hypotheses, while an oblique example defeats that positivity. Comparison of all four Zenodo deposits identifies a necessary correction: a log-determinant source Hessian is a susceptibility, not a spatial force. We supply the distinct quadratic-energy elimination that would produce a force after a physical Green function and source calibration are specified. A block-coupling identity also connects the positive unitary tangent, the negative similarity tangent, and the zero-time memory weight of the current Universal Projector Geometry manuscript. Einstein, Newton and MOND reconstructions retain explicit additional assumptions. The resulting paper is a finite operator theory with conditional gravitational applications; a unified covariant gravitational model remains a separate construction. Edition 8 adds one physical instance of the coupling weight. The linearised neutrino collision operator of the companion paper is a cut whose weight E<sub>B</sub> = ‖PH(1−P)‖<sub>F</sub>² equals k²/3 = c<sub>s</sub>²k², the square of the radiation sound speed, and the kept population obeys Ȧ² ≤ 4E<sub>B</sub>A(1−A) (Propositions 34–36). It also restores a repaired exponent measurement: the integrated line element scales as d<sup>1+n/2</sup> with <i>n</i> read from the soft eigenvalue, matching the prediction to 0.11% and 0.40% at a stated 1% tolerance.</p>
<p>Appendix C lists the changes in this edition and the withdrawn wording; Appendix D is a curated eleven-item recovery index, not an exhaustive census, and includes D3 Propositions 9 and 17. The 22 December 2026 major-fix revision corrects the selected-trace and exponent-scope statements and preserves the corrected pre-deposit errata of 21 December 2026.</p>
```

## 5. `.zenodo.json` template for route B

```json
{
  "title": "The Ledger Outlives the Metric — Research Edition 8",
  "description": "<p><strong>The Ledger Outlives the Metric: Finite projector walls, source response, and the assumptions behind gravitational recovery</strong></p> <p><em>Research Edition 8 · 22 December 2026 · 43 pages, 2 figures · supersedes Edition 6 (Zenodo record 22959910)</em></p> <p>…paste the §4 text here…</p>",
  "creators": [{"name": "Beasley, Jeromie", "orcid": "0009-0006-4645-5643"}],
  "upload_type": "publication",
  "publication_type": "preprint",
  "publication_date": "2026-12-22",
  "version": "8",
  "license": "cc-by-4.0",
  "access_right": "open"
}
```

Notes: Zenodo's GitHub release default is `upload_type: software`; `.zenodo.json` overrides it (the
example in Zenodo's docs uses `"upload_type": "software"`, other upload types are accepted by the
deposit schema). If you leave `.zenodo.json` out, Zenodo uses `CITATION.cff` (title "The Ledger
Outlives the Metric: Lean proofs", version 1.0.0) — which names the code, not Edition 8.

## 6. What was prepared earlier and still works if you get a token

`results/edition8/deposit_edition8.py` — `ZENODO_TOKEN=… python3 results/edition8/deposit_edition8.py deposit`
(new version of 22959910, uploads the three files, sets the §4 description and date, publishes) and
`fix-desc` (the two old descriptions in §2). `verify` prints the public record chain.
