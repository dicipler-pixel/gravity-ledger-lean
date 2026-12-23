.ultramath/smxxaustm/m7/REPORT.md
# Direction E: notation, cross-reference, and provenance audit

## Verdict

**ACCEPT AFTER THE REQUIRED EDITS IN `edits.md`.** I found no FATAL/mathematical error in this direction. Two required integration defects remain: Part 0's symbol quarantine does not match the symbols actually proved with, and its global branch/part references point to nonexistent Section 9/Section 10/Part II targets. The optional edits remove assembly residue and one avoidable local symbol collision.

## What I checked

- Read the 199,490-byte, 4,273-line integrated manuscript in consecutive byte ranges and all 192 lines of `build_single_paper.py`; inspected every top-level heading and every R/G-prefixed declaration/reference.
- Mechanically extracted 104 equation tags: all 104 are unique. Checked every explicitly numbered R/G0/G1 named reference against the union of declarations and tags: zero missing targets.
- Checked the highlighted spectral link. **Lemma R.27** is declared at manuscript line 1343 and its display is equation (R.25). Equation **(R.27)** at line 1399 is instead in Theorem R.29. These are separate declaration and equation numbering streams, not a collision or an unresolved reference. The entropy use at line 2514 correctly names Lemma R.27.
- Checked duplicate declaration identifiers. The only same-kind duplicate is **Premise S1**, at lines 2212 (offset) and 3706 (screen). Both uses are locally scoped and no cross-part reference confuses them, so this is not an error and needs no edit.
- Scanned for Edition-8/source-path/citation-command residue and inspected the generator's integration substitutions. No `Edition 8`, `.ultramath/` source marker, URL, `\\cite`, bibliography, DOI, arXiv, TODO, FIXME, or `sorry` occurs. The phrase “after the indicated sections are inserted” at line 138 is assembly residue only.

## Demonstrated defects

1. **REQUIRED — stale global notation quarantine.** Lines 71, 73–80, 149–150, and 189 use $g^{\\mathrm{off}}$, $S^{\\mathrm{off}}$, $S_{\\mathrm{cov}}[h]$, $B_{\\mathrm{cut}}$, and lowercase $\\gamma(t)$. The actual offset definitions at lines 2221–2222 use $g,S$; the covariant action in Definition G0.3 and equation (G0.9) is $S[h]$; the cut defines $B=QHP$; the damping law in Definition 8.12 uses capital $\\Gamma(t)$. Part 0 therefore currently misstates the notation it is meant to quarantine.
2. **REQUIRED — false global targets.** Line 118 cites Sections 9 and 10, but the actual branches are G0 (line 3146) and G1 (line 3695). Lines 122–132 impose Part I–VII labels absent from every corresponding top-level heading and specifically locate Lemma R.27 in nonexistent “Part II.” Exact replacements are in `edits.md`.
3. **OPTIONAL — local action/selection collision.** Definition G0.3 uses $S[h]$ for the action, while Theorem G0.4 uses bare $S$ for a selected-sector set and $|S|$ for its cardinality. Renaming only the latter $\\mathcal S$ removes the collision without changing mathematics.

No theorem statement or proof needs rewriting for these corrections. This verdict covers notation/reference/provenance only; mathematical dependency, coefficient, premise, reproducibility, and readability verdicts belong to the other directions.

## Reproduction

From this member directory run `python3 audit_E.py`. It reads the accepted manuscript without modifying it and writes `audit_E.out`; the checked-in output reports the tag/reference counts, duplicate declarations, residue hits, and exact stale-symbol lines.
