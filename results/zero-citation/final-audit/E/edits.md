# Direction E exact edit list

All line numbers refer to `results/zero-citation/single-paper.md` as supplied (4,273 lines). No edit below changes a mathematical claim.

## 1. REQUIRED rigour fix — make Definition 0.4 agree with the body

**Location:** manuscript lines 66–80, Part 0, Definition 0.4.

Replace that whole definition (heading through the damping bullet) with:

```markdown
### Definition 0.4 — Distinct regional, response, and dynamical symbols

The following symbols are local to their stated sections and are not identified with one another.

* In source response, $G^K=K^{-1}$; its entries are not metric components.
* In the offset theorem, $g=\tfrac12\|\dot P\|_F^2$ and $S=\operatorname{Tr}[C(I-C)]^{-1}$. The latter is not called an entropy.
* In regional calculations, $S_A$ is the explicitly defined binary spectrum sum.
* In the covariant branch, $h$ is the Lorentzian metric and $S[h]$ is the stipulated action.
* In the cut theorem, $B:=QHP$ is the lower-left block. In the eliminated-memory calculation, $B_{\mathrm{ur}}$ denotes the upper-right block. Thus
  $$
  H=\begin{pmatrix}A&B_{\mathrm{ur}}\\B_{\mathrm{ur}}^\dagger&D\end{pmatrix},
  \qquad B=B_{\mathrm{ur}}^\dagger,
  $$
  and $[H,P]$ has upper-right $-B_{\mathrm{ur}}$ and lower-left $B$.
* Contour symbols are local to their definitions ($\Gamma$, $C$, or $\mathcal C$). The nonnegative scalar damping rate in the kept-population theorem is $\Gamma(t)$; no arbitrary positive damping operator is substituted for it. The gamma function $\Gamma(s)$ in Section G1 is a separate locally defined function.
```

Then make these three concordance edits:

- **Line 149, Master PREMISES LIST item 10:** replace `$\\|T\\|_F^2=2S^{\\mathrm{off}}$` with `$\\|T\\|_F^2=2S$`.
- **Line 150, item 11:** replace `$B_{\\mathrm{cut}}=QHP$` with `$B=QHP$`.
- **Line 189, Section 0.5:** replace `$S^{\\mathrm{off}}$` with `$S$`.

## 2. REQUIRED rigour fix — repair Theorem 0.4's branch references

**Location:** manuscript line 118, Theorem 0.4 proof.

Within this line only, replace both occurrences of `Sections 1–8` with `the finite sections preceding Section G0`, replace `Section 9` with `Section G0`, and replace `Section 10` with `Section G1`. The resulting proof reads:

```markdown
**Proof.** The finite sections preceding Section G0 use only their stated operator, contour, lattice, and real-analysis hypotheses. Section G0 additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Section G1 instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of the finite sections preceding Section G0, and the two sets do not imply one another. The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. $\square$
```

## 3. REQUIRED rigour fix — use real top-level targets in Section 0.2

**Location:** manuscript lines 122–134; generator `front_order` at lines 43–57.

Replace the two paragraphs in both places with:

```markdown
The proofs appear in this order: Part 0; “Operators and tangent geometry”;
“Reciprocity, moving wall, and source response”; “Stress, scalar baselines, and
logarithmic records”; “Offset speed limit and the relative-entropy obstruction”;
“The neutrino cut”; Section G0; Section G1. The non-derivation and
reproducibility appendices come last and feed no result back into the proofs.

Numbering is local to each top-level section. Every cross-section reference
names its target. The finite Hermitian spectral resolution is proved as Lemma
R.27 in “Reciprocity, moving wall, and source response” and is used by the
entropy and positive-response arguments without a second proof. Physical and
modelling premises are confined to the register below and to the conditional
statements that explicitly invoke them.
```

This preserves the valid Lemma R.27 link while removing references to unprinted Part I–VII labels.

## 4. OPTIONAL simplification — remove assembly-stage residue

**Location:** manuscript line 138, Section 0.3 heading.

Replace `### A. Proved here, after the indicated sections are inserted` with `### A. Proved in this manuscript`.

## 5. OPTIONAL simplification — disambiguate selected sectors from the action

**Location:** manuscript lines 3534–3557, Theorem G0.4, and line 3672, Section G0.7 item 7.

In these locations only, rename the sector-set $S$ to $\\mathcal S$: replace `$S\\subseteq\\{0,1,2\\}$` with `$\\mathcal S\\subseteq\\{0,1,2\\}$`, each `\\in S` with `\\in\\mathcal S`, and each `|S|` with `|\\mathcal S|`. Do **not** replace the action $S[h]$ or the screen premises S1–S7.

## Persistence in the generator

The manuscript is generated. For a subsequent maintainer revision, edits 1, 2, and 4 belong in the unique matching text of `D1-paper-skeleton-paper_part.md`; edit 3 belongs in the generator's `front_order`; edit 5 belongs in Theorem G0.4 of `D6-einstein-leading-paper_part.md`. Regenerate afterward rather than maintaining output-only changes. I did not modify any accepted source or output.
