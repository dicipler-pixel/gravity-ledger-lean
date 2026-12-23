# Simplification memo: numerical verification and reader checklist (S8)

## Scope and outcome

I audited the accepted A1--A12/B1--B12 fragments and all 14 Python files in `results/zero-citation/`. At inspection time, the eight ASSEMBLY directories `.ultramath/smxx9eo4p/m1/` through `m8/` contained no files, so no later assembly wording is covered by this audit.

All 14 scripts were rerun with exit status 0. Thirteen outputs were byte-identical to their accepted stored outputs. `A4-reciprocity-verify.py` also passed, but no accepted stored output exists; its rerun output is stable and its hash is supplied below. No accepted file was edited. The executable audit runner is `verify-all.sh` beside this memo.

The principal simplification is to replace the many fragment-specific “verification” narratives by **one computational appendix and one canonical artifact per claim**. Exact proofs remain in the mathematical sections. Floating-point experiments, random sampling, and regression are corroboration only.

## 1. Exact editorial edits

### 1.1 Use four status labels, and do not interchange them

Insert this paragraph at the start of the computational appendix:

> **Status of computations.** “Exact example” means a finite rational or symbolic identity whose displayed verification can be checked without floating-point approximation; it does not replace the proof of a general theorem. “Numerical check” means quadrature, finite differences, numerical eigensystems, root solving, random sampling, or regression, and is corroboration only. “Physical input” means a stipulated law, normalization, parameter, or unit conversion, not a theorem of this paper. An exit status or a hash establishes reproducibility of an artifact, not mathematical or physical truth.

Apply these consequences throughout:

* Keep the analytic proofs of neutral inertia, the overlap identity, the contour count/log evaluation, the source derivative, the entropy bound, the cut identities, and the population speed bound in the main text. Do not replace any proof by a script reference.
* Keep exact finite counterexamples and exact rational values such as $25000/7980973$ in the main text. Their decimal expansions are optional and should be marked approximate.
* Move all random-sample maxima, finite-difference errors, quadrature errors, floating residuals, and fitted exponents to the computational appendix. They are not theorem statements.
* Delete a numerical claim if its inputs and deterministic generator are absent. An output-only text file is not a reproducible generator.

### 1.2 Merge duplicate verification sections

Use the following canonical sources and delete the duplicate numerical narratives elsewhere. This merges verification material, not the independent mathematical counterexamples.

| Topic | Canonical artifact(s) | Exact deletion/compression elsewhere |
|---|---|---|
| Full and restricted tangent inertia; orthogonal-base negative tangent | `verify_exact.py`, `exact_output.txt`; exact matrices in B1 | Delete report-only random residuals in A2. Keep B10's independent exact counterexample only if the text needs an alternative derivation; do not print both scripts' numerical Gram eigensystems. |
| Overlap polynomial families | `verify_overlap.py`, `verify_overlap.out` | Keep one displayed list of negative/null/cubic/quartic/positive-local-not-global examples. Remove repeated decimal cap diagnostics. |
| Reciprocity determinant | `A4-reciprocity-verify.py` | Add the two-line output below as `A4-reciprocity-verify.out`; remove the stale command `python3 -u verify.py`. |
| Moving wall | A5 proof for the analytic count/log; `wall_check.py`, `wall_check.out` for optional quadrature | Keep one wall script in the appendix. A5's small symbolic script may be retained as a shorter exact check, but B11's second wall scan and B3's 2048-node scan need not both be summarized in the paper. |
| Source coefficient and oblique response | `B4-source_check.py`, `B4-source_check.out` | Merge A7's Hessian verification text into this entry. Keep the exact value $(\sqrt5-1)/50$ and exact response $-1$; the centred finite difference is corroboration only. |
| Curvature coefficients | `verify_b5.py`, `verify_b5.out` | Delete A10's ungenerated random-curvature residual and B11's floating residual table from the main text. Retain the exact coefficients $3$, $17/24$, and optionally $157/432$ with their algebraic derivation. |
| Screen model | `screen_check.py`, `screen_check.out` | Keep one six-row table and one 801-point scan in the appendix. Do not repeat these values in A11, B6, and B11-style audit summaries. |
| Cut/link identities and exact speed-bound saturation | `check_b7.py`, `check_b7.out`; analytic proof in B7/A12 | Delete all random maxima from the main text. The exact unitary equality family supersedes random testing as an illustration. |
| Offset speed law | B8's proof and exact saturating family | Treat `B8-verify.py` as optional corroboration. Remove A8's separate 211-instance numerical summary; it has no accepted generator and duplicates B8. |
| Stress/baseline algebra | `B9-verify.py`, `B9-verify.out` | Remove A9's output-only random residuals. The exact $d=1,\dots,4$, $k=1,\dots,5$ enumeration is only a finite check of, not a substitute for, the general $\ell^1$-sphere proof. |
| Repaired exponent table | `audit.py`, `audit.out` (B10) | Use this single table. Delete B11's claim that the fits cannot be regenerated and replace it by the rounding reconciliation in §1.4 below. |

The orphan files `A7-quadratic-energy-verification.txt`, `A8-offset-entropy-verification.txt`, and `A9-stress-baselines-checks.txt` should not be cited as standalone reproducibility evidence: no corresponding accepted generators were located. Their exact mathematical assertions remain usable only where a proof or one of the canonical scripts actually supplies them.

### 1.3 Delete or qualify numbers that are not reproducible from the accepted set

Make these edits explicitly:

1. **Restricted inertia samples.** Delete the historical triples $(48,0,49)$, $(29,31,0)$, $(58,0,2)$, $(28,32,0)$, $(54,0,6)$, $(96,98,0)$, $(97,97,0)$, and $(96,97,1)$ as measured results unless the exact generators and perturbation matrices are added. Dimensional consistency is not reproduction. Retain $(2,2,0)$, $(4,4,0)$, $(768,768,0)$, and the dimension counts $75272$ and $1536$ only as exact examples/consequences of the proved full-tangent theorem.
2. **Fixed-probe wall.** Delete $\kappa_*=0.6271277514757786$ unless the two generalized Gram matrices, or enough probe data to construct them, are printed. Retain the exact diagonal example $N=2$, $Z=\log6$; its decimal is only an approximation.
3. **A1 report.** Remove the Jordan-block contour error $2.32\times10^{-16}$ and the ungenerated random-check claim from the manuscript. No accepted script/output pair reproduces that particular experiment. The exact Jordan calculation is independent of this deletion.
4. **A2 report.** Remove “400 random cases” and $3.55\times10^{-15}$. The exact rectangular-matrix proof needs neither.
5. **A10 report.** Remove the random algebraic-curvature residual $7.11\times10^{-15}$. `verify_b5.py` supplies exact checks instead.
6. **A12 report.** Remove the report-only 100-generator/20-trajectory summary and maximum $0.9935177570013756$; no accepted matching generator was located. Keep the exact proof and exact saturation.
7. **Random speed-bound maxima.** Do not present $0.7073214367261583$, $0.643411732782$, $0.638720$, $0.507073$, $0.512073507552$, $0.9935177570013756$, or B8's $0.31672159965375107$ as comparable results. They come from different generators, dimensions, conditioning, or samples. If any is kept in the appendix, attach its precise script and seed and label it sample-dependent. The shortest rigorous choice is to delete all of them from the paper and retain the analytic inequality plus exact saturation.
8. **Unsupplied legacy scans.** Delete rotation slopes, instrument floors, lattice kernels, count-volume/trace-log-area slopes, collapse thresholds, and the old clock fit unless raw arrays and deterministic code are added. Do not replace “roughly 120 points” by “20 points” and then retain the scan without data; delete the scan. No simulation is an observational test.
9. **Old exponent gate.** Remove the old square-root-of-the-same-eigenvalue fit as circular. The repaired integrated-length calculation remains only a finite-grid consistency check; it does not independently determine an integer vanishing order or an operational clock.

These deletions do not remove any independent counterexample: the exact negative tangent, null and higher-order overlap families, oblique response, non-Hermitian positive restricted metric, positive-operator-$\Gamma$ example, and finite-mode screen obstruction all remain.

### 1.4 Reconcile the two exponent audits instead of printing a false correction

B10's `audit.py` regenerates the fits from a printed analytic-projector model. Its full-precision output is

| case | fitted $n$ | fitted $L$ exponent | $1+n/2$ | deviation computed before rounding |
|---|---:|---:|---:|---:|
| Hermitian touching | 1.9868360664 | 1.9956157825 | 1.9934180332 | 0.110250% |
| non-Hermitian crossing | 1.0308000179 | 1.5093270228 | 1.5154000089 | 0.400751% |

Thus a main table rounded to $1.9868$, $1.9956$, $1.9934$, $0.110\%$ and $1.0308$, $1.5093$, $1.5154$, $0.401\%$ is consistent **if the percentages are computed before rounding**. Add exactly that footnote and cite the internal computational appendix, not another paper.

B11 instead uses only the four rounded inputs and obtains $0.110364202\%$ and $0.402533984\%$. Both calculations are arithmetically correct on their respective inputs. Replace B11 §5 and its “not independently regenerated” ledger item by:

> The canonical internal script `audit.py` regenerates both rows and supplies the unrounded values. Percentages in the rounded table are computed before rounding. Recomputing from the four-decimal displays alone gives $0.110364202\%$ and $0.402533984\%$; this rounding diagnostic is omitted from the main table.

Accordingly, in B12 F3.6, change the conditional “COMPUTED HERE only if ...” to “COMPUTED HERE in the computational appendix by `audit.py`; finite-grid corroboration only,” and list the actual fitting distances $0.03,0.01,0.003,0.001$. The script uses a 61-point bracket scan, `brentq(xtol=1e-14)`, a bounded touching search with `xatol=1e-13`, and `quad(epsabs=2e-13, epsrel=2e-11, limit=300)`. These details belong in the appendix, not the asymptotic proof.

### 1.5 Screen numbers: distinguish arithmetic, numerics, and physical inputs

The exact statements are $K=\pi^2/6$, $a_D=Ka_0$, offset $a_D/4$, and $T_D=\hbar a_D/(2\pi c k_B)$ under the stipulated screen/temperature laws. The six roots, the 801-point extremum, finite-mode decimal ratios, and high-$t$ decimal differences are numerical corroboration.

Mark $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ as a **physical input**, not a prediction. The script then uses $\hbar=1.054571817\times10^{-34}$, $c=299792458$, $k_B=1.380649\times10^{-23}$ in SI units. In particular, the printed $\hbar$ is a truncated numerical input; do not call the entire scale conversion an exact constant computation. The resulting values $a_D=1.97392088022\times10^{-10}$, offset $4.93480220054\times10^{-11}$, and $T_D=8.00427586211\times10^{-31}\,\mathrm K$ are conditional numerical substitutions. The comparison curve $X/(1-e^{-\sqrt X})$ is separately stipulated, not derived.

## 2. Referee-runnable checklist

### 2.1 Environment and one command

The verified environment was Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1, and mpmath 1.3.0. Record these versions in the appendix. Byte-level output hashes are environment-sensitive; on another BLAS/version, inspect numerical tolerances rather than treating a different last digit as a mathematical failure.

For this audit, from `.ultramath/smxx9fwyz/m3/`, the exact command is:

```bash
bash verify-all.sh /workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo "$PWD/referee-rerun"
```

For the paper, place the same runner at `verification/verify-all.sh`; from the repository root the referee runs:

```bash
bash verification/verify-all.sh "$PWD" verification-rerun
```

The runner sets `PYTHONHASHSEED=0` and the BLAS thread counts to 1, verifies every script hash, executes each script, verifies every output hash, and byte-compares the 13 outputs that have accepted stored counterparts. It never overwrites the accepted outputs. Success ends with:

```text
ALL 14 SCRIPTS EXITED 0; ALL SCRIPT/OUTPUT HASHES MATCHED.
```

For a single check, the pattern is:

```bash
ZC=results/zero-citation
OUT=verification-rerun
mkdir -p "$OUT"
PYTHONHASHSEED=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
  python3 "$ZC/audit.py" > "$OUT/audit.out"
cmp "$OUT/audit.out" "$ZC/audit.out"
sha256sum "$ZC/audit.py" "$OUT/audit.out"
```

Expected final line: `ALL AUDIT CHECKS PASSED`. Expected hashes are in the ledger below.

### 2.2 Complete artifact and expected-output ledger

Each output file named here is the full expected output in the verified environment. The sentinel is an additional quick check; the SHA-256 is the exact check. For A4, the output is a proposed new canonical stored file, since none was accepted.

```text
script  script_sha256  output  output_sha256  expected_sentinel
A4-reciprocity-verify.py  27053d47407ddd4abe4f4f229242b18fb44cc6c15326ae2bb1fd3daa6c211814  A4-reciprocity-verify.out  29df1ee9b71bcfea2779683439d9af9f48fa94c29c522385cd1334e5d1a95127  PASS: determinant identities, explicit reciprocal two-level realization, and proxy completion of square
A5-moving-wall-verify.py  4e62b6771d0ffe17dda4c961e8c7f7bc535bde6557bf6730eb40247cecc87be8  A5-moving-wall-verification.txt  24ae2c698c65b904bc5d7c01fd952a7c8262ce9404684c65cd453935728e5b50  PASS: P_y(0,0)=i E_21 != 0
B4-source_check.py  4db7cbe9ad36ade6d5d9fba0fc0cc324a1343284d0b8af86a6182a6e38e0c83d  B4-source_check.out  b841f33afc23ed565ec12ac5939d819e5fe8069c2b587abc1d68d6acfd29cc26  centred finite difference = 0.02472135621212 ; absolute error = 3.3378751117252303e-09
B8-verify.py  4479598c9a393c3ec583dba39472fc3eb252f78a421fa1109e0732968578f77e  B8-verify.out  013ce0f18acc7c3a938b95d7aea5a1dbef1559660fa80741d901de156b2b981d  ALL ASSERTIONS PASSED
B9-verify.py  49e73b33bbc0d1ddf9bffe336347d0c3284372059f8a5689bf3e2312137b64ed  B9-verify.out  2abfa3dfaea42dbad4635645e6c26c02ca83093f92264e5ba5d9e066fd8183ff  ALL EXACT B9 CHECKS PASSED
audit.py  338ece1c277965c39578adecd1f587f8565aba342e64fa3ef60eb69bb2098048  audit.out  dc9e0f3275775d28bd1a907befe5896df5ef0d320b957c9ad28cb8850fdb687e  ALL AUDIT CHECKS PASSED
check_b7.py  fa971b1036c4d715ec13e6ac42c1f869b20b67d99b98e8909389c653ae21f97e  check_b7.out  3319012225112ba0b29dc3a7d75b6c7482ba06bb3a0ac8b4e93280a2d5bc35b6  ALL EXACT ASSERTIONS PASSED
checks.py  536ccf73bf745d8c3d955837a672d197d810e04d1d75a5b9bbf5b2db8ee3ec87  checks.out  2270b7d51935999a424340d9d62bc567a779aacb1840e9828113dcb768ea247b  ALL EXACT AND NUMERICAL CHECKS PASSED
independent_audit.py  8933f96620e29fa1d1b62cb6b4a16d3949478c6d8b24302ea664afe56da8ef6f  independent_audit.out  95a573b4a1429e9568af4aaf177e16e214c98fb58ad21ffc8f29dd456986091f  ALL EXECUTED CHECKS PASSED
screen_check.py  83fbec7c557521550c4d759b89b2947a28f891d624e529c050db33ef303afe0d  screen_check.out  223746af7f3e55aa99118ef99fe268815493902f7c8306cf49fc6721e66cc122  script sha256: 83fbec7c557521550c4d759b89b2947a28f891d624e529c050db33ef303afe0d
verify_b5.py  9c4470a5d921541d22d464f21cf42401ec0f17910cd8746a1a1c0af029c61379  verify_b5.out  17012677e9168abacf9b64dbee53986f4c72f3c66cd12656e8f4c6ea257ed9f1  ALL ADDITIONAL EXACT ASSERTIONS PASSED
verify_exact.py  5db0517ef63cf943a359b7b272724357fd6a03904c7889fca7630f7b5fe040e1  exact_output.txt  705e164a46e52a71e3199003d390f2af8970f1bc4a517327d817d6f7a02f105b  ALL EXACT CHECKS PASSED
verify_overlap.py  a93fa998a92adfb40dca27436dbc60b8e9958e7418feb9d5ce425e48263af52a  verify_overlap.out  b8d6ad4acf4d0312bcb06dfcfe2f6056bf3e49307ee697d033af0d0a6ea02a9e  ALL EXACT CHECKS PASSED
wall_check.py  a9908ca865ef6ee697a312e66390fab54df056a586a5117884402dff80246e6b  wall_check.out  afe2378c9c5ef0cae54e552a9689a89200c02796c5c720cc39687016670dd456  DIRECT CONTOUR CHECKS: 2048-node midpoint quadrature completed
```

The complete new A4 expected output is:

```text
PASS: determinant identities, explicit reciprocal two-level realization, and proxy completion of square
Q = Matrix([[1, I], [I, -1]]) ; g = Matrix([[1, 0], [0, -1]]) ; det(Q), det(g) = 0 -1
```

Replace stale names in fragment reports (`verify.py`, `source_check.py`, old `.ultramath/smxx6ypwi/m*/` paths) with the accepted filenames above. Such internal paths are not literature citations, but leaving them breaks the paper's self-contained reproduction instructions.

## 3. Which numbers are proofs and which are corroboration?

### Exact mathematical content (retain with a proof or exact displayed derivation)

* Full-tangent dimensions and inertias, including $2\cdot194^2=75272$, $4\cdot2\cdot192=1536$, and $(768,768,0)$; exact small Gram spectra $\pm1/2$ and inertias $(2,2,0)$, $(4,4,0)$.
* Explicit counterexample values $q(D)=-1$ or $-2$, the exact restricted metric at $y=-1/10$, and the finite exact overlap families.
* Moving-wall formulas for $g$, $\det g$, eigenvalue separation, $N=1$, and $Z=\log(2+y/10)$; the exact finite-step excess $25000/7980973$; the fixed-base record $N=2$, $Z=\log6$.
* Source values $(\sqrt5-1)/50$, $-1/25$, $-4/9$, $-20/27$, and oblique responses $-1$ and $-1/3$, with their exact derivations.
* Curvature coefficients $3$, $17/24$, $157/432$, the normalization $1/(16\pi G)$ conditionally on the stipulated action and $\beta$, and the exact nonconstant/product-curvature controls.
* Chain coefficients $c_0^2=1/3$, $c_1^2=4/15$, the algebraic one/two-rate formulas, the exact speed inequality, and its exact saturating trajectory. Decimal choices $k=1.2$, $\kappa=0.7$, $\kappa_2=0.3$ are merely exact rational substitutions; $0.48$, $0.2352$, and $0.29664$ do not prove a physical coupling.
* Exact entropy series coefficients, the finite-mode asymptotic obstruction, and $\zeta(2)=\pi^2/6$ when the internal proof is included.
* The asymptotic relation $L(d)\sim Cd^{1+n/2}$ under its finite-order hypothesis. This is a theorem; a numerical fit is not its hypothesis.

### Numerical corroboration only (appendix or delete)

* All contour quadrature errors and computed inertia signs from `eigvalsh` tolerances.
* The centred finite-difference value and error in B4.
* Floating residuals at $x=10^{-2},10^{-3},10^{-4}$ for the curvature expansion.
* Every random-sample maximum, norm discrepancy, and finite-difference diagnostic, including B8's 486-point floating saturation check.
* Chain identity discrepancies below $2\times10^{-14}$, the high-precision early-time ratio $0.9999999953333332632584137$, and any sampled ratio below one. These support implementation checks but do not strengthen the analytic inequality.
* The two fitted exponent rows, roots, along-path slopes, integrated lengths, and percentage gate. They are finite-grid checks from the same metric, not exact integer-order measurements or observational evidence.
* The screen roots, grid extremum $-0.07953860422$ dex at $X=0.3715352291$, ratio $0.832647909$, finite-mode decimal ratios, and high-$t$ quadrature differences.

### Inputs, not theorems

* The physical screen, thermal, covariance-action, field-energy, chain, Gaussian-region, and data premises listed in B12.
* $\ell_P^2=G$, $\beta=G/(48\pi)$, the stipulated sector spectrum, and any identification with Einstein--Hilbert dynamics. Coefficient matching does not derive $G$, an action, or a field equation.
* The Legendre-chain coefficients and interpretations of $k,\kappa,c_s$ as physical quantities.
* $a_0$, the numerical constants used for unit conversion, the screen comparison function, and circular-orbit/inertial-response laws.

## 4. Places where further shortening would break rigour

1. Do not delete the full-tangent proof and leave only exact Gram examples: examples do not prove the general neutral signature or Sylvester invariance.
2. Do not delete the differentiability/trace step in the overlap argument and cite polynomial families: those families do not prove the general local limit.
3. Do not replace the analytic contour evaluation by numerical quadrature. A5 correctly notes that quadrature is unnecessary for the exact wall count and record.
4. Do not remove the projector-derivative term in the selected second source response because the full log-determinant Hessian is shorter; it is a different quantity.
5. Do not infer positive response from positive eigenvalues using numerical SPD tests; the exact oblique counterexample blocks that shortcut.
6. Do not infer the speed bound from random tests, or drop $H=H^\dagger$, $\Gamma\ge0$, or initial normalization. `check_b7.out` contains exact failures of those stronger variants, including the positive-operator-$\Gamma$ example.
7. Do not call the exponent fit a proof of finite order, and do not remove the absolute value in the sign-crossing line-element estimate.
8. Do not derive the continuum deep screen law from a fixed finite-mode sum; the order-of-limits counterexample is essential.
9. Do not present curvature-series code as a derivation of the covariant action, its variation, conservation, lensing, or propagation.
10. Do not use hashes to promote an assumed value or model to a theorem. Hashes only freeze the computational evidence.

## 5. Minimal final appendix structure

1. Environment and status paragraph (§1.1 and §2.1).
2. The runner and the 14-row artifact ledger (§2.2), or a deliberately reduced subset if duplicate scripts are removed.
3. One canonical screen table and one canonical exponent table, each explicitly numerical.
4. Exact counterexample scripts only where they shorten checking of displayed matrices; otherwise the matrices and rational arithmetic in the main text suffice.
5. A final “not reproduced, therefore omitted” list containing the historical restricted inertias, $\kappa_*$, legacy scans/slopes/floors/thresholds, and report-only random experiments.

This structure removes repetition without turning numerical corroboration into proof and without losing any exact independent counterexample.
