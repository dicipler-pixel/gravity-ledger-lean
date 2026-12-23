# Direction C — Part 0 and Part I written-proof audit

## Outcome

The detailed **Part I operator, Riesz/contour, tangent-geometry, restricted-inertia, and overlap results are mathematically sound in both frozen versions** under their printed hypotheses. I found no counterexample to those guarded body theorems. The expanded and simplified Part I bodies are identical except for one proof sentence.

This is not a blanket clean bill for Part 0. I found one false expanded-only integrated-length summary, one shared overgeneralization about selected direct-sum records, expanded roadmap/notation defects, and two shared proof-rigour issues. All are locally repairable. The false integrated-length summary does not infect the detailed body theorem.

My scoped recommendation is **simplified for Part 0/Part I reading and navigation**, because its Part I is the same and its roadmap is cleaner. Expanded retains useful extra derivation material but needs the summary repairs below. This is not a recommendation to promote either optional artifact or a judgment of the whole manuscripts.

## Frozen inputs and exact scope

Fresh `sha256sum` and `pdfinfo` output is in `identity.out` and `checks.out`.

| Artifact | SHA-256 | Pages |
|---|---|---:|
| `single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | — |
| `single-paper-expanded.pdf` | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | 103 |
| `single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | — |
| `single-paper.pdf` | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | 91 |
| `build_single_paper.py` | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` | — |
| current `e8.md` | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | 43 (PDF) |
| current E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` | — |

Audited locations:

- **Expanded:** Part 0, lines 17–654, PDF 4–19; Part I, lines 656–1082, PDF 20–29. The direct-sum dependency in Appendix A.4 is at lines 4803–4807, PDF 102.
- **Simplified:** Part 0, lines 17–167, PDF 3–7; Part I, lines 169–595, PDF 8–16. The direct-sum dependency in Appendix A.4 is at lines 4316–4320, PDF 90.
- **E8 comparison:** §§1–4, lines 12–203, PDF 3–7, plus Proposition 17 at lines 481–489 for the exponent repair.

I read the complete expanded Part 0 roadmap. I independently re-derived the Part I proofs and the specific roadmap/body claims discussed below. I did not re-derive every physical claim in Parts II–VII merely because it is summarized in Part 0; those bodies belong to the other specialist directions.

## Structural comparison in this scope

`audit_partI.py` extracted both Part I bodies and wrote `partI-source.diff`. There is exactly one replacement:

- Expanded Lemma 4.2, line 983/PDF 27, calls the duplicate Part 0 Lemma 0.1.
- Simplified Lemma 4.2, line 496/PDF 15, prints the same range–kernel argument inline.

No definition, equation, counterexample, or proof step is otherwise changed in Part I. The simplified Part 0 forward references resolve correctly:

- rank/trace and orthogonal cap → Part I Lemmas 4.2 and 4.1;
- unit-block/scaling records → Part III Theorem 4.5 and Example 4.8;
- finite Hermitian spectral resolution → Part II Lemma R.27.

Fresh PDF extraction independently resolved all 15 scoped body labels in each version; see `navigation-map.json` and `audit_navigation.out`.

## Findings requiring local attention

### C-01 — Expanded Theorem 6.3 omits a necessary positive-order premise

**Location:** expanded lines 327–336, especially 331–334; PDF 11.  
**Status:** real mathematical defect in the expanded Part 0 summary; not present in simplified and not present in the detailed body.

The summary assumes only

$$\lambda(t_*-\tau)=c\tau^n(1+o(1)),\qquad c>0,$$

and asserts an integrated-length asymptotic. Take $n=-4$, $c=1$, so $\lambda(t_*-\tau)=\tau^{-4}$. Then

$$\sqrt{|\lambda(t_*-\tau)|}=\tau^{-2},\qquad
L(d)=\int_0^d\tau^{-2}\,d\tau=+\infty,$$

contradicting the displayed finite asymptotic. `audit_partI.py` check 61 evaluates this divergence exactly.

The detailed body is safe: expanded Lemma 4.3/Corollary 4.4.1, lines 2420–2457/PDF 55 (simplified PDF 43), uses $r=2m$ with $m$ a positive integer and obtains

$$L(d)=\frac{\sqrt c}{m+1}d^{m+1}(1+o(1)).$$

E8 Proposition 17 likewise states integer order $m\ge1$ at lines 481–489.

**Minimal repair:** add `$n>0$` to the summary premise at expanded line 331. This restores the intended positive-order specialization; no body change is needed.

### C-02 — Selected-record direct-sum additivity needs compatible selections

**Locations:** expanded Appendix A.4, line 4807/PDF 102; simplified Appendix A.4, line 4320/PDF 90. Simplified Part 0 lines 84–87/PDF 5 also attributes “direct-sum and scaling identities” to Theorem 4.5, although that theorem prints unit-block extension and scaling, not arbitrary direct sums.  
**Status:** shared local scope overgeneralization plus a simplified attribution/proof-completeness issue. The narrower full-spectrum and unit-block claims are correct.

For arbitrary independently selected clusters, additivity need not hold. Let

$$H_1=\operatorname{diag}(1,2),\qquad H_2=\operatorname{diag}(3,4).$$

Select eigenvalue $1$ in $H_1$ and $3$ in $H_2$. Then

$$N_1+N_2=2,\qquad Z_1+Z_2=\log1+\log3=\log3.$$

In $H_1\oplus H_2=\operatorname{diag}(1,2,3,4)$, independently select eigenvalue $4$. Then $N=1$ and $Z=\log4$, neither sum agrees. Small disjoint circles and the ordinary real logarithm make all three selections admissible. This is check 60; check 59 confirms full-spectrum additivity.

**Minimal repair:** qualify Appendix A.4 by “full-spectrum records, or a direct-sum contour/branch selecting precisely the union of compatibly selected summand clusters,” and print the one-sentence eigenvalue-union proof. In simplified Part 0 change “direct-sum and scaling identities” to “unit-block and scaling identities.” The no-automatic-area-law conclusion survives.

### C-03 — Expanded roadmap theorem numbers do not identify the actual Part I targets

**Location:** expanded lines 131–205/PDF 6–8; Gap 2 at lines 628–630/PDF 19 acknowledges unresolved local numbering.  
**Status:** expanded-only navigation/assembly defect, not a mathematical substitution in the body.

Fresh source/PDF alignment gives:

| Printed roadmap label | Roadmap line/PDF | Actual target | Target line/PDF |
|---|---:|---|---:|
| Definition 1.1 | 131 / 6 | Part I Definitions 1.1, 1.3 | 660, 678 / 20 |
| Theorem 1.2 | 133 / 6 | Theorem 1.5 | 720 / 21 |
| Theorem 1.3 | 140 / 6 | Theorem 1.6 | 771 / 22 |
| Lemma 1.4, nilpotent | 150 / 7 | Lemma 1.5A | 763 / 22 |
| Theorem 2.1 | 159 / 7 | Lemmas 2.2–2.3 | 817, 835 / 23–24 |
| Theorem 2.2 | 168 / 7 | Theorem 2.4 | 856 / 24 |
| Theorem 2.3 | 178 / 7 | Theorems 3.3, 3.5–3.6 | 895–951 / 25–26 |
| Counterexample 2.4 | 185 / 8 | Example 3.4 and Counterexample 3.7 | 904, 953 / 25–27 |
| Theorem 3.1 | 189 / 8 | Theorem 4.3 | 985 / 27 |
| Corollary 3.2 | 205 / 8 | local-cap paragraph of Theorem 4.3 | 995–1013 / 27 |

The counterexample paragraph also says “immediately after Theorem 2.3,” another stale target. Simplified removes this fragment-local roadmap and uses valid named forward references.

**Minimal repair:** qualify the roadmap labels by their actual Part I targets, or explicitly declare them non-referential fragment-local labels. The candidate patch performs the former for the ten entries and fixes the following “Theorem 2.3” sentence.

### C-04 — Lemma 1.5A has an unreduced nilpotent-trace dependency

**Location:** expanded lines 763–769/PDF 22; simplified lines 276–282/PDF 10.  
**Status:** correct theorem, minor self-containment gap in an explicitly complete elementary proof.

The proof says that nilpotent $X^r$ has only zero eigenvalues, hence $\operatorname{Tr}X^r=0$. This uses the eigenvalue–trace relation/algebraic-multiplicity theory that the section has not established. It is not a false statement, and it does not secretly require diagonalizability of $J$, but it is an imported standard step in a manuscript claiming full elementary derivation.

A citation-free local proof is available. If $X^m=0$, put $p(t)=\det(I+tX)$. Then

$$(I+tX)\sum_{j=0}^{m-1}(-tX)^j=I.$$

Taking determinants shows that $p(t)$ times another polynomial is $1$, so $p$ is constant. Direct determinant expansion gives its linear coefficient as $\operatorname{Tr}X$, hence $\operatorname{Tr}X=0$. Apply this to each nilpotent $X^r$. This avoids triangularization and Jordan form. Checks 57–58 test the argument symbolically.

**Minimal repair:** replace the eigenvalue sentence with this determinant-polynomial argument, as in `candidate-fixes.patch`.

### C-05 — “Logical separation” proves manuscript non-use, not formal non-implication

**Location:** expanded Theorem 0.4, lines 114–118/PDF 6; simplified “Logical separation,” lines 90–94/PDF 5.  
**Status:** rigour-wording issue if “follows” and “do not imply” are read model-theoretically; the manuscript-dependency description itself is accurate.

Listing distinct physical postulates and observing that they are not conclusions of earlier sections shows that the present derivations do not use one branch to derive another. It does not construct models/countermodels establishing logical non-implication.

**Minimal repair:** say “this manuscript does not derive either physical branch from the other” and explicitly call this a dependency statement about the present manuscript, not a model-theoretic independence theorem. No physical or mathematical premise needs to change.

### C-06 — Expanded kept-population summary uses undefined $\gamma$

**Location:** expanded line 465/PDF 14.  
**Status:** expanded-only notation typo.

The hypothesis defines scalar $\Gamma(t)$, but the summary prints

$$\dot N=-2\gamma\|Qv\|^2.$$

The detailed body, expanded lines 3592–3606, correctly uses $\Gamma$ (and $\Gamma(s)$ after integration). Simplified omits the faulty summary.

**Minimal repair:** replace $\gamma$ by $\Gamma(t)$ at line 465 only.

## Written-proof audit of the detailed Part I body

| Result group | Locations, expanded / simplified | Independent assessment |
|---|---|---|
| Trace/norm and scalar contour calculus, Lemmas 1.2–1.4 | 668–718 / 181–231 | Rectangle identity, complex Green form, circle winding, and residue uses are consistent. The final arbitrary-Jordan-contour approximation remains a standard compressed analytic argument, not a Lean-formalized step. |
| Riesz spectral idempotent, Theorem 1.5 | 720–761 / 233–274 | Double-contour signs are correct. With the manuscript’s $B_z$, $(zI-H)B_z=P-\nu_\Gamma(z)I$: exterior gives $P$, interior gives $P-I$. Range/kernel invariance and finite-dimensional one-sided inverses yield both spectral claims. |
| Nilpotent traces and continuation, Lemma 1.5A–Theorem 1.6 | 763–802 / 276–315 | Taylor/trace formula and resolvent estimates, derivative, Neumann series, regularity, and integer-count constancy check out, subject only to C-04’s self-containment cleanup. |
| Off-diagonal tangent and actual realization, Lemmas 2.2–2.3 | 817–854 / 330–367 | $PDP=0$, complementary vanishing, block products, and the explicit exponential similarity path realize every formal tangent. Real dimension $4k(n-k)$ is correct, including endpoint ranks. |
| Neutral signature, Theorem 2.4 | 856–879 / 369–392 | $q=\operatorname{Re}\operatorname{Tr}(XY)=\|U\|_F^2-\|V\|_F^2$; mixed traces are purely imaginary. Hence $(2k(n-k),2k(n-k),0)$, while nonzero null tangents remain possible. |
| Restricted inertia, Lemma 3.2–Example 3.4 | 885–919 / 398–432 | Internal diagonalization and maximal definite-subspace argument prove basis invariance. $\ker J$ lies in the radical; definite subspaces map injectively, giving all printed rank/nullity bounds. |
| Hermitian positivity and orthogonal slice, Theorems 3.5–3.6 and Counterexample 3.7 | 921–965 / 434–478 | Hermitian coefficients give $q=\|D\|_F^2/2$ and radical exactly $\ker J$. The skew-Hermitian exponential realizes every orthogonal-slice tangent. The explicit oblique path has orthogonal base but $q=-1$, so base self-adjointness alone is insufficient. |
| Orthogonal cap and trace constancy, Lemmas 4.1–4.2 | 969–983 / 482–496 | Orthonormal range basis proves $0\le\operatorname{Tr}(PR)\le k$. Range–kernel normalization makes idempotent trace an integer; point continuity makes it locally constant. No global continuity or second derivative is needed. |
| Exact overlap/local cap, Theorem 4.3 | 985–1015 / 498–528 | Expansion of $(Q-P)^2$ and trace cyclicity prove the identity. Only $\Delta/t\to D$ is used, so one-point differentiability suffices. The two-sided sign consequences and necessity $q(D)\ge0$ follow correctly. |
| All overlap counterexamples, Propositions 4.4–4.5 | 1017–1048 / 530–561 | All five polynomial families are exactly idempotent with the printed overlaps and $q$ values. The $P_+$ cap holds exactly for $|t|\le1$. The cubic, quartic, zero-excess, and non-nesting controls are valid. |

## Fidelity to current repaired E8

The zero-citation Part I agrees with, and in several places usefully expands, E8 rather than regressing it:

| Zero-citation result | Current E8 counterpart | Comparison |
|---|---|---|
| Lemma 4.1 orthogonal cap | Theorem 1, line 57/PDF 4 | Same cap and proof. |
| Theorem 3.5 Hermitian positivity | Theorem 2, line 69/PDF 4 | Same positive Frobenius identity and base-versus-tangent warning. |
| Lemma 2.2 off-diagonal tangent | Theorem 5, line 110/PDF 5 | Same block algebra; zero-citation also prints actual curve realization in Lemma 2.3. |
| Theorem 2.4 neutral signature | Theorem 6, line 126/PDF 5 | Same $U,V$ diagonalization and unrestricted scope. |
| Theorem 3.3 restricted inertia | Corollary 7, line 155/PDF 6 | Same restricted-versus-full distinction; zero-citation adds explicit rank/nullity inequalities and an internal inertia proof. |
| Theorem 4.3 overlap/local cap | Theorem 8 and Corollary 9, lines 165–197/PDF 6–7 | Same exact identity, quadratic limit, two-sided excess, and necessary nonnegativity. Zero-citation derives local trace constancy directly. |

No Lean-complete claim follows from this comparison. The present audit is written mathematics plus independent computations, not a new formalization.

## Checks actually run

### Independent mathematical/symbolic/numerical script

Command: `python3 audit_partI.py`  
Final result: **61/61 checks passed**, recorded in `audit_partI.out` and `checks.out`.

Coverage includes:

- six source identities in the script and the structural Part I diff (`identity.out` additionally records the E8 generator hash);
- exact idempotency, determinant, derivative, $q$, overlap, and normalized-limit checks for every displayed polynomial overlap family;
- the four-direction Gram matrix $\operatorname{diag}(1,1,-1,-1)$, nonzero-null and positive non-Hermitian tangents;
- general non-Hermitian $U,V$ algebra and a rectangular orthogonal-slice generator;
- an independent 4096-point contour quadrature for a nonnormal Jordan-block example: projector error tolerance $2\times10^{-13}$, idempotence/commutation tolerance $5\times10^{-13}$, count tolerance $2\times10^{-13}$, and $Z=2\log2$ tolerance $2\times10^{-12}$;
- exact interior/exterior $B_z$ residue controls;
- an independent 2048-point contour derivative test, central difference $h=2\times10^{-5}$, tolerance $2\times10^{-8}$, observed max error $4.864\times10^{-11}$;
- a noncommuting oblique exact-overlap example and an intentional falsification control showing that dropping idempotency leaves residual $2$;
- the nilpotent determinant repair, full-versus-incompatible direct-sum selections, and the $n=-4$ divergent-length counterexample.

These computations corroborate the written proofs; they are not substitutes for the general derivations above.

### Navigation/PDF text audit

Command: `python3 audit_navigation.py`  
Result: all scoped source labels and fresh `pdftotext -layout` page targets resolved, including 103/91/43-page counts and the simplified forward references. Outputs: `audit_navigation.out`, `navigation-map.json`.

This was text extraction and source/PDF navigation, **not raster visual inspection**; I make no font, clipping, or margin claim.

### Candidate patch validation

`make_candidate_patch.py` generates `candidate-fixes.patch` without modifying central sources. The patch contains the local repairs for C-01 through C-06. Command:

```text
python3 make_candidate_patch.py
patch --dry-run -p1 -d PROJECT_ROOT < candidate-fixes.patch
```

Both files passed the dry run. Frozen hashes were rechecked and remain unchanged. The patch is a candidate for coordinator review, not an applied repair or a rebuilt artifact.

### Preserved failed checks

The complete log is `checks.out`.

1. The first `audit_partI.py` run stopped at check 45 because SymPy compared simplified `6` with an unsimplified but equal `(1-I)(1+I)+4`. The harness was corrected to simplify the difference. Full failure: `audit_partI.failed-run1.out`.
2. The first navigation run stopped on the PDF ligature in `insuﬀicient`. A unique theorem-label prefix fallback was added. Full failure: `audit_navigation.failed-run1.out`.
3. The non-idempotent overlap control and the two mathematical counterexamples are intentional discriminating tests, not harness failures.

No original-author scientific script was run. All mathematical scripts here were written independently for this audit.

## Coverage limits

- Detailed proof reconstruction covers Part I and the Part 0 items explicitly discussed. Other Part 0 roadmap formulas were read for consistency but their Parts II–VII bodies were not all re-derived in this direction.
- No deterministic manuscript rebuild, new Lean development, axiom audit, observational validation, or institutional-grade assessment was performed.
- Lemma 1.4’s standard Jordan-contour approximation was checked as written but not expanded into a separate formal topology development; no formal self-containment claim is made beyond the written audit.
- I did not inspect rendered page images or evaluate whole-document layout.
- Other omissions elsewhere in the manuscripts, including simplification choices outside the direct dependencies discussed here, require the other directions’ reports.

## Artifacts

- `REPORT.md` — this report.
- `checks.out` — combined identities, successful checks, failed runs, navigation, and patch dry run.
- `audit_partI.py`, `audit_partI.out` — independent 61-check mathematical suite.
- `audit_navigation.py`, `audit_navigation.out`, `navigation-map.json` — fresh source/PDF target map.
- `partI-source.diff`, `source-structure.json` — exact scoped structural evidence.
- `make_candidate_patch.py`, `candidate-fixes.patch`, `candidate-patch-check.out` — unapplied local repairs and validation.
- `audit_partI.failed-run1.out`, `audit_navigation.failed-run1.out` — preserved initial failures.
- `identity.out` — exact frozen hashes and PDF metadata.
