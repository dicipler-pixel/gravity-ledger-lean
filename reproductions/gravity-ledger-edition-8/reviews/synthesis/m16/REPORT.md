# Direction O — independent adversarial comparative review

## Outcome

I found **one genuine expanded-only mathematical premise omission**, one expanded-only summary typo, one shared overstatement of what the branch-separation argument proves, and one stale expanded editorial note. I found **no new counterexample to the guarded main-body theorems** in the shared Part-I-through-appendix text. This is not an error-free or formal-completion claim: the exact unchecked scope is listed below.

The simplified manuscript is preferable to the expanded manuscript for mathematical reading **as currently frozen**, because it omits the defective duplicate exponent summary and stale assembly notes while retaining the same substantive body. The expanded version remains useful as an audit trail after minimal patches O-01/O-02. Current citation-bearing E8 remains the appropriate source for literature provenance, explicit numerical evidence status, and Lean coverage; neither zero-citation artifact replaces those functions.

## Frozen identities and body relationship

`source_checks.py` freshly verified all seven identities below, both PDF page counts, and fresh `pdftotext -layout` output byte-for-byte against the stored extractions.

| Artifact | SHA-256 |
|---|---|
| expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| expanded PDF, 103 pp | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| simplified PDF, 91 pp | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| zero-citation generator | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| current E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| current E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |

From `# Part I — Operators and tangent geometry` through the appendices, the expanded and simplified texts are identical after replacing exactly one sentence in Lemma 4.2's proof: expanded cites its earlier Lemma 0.1, whereas simplified reproduces the range–kernel justification inline. The body strings have 191,955 and 191,922 characters respectively. Thus the main-body mathematical conclusions below apply to both versions; the front-matter differences are assessed separately. The complete diff is `expanded-vs-simplified.diff`.

## Confirmed defects and minimal dispositions

Full candidate patches are in `candidate-patches.md`; none was applied centrally or promoted into a rebuilt artifact.

### O-01 — Expanded summary omits the exponent domain

**Location:** expanded Part 0, Theorem 6.3, Markdown lines 331–334, PDF p. 11; generator source `D1-paper-skeleton-paper_part.md` line 317. Simplified omits this duplicate summary.

The summary states that if $\lambda(t_*-\tau)=c\tau^n(1+o(1))$ with $c>0$, then

$$L(d)=\frac{\sqrt c}{1+n/2}d^{1+n/2}(1+o(1)).$$

It imposes no condition on $n$. Take $n=-4$, $c=1$, and $\lambda(t_*-\tau)=\tau^{-4}$. The printed asymptotic premise holds, but

$$L(d)=\int_0^d\sqrt{\tau^{-4}}\,d\tau=\int_0^d\tau^{-2}\,d\tau=+\infty,$$

not the displayed power law. This counterexample is evaluated symbolically in `checks.numeric.out`.

**Minimal patch:** change `with $c>0$` to `with $n>0$ and $c>0$`. Positive $n$ is sufficient for the asymptotic integration and matches the intended zero-order language and E8 §8.1 (E8 lines 501–506 calls $n$ the order of the zero). The detailed body Corollary 4.4.1 is already guarded by a positive integer $m$ and is correct (expanded PDF p. 55; simplified PDF p. 43). The defect therefore does **not** propagate into the detailed proof or the simplified body.

### O-02 — Expanded summary uses undefined $\gamma$

**Location:** expanded Part 0, Theorem 8.3, Markdown line 465, PDF p. 14; D1 source line 451. The displayed norm equation is $\dot N=-2\gamma\|Qv\|^2$, although the premise names $\Gamma(t)$.

**Minimal patch:** use $\dot N=-2\Gamma(t)\|Qv\|^2$. At source level, writing `\gamma(t)` suffices because the existing generator normalizes it to `\Gamma(t)`. Detailed Theorem 8.13 derives the correct $\dot N=-2\Gamma\|Qv\|^2$ with $\Gamma=\Gamma(t)$ (expanded PDF pp. 77–78; simplified pp. 65–66). This is a summary typo, not a defect in the norm-loss proof.

### O-03 — Shared “logical separation” proof overstates its conclusion

**Location:** expanded lines 114–118, PDF p. 6; simplified lines 90–94, PDF p. 5; D1 lines 102–104 and generator `new_branch_proof` line 120.

The statement says neither physical branch “follows” from the other, and the proof says the two premise sets “do not imply one another.” The actual argument only inventories different postulates and shows that the manuscript supplies no derivation. Different premises do not, by themselves, establish absolute metalogical non-implication.

**Minimal patch:** say “This manuscript derives neither physical branch …” and “no argument in this manuscript derives either set from the other.” This preserves the intended and verified dependency separation without an unsupported independence theorem. D1 and both generator replacement strings must be updated together to preserve unique-marker matching.

### O-04 — Expanded editorial status is stale

**Location:** expanded lines 628–630, PDF p. 19: “Local proof numbering and notation are not yet a manuscript” and “The final assembler must …”. The document is already assembled and uses explicitly local numbering. Simplified omits this section. A minimal present-tense editorial replacement is supplied in `candidate-patches.md`; no mathematical statement depends on it.

## Strongest adversarial tests that survived

I read every main-body statement and proof in both versions (the second via the exact body-identity check), then independently reconstructed the following high-load claims. These are targeted checks, not a substitute for a formalization.

| Claim and exact location | Independent test and surviving scope |
|---|---|
| One-partner determinant and moving-wall records: R.7/R.21; expanded PDF pp. 32–35, 39; simplified pp. 20–23, 27 | Exact symbolic differentiation gives $\det g=-(x_1y_2-y_1x_2)^2$, the finite-step excess $h^2(2y+h)/[(1-y^3)(1-(y+h)^3)]$, $\omega=(1-2y)/(1-y^3)^2$, and the printed proxy determinant. The exact excess sample is $25000/7980973>0$. The wall therefore does not require an exceptional point or singular contour record. |
| Oblique source response and selected Hessian: R.30–R.35; expanded pp. 45–47; simplified pp. 33–35 | Independent inversion gives $q_C(x,y)=(x^2-axy)/\lambda$, indefinite for every $a\ne0$. The explicit R.33 log response is $-1$; the lower-selected Hessian is exactly $(\sqrt5-1)/50>0$, versus full-log Hessian $-1/25$. The projector-derivative term is necessary and survives. |
| Offset speed limit and saturation: Part IV Theorems 1–4; expanded p. 64 onward; simplified p. 52 onward | Independently reconstructed $T=PFQ+QFP$, $\|T\|_F^2=2S$, and $\dot\tau=\operatorname{Tr}(T\dot P)$. In 100/100 seeded generic interior trials, the norm identity and $\dot\tau^2\le4gS$ held within $10^{-7}$; maximum ratio was $0.552500083498$. Exact symbolic saturation and the entropy coefficients $1/98000$, $1/49000$, and $\log(2/5)/490$ also passed. Boundary covariance and infinite-dimensional extensions remain unproved. |
| Regional compression/entropy: Part III Theorem 4.9; expanded pp. 57–59; simplified pp. 45–47 | A fresh six-dimensional orthogonal-projector witness verified $C-C^2=BB^\dagger$, $S_A\le\sqrt2\|B\|_1$, $F_A\le\|B\|_1\le\kappa_A$. Locality is an explicit premise, not derived from a spectral gap. |
| Kept-population bound: Theorem 8.13; expanded pp. 77–80; simplified pp. 65–68 | Independently verified $\dot N=-2\Gamma\|Qv\|^2$, the exact two-level saturation trajectory, and the link sum including imaginary diagonal entries. The printed positive-operator damping example gives $\dot A=-1$, $\dot N=-2$, $E_B=0$, confirming that scalar $\Gamma\ge0$, forward time, and unit initial norm cannot be dropped. |
| Covariant coefficients: G0.3 and product control; expanded pp. 85–86; simplified pp. 73–74 | Exact series gives $3\beta R+17\beta^2R^2/24+157\beta^3R^3/432$. Direct summation over the eleven product-background eigenvalues gives quadratic coefficient $33$, not $51/2$. Fresh general algebraic-curvature tensors in both Riemannian and Lorentzian signatures also give $\operatorname{Tr}A_2=R$ and $\operatorname{Tr}A_2^2=\operatorname{Riem}^2$ within $10^{-9}$, independently confirming the unhalved normalization. Constant scalar curvature is therefore insufficient for the constant-sectional formula. Only the stipulated action and truncation are checked, not a full field equation. |
| Screen limits: G1.7–G1.12; expanded pp. 96–100; simplified pp. 84–88 | Independent quadrature verified strict monotonicity for $p=0,1,2$. Unique-root calculations at $a_N/a_D=100,1000$ gave offsets $0.24972291444474145932$ and $0.24997222916443753248$, approaching $1/4$ without assuming it. Fixed-midpoint asymptotics passed for $m=1,2,5$; the finite and continuum deep limits remain distinct. |

A suspected error in R.19's outside-pole Fourier series was explicitly rejected: with $s=b-2$, $\zeta-b=re^{i\theta}-s$, so its signs are correct and every frequency is strictly positive. It is not reported as a defect.

## Checks and retained failures

Run `./run_all.sh` in this directory. It writes no central file and executes no original author scientific script. Final `checks.out` records:

- **41/41** independent symbolic/numerical checks passed;
- **22/22** frozen-input/source/PDF-text checks passed;
- **3/3** intended violations of stronger, unguarded readings confirmed;
- 100/100 actual seeded offset trials inside the random-test check (not 100 additional report-level checks);
- matrix tolerance $10^{-7}$ absolute, seed `160935`, and per-test asymptotic tolerances printed in the script/output.

Environment for the final run: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, mpmath 1.3.0. Fresh PDF extraction matched the stored text hashes `d4709c6a…096b7` (expanded) and `995cf915…75068` (simplified).

Six earlier harness failures are preserved in `checks.failed-01.out` through `checks.failed-05.out` and `source-checks.failed-01.out`. `FAILURES.md` explains each: SymPy structural equality, missing $\sigma^2=1$, two-sign simplification, a zero-trial random-summary bug, series extraction order, and an aligned-equation exact-match assumption. All were checker faults corrected before the final run; none is evidence against a manuscript theorem. Artifact hashes are in `artifact-hashes.out`.

## Exact limits of this review

- I did **not** run Lean, make an axiom report, or infer any theorem coverage. The stated E8 5/38 and partial R13 coverage was not independently audited in this direction.
- I did **not** rerun the original 14-artifact/D8 numerical suites, historical raw simulations, or deterministic manuscript builds. My scripts are independent targeted checks only.
- I extracted and mapped actual PDF text but made **no rendered-page visual/layout judgment**; that belongs to the visual directions.
- The scalar contour deformation proof's final homotopy/polygon-approximation step remains a prose sketch. I checked its statements and subsequent uses but did not supply a fully formal topological proof. No counterexample was found.
- I did not independently establish any infinite-dimensional trace-class extension, singular-covariance boundary limit, continuum transport model, physical screen realization, gravitational dynamics, lensing law, or observational claim. The manuscripts generally mark these as out of scope.
- E8 was consulted only for targeted repaired-exponent/context comparison, not given a full fresh mathematical, citation, numerical, or Lean audit.

Files: `REPORT.md`, `checks.out`, `checks.numeric.out`, `source-checks.out`, `adversarial_checks.py`, `source_checks.py`, `run_all.sh`, `candidate-patches.md`, `coverage.tsv`, `FAILURES.md`, `expanded-vs-simplified.diff`, and preserved failed logs.
