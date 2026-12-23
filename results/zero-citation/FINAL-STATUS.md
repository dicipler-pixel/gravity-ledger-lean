# Final integrated-paper status (22 December 2026, comparative-synthesis revision)

## Deliverables

| Version | Markdown | PDF |
|---|---|---|
| Simplified | `single-paper.md` — 4,440 lines / 212,557 bytes; sha256 `a9304aabeaeb683a5ba3d2d89ec65d77ab4245e20cb8c694d02ca7f81a4fa222` | `single-paper.pdf` — 93 pages / 418,430 bytes; sha256 `5cbd4dc8faab02a5fab1f9ffdb9292866e6950c03345ca9685678f07cfd73e75` |
| Fully expanded | `single-paper-expanded.md` — 4,931 lines / 245,071 bytes; sha256 `4d9f8ab9d2cb7c476d46f0890f9f6a647260408cc74cc346a7ab9a36e636f62d` | `single-paper-expanded.pdf` — 105 pages / 471,625 bytes; sha256 `f4f0c5258d74609d98a301c4220969fab380fd4daabc8bd84b62c5ff0e3943ad` |

Generator: `build_single_paper.py`, sha256 `420d2ae0a2fedf8446fa09fc6e65319722a783f56d84a3d54f976eca85697a9a`.
Rebuild with `python3 results/zero-citation/build_single_paper.py` and append `--expanded` for the
fully expanded version. Each build has its own manifest. Both variants were regenerated twice and the
Markdown/manifests were byte-identical across the two runs.

These commands regenerate Markdown and JSON manifests only; they do not render PDFs. The verified visual
rendering recipe is:

```bash
pandoc results/zero-citation/single-paper.md --toc --toc-depth=3 \
  --pdf-engine=xelatex -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true \
  -o results/zero-citation/single-paper.pdf
pdftotext -layout results/zero-citation/single-paper.pdf results/zero-citation/single-paper-pdf.txt

pandoc results/zero-citation/single-paper-expanded.md --toc --toc-depth=3 \
  --pdf-engine=xelatex -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true \
  -o results/zero-citation/single-paper-expanded.pdf
pdftotext -layout results/zero-citation/single-paper-expanded.pdf \
  results/zero-citation/single-paper-expanded-pdf.txt
```

On the frozen pre-comparison sources this recipe reproduced 91/103 pages, byte-identical extracted text and,
with `colorlinks=true`, zero different RGB pixels on every page. It does **not** give deterministic PDF
binaries: creation timestamps and font-subset prefixes can change. The current 93/105-page counts reflect
the added derivations and are not forced back to the old counts.

The simplified version drops duplicate Part-0 proofs in favour of forward signposts. The fully expanded version
retains the complete Part-0 outline, Lemmas 0.1–0.3, assembly dispositions and the explicitly under-specified
DRIVE material. Parts I–VII and the integration supplements come from the same source pipeline. The simplified
version is not a strictly duplicate-only reduction: the full relative-entropy equality case and repeated-copy
identities have now been restored in the shared body, and the proof-dependency disclosure is explicit.

## Comparative review and applied repairs

Swarm `smxz9bl8j` used 16 Kimi K3.1 Pro members at maximum reasoning and ended solved with **16/16 accepted
directions**. Reports, failed checks and frozen inputs are archived under
`reproductions/gravity-ledger-edition-8/reviews/synthesis/`; the coordinator report is
`results/gravity-synthesis/REPORT.md`.

Applied local repairs include:

- normalized covariant logarithm branches and explicit transported-log/inverse scope;
- corrected Example 8.19's trajectory and the expanded damping symbol;
- added $n>0$ and local Lebesgue integrability to the integrated-length statements;
- required nonempty selection in Proposition R.31 and replaced its Jordan-basis proof by determinant residues;
- restored relative-entropy equality and full-spectrum direct-sum identities, with compatible-selection scope;
- replaced nilpotent, improper-integration and termwise-integration sketches by local proofs, while retaining
  an explicit residual disclosure for Gaussian/polar integration and general planar contour calculus;
- corrected roadmap/branch-dependency wording, expanded recaps and the RESPONSE-IMPLEMENTATION register;
- repaired the shared Appendix-B and expanded-only numerical-threshold margin overflows;
- updated stale G/D8 verification anchors and the source-character output, without hiding any numerical change.

The subtitle now reads **“A citation-free derivation with explicit mathematical and physical premises”**, not
an unqualified self-containment claim. These remain optional local mathematical artifacts with conditional
physical models; they are not the primary citation-bearing Research Edition 8, Lean formalizations,
observational papers, or replacements for its provenance record.

## Checks actually run after integration

- Deterministic simplified/expanded Markdown and manifest builds: two identical runs per mode.
- Referee G: all 14 S8 scripts exited 0 and all 14 stored-output comparisons passed; D8 passed with the updated
  expected source count of 29,089 characters; clean generation and injected-citation controls passed.
- Final audits A–F and H: 9/9 process runs exited 0. E reports 173 declarations, 104 unique equation tags and
  no missing prefixed targets. No explicit literature citation was introduced.
- Independent numerical implementation: 79/79 checks passed. Historical F05 and missing raw protocols remain
  limitations rather than hidden successes.
- Fresh all-page review: 93 simplified and 105 expanded pages rendered; zero `Overfull` diagnostics, no physical
  page-edge ink, no extraction replacement characters, and no word box beyond 545 pt. All 11 fonts per PDF are
  embedded/subsetted with Unicode maps. Simplified has 100 valid headings/links; expanded has 119 headings and
  120 valid links (one additional link for the wrapped subtitle), with all printed TOC targets matching.
- Citation-bearing E8: 191/191 closeout checks; 38 production theorem declarations, standard-only axioms, four
  false controls rejected, and all five targeted `leanchecker` runs passed. Local Lean/Mathlib is 4.35.0, not a
  local reproduction of the pinned 4.33.0 workflow. Statement-level E8 coverage remains 5/38 with R13 partial.

No commits, pushes, merges or Zenodo deposits were made. Older reports and the snake-stick mechanism synthesis
remain separate under `results/zero-citation/` and `results/snake-stick/`.
