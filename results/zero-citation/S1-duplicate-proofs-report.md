.ultramath/smxx9fwyz/m1/REPORT.md
# S1 duplicate-proof audit — report

Completed the duplicate-proof audit of the accepted A1–A12/B1–B12 material and the B12 assembly skeleton. The concrete edit plan is in [simplify.md](simplify.md).

Main decisions:
- Use one main proof for each result: B1 neutral signature, B2 overlap, B3 moving wall (radius $0.4$), B8 offset core with A8's analytic lemmas and stronger no-go wording, B7 neutrino cut, and B6 screen model.
- Merge the additional duplicates in source insertion, selected Hessians, curvature normalization, stress baselines, and numerical corroboration. Preserve unique counterexamples in one sharpness appendix rather than repeating the theorem proofs around them.
- Replace B2/A3's separate polynomial/rational overlap exhibits by one checked two-parameter construction retaining all five behaviours: negative, cubic null, quartic null, zero-excess null, and positive-local/global-failure.
- Scrub audit/provenance prose and internal references to Edition 8 and old proposition numbers. No `arXiv`, DOI, URL, `\cite`, or bibliography entry was found in the accepted Markdown, but named unproved routes and stale cross-references remain and are itemized.

Repairs required before assembly include B8's missing second `\det`, B12's nonexistent `F7–F9`, its real/complex overlap display, its wrong rectangular block shapes, its stale “offset incomplete” status, and its assumption of angular coefficients already proved in B7/A12. The notation table fixes the contour/damping $\Gamma$ clash and enforces $B=QHP$ with the stated commutator orientation.

At audit time `.ultramath/smxx9eo4p/m*/` contained no output files, only sibling transcripts. Accordingly, the memo uses the accepted B12 skeleton as the assembly baseline and does not claim to have reviewed nonexistent assembled chapters.

No manuscript, `results/`, Lean, or sibling-member file was modified. No Lean or numerical manuscript suite was run. The new compressed overlap family was checked symbolically with SymPy for a general cubic polynomial parameter; idempotency, trace, derivative, square, and overlap identities all returned zero as expected.
