# Coordinator verdict — Direction N (m15)

Accepted after reviewing the all-page geometry/navigation evidence, exact rebuild results, retained failures, all six simplified contact sheets, and both before/after overflow images.

- Simplified p91 / expanded p103: long reproducibility filename crosses the nominal right text margin; no physical-page clipping.
- Expanded p19: long fixed-probe threshold crosses the nominal right text margin; no physical-page clipping.
- Both minimal hard-break patches are accepted for integrated rebuilding.
- Exact recipe: `pandoc INPUT.md --toc --pdf-engine=xelatex -V geometry:margin=1in -V fontsize=11pt -V colorlinks=true -o OUTPUT.pdf`. Frozen-source candidates have byte-identical extracted text and, with colorlinks, zero different RGB pixels on every page. Binary hashes are not stable and are not claimed deterministic.
- This is not PDF/UA accessibility certification or mathematical validation.
