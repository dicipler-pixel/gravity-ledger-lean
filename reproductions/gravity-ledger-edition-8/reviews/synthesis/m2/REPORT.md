# M — Expanded PDF visual/structural review

## Outcome

The frozen expanded PDF has **two genuine right-margin overfull lines**, on physical/printed pages **19** and **103**. The page-103 defect is also present, with the same coordinates, on simplified PDF page **91**. Neither original line is clipped by the 612 pt physical page, but the Appendix B line leaves only **21.6 pt** of right white space and is not suitable as a claim of clean print layout.

A minimal two-source-file candidate repair is in `candidate/layout-source.patch`. It was tested locally without changing any central artifact. The repaired candidates retain **103/91 pages**, remove both overflows, change only the intended pages, and restore **70.8 pt** right ink margins at 300 dpi. The patch is a candidate for coordinator review, **not an applied or promoted artifact**.

No blank pages, missing text pages, page-edge ink, broken TOC destinations, footer collisions, unembedded fonts, or Unicode replacement/NUL extraction failures were found in the expanded original.

## 1. Frozen identities and scope

Verified directly:

| Artifact | SHA-256 |
|---|---|
| Expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| Expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| Simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| Simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| Zero-citation generator | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| Current E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |

The expanded original is Letter size, **612 × 792 pt**, 103 pages, unencrypted, PDF 1.7, created by LaTeX via Pandoc and produced by `xdvipdfmx (20250410)`. Physical and printed page numbers agree throughout.

Coverage was:

- **Every one of 103 pages** rendered independently at 120 dpi and analyzed at pixel level.
- Six contact sheets covering all pages, in `audit/contact-sheets/`.
- Positioned text extraction for **45,660 words / 5,846 lines**, plus plain and layout text.
- Higher-resolution 300 dpi review of expanded pages **19, 39, 60, 61, 79, 80, 99, 100, 103** and simplified page **91**.
- Targeted 300 dpi repaired-candidate pages expanded **19/103** and simplified **91**.
- Ten focused crops with hashes in `audit/crops/manifest.json`, including both original overflows, both repaired overflows, all table regions, and Example 8.16.

This was computational rendered-page inspection using rasters, ink bounds, positioned glyphs, and targeted crops. The contact sheets and crops are supplied for human follow-up; no separate human visual or screen-reader pass is claimed.

## 2. Confirmed layout defects

The nominal text block ends at approximately `x = 540 pt`. A conservative `xMax > 545 pt` screen isolates exactly two original lines; ordinary mathematical glyph overhang tops out at `xMax = 542.138574 pt`.

| Location | Exact evidence | Assessment |
|---|---|---|
| Expanded p19, §0.4 **Gap 4 — Numerical material with missing raw premises must be removed** | Text line at `yMin=288.476265`, `yMax=301.445462`, `xMax=554.99473 pt`: “Do not promote the historical restricted ansatz triples, fixed-probe threshold …”. Expanded source line **638**; underlying `D1-paper-skeleton-paper_part.md` line **624**. 300 dpi right ink margin **57.84 pt**. | Genuine overfull line, 14.99473 pt beyond nominal text edge; not physically clipped. |
| Expanded p103, **Appendix B** | Text line at `yMin=444.828265`, `yMax=456.042820`, `xMax=591.34873 pt`: “S8-verify-all.sh; its ledger and expected-output hashes are in S8-verification-checklist-simplify.md.” Expanded source lines **4836–4837**; underlying `build_single_paper.py` line **326**. 300 dpi right ink margin **21.6 pt**. | Genuine overfull line, 51.34873 pt beyond nominal text edge; not physically clipped, but unnecessarily close to page edge. |
| Simplified p91, **Appendix B** | Same text and `xMax=591.34873 pt`; simplified source lines **4349–4350**; same generator origin. 300 dpi right ink margin **21.6 pt**. | Same shared source defect, independently confirmed in the simplified PDF. |

Original and repaired crops are in `audit/crops/`. Original full-page metrics are in `audit/data/text_page_metrics.csv`, `audit/data/raster_page_metrics.csv`, and `audit/data/lines.csv`.

## 3. All-page geometry, fonts, and navigation

### Raster and page geometry

Across all 103 original expanded pages:

- Blank raster pages: **0**. Text-empty pages: **0**.
- Pages with ink on the physical edge: **0**. Pages with ink within 5 pt of an edge: **0**.
- Ink left margins ranged from **70.8 to 72.0 pt**; no page had less than 60 pt.
- Ink top margins ranged from **72.0 to 87.0 pt**.
- Footer-driven bottom ink margin was **42.0–42.6 pt**.
- Ink fraction ranged from **0.03103 to 0.09609**; no density outlier suggested a missing or accidentally duplicated page.
- Every page has exactly one footer equal to its physical page number. The minimum positioned body-to-footer gap is **13.49990 pt on page 68**; there is no footer collision.

These tests support the stated geometry findings, but ink density alone is not used as a proof that every mathematical line is correct.

### Fonts and objects

- **11 font resources** are listed; every one has `emb=yes`, `sub=yes`, and `uni=yes`.
- `pdfimages -list` reports **zero images**. Text, equations, and tables are vector content rather than page-image substitutions.
- The smallest fonts occur in mathematical scripts, not body prose. LMRoman5 contributes only five glyphs on page 22; Latin Modern Math supplies the small mathematical sub/superscripts.
- The file is **untagged** and has no metadata stream. This is an accessibility limitation, not silently converted into a visual-pass claim.
- `mutool clean -gg` completed with exit 0 and no diagnostics. Ghostscript attempts are recorded as failed checks below.

### TOC, outlines, and links

- Markdown headings: **119**. Outline titles: **119**. Their normalized sequence matches exactly.
- TOC hyperlinks: **119**. Every title matches its outline title.
- Every printed TOC page number agrees with both the hyperlink target and the named outline destination.
- Invalid or out-of-range link targets: **0**. Empty link text: **0**. External URLs: **0**.
- Named destinations: **446**, including page, section, item, and equation destinations.

Machine-readable results are in `audit/navigation-summary.json`, `audit/data/toc_checks.csv`, `audit/data/all_links.csv`, `audit/data/pdfdests.txt`, and `audit/data/font_usage.csv`.

## 4. Equations, tables, code, and text extraction

The expanded source contains **625 display-math blocks**, four Markdown tables with **43 data rows**, and two fenced code blocks. No display-math/table line beyond the two prose defects exceeded the conservative 545 pt screen.

The four tables were checked on rendered pages:

| Source lines | PDF page(s) | Data rows | Content |
|---|---:|---:|---|
| 1604–1608 | 39 | 3 | Moving-wall location, real trace form, count, trace-log |
| 2724–2735 | 61 | 10 | Part III premise/use ledger |
| 3701–3718 | 80 | 16 | Cut premise/status/use ledger |
| 4743–4758 | 99–100 | 14 | Screen ingredient/status/use ledger |

All rows and columns are present, with no table-derived overfull line or page-edge clipping. See `audit/table-and-example-review.json` and the table crops.

The supplied `single-paper-expanded-pdf.txt` is current: a fresh independent `pdftotext -layout` extraction is **byte-identical**, SHA-256 `d4709c6a351783299a8f340f0a25582fa7c8c5acb3ba8584def233bb91a096b7`. No replacement characters or NULs were extracted.

A naive ordered prose-token control failed at Definition 0.3 because PDF extraction moves “are distinct objects” around a hatted matrix symbol. That failure is retained, not misreported as missing content. The final layout-aware fragment control tested **1,199 prose fragments of at least six tokens**:

- **1,165** matched automatically.
- **33** residuals were table-derived reading-order flags, resolved against the rendered table rows.
- One residual was Example 8.16 on page 79. Positioned lines show the intended rendered order: the “But … even though” line followed by “the norm is initially decreasing …”. Accented mathematics changes extraction order, not the visible wording.
- Unexplained residual omissions after rendered review: **0**.

This is a text-presence control, **not a semantic verification of mathematical extraction** and not a proof of the 625 equations. Screen-reader reading order can differ from visual order, as these examples demonstrate.

## 5. Independent build reproduction

The correct PDF layout command was established empirically, using only local outputs:

```bash
pandoc candidate/expanded-original.md \
  --pdf-engine=xelatex --toc --toc-depth=3 \
  -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true \
  -o candidate/expanded-original-rebuilt-11pt.pdf
```

A default 10 pt attempt produced **90 pages**, so it was rejected as a geometry match and was not used to assess patches. The 11 pt build produced **103 pages**, exactly the same **5,846 positioned text lines**, and **identical PNG hashes for every one of the 103 pages at 120 dpi**. Patch tests therefore use a verified visual baseline rather than an assumed Pandoc command.

## 6. Minimal candidate repair

`candidate/layout-source.patch` changes only:

1. `results/zero-citation/D1-paper-skeleton-paper_part.md`: split “Do not promote” into two sentences, giving TeX a safe break before the long threshold math without changing the threshold or meaning.
2. `results/zero-citation/build_single_paper.py`: end the runner sentence after `S8-verify-all.sh` and put the ledger filename in a separate paragraph. No filename, command, version, or verification claim changes.

Assembled diffs are also supplied for inspection as `candidate/expanded-assembled-final.patch` and `candidate/simplified-assembled-final.patch`; the **source patch**, not the assembled-only patches, is the durable repair.

Validation results:

| Check | Expanded candidate | Simplified candidate |
|---|---:|---:|
| Pages | 103 | 91 |
| Positioned lines above 545 pt | 0 | 0 |
| Global maximum `xMax` | 542.138574 pt | 542.138574 pt |
| Changed pages versus frozen positioned lines | 19, 103 only | 91 only |
| All other positioned lines | Identical | Identical |
| Repaired right ink margins at 300 dpi | 70.8 pt on both pages | 70.8 pt on p91 |
| Page-edge ink | 0 | 0 |

The two-file patch applied cleanly in an independent local patch-test mirror. Running the patched generator there reproduced both variant-D Markdown files byte-for-byte:

- Expanded candidate Markdown: `4a3d5d4560cd0dd8aa441346101986d5b8ab1bc7e16526df6d6d86ec5a367d2a`.
- Simplified candidate Markdown: `085e6bf961c74bd386781f1e1e67c22adbace98e56dbca3e690e73552eb90c58`.
- Expanded candidate PDF (latest reproduction): `cfff104735f3c1d6d5cf8b43340d7ad2196f2059fe910a352107b1c6ae422d7b`.
- Simplified candidate PDF (latest reproduction): `8d12201580461d5b252bc619ff13ed411ddd7068ef12c8ef59318610a050b6e1`.
- Source patch: `58197bb0363981961b9bedd2a7b076fdbc5c2ce80964ae32a2b4a1c1f1202ca9`.

PDF hashes identify the local candidate files only; they are not proposed replacement frozen identities.

### Rejected patch attempts

Full negative results are retained in `candidate/rejected-and-accepted-variants.json` and `candidate/patch-evaluation-failed-variant-1.json`:

- Splitting only the threshold math spans left p19 at `xMax=553.776730 pt`; changing only the Appendix semicolon worsened Appendix pages to `593.868730 pt`.
- Variant A fixed p19 but sent Appendix p103 to `xMax=612.807325 pt`, beyond the physical page; filename extraction truncated at “simp”.
- Variant C reached `615.327325 pt` and was likewise rejected.
- Only variant D is recommended for coordinator consideration.

## 7. Failed checks and limitations

Failed or rejected checks are retained, including:

- `audit/navigation-run-initial-failure.out` and `audit/navigation-run-pageparse-failure.out`: initial font-table and TOC-number parser failures, followed by corrected checks.
- `audit/text-coverage-run.out` and the earlier `audit/prose-fragment-run-*failure.out` files: extraction-order and preprocessor false positives, followed by rendered resolution.
- `audit/data/ghostscript*.stdout/stderr`: Ghostscript 10.06.0 consistently exited 1 with `Permission denied` / `undefinedfilename`, including on an owned local copy and with `-dNOSAFER`. **No Ghostscript validation is claimed.** Poppler rendering/extraction and mutool rewriting succeeded.
- `candidate/rebuild-original-10pt-geometry-failure.log` and rejected patch records.

Direction M does **not** provide a mathematical correctness audit, Lean coverage judgment, citation/self-containment judgment, or recommendation between expanded, simplified, and E8 for scientific use. The full simplified PDF was not independently reviewed page by page here; only its identity and targeted page 91 defect/repair were checked. Those tasks belong to the other directions.

If the coordinator accepts the layout repair, the minimal next step is to apply `candidate/layout-source.patch`, regenerate both manuscripts and PDFs with the verified 11 pt command, update manifests/hashes, and rerun the full all-page gate. The current report does not apply that patch or promote the optional zero-citation artifacts.

## 8. Reproduction and evidence map

From this member directory:

```bash
bash run_all.sh                       # core frozen-PDF rerun; writes checks.out
bash candidate/reproduce_candidate.sh # local mirror generator + candidate PDFs
python3 validate_review.py            # consolidated expectations; exit 0 here
```

Key files:

- `checks.out`: **36 expected outcomes verified, 0 unexpected failures**, with defects and XFAILs shown explicitly.
- `run_all.out`: full core end-to-end rerun output (exit 0); `candidate/reproduce_candidate.out`: full candidate regeneration/rebuild output (exit 0).
- `inspect_expanded.py`, `analyze_layout.py`, `audit_navigation.py`, `check_prose_fragments.py`, `validate_review.py`: independently runnable checks.
- `audit/summary.json`, `audit/layout-summary.json`, `audit/navigation-summary.json`: headline counts.
- `audit/data/`: commands, positioned words/lines, page/font/link/footer metrics, independent extraction, and failed Ghostscript logs.
- `audit/renders/`: all-page and targeted rasters; `audit/contact-sheets/` and `audit/crops/`: review images.
- `candidate/layout-source.patch`: minimal durable candidate repair.
- `candidate/final-patch-evaluation.json`, `candidate/rejected-and-accepted-variants.json`: accepted-candidate measurements and rejected alternatives.
