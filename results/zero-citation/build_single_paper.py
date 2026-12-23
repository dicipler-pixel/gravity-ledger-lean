#!/usr/bin/env python3
"""Assemble the accepted zero-citation sections into one manuscript.

Default: the simplified build, `single-paper.md`. With `--expanded`, retain the
complete Part-0 outline and assembly notes in `single-paper-expanded.md`.

The source sections are never edited. Every extraction and integration edit is
checked for a unique marker so a changed source fails the build rather than
silently dropping content.
"""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
ZC = ROOT / "results" / "zero-citation"
EXPANDED = "--expanded" in sys.argv[1:]
OUT = ZC / ("single-paper-expanded.md" if EXPANDED else "single-paper.md")
MANIFEST_PATH = ZC / ("single-paper-expanded-manifest.json" if EXPANDED else "single-paper-manifest.json")
SUPPLEMENT_PATH = ZC / "integration-supplements.md"

NAMES = {
    "D1": "D1-paper-skeleton-paper_part.md",
    "D2": "D2-operators-tangent-paper_part.md",
    "D3": "D3-reciprocity-wall-source-paper_part.md",
    "D4": "D4-stress-baselines-paper_part.md",
    "D5": "D5-offset-entropy-paper_part.md",
    "D6": "D6-einstein-leading-paper_part.md",
    "D7": "D7-screen-model-paper_part.md",
    "D8": "D8-neutrino-cut-paper_part.md",
}
text = {
    key: re.sub(r"^\.ultramath/[^\n]+\n+", "", (ZC / name).read_text(), count=1)
    for key, name in NAMES.items()
}

# Short accepted modules needed to make Part 0's master ledger true.
supplement_text = SUPPLEMENT_PATH.read_text()
supplements = {}
for match in re.finditer(r"<!-- SUPPLEMENT:([A-Z_]+) -->\n(.*?)\n<!-- END -->", supplement_text, re.S):
    supplements[match.group(1)] = match.group(2).strip()
assert set(supplements) == {"JORDAN", "SCALE", "GAUSSIAN_MEMORY", "PHASE", "SCHUR"}


def insert_before(s, marker, addition):
    assert s.count(marker) == 1, (marker, s.count(marker))
    return s.replace(marker, addition + "\n\n" + marker)


def replace_heading(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new, 1)


def replace_once(s, old, new):
    assert s.count(old) == 1, (old, s.count(old))
    return s.replace(old, new, 1)


def cut_between(s, start, end, replacement):
    assert s.count(start) == 1, (start, s.count(start))
    assert s.count(end) == 1, (end, s.count(end))
    a = s.index(start)
    b = s.index(end, a)
    return s[:a] + replacement + s[b:]


front_order = """## 0.2 Manuscript order

The proofs appear in this order: Part 0; Part I (finite operators, tangent
geometry and overlap); Part II (reciprocity, moving wall and source response);
Part III (stress, baselines and regional records); Part IV (offset and relative
entropy); Part V (the neutrino cut); Part VI (the independent conditional
covariant branch); Part VII (the independent conditional screen branch). The
non-derivation and reproducibility appendices come last and feed no result back
into the proofs.

Numbering is local to each part. Every cross-part reference names the target
lemma. The finite Hermitian spectral resolution is proved as Lemma R.27 in Part
II and is used by the entropy and positive-response arguments without a second
proof. Physical and modelling premises are confined to the register below and
to the conditional statements that explicitly invoke them.

"""
if EXPANDED:
    # Preserve the complete theorem-by-theorem outline and assembly dispositions.
    part = text["D1"]
else:
    part = cut_between(
        text["D1"],
        "## 0.2 Dependency-ordered body of the manuscript",
        "## 0.3 Master PREMISES LIST",
        front_order,
    )
    part = cut_between(
        part,
        "## 0.4 Assembly gaps and required dispositions",
        "## 0.5 What this part and the assembled sections do not prove",
        """## 0.4 Editorial disposition

The optional under-specified operational-drive subsection is omitted. Numerical
claims without a deterministic generator and raw input are omitted rather than
promoted to evidence. The remaining physical inputs are assumptions, not gaps
that can be removed by renaming them. The manuscript is citation-free, but citation-free is not by itself a proof that every standard mathematical ingredient has been derived. Proposition R.37 still uses nonnegative two-dimensional integration and polar change of variables for the Gaussian integral, and Lemma 1.4 still uses general planar contour-deformation and winding facts. These are mathematical library dependencies, distinct from the explicitly registered physical premises. They must either be proved internally or explicitly delimited as standard-mathematics premises before the manuscript is described as strictly self-contained.

""",
    )
    part = part.replace(
        "10. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.\n11. **DATA:**",
        "10. **DATA:**",
    )
    assert "DRIVE:**" not in part

# Direction H: make the global branch map name the actual parts, and remove
# assembly-tense wording. Only the simplified build drops duplicate front proofs.
old_branch_proof = r"""**Proof.** Sections 1–8 use only their stated operator, contour, lattice, and real-analysis hypotheses. Section 9 additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Section 10 instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Sections 1–8, and no argument in this manuscript derives either set from the other. The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\square$"""
new_branch_proof = r"""**Proof.** Parts I–V use only their stated operator, contour, lattice, and real-analysis hypotheses. Part VI additionally postulates a Lorentzian manifold, a form-space curvature operator, an action, a measure, and a calibration. Part VII instead postulates screen, thermal, inertial, cutoff, and orbital laws. Those postulates are not among the conclusions of Parts I–V, and no argument in this manuscript derives either set from the other. The explicit moving wall in Part II only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\square$"""
part = replace_once(part, old_branch_proof, new_branch_proof)
part = replace_once(
    part,
    "### A. Proved here, after the indicated sections are inserted",
    "### A. Results proved in the body",
)
if not EXPANDED:
    part = cut_between(
        part,
        "### Lemma 0.1 — Rank and trace are locally constant on a continuous idempotent path",
        "### Theorem 0.4 — Logical separation of the branches",
        """### Forward references for results proved in the body

Rank/trace constancy and the orthogonal overlap cap are proved below as
Lemmas 4.2 and 4.1 of Part I. The full-spectrum direct-sum and scaling identities behind
the independence of count and raw trace-log are proved as Theorem 4.5 of
Part III, with exact volume scaling in Example 4.8. These forward references
are signposts only; no statement here is used as a premise of those proofs.

""",
    )
    part = replace_once(
        part,
        "### Theorem 0.4 — Logical separation of the branches",
        "### Logical separation of the branches",
    )

# Direction E: make Part 0's notation quarantine agree with the actual proofs.
old_definition_04 = r"""### Definition 0.4 — Distinct regional, response, and dynamical symbols

The following symbols remain distinct throughout.

* In source response, $G^K=K^{-1}$; its entries are not metric components.
* In the offset theorem, $g^{\mathrm{off}}=\tfrac12\|\dot P\|_F^2$ and $S^{\mathrm{off}}=\operatorname{Tr}[C(I-C)]^{-1}$. The latter is not called an entropy.
* In regional calculations, $S_A$ is the explicitly defined binary spectrum sum.
* In the covariant branch, $h$ is the Lorentzian metric and $S_{\mathrm{cov}}[h]$ is the stipulated action.
* In the cut theorem, $B_{\mathrm{cut}}:=QHP$ is the lower-left block. In the eliminated-memory calculation, $B_{\mathrm{ur}}$ denotes the upper-right block. Thus
  $$
  H=\begin{pmatrix}A&B_{\mathrm{ur}}\\B_{\mathrm{ur}}^\dagger&D\end{pmatrix},
  \qquad B_{\mathrm{cut}}=B_{\mathrm{ur}}^\dagger,
  $$
  and $[H,P]$ has upper-right $-B_{\mathrm{ur}}$ and lower-left $B_{\mathrm{cut}}$.
* The contour is $\mathcal C$; the nonnegative scalar damping rate in the kept-population theorem is $\gamma(t)$. No arbitrary positive damping operator is substituted for $\gamma(t)$."""
new_definition_04 = r"""### Definition 0.4 — Distinct regional, response, and dynamical symbols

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
* Contour symbols are local to their definitions ($\Gamma$, $C$, or $\mathcal C$). The nonnegative scalar damping rate in the kept-population theorem is $\Gamma(t)$; no arbitrary positive damping operator is substituted for it. The gamma function $\Gamma(s)$ in Part VII is a separate locally defined function."""
part = replace_once(part, old_definition_04, new_definition_04)
for old_symbol, new_symbol in [
    (r"g^{\mathrm{off}}", "g"),
    (r"S^{\mathrm{off}}", "S"),
    (r"S_{\mathrm{cov}}[h]", "S[h]"),
    (r"B_{\mathrm{cut}}", "B"),
    (r"\gamma(t)", r"\Gamma(t)"),
]:
    part = part.replace(old_symbol, new_symbol)
if EXPANDED:
    part = part.replace("|S|", "|\\mathcal S|")

# Integrated audit repairs: prove the rectangle identity directly, localize the
# contour expansion, close the entropy differentiability case split, and make
# two existing dependencies explicit. Accepted D-source files remain unchanged.
d2 = text["D2"]
old_fubini = r"""*Proof.* For a rectangle $R$, Fubini's theorem and the one-variable fundamental theorem give
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Indeed, applying the same calculation to $P\,dx+Q\,dy$ proves the rectangle identity $\oint(P\,dx+Q\,dy)=\iint(Q_x-P_y)\,dx\,dy$; substituting $h\,dz=(u+iv)(dx+i\,dy)$ gives the displayed formula. Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations."""
new_fubini = r"""*Proof.* Let $R=[a,b]\times[c,d]$ and let $P,Q$ be $C^1$ on a neighborhood of $R$. Parametrizing the four oriented sides and applying the one-variable fundamental theorem on each slice give
$$
\oint_{\partial R}P\,dx+Q\,dy
=\int_c^d\!\!\int_a^b Q_x(x,y)\,dx\,dy
-\int_a^b\!\!\int_c^d P_y(x,y)\,dy\,dx.
$$
Each iterated integral here equals the corresponding rectangle Riemann integral. Indeed, uniform continuity makes the values on a sufficiently fine cell differ by less than any prescribed $\varepsilon$; thus an arbitrary rectangular Riemann sum is approximated by one using paired slice samples, and that double sum can be evaluated successively. Consequently
$$
\oint_{\partial R}P\,dx+Q\,dy=\iint_R(Q_x-P_y)\,dx\,dy.
$$
Substituting $P=h$ and $Q=ih$, equivalently $h\,dz=(u+iv)(dx+i\,dy)$, gives
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations."""
d2 = replace_once(d2, old_fubini, new_fubini)
d2 = replace_once(
    d2,
    "The range-kernel decomposition in Theorem 1.5 applies to every idempotent and shows $\\operatorname{Tr}P(t)=\\operatorname{rank}P(t)\\in\\mathbb Z$.",
    "Lemma 0.1, proved directly from the range--kernel decomposition of an arbitrary idempotent, gives $\\operatorname{Tr}P(t)=\\operatorname{rank}P(t)\\in\\mathbb Z$.",
)
if not EXPANDED:
    d2 = replace_once(
        d2,
        "Lemma 0.1, proved directly from the range--kernel decomposition of an arbitrary idempotent, gives",
        "The range--kernel decomposition of an arbitrary idempotent gives",
    )

d3 = replace_once(text["D3"], "On and inside $\\Gamma$,", "On $\\Gamma$,")
d3 = replace_once(
    d3,
    "Put $\\mu=u^\\dagger Ku$.",
    "Put $\\mu=u^\\dagger Ku$. Hermiticity gives $\\overline\\mu=(u^\\dagger Ku)^\\dagger=u^\\dagger K^\\dagger u=u^\\dagger Ku=\\mu$, so $\\mu$ is real. The same argument applies at every induction step.",
)

# Link the entropy diagonalization to the internal proof, not an external theorem.
d5 = text["D5"]
old = "*Proof.* Diagonalize\n$$\n\\rho=\\sum_i"
new = "*Proof.* Using the finite Hermitian spectral resolution proved in Lemma R.27, diagonalize\n$$\n\\rho=\\sum_i"
assert d5.count(old) == 1
d5 = d5.replace(old, new)

old_no_go = r"""*Proof.* Definition 4 gives
$$
\Delta Z(0)=0,\qquad(\Delta Z)'(0)=\frac1{20},
$$
and direct expansion of the logarithm gives $\Delta Z(y)=y/20+O(y^2)$. Differentiating the hypothetical identity (20) at $y=0$ and using Theorem 4 would imply
$$
\frac1{20}=c f'(0)=0,
$$
a contradiction. This includes $c=0$. $\square$"""
new_no_go = r"""*Proof.* Definition 4 gives
$$
\Delta Z(0)=0,\qquad(\Delta Z)'(0)=\frac1{20},\qquad
\Delta Z(y)=\frac y{20}+O(y^2).
$$
Suppose (20) holds on a two-sided neighborhood of $0$. If $c=0$, choose a nonzero $y$ in that neighborhood with $|y|<20$; then $\Delta Z(y)\ne0$ while $cf(y)=0$, a contradiction. If $c\ne0$, the identity gives $f=\Delta Z/c$, so $f$ is differentiable at $0$. Theorem 4 therefore gives $f'(0)=0$. Differentiating (20) at $0$ now yields
$$
\frac1{20}=c f'(0)=0,
$$
a contradiction. Thus no such real $c$ and neighborhood exist. $\square$"""
d5 = replace_once(d5, old_no_go, new_no_go)

# Keep the cut section with the finite core and its paper-wide appendix at the end.
appendix_marker = "# Appendix A. What is not derived in this manuscript"
assert text["D8"].count(appendix_marker) == 1
d8_main, appendix = text["D8"].split(appendix_marker)
appendix = appendix_marker + appendix

# Insert the short modules at the places where later proofs actually use them.
d2 = insert_before(d2, "**Theorem 1.6 (fixed-contour continuation).**", supplements["JORDAN"])
d3 = insert_before(d3, "## R.6 Positive self-adjoint selection and source tomography", supplements["SCALE"])
d3 = insert_before(d3, "## R.9 Premises list and exact scope", supplements["GAUSSIAN_MEMORY"])
d4 = insert_before(text["D4"], "## 4.8. Premises list", supplements["PHASE"])
d5 = insert_before(d5, "## 2. Two preliminary lemmas", supplements["SCHUR"])

# Make the part labels agree with the reading guide; local statement numbering is unchanged.
d2 = replace_heading(d2, "# Operators and tangent geometry", "# Part I — Operators and tangent geometry")
d3 = replace_heading(d3, "# Reciprocity, moving wall, and source response", "# Part II — Reciprocity, moving wall, and source response")
d4 = replace_heading(d4, "# 4. Stress, scalar baselines, and logarithmic records", "# Part III — Stress, scalar baselines, and logarithmic records")
d5 = replace_heading(d5, "# Offset speed limit and the relative-entropy obstruction", "# Part IV — Offset speed limit and the relative-entropy obstruction")
d8_main = replace_heading(d8_main, "# 8. The neutrino cut", "# Part V — The neutrino cut")
d6 = replace_heading(text["D6"], "# G0. Einstein leading term of the trace-log action", "# Part VI — Einstein leading term of the trace-log action")
# The selected-sector set is distinct from the stipulated action S[h].
d6 = replace_once(d6, "$S\\subseteq\\{0,1,2\\}$", "$\\mathcal S\\subseteq\\{0,1,2\\}$")
assert d6.count("\\in S") == 3
d6 = d6.replace("\\in S", "\\in\\mathcal S")
d6 = d6.replace("|S|", "|\\mathcal S|")
d7 = replace_heading(text["D7"], "# G1. Conditional spectral-screen model", "# Part VII — Conditional spectral-screen model")

TITLE = """# Finite Operator Records and Conditional Physical Models
## A citation-free derivation with explicit mathematical and physical premises

**Assembled:** 21 December 2026  
**Status:** mathematical manuscript, not a Lean formalization and not an observational paper

This manuscript derives its finite operator, contour, tangent, overlap, source,
regional, offset and cut results internally. Two subsequent branches are kept
explicitly conditional: a stipulated covariant trace-log action and a stipulated
screen/thermal model. No literature citation is used, including citation of the
author's earlier work. Physical laws, units, calibrations and data are never
silently promoted from assumptions to theorems. In particular, no gravitational
field equation follows from a trace-log alone.

"""
if EXPANDED:
    TITLE = TITLE.replace(
        "## A citation-free derivation with explicit mathematical and physical premises",
        "## Fully expanded edition — a citation-free derivation with explicit mathematical and physical premises",
    )

VERIFICATION = """# Appendix B. Reproducibility and status of computations

Exact matrix identities and counterexamples are proved in the main text.
Floating-point quadrature, numerical eigensystems, random tests, finite
differences, root solving and fitted exponents are corroboration only. A script
exit status or hash establishes reproducibility of an artifact, not mathematical
or physical truth. Physical inputs and unit conversions remain inputs even when
their arithmetic is exact.

The original 14-artifact referee suite was run with Python 3.12.14, NumPy 2.5.3,
SymPy 1.14.0, SciPy 1.18.1 and mpmath 1.3.0. Every script exited zero; every
script/output hash matched, and all 13 pre-existing stored outputs compared
byte-for-byte. The fourteenth output, `A4-reciprocity-verify.out`, is now stored
with its canonical hash. The runner is `S8-verify-all.sh`; its ledger and
expected-output hashes are in  
`S8-verification-checklist-simplify.md`.

The screen script's comparison column uses only the separately stipulated
function-to-function comparison $R(X)=X/(1-e^{-\\sqrt X})$; it is neither a
galaxy data set nor a derived empirical law. Its $a_0$ value is a stipulated
physical input and its printed $\\hbar$ is truncated. The resulting scale
conversions are conditional numerical substitutions, not exact physical predictions.

From the repository root, the suite is reproduced by:

```bash
bash results/zero-citation/S8-verify-all.sh "$PWD" verification-rerun
```

The later cut-section checks are reproduced separately by:

```bash
cd results/zero-citation
python3 D8-neutrino-cut-checks.py > D8-neutrino-cut-checks-rerun.out
cmp D8-neutrino-cut-checks-rerun.out D8-neutrino-cut-checks.out
```

These computations supplement, and never replace, the displayed proofs. No
observational likelihood, selection function, noise model, systematic-error
budget or experimental data set is supplied.

"""

parts = [
    TITLE,
    part,
    d2,
    d3,
    d4,
    d5,
    d8_main,
    d6,
    d7,
    appendix,
    VERIFICATION,
]
manuscript = "\n\n---\n\n".join(s.strip() for s in parts) + "\n"

# Refuse citation-shaped or editorial residue in the assembled paper.
for pattern in [
    r"https?://", r"\\[A-Za-z]*cite[A-Za-z]*\b", r"\\bib(?:item|liography)\b",
    r"\\begin\{thebibliography\}", r"\barxiv\b", r"\bdoi\b", r"\bet al\.",
    r"\[[0-9]+\]", r"Edition 8", r"\bTODO\b", r"\bFIXME\b", r"\bsorry\b",
    r"(?m)^\.ultramath/",
]:
    assert not re.search(pattern, manuscript, re.I), pattern
assert manuscript.count("$$") % 2 == 0
if not EXPANDED:
    assert "DRIVE:**" not in manuscript
assert "Lemma R.27, diagonalize" in manuscript
for supplement in supplements.values():
    assert supplement in manuscript
for heading in ["# Part I —", "# Part II —", "# Part III —", "# Part IV —", "# Part V —", "# Part VI —", "# Part VII —"]:
    assert heading in manuscript

# Write atomically and record exact source/output hashes.
tmp = OUT.with_suffix(".md.tmp")
tmp.write_text(manuscript)
tmp.replace(OUT)
manifest = {
    "output": str(OUT.relative_to(ROOT)),
    "bytes": len(manuscript.encode()),
    "lines": manuscript.count("\n"),
    "sha256": hashlib.sha256(manuscript.encode()).hexdigest(),
    "sources": {
        name: hashlib.sha256((ZC / name).read_bytes()).hexdigest()
        for name in NAMES.values()
    },
    "integration_supplements": hashlib.sha256(SUPPLEMENT_PATH.read_bytes()).hexdigest(),
}
MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n")
print(f"wrote {OUT.relative_to(ROOT)}: {manifest['lines']} lines, {manifest['bytes']} bytes")
print(f"sha256 {manifest['sha256']}")
print("PASS: citation/editorial scan, display delimiters, source markers and internal spectral cross-reference")
