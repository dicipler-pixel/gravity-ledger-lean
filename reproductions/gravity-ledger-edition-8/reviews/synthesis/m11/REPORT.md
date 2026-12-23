# Direction K — independent numerical reproduction

## Verdict

The covered numerical claims reproduce on the frozen inputs. I found **no new numerical contradiction in the manuscripts** within the exact scope below. This is not an error-free, observational, or Lean-completeness claim.

There is one real **audit-harness defect**, not a manuscript defect: `results/zero-citation/final-audit/G/referee_audit.py:88` still assumes that the generator has the pre-hardening citation regex and exits 1 before its negative controls. The minimal version-aware patch in `referee_audit_current.patch` was applied only to my copy and the resulting driver exited 0. The current generator and D8 checker themselves passed clean builds and rejected every fresh citation injection.

The older fixed-base F05 failure is also retained: right-eigenvector projectors give wall spread $1.73949954440644\times10^{-9}$, whereas the contour implementation gives $1.20944587678196\times10^{-9}$. Current E8 explicitly records both values (PDF p. 10), so no repair should hide this method sensitivity.

## Frozen identity and environment

All seven supplied SHA-256 identities matched exactly:

| artifact | SHA-256 |
|---|---|
| expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| zero-citation generator | `99cd2f233099a4da3e08d7bd31cc4a249d386ade5eae346232a720628bf53eb9` |
| current E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| current E8 generator | `1257f9d83b362373c2f37bf90d3741a4b9c2cc5909f0fca69c7c7688aaf6eaf2` |

`pdfinfo` confirms 103 expanded pages and 91 simplified pages. Environment: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1, mpmath 1.3.0, exactly the versions stated in simplified PDF p. 91 and expanded PDF p. 103. A hash ledger of every file under `results/zero-citation` and `results/edition8` was unchanged from the first run to the final check (`central-inputs-final.cmp`, exit 0).

## What was rerun

### 1. Zero-citation S8 and D8

- Fresh S8 run: exit 0; **14/14 scripts exited 0 and 14/14 script/output hash checks passed**. A second run inside final-audit G produced an identical output directory. Independently comparing **all 14**, including A4, against their stored outputs gave **14/14 byte-identical** (`comparisons/S8-*.status`).
- Fresh D8: exit 0 and stored-output comparison exit 0. Maximum cut and link discrepancies were both $1.421\times10^{-14}$. G's second D8 run also passed.
- The full-precision analytic-projector S8 computation gives deviations $0.110250\%$ and $0.400751\%$; the independently rerun E8 exponent script prints rounded $0.110\%$ and $0.401\%$, both inside its declared $1\%$ gate. These are two integrated-arc-length gates, not observational tests.

Relevant locations: simplified Appendix B, PDF p. 91 / Markdown lines 4336–4368; expanded Appendix B, PDF p. 103; E8 §8.1, PDF p. 15 / Markdown lines 497–513.

### 2. All final-audit A–H scripts

A, B, C, D, E, F-simplified, F-expanded, H-simplified and H-expanded each exited 0 (**9/9 process runs**). A–E and H-simplified outputs were byte-identical to their current stored outputs. F-simplified differed only because the stored output belongs to the older 4,381-line snapshot; the frozen simplified input is 4,368 lines and now has zero named-result hits. F-expanded has two hits on the same expanded-only proof-completion note (finite Fubini and the finite spectral theorem), not literature callouts. These scans are not substitutes for direction L's source audit.

The original G run then exited 1 at its obsolete patch anchor. Before failing it passed the frozen manifest, zero-citation scan, second S8, all 14 stored-output comparisons, and D8. With `referee_audit_current.patch`, my copy completed all referee checks, including clean byte-identical generation and rejection of injected `\citep`. No central source was edited.

A's old full-rank counterexample remains mathematically valid, but its printed “standing wording” sentence does not itself test the repaired current prose; I do not count it as a current-text regression test.

### 3. Current E8 independent scripts and unified-review numerical suite

- `results/clock-repair/independent_exponent.py`: exit 0, stdout byte-identical to stored output. Touching exponents: $n=1.9868$, $e_L=1.9956$; crossing: $n=1.0308$, $e_L=1.5093$.
- `results/edition8/check_bridge.py`: exit 0, stdout byte-identical to stored output. It reproduces the one/two-rate link energies, trajectory maximum 1.000000 and seeded 200-generator maximum 0.638720. These maxima are protocol-dependent, not universal constants.
- A copy of the independent m14 main suite: **111/111** comparisons passed. Its exponent suite: **18/18** passed. Its fixed-base suite: **23/24**, with the intentional F05 mismatch above and F06 contour follow-up passing. Total: **152/153** comparisons passed. All three fresh JSON files are byte-identical to the stored JSON. Main/exponent stdout differs from stored stdout only by the stored files' externally appended `... exit=0` line; fixed-base stdout is byte-identical.

Relevant locations: E8 Theorem 13, PDF p. 8; fixed-base method table, p. 10; §9 clock/shift, pp. 15–16; §14 screen table, pp. 20–22; §21, pp. 29–31; §23, pp. 34–35.

## Fresh independent controls

`independent_checks.py` implements fresh checks without reading any repository file or importing an author's scientific program. Targets and tolerances are in `EXPECTED.md`; observed values are in `independent_checks.out` and `independent_results.json`.

**Normal run: 79/79 checks passed; independent repeat: exit 0 with byte-identical stdout and JSON.** Notable results:

1. **Corrected Theorem 13 scope:** on truncations of the $\ell^2$ example at $z=i$, selected $PR(z)$ trace remains $-i$, while full-resolvent trace-norm partial sums are $5.0249,45.2741,447.7664$ for $N=10,100,1000$. This independently illustrates why finite-rank selected trace does not make the full resolvent trace class (E8 PDF p. 8).
2. **Arc length:** 60-digit quadrature for $n=1,2,3,4$ and $d=10^{-2},10^{-3}$ matches
   $$L(d)=\frac{\sqrt2\,d^{1+n/2}}{1+n/2}$$
   with absolute errors below $7.6\times10^{-65}$, testing the coefficient as well as the exponent in repaired E8 §8.1.
3. **Clock/shift:** directly constructed matrices for $d=3,4,8,32$ satisfy $UV=e^{2\pi i/d}VU$, $R=e^{2\pi i/d}I$, $w=1$, and $\delta_d=4\sin^2(\pi/d)$ within $2\times10^{-12}$. The $d=2$ spectrum contains $-1$, confirming the branch-cut exclusion.
4. **Transported logarithm:** for eigenvalues $-2\pm i/2$, $\alpha=7$, the transported branch gives exactly $2\log\alpha$. An intentionally independent branch switch differs by $4\pi i$, demonstrating why the branch must be transported rather than silently reselected (E8 Proposition 30, PDF p. 26).
5. **Scalar versus entry zero orders:** for $\Sigma(t)=[[t^2,t^3],[t^3,2t^4]]$, fresh symbolic series give determinant $t^6$, eigenvalue orders 2 and 4, and off-diagonal entry order 3.
6. **Forward time:** fixed-step RK4 with $H=0.83\sigma_x$, $\Gamma=2Q$ gives maximum eligible forward ratio $0.9999736291$ and no norm growth. At $t=-0.1$, $N=1.0010686509$ and the ratio is $1.1453092377>1$. This intentional backward-time failure confirms that the forward hypothesis is non-redundant; it does not refute the theorem (zero-citation simplified PDF p. 65 / expanded p. 77; E8 §23.3).
7. **Independent screen method:** 128-node Gauss–Legendre quadrature and 80-step bisection, rather than the stored scripts' adaptive quadrature/Brent method, reproduce all six E8 §14 rows and the 801-point extremum
   $$X=0.3715352290971728,\qquad \log_{10}(a/a_{\rm RAR})=-0.0795386042205971,\qquad a/a_{\rm RAR}=0.832647909036922.$$
   Finite-mode ratios are $0.2062262804244$, $0.9873348520447$, and $0.2062262804244$.
8. **Deep ratio:** fresh roots give $v^4/(GMa_0)=A^2/X=1.0223264835273$ at $X=0.1$ and $1.0000007616853$ at $X=0.01$. The full response is not exactly the ideal deep law; equality is asymptotic unless separately imposed (simplified PDF p. 84 / expanded p. 96).
9. **Repairs outside the zero-citation body:** the explicit $m\ne n$ round trip and exterior-level dependence also pass exact checks. These are E8 controls; absence of a corresponding numerical claim from the zero-citation versions is not counted as a numerical failure.

### Non-vacuity and retained harness failure

- `--mutate deep-equality` intentionally demands exact $v^4=GMa_0$ at $X=0.1$. It exits 1 with **78/79** passing and error $0.0223264835$, proving that the deep-law gate can fail.
- The first normal harness run also remains archived. Its $X=10^{-6}$ target was beyond binary64 resolution after the deliberate exponential-tail truncation, returned ratio exactly 1, and failed the strict $>1$ criterion (**78/79**, exit 1). I moved that target to $X=10^{-2}$, which uses direct quadrature. This was a harness-resolution error, not a manuscript failure; see `independent_checks.initial-harness-failure.out` and the correction note in `EXPECTED.md`.

## Scanner/build controls prompted by G

`run_scanner_controls.sh` uses only isolated copies. Clean simplified and expanded builds plus four output/manifest comparisons were byte-identical to the frozen artifacts. The current generator rejected **6/6** injected forms (`cite`, `citep`, `citet`, `parencite`, `citeauthor`, `bibitem`), and current D8 rejected **6/6** corresponding injections. Thus the obsolete G driver should be patched; the current manuscript generator does not need a citation-scanner repair.

## Limits and recommendation

- I did **not** run the 19 historical scientific programs, external neutrino collapse/rate-law/0.87 trajectories, original-author scripts, observational analyses, or Lean. The quoted external $0.11$ dex SPARC residual width and the published provenance of the stipulated RAR function were not checked against external literature. My RAR result is only a fresh calculation from the function printed in E8.
- Historical restricted-inertia matrices and other missing raw protocols remain unreproduced. The expanded-only $\kappa_*=0.6271277514757786$ appears in an explicit “do not promote” warning (expanded PDF p. 19), not as a validated zero-citation numerical result. The corpus-dependent m14 implementation does reproduce that value, but this does not make the zero-citation warning self-contained.
- Page references above come from text extraction and `pdfinfo`, not visual PDF inspection; directions M/N own layout review. I made no structural-completeness or citation-fidelity judgment beyond the scans stated here.
- For **numerical inspection and replication**, current repaired E8 is preferable: it prints the numerical targets, method distinctions and limitations that the zero-citation body mostly omits. For running the **zero-citation verification suite**, expanded and simplified are equivalent in the tested Parts I–VII and Appendix B; the expanded file adds front-matter warnings, not additional validated numerical evidence. This does not promote either optional artifact.

## Artifacts

- `checks.out`: consolidated raw outputs and status ledger.
- `EXPECTED.md`, `independent_checks.py`, `independent_results.json`: fresh runnable checks and data.
- `independent_checks.out`, `independent_checks.second.out`, mutation and initial-failure records.
- `reruns/`: all S8/D8/final-audit/E8/m14 outputs, statuses and JSON.
- `comparisons/`: stored-output and deterministic-repeat comparisons.
- `run_scanner_controls.sh`, `scanner-controls/`: clean builds and 12 negative controls.
- `referee_audit_current.patch`, `referee_audit_current.py`, `reruns/final-audit/G/patched-current.out`: minimal tested harness repair.
- `REPRODUCE.md`: commands and interpretation of expected nonzero statuses.
