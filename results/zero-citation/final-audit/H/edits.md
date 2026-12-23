# Exact edits — Direction H

Target: `results/zero-citation/single-paper.md`. Line numbers refer to frozen snapshot SHA-256 `4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874`; the quoted anchors are controlling if lines move.

## E1 — REQUIRED rigour fix: repair the global branch map

**Location:** line 118, Part 0, Theorem 0.4, its entire `**Proof.**` paragraph.

**Replace exactly**
```text
**Proof.** Sections 1–8 use only their stated operator, contour, lattice, and real-analysis hypotheses. Section 9 additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Section 10 instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Sections 1–8, and the two sets do not imply one another. The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. $\square$
```
**with**
```text
**Proof.** Parts I–V use only their stated operator, contour, lattice, and real-analysis hypotheses. Part VI additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Part VII instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Parts I–V, and the two sets do not imply one another. The explicit moving wall in Part II only computes a two-parameter matrix family; it supplies neither set of physical premises. $\square$
```
**Reason:** the displayed body has Parts I–VII and G0/G1 local labels, not Sections 9 and 10. This changes no mathematical hypothesis or conclusion.

## E2 — OPTIONAL simplification: drop duplicate Part 0 proofs, keep later proofs

**Location:** lines 82–113, from `### Lemma 0.1 — Rank and trace are locally constant on a continuous idempotent path` through the proof of Lemma 0.3, immediately before `### Theorem 0.4`.

**Replace that entire block with**
```markdown
### Forward references for results proved in the body

Rank/trace constancy and the orthogonal overlap cap are proved below as
Lemmas 4.2 and 4.1 of Part I. The direct-sum and scaling identities behind
the independence of count and raw trace-log are proved as Theorem 4.5 of
Part III, with exact volume scaling in Example 4.8. These forward references
are signposts only; no statement here is used as a premise of those proofs.
```

Also replace the next heading, `### Theorem 0.4 — Logical separation of the branches`, with `### Logical separation of the branches`, leaving its Statement and E1-corrected Proof intact. No internal reference to Lemmas 0.1–0.3 or Theorem 0.4 needs renumbering.

**Reason:** Lemma 0.1/Lemma 4.2 and Lemma 0.2/Lemma 4.1 prove the same statements twice; Lemma 0.3 repeats the substance of Theorem 4.5 and Example 4.8. The replacement removes the 32-line front block but retains a later proof of each needed statement in its logical location. Do not delete the later lemmas/theorem.

## E3 — OPTIONAL simplification: remove assembly-stage tense

**Location:** line 138, section 0.3(A).

Replace `### A. Proved here, after the indicated sections are inserted` with `### A. Results proved in the body`.

**Reason:** the sections are already inserted. This is editorial residue, not a mathematical defect.

## Keep/merge decisions (no edit)

- **Keep** the master premise ledger and all local premise lists. The former is a global reader map; the latter are the binding local hypotheses. Do not merge them into one longer list.
- **Keep** Appendix A and local “What this section does not prove” lists. Appendix A integrates physical limitations; local lists delimit particular theorems.
- **Keep** the line-179 optional-drive omission notice and Appendix B computational disclaimers. They are scope statements, not retained drive or numerical material.

## Reproducible application

These blocks originate in `results/zero-citation/D1-paper-skeleton-paper_part.md` and are carried through assembly. Make the corresponding source edits and regenerate, or add equivalent unique-marker transformations in `results/zero-citation/build_single_paper.py` before its `parts = [...]` assembly. Do not make only output-file edits, which the generator would overwrite. After regeneration, verify the manuscript hash/manifest and rerun `python3 audit_plain_reader.py <new-single-paper.md>`; update the frozen line numbers above if content shifts.
