.ultramath/smxxaustm/m3/REPORT.md
# Direction C — offset and cut audit

## Verdict

**ACCEPT with no Direction-C edits.** I found no FATAL mathematical error, REQUIRED rigour fix, or OPTIONAL simplification necessary to preserve rigour in the assigned offset/cut scope. This is a scoped verdict, not a substitute for the other seven audits.

Files audited: `results/zero-citation/single-paper.md`, especially lines 2195–2672 (offset/relative entropy) and 2673–3145 (neutrino cut), and the D5/D8 assembly logic in `results/zero-citation/build_single_paper.py`.

## Independent mathematical checks

### Offset, equality generator, and saturation

* Recomputed `dot(tau) = Tr(W dot(C)) = Tr(F dot(P))`, the crossing decomposition `T = PFQ + QFP`, and the trace reduction. Since `W` commutes with `C`, `C W^2 - C W C W = W^2 C(I-C) = -W`; therefore the two orthogonal crossing blocks give `||T||_F^2 = -2 Tr(W) = 2S`. The factor of two is correct.
* Real Hilbert–Schmidt equality is exactly `dot(P) = lambda T` with real `lambda`; strict interior covariance gives `S>0`, hence `T != 0`, so there is no omitted reverse-dependence case.
* Expanded the generator sign directly: `H_lambda = i lambda [T,P]` is Hermitian and `-i[H_lambda,P] = lambda [[T,P],P] = lambda [P,[P,T]] = lambda T`.
* Recomputed the one-mode idempotency relation `|b|^2=c(1-c)`, `g=dot(c)^2+|dot(b)|^2`, and defect (10). Its numerator reduces to `4 Im(conj(b) dot(b))^2`, and zero phase change is exactly the equality case.
* Independently reconstructed the saturating path. Its covariance is `(1-sigma sin(2 Omega t))I_m/2`, `g=m Omega^2`, `S=4m/cos(2 Omega t)^2`, and `dot(tau)=4 sigma m Omega/cos(2 Omega t)`; hence equality holds on every strictly interior interval.

### Same versus different reference entropy

* Checked the noncommuting positive-eigenvalue overlap proof of relative-entropy nonnegativity, including both row and column sums of the overlap matrix.
* Checked that fixed reference `rho(0)` gives a nonnegative function vanishing at zero, forcing a two-sided first derivative to vanish; consequently the displayed linear scalar record cannot be a constant multiple of it.
* Symbolically differentiated the different-reference example: its derivative at zero is exactly `log(2/5)/490`. For the same-reference diagonal example, `f''(0)=1/49000`, so the quadratic coefficient is exactly `1/98000`.

### Cut orientation and link sum

* Using `B=QHP` and `w=QHu`, directly obtained `B=|w><u|`, `PHQ=B^dagger`, and `[H,P]=B-B^dagger`. Thus `B` is lower-left and `B^dagger` is upper-right in the `Ran(P) + Ran(Q)` ordering. Also `[H,P]^2=-BB^dagger-B^dagger B`, so `||[H,P]||_F^2=2E_B`, `-q([H,P])=E_B`, and `q(-i[H,P])=E_B`; all signs agree.
* Recomputed the angular normalization and recurrences, yielding `c_0^2=1/3` and `c_1^2=4/15`.
* For the link operator, `[L,L^dagger]=2[A,D]`. Each undirected link supplies two entries of squared magnitude `a_l^2(D_{l+1}-D_l)^2` to `[A,D]`; multiplication by `4/8` leaves exactly one such term per link in the claimed sum. Both damping-profile substitutions have the correct jumps and coefficients.

### Scalar-damping population bound and sharpness

* Recomputed `dot(A)=2 Im(<Pv|H|Qv>)`; the sign conversion `Re(-iz)=Im(z)` is correct. Cauchy–Schwarz gives `dot(A)^2 <= 4 E_B A(N-A)`.
* Independently derived `dot(N)=-2 Gamma ||Qv||^2`, so scalar nonnegative damping and unit initial norm give `A <= N <= 1` and the final `4E_B A(1-A)` bound.
* Checked all equality cases. In the nondegenerate case the four displayed conditions are simultaneously necessary and sufficient for equality in norm loss, Cauchy–Schwarz, imaginary-part, and residual-norm estimates.
* Checked the two-level trajectory saturating the bound at every time. Also recalculated Examples 8.16–8.19: the positive operator rate can directly drive the kept amplitude; the non-self-adjoint example has the listed seven values after `E_B`; negative scalar damping produces the stated amplified state; and doubled initial norm gives `A=2`, `dot(A)^2=16`, and final right-hand side `-8` at `t=pi/4`.

## Runnable corroboration

`audit_c.py` is a deterministic NumPy/SymPy harness (seed 20261221). It independently tests the general offset norm and generator, one-mode defect and equality, saturation path, both entropy coefficients symbolically, cut identities and orientation, link sum with nonzero imaginary diagonal, population saturation, operator-rate counterexample, and negative-rate closed form.

Command run from this member directory:

```bash
python3 audit_c.py | tee audit_c_output.txt
```

Exit status: **0**. Final output line: `ALL DETERMINISTIC CHECKS PASSED`. Full output is in `audit_c_output.txt`. The harness initially rejected its own test setup because a rank/compression dimension choice forced a covariance eigenvalue equal to one; I corrected the test to `n=6,m=3` before any formula checks. That was not a manuscript failure.

No Lean file was needed. No external source or web search was used. No accepted manuscript, generator, fragment, or sibling file was modified.
