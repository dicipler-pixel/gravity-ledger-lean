.ultramath/smxxaustm/m4/REPORT.md

# Direction H — plain-reader simplification audit

## Verdict

**ACCEPT AFTER THE REQUIRED EDIT E1 in `edits.md`; E2–E3 are optional.** I found no FATAL/mathematical error in this direction and no fatal readability blocker. E1 repairs a genuinely misleading global navigation proof: Theorem 0.4 still cites nonexistent Sections 9 and 10 and the indefinite range “Sections 1–8,” although the body is Parts I–VII with G0/G1 numbering. E2 removes three duplicated front-matter proofs while retaining later proofs of each needed statement; E3 removes assembly-stage wording.

The live draft changed twice during this audit. The initially requested file was 199,490 bytes/4,273 lines, SHA-256 `672f85a5ce52f7f9ae51a2f46d8cf751faf912cb43ee4494f6c5006e955ee60f`; an intermediate read was 205,996 bytes/4,375 lines, SHA-256 `09f2dbf108d645a280bbbcb3b041d157f09088b98fa663079582d4c9a11c4429`; the final frozen snapshot read was 206,268 bytes/4,381 lines, SHA-256 `4029096ac121894ddc6c376537d1e0c22ba1ed5e5a7232ff161b9820103b6874`. I did not modify the manuscript. The findings below concern invariant front matter and the final snapshot, saved as `single-paper-audited-snapshot.md`. Acceptance should be against a frozen regenerated artifact.

## What I checked

- Read Part 0, all body/appendix headings and transitions, every local premises/scope list, Appendices A–B, and the initial 192-line generator. Compared the front lemmas with their body counterparts: Lemma 0.1 duplicates Lemma 4.2; Lemma 0.2 duplicates Lemma 4.1; Lemma 0.3 duplicates the substance of Theorem 4.5 plus Example 4.8. Exact-paragraph scanning found no verbatim duplicate prose paragraph of at least 100 characters; these are mathematical duplications with differently worded proofs.
- Followed the front spectral-resolution pointer both ways: Part 0 lines 130–133 points to Lemma R.27; in the frozen draft its proof begins at line 1365 and the entropy proof explicitly invokes it at line 2622. This is a valid forward signpost, not a missing proof. E2 preserves it.
- Kept the master and local premise lists: the master is a global map, while the local lists bind hypotheses to proofs. Kept Appendix A: it integrates physical non-derivations rather than merely repeating one section’s scope. Only the assembly-tense heading at line 138 is residue.
- Scanned every line for drive/two-band/conjugate-arm/phase-matching/laboratory-realization terms. The sole drive hit is the explicit omission notice at line 179; there are zero content-marker hits. Thus the optional drive itself is absent.
- Scanned all decimal/scientific/percentage/approximate-number patterns and every occurrence of computational vocabulary. The residual decimal candidates are three premise-table cross-reference lines; Appendix B separately lists software versions. Scientific/percentage/approximate-numeric data hits are zero. Computational-vocabulary hits are disclaimers in Part 0 and Appendices A–B, not numerical results. Analytic asymptotics using `\sim` are symbolic limits, not unsupported numerics. I found no unsupported numerical result in the prose. I did not rerun the referee suite; its artifact counts and software versions remain reproducibility claims for Direction G.

## Reproduction and limits

Run `python3 audit_plain_reader.py single-paper-audited-snapshot.md`; output is in `audit_plain_reader.out`. The scan is lexical and the classifications above were manually checked; it is not a mathematical verifier. My initial exploratory numeric scan had a regex error and was superseded by the runnable script/output. No Lean check was needed for these editorial findings.
