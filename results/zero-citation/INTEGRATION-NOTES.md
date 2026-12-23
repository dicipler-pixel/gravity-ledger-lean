# Integrated-paper coordinator notes (21 December 2026)

Current audit target: `single-paper.md`, 4,273 lines / 199,490 bytes, sha256
`672f85a5ce52f7f9ae51a2f46d8cf751faf912cb43ee4494f6c5006e955ee60f`.
Generator rebuild is deterministic and the citation/editorial scan passes. Draft PDF: 89 pages,
396,735 bytes, sha256 `b10788045669a899775726acc5684e910f05ee7b60da20d98fe8a1f37abd8afd`;
`single-paper-pdf.txt` was re-extracted and its opening/end inspected. This is not final sign-off.

## Repairs already made after the first build

- Removed two leading `.ultramath/...` provenance lines (D1 and D2) through the generator; the scan now
  rejects any later member-path residue.
- `D8-neutrino-cut-checks.py` now reads `D8-neutrino-cut-paper_part.md` instead of the member-local
  `paper_part.md`. The exact Appendix-B command was run from `results/zero-citation/`; output matched
  `D8-neutrino-cut-checks.out` byte-for-byte. Current script sha256
  `a9e14417c135a5215477830cd0501be00c9b31c0bd8d78da64af3372cfb7b222`.

## Required integration repairs prepared for the next build

Part 0's master ledger still named results whose detailed statements were removed with the old outline.
The accepted material for each is now collected in `integration-supplements.md` (117 lines, 6,879 bytes):
- Jordan/nilpotent block trace (`JORDAN`), with matrix dimension $d$ distinct from nilpotence order $m$;
- geometry/record/source scale corollary (`SCALE`), including the $\alpha^{-1}$ response;
- Gaussian normalization and eliminated hidden-block memory (`GAUSSIAN_MEMORY`), with $B_{\rm ur}$ and
  $B_{\rm cut}=B_{\rm ur}^\dagger$ kept orientation-safe;
- determinant phase wrap (`PHASE`), including $d\ge3$ for the root-of-unity example;
- general Schur identity (`SCHUR`): $\tau(C)=\tau(C_B)+\log(s_0/s_1)$, with the shorter formula only under
  $\det C_B=\det(I-C_B)$.

A direct symbolic/numeric spot-check of the Gaussian sign, memory norm/q signs, d=3 phase and Jordan block
passed (`.scratch/zero-citation/integration-supplements-check.out`). The next build must insert these
modules at their dependency points, and rename the top-level headings explicitly to Part I through Part VII
so the reading guide and headings agree. No source D-section is being edited; all changes belong in the
generator/supplement source followed by a rebuild and fresh PDF extraction.

Final integrated audit `smxxaustm` is reviewing the original target above. Its findings and these coordinator
repairs will be applied together, then the new integrated text will be rechecked.

## v2 build (applied)

The six supplements and Part I–VII headings are now applied. Current manuscript: 4,375 lines / 205,996 bytes,
sha256 `09f2dbf108d645a280bbbcb3b041d157f09088b98fa663079582d4c9a11c4429`. Deterministic rebuild matched.
Current PDF: 91 pages / 408,517 bytes, sha256
`dfb9d2d049cdcce106b1bfcc32daceb5e49deeb4b2f8632be9b1c0accc797fe9`; `single-paper-pdf.txt` regenerated.
Visual title/ToC and offset-formula pages were inspected successfully. The original v1 hash and the audit target
remain recorded above, so no finding is silently applied to the wrong text.

## v2.1 — Schur derivation made internal

The Schur supplement now proves the determinant identities by direct block-elimination matrices rather than
naming the Schur-complement theorem. Current manuscript: 4,381 lines / 206,268 bytes, sha256
`4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874`. Current PDF: 91 pages / 408,892 bytes,
sha256 `2d67966747b16e5031f2214f285f7e513bd527038d84872a5b127f1ad693b685`; `single-paper-pdf.txt` refreshed.
The build's citation, marker and supplement checks pass. Integrated audit `smxxaustm` remains pending; this is
still not final acceptance.

## Two retained versions — simplified and fully expanded

At the person's request, both versions are now kept; neither overwrites the other.

| Version | Markdown | Markdown sha256 | PDF |
|---|---|---|---|
| Simplified | `single-paper.md` — 4,381 lines / 206,268 bytes | `4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874` | `single-paper.pdf`, 91 pp / 408,892 bytes, sha256 `2d67966747b16e5031f2214f285f7e513bd527038d84872a5b127f1ad693b685` |
| Fully expanded | `single-paper-expanded.md` — 4,844 lines / 236,601 bytes | `3427df7a14cf9c828fecc9e5e8f11978e2c99edae2f92d2dbe0d6753471adf10` | `single-paper-expanded.pdf`, 102 pp / 458,229 bytes, sha256 `3e8380b54e053684051f26bccb196226a695078bd83d3ac48b444e4193e9fede` |

Rebuild commands:

```bash
python3 results/zero-citation/build_single_paper.py
python3 results/zero-citation/build_single_paper.py --expanded
```

The simplified file remained byte-for-byte unchanged when the dual-mode generator was introduced. The expanded
build retains D1's complete §0.2 theorem-by-theorem outline, §0.4 assembly dispositions and the explicitly
optional/under-specified DRIVE premise. Parts I–VII, integration supplements and both appendices are generated
from the same sources in both builds. Expanded PDF text confirms the full outline and assembly-gap headings.
The integrated audit's original target is still the earlier simplified draft; the expanded Part 0 is the already
reviewed D1 text, not an unexamined new mathematical branch.

## Final accepted state — superseding the draft tables above

The integrated audit `smxxaustm` is closed solved, 8/8 accepted (A–H). Current authoritative version table and
verification summary: `FINAL-STATUS.md`.

- Simplified: `single-paper.md` 4,368 lines / 205,414 bytes, sha256
  `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef`; PDF 91 pp / 407,583 bytes, sha256
  `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50`.
- Fully expanded: `single-paper-expanded.md` 4,855 lines / 237,359 bytes, sha256
  `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256`; PDF 103 pp / 459,565 bytes, sha256
  `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908`.

Final S8 (14/14) and D8 checks pass; both builds are deterministic; injected-citation negative controls fail as
intended. Accepted reports are in `final-audit/`. No commits, pushes or deposits.

## Comparative-synthesis revision — 22 December 2026

The full 16-direction comparison `smxz9bl8j` is closed solved with all reports accepted. The coordinator applied
its deduplicated source-level repairs, regenerated both modes twice, rebuilt both PDFs with the recovered
11 pt XeLaTeX recipe, and reran the mathematical, citation, numerical, Lean and fresh all-page gates. Current
authoritative version table and exact commands: `FINAL-STATUS.md`; full comparison:
`results/gravity-synthesis/REPORT.md`.

Current identities:
- Simplified Markdown: 4,440 lines / 212,557 bytes, sha256
  `a9304aabeaeb683a5ba3d2d89ec65d77ab4245e20cb8c694d02ca7f81a4fa222`; PDF 93 pp / 418,430 bytes, sha256
  `5cbd4dc8faab02a5fab1f9ffdb9292866e6950c03345ca9685678f07cfd73e75`.
- Fully expanded Markdown: 4,931 lines / 245,071 bytes, sha256
  `4d9f8ab9d2cb7c476d46f0890f9f6a647260408cc74cc346a7ab9a36e636f62d`; PDF 105 pp / 471,625 bytes, sha256
  `f4f0c5258d74609d98a301c4220969fab380fd4daabc8bd84b62c5ff0e3943ad`.

The new page counts follow from the integrated proof expansions. Both PDFs have zero `Overfull` diagnostics and
fresh all-page navigation/raster checks. Frozen pre-comparison inputs and all accepted reports remain under
`reproductions/gravity-ledger-edition-8/reviews/synthesis/`. No commits, pushes or deposits.
