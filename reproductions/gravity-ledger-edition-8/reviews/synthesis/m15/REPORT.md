# Direction N — Simplified PDF visual/structural review

## Outcome

The frozen **91-page simplified PDF is readable, complete as a rendered artifact, and correctly navigable**, with one genuine layout defect:

* **Simplified p. 91, Appendix B:** one reproducibility filename forces a line **51.349 pt past the nominal right text edge**. It remains inside the physical page and is not clipped. The identical defect occurs on **expanded p. 103**.
* The comparison also found an **expanded-only p. 19** margin overflow of **14.995 pt** at the long fixed-probe decimal. This passage is not in the simplified body.

I found no blank pages, physical-edge clipping, missing printed page numbers, broken TOC destinations, or unembedded fonts. All four tables are present, including repeated headers on the two split tables. Ten extraction-bounding-box overlap candidates were retained and inspected; they arise from split accent/radical/math boxes rather than additional physical-page overflow.

Two minimal candidate hard-break patches remove every `Overfull` warning without changing either page count. They were tested only on member-owned copies; **no central artifact was edited and no optional artifact is promoted**.

## 1. Frozen identities and scope

| Artifact | Verified SHA-256 | Pages / size |
|---|---|---:|
| `single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | 4,368 lines |
| `single-paper.pdf` | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 pages; 407,583 bytes |
| `single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | 4,855 lines |
| `single-paper-expanded.pdf` | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 pages; 459,565 bytes |

Every simplified and expanded page is unrotated US Letter, $612\times792$ pt, with identical MediaBox and CropBox. The simplified PDF has no raster images, encryption, forms, or JavaScript. MuPDF `clean -gg` completed successfully.

This is direction N, not a mathematical-proof, source-completeness, Lean, citation, or E8-content audit. I rendered all 103 expanded pages for the requested comparison, but this does not replace direction M's dedicated expanded review.

## 2. Independent method

1. Recomputed hashes and `pdfinfo`/page-box inventories.
2. Rendered **all 91 simplified pages and all 103 expanded pages at 120 dpi** with Poppler 26.01.0; every simplified raster is $1020\times1320$ px.
3. Re-ran `pdftotext -layout` and `-bbox-layout`. Fresh layout extraction is byte-identical to the repository extraction:
   * simplified `995cf9151d825982a2eab9d3618d48d4df0dd4b02406907a09fa28163d757068`;
   * expanded `d4709c6a351783299a8f340f0a25582fa7c8c5acb3ba8584def233bb91a096b7`.
4. Measured actual raster ink and text boxes on every simplified page; checked physical edges, nominal margins, blank/sparse pages, footer numbers, severe horizontal overflow, and line-box overlap candidates.
5. Independently ran Ghostscript 10.06.0 `bbox` over all 194 pages. No page has ink outside its MediaBox.
6. Resolved every bookmark and link annotation through MuPDF/named destinations and compared printed TOC numbers with actual target pages.
7. Rebuilt both PDFs in scratch with Pandoc 3.12 and XeTeX/TeX Live 2025. The exact visual recipe is:

   ```bash
   pandoc INPUT.md --toc --pdf-engine=xelatex \
     -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true -o CANDIDATE.pdf
   ```

   For each edition, the candidate has the same page count, **byte-identical extracted text, and zero different RGB pixels on every page**. Binary PDF hashes differ because timestamps/font-subset prefixes are not stable; binary reproducibility is not claimed.

All simplified pages appear in six contact sheets and an ASCII raster census. The 26 changed/reflowed pages and every flagged page are also saved at full 120-dpi resolution. I used these rendered artifacts plus raster/box/text diagnostics; no interactive image viewer or OCR was available, so this is not a claim of human PDF/UA or screen-reader certification.

## 3. Simplified structure and navigation

Physical-page map (parts can begin midway down a page):

| Pages | Content |
|---|---|
| 1–3 | Contents; title and Part 0 begin on p. 3 |
| 3–7 | Title and Part 0, dependency architecture/global premises |
| 8–17 | Part I, operators and tangent geometry |
| 18–39 | Part II, reciprocity, moving wall, source response |
| 39–50 | Part III, stress, scalar baselines, logarithmic records |
| 50–59 | Part IV, offset speed limit and relative entropy |
| 59–69 | Part V, neutrino cut |
| 69–78 | Part VI, Einstein leading term |
| 78–89 | Part VII, conditional spectral-screen model |
| 89–91 | Appendix A; Appendix B begins on p. 91 |

Navigation checks are exact:

* 100 Markdown level-1–3 headings = 100 outline entries, in the same order.
* 100 outline destinations exist, and each target page contains its heading.
* 100 internal link annotations resolve inside the page and match the outline sequence.
* 100 visible TOC entries have printed page numbers equal to their resolved targets.
* Printed footers equal the physical page number on all 91 pages.

Data: [visible-toc.tsv](evidence/visible-toc.tsv), [toc-links.tsv](evidence/toc-links.tsv), and [layout-checks.out](evidence/layout-checks.out).

## 4. Expanded comparison and changed-page coverage

After removing only the footer and normalizing whitespace:

* **65 simplified pages have exact expanded-body counterparts and are pixel-identical outside the footer:** simplified p. 6 ↔ expanded p. 17, and simplified pp. 28–91 ↔ expanded pp. 40–103.
* The isolated p. 6 match is repeated premise content, not a claim about sequence position.
* **26 pages have changed or reflowed bodies:** simplified pp. 1–5 and 7–27. Every one has a standalone raster in [changed-pages/](evidence/changed-pages/), a nearest expanded-page entry in [expanded-page-map.tsv](evidence/expanded-page-map.tsv), and a synopsis in [changed-page-index.txt](evidence/changed-page-index.txt).

This is a rendered-page map, **not** a proof that simplification preserved every premise or derivation; direction B must decide that substantive question.

### Tables

| Table | Markdown lines | Simplified pages | Expanded pages | Data rows |
|---|---:|---:|---:|---:|
| Moving-wall regimes | 1117–1121 | 26–27 | 38–39 | 3 |
| Regional premises | 2237–2248 | 49 | 61 | 10 |
| Cut premises | 3214–3231 | 68 | 80 | 16 |
| Screen premises | 4256–4271 | 87–88 | 99–100 | 14 |

Headers repeat on simplified pp. 27 and 88, and all rows are present in extraction. See [table-inventory.tsv](evidence/table-inventory.tsv).

## 5. Defect N1 — shared Appendix B right-margin overflow

**Location:** simplified PDF p. 91, Appendix B, paragraph beginning “The original 14-artifact referee suite”; simplified Markdown lines 4345–4350; generator line 327. Expanded PDF p. 103 has the same coordinates.

The affected extracted line is:

```text
S8-verify-all.sh; its ledger and expected-output hashes are in S8-verification-checklist-simplify.md.
```

Independent measurements:

* verbose XeLaTeX: `Overfull \hbox (49.4063pt too wide)` at simplified TeX lines 5968–5976 (expanded 6666–6674), once in each of four passes;
* Poppler line box: $x=72.000000$ to **591.348730 pt**, $y=444.828265$ to 456.042820 pt;
* nominal right text edge: 540 pt, hence **51.348730 pt beyond it**;
* physical right clearance: $612-591.348730=\mathbf{20.651270}$ pt;
* Ghostscript ink maximum on that page: 590.399982 pt.

Thus the line visibly invades the margin and approaches the paper edge, but **no glyphs are clipped or omitted**. Ghostscript confirms that no page ink falls outside the MediaBox. Before/after rasters: [appendix-b-before-after.png](evidence/appendix-b-before-after.png).

**Minimal candidate repair:** insert a Markdown hard line break (two trailing spaces) before `` `S8-verification-checklist-simplify.md`. `` in the generator's `VERIFICATION` string. Patch: [candidate-appendix-b-margin.patch](candidate-appendix-b-margin.patch). It changes presentation only, not mathematical or reproducibility content.

## 6. Defect N2 — expanded-only p. 19 numerical-threshold overflow

**Location:** expanded PDF p. 19, Part 0 “Gap 4 — Numerical material with missing raw premises must be removed”; expanded Markdown line 638; source `D1-paper-skeleton-paper_part.md` line 624.

The line ending in `fixed-probe threshold $\kappa_*=0.6271277514757786$,` has:

* XeLaTeX `Overfull \hbox (13.52841pt too wide)` at lines 1106–1114;
* Poppler $x$-maximum **554.994730 pt**, or **14.994730 pt** beyond the nominal edge;
* Ghostscript ink maximum 554.183983 pt;
* physical right clearance 57.005270 pt, so again no physical clipping.

The expanded-only front-matter passage is absent from the simplified edition. Before/after: [expanded-p19-before-after.png](evidence/expanded-p19-before-after.png).

**Minimal candidate repair:** put a Markdown hard break between `fixed-probe` and `threshold` in D1 line 624. Patch: [candidate-expanded-p19-margin.patch](candidate-expanded-p19-margin.patch).

## 7. Candidate-patch verification

[verify_candidate_patches.py](verify_candidate_patches.py) applies both patches only to a copied source tree, reruns both generators, builds both PDFs, and compares every page with the frozen render.

* Patched simplified Markdown SHA-256: `e2af19da09f1c1dbafaade5ff07cbe430a2ece542e6f281758a0b8b222850c3a`.
* Patched expanded Markdown SHA-256: `b4fcc1f9b12202ccdbd905448f9da0e08e0fa17c6006901b63495bb690448fac`.
* Both generator citation/editorial gates pass.
* Both PDFs have **zero `Overfull` occurrences**, unchanged 91/103-page counts, and no severe horizontal overflow.
* Only simplified p. 91 changes in text/raster.
* Only expanded pp. 19 and 103 change in text/raster; there is no downstream reflow.

Exact results: [candidate-checks.out](evidence/candidate-checks.out). These are repair candidates for coordinator review, not replacement editions.

## 8. Other layout, font, and extraction observations

* Eleven fonts in each PDF are embedded, subsetted, and have Unicode maps. No `.notdef`/replacement-character conclusion is inferred merely from font names: actual extraction has zero U+FFFD, NUL, or illegal control characters.
* The simplified PDF is **untagged**. Stable `pdftotext` output does not imply accessible reading order. Accents, hats, radicals, subscripts, and matrices can be extracted out of visual order.
* Ten conservative line-box overlap candidates occur on pp. 4, 22, 28, 44, 54, 67, 85, and 89. Their text roles are split accent/radical/math boxes; full-page rasters and exact boxes are retained in [overlap-candidates.tsv](evidence/overlap-candidates.tsv) and `flagged-page-*.png`. They are not counted as additional clipping defects.
* The two simplified `Infinite glue shrinkage` warnings coincide with the moving-wall and screen table page splits (pp. 26–27 and 87–88). Repeated headers and complete rows are present. Two unique `Underfull` paragraph warnings remain; these are looseness warnings, not clipping.
* Apart from N1/N2, the rebuild logs expose no other `Overfull` warning. Small microtype/math bounding-box protrusions remain and are not misreported as the 49.4 pt defect.

## 9. Visual-scope recommendation and limits

For ordinary reading, the simplified PDF has fully checked navigation, 12 fewer pages, and one fewer identified margin defect than expanded. The expanded version retains useful assembly/audit front matter. Within this **visual/navigation scope only**, simplified is the cleaner reading copy after N1; expanded needs N1 and N2. This is not a recommendation to replace the citation-bearing E8 or promote optional zero-citation artifacts.

Not covered here: mathematical correctness, proof/premise completeness, hidden assumptions, citation fidelity, numerical/Lean claims, E8 layout or content, PDF/UA accessibility, and human screen-reader testing. No original-author scientific script was run. No installation, commit, central edit, or artifact promotion occurred.

## 10. Reproduction and evidence index

Run from this member directory:

```bash
./run_checks.sh
```

The full rerun completed with exit 0 in about 150 seconds in the supplied VM. It requires Pandoc, XeLaTeX, Poppler, MuPDF, Ghostscript, Python/NumPy/Pillow, and `patch`; it writes only here.

Key records:

* [checks.out](checks.out) — consolidated exact current checks;
* [failed-checks.md](evidence/failed-checks.md) — rejected recipes, Ghostscript denials, and checker false positives;
* [layout-checks.out](evidence/layout-checks.out) — all-page layout/navigation/Ghostscript results;
* [rebuild-checks.out](evidence/rebuild-checks.out) — deterministic text/raster comparisons;
* [candidate-checks.out](evidence/candidate-checks.out) — independently rebuilt candidate repairs;
* [page-metrics.tsv](evidence/page-metrics.tsv), [overflow-lines.tsv](evidence/overflow-lines.tsv), and [expanded-overflow-lines.tsv](evidence/expanded-overflow-lines.tsv);
* [contact-sheets/](evidence/contact-sheets/) and [raster-ascii.txt](evidence/raster-ascii.txt) — all 91 pages;
* [changed-pages/](evidence/changed-pages/) — every changed/reflowed simplified page;
* [environment-and-syntax.out](evidence/environment-and-syntax.out) and [render-extract-rerun.out](evidence/render-extract-rerun.out).
