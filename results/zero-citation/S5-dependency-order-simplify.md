# Simplification memo — dependency-order audit (S5)

## Scope and verdict

I read `results/zero-citation/B12-zero-citation-outline-proof.md` forward and backward against the accepted A1–A12 and B1–B12 fragments. Section labels below refer to B12 and serve as stable insertion instructions for assembly.

The order `D0 → F0 → … → G2` is mostly sound, but it is not yet a self-contained dependency chain. There are two genuine proof gaps (actual tangents and Hermitian spectral resolution), one explicit use-before-proof (source scaling), several missing hypotheses, and one outdated verdict (the offset speed limit). These fixes shorten the paper overall: unused general theory is removed while only lemmas needed downstream are inserted.

## Assembly reconciliation

I subsequently checked all then-available assembly parts in full: `.ultramath/smxx9eo4p/m2/paper_part.md`, `m3/paper_part.md`, `m4/paper_part.md`, `m5/paper_part.md`, and `m7/paper_part.md`.

* **E15 is already implemented in m2:** Definitions G0.3–G0.4, Lemmas G0.1–G0.2, and Theorems G0.1–G0.2 contain the norm bound, contractions, remainder, and measured normalization. Reuse them rather than B12’s sketch. For Theorems G0.4–G0.5, cross-reference the paper’s internal scalar-contour calculation instead of adding a residue-theorem citation.
* **E6 and E12 are already implemented in m3:** Standing hypotheses R.2 state non-isotropy and one-partner scope; Definition R.22 states the source contour/log hypotheses; Lemma R.27 proves Hermitian spectral resolution; Theorem R.34 retains the projector Hessian term. E1 therefore means **hoist Lemma R.27 to F0.0 and cite it**, not insert a second proof. The source-scale corollary in E10 is not present in m3 and should still be added after Theorem R.25 if the scaling sentence is retained.
* **E9 is already implemented in m4:** Definition 4.3, Lemma 4.3, and Corollary 4.4.1 give the two-sided finite-order and integrated-length statements. Use those passages instead of B12 F3.6; do not insert a duplicate asymptotic lemma. Global F0.0 also covers m4 Lemma 4.7’s diagonalization step.
* **E2 and E18 are already implemented in m5:** Lemmas 1–3 and Theorems 1–5 prove the log derivative, offset speed bound, entropy positivity/stationarity, and same-reference no-go with strict interiority. Use this section once; delete B12’s obsolete “ASSUMED / INCOMPLETE” verdict rather than adding another offset proof.
* **E16 is already implemented in m7:** Lemmas G1.2–G1.4 and Theorems G1.5–G1.7 include the double-integral Basel evaluation, tails, strict monotonicity, unique root, and both limits. Use that section intact rather than adding the proposed Fourier/Parseval route.
* E3, E8, E10, E13–E14, and E17 remain global merge checks for material not present in the parts read. The other edits concern deduplication and correct cross-referencing, not defects in the already completed assembly sections.

## 1. Required edits, in manuscript order

### E1. D0/F0: put finite Hermitian spectral resolution first

**Problem.** F0.3 diagonalizes both density matrices; F1.4 uses eigenvectors; F5.2 writes `P_C = sum P_lambda`; positive-matrix logarithms in G2 also presuppose spectral functional calculus. No preceding B12 lemma proves these facts.

**Exact edit.** Insert **F0.0 (finite Hermitian spectral resolution)** before F0.1:

> For every Hermitian `K` on a finite-dimensional Hilbert space there are orthogonal projectors `P_lambda` and real scalars `lambda` such that `P_lambda P_mu = 0` for `lambda != mu`, `sum P_lambda = I`, and `K = sum lambda P_lambda`. Consequently `f(K) = sum f(lambda)P_lambda` for any scalar function defined on the spectrum.

Prove it inductively by maximizing `x^*Kx` on the compact unit sphere and restricting to the orthogonal complement, as in accepted A6, §5, Lemma 3. Include the compactness step; do not merely name a spectral theorem. Follow it with the two-line Cauchy–Schwarz proof from A12, §2, Lemma 2, so F6.3 and A8 need not repeat it. Define density matrices and positive-Hermitian logarithms in D0 before F0.3.

### E2. F0.3: add the entropy differentiability companion

The convexity route is valid only after E1. F4.5 also needs differentiability of same-reference entropy, which nonnegativity alone does not state. Keep the shorter doubly stochastic spectral-overlap proof from A8, §6, Lemmas 3–4. Immediately afterward state A8 Theorem 3:

> If `rho` is a `C^1` full-rank density path, `rho_0=rho(0)`, and `f(y)=D(rho(y)||rho_0)`, then `f(0)=0`, `f>=0`, and `f'(0)=0`. The resolvent integral for the positive-matrix logarithm proves differentiability; the two one-sided difference quotients then force the derivative to vanish.

This is all F4.5 needs. Twice differentiability and the diagonal Fisher example are optional appendix material.

### E3. F1.2: prove every formal tangent is actual before counting dimension

**Problem.** B12 derives the off-diagonal form only as necessary and then asserts full real dimension. Without the converse, neutral signature has a gap.

**Exact insertion after the block form.**

> Conversely, for arbitrary complementary blocks `X,Y`, put `A=[[0,-X],[Y,0]]` and `P(t)=exp(tA)P_0exp(-tA)`. Each `P(t)` is an idempotent of rank `k`, and `P'(0)=[A,P_0]=[[0,X],[Y,0]]`. Thus every formal off-diagonal block is an actual curve tangent, and the tangent space has real dimension `4k(n-k)`.

Then keep the positive/negative subspace calculation. Replace “Sylvester’s law” by an internal lemma number and retain the short Gaussian-elimination proof from A2, §4, Lemma 5. The converse display must not be deleted during compression.

### E4. F1: remove unused material

F1.4 (“Hermitian round trip”) is not invoked later in B12. Move it to an appendix with precise nondegenerate-transition hypotheses, or delete it from the main chain. In F0.1 delete the principal-angle/singular-value sentence: only `0<=Tr(PR)<=rank P` is used later, and the compression proof already establishes it. Neither deletion affects a downstream result.

### E5. F2.1: derive, rather than re-assume, equal real trace

Before the overlap identity, insert the accepted rank/trace fact: a finite idempotent decomposes the space as range plus kernel, hence has trace equal to rank; continuity at the base fixes this integer locally. Replace the standing equal-real-trace premise by `k=rank P_0`. Retain the general identity

`2 Re Tr(AB)=Re Tr(A+B)-Re Tr((B-A)^2)`

for arbitrary idempotents, and specialize afterward. No second derivative or contour lemma is needed.

### E6. F2.2: restore hypotheses hidden by “normalize” and “one-partner”

Simplicity and `B`-symmetry do not imply `R_j^TBR_j!=0`; the tangent-amplitude formula is not a general multi-partner statement.

**Exact replacement for the opening hypotheses.**

> Assume `B=B^T` is invertible, `H^TB=BH`, and `V_a^TB=BV_a`. For the two distinct simple eigenpairs, assume `R_j^TBR_j!=0`, allowing normalization to one. Work either in the exact two-state resolvent model or with one explicitly isolated cross-resolvent summand; in the latter case state precisely which contour and partner are selected.

Only then define `u_a=M_a/(lambda_m-lambda_n)` and conclude `det g=-[Im(conj(u_1)u_2)]^2<=0`. Do not strengthen this to `det g=0`, and do not apply it to unrestricted sums of transitions; A4 supplies counterexamples to both extensions.

### E7. F3: make the exact wall independent of unused transversality

F3.2 invokes the implicit function theorem but no downstream proof needs it: A5/B3 prove the exact wall and persistent spectral gap directly. Delete F3.2 from the main dependency chain (or label it an optional, proved appendix). Do not use it as a substitute for F3.4’s explicit calculations.

In F3.1 keep the fixed-contour resolvent estimate and derivative formula. The Jordan-trace remark can move to an appendix because no later section uses it.

### E8. F3.3: add the gap and correct the positivity dependency

A diagonal base alone does not make `(p_m-p_n)/(lambda_m-lambda_n)` defined. F1.3 gives positivity for Hermitian tangents, not directly for the anti-Hermitian coefficient.

Before the tangent formula state:

> Fix an admissible contour and assume `lambda_m!=lambda_n` whenever `p_m!=p_n`; this is exactly the selected/unselected gap needed to differentiate that contour projector.

Replace “both ... by F1.3” by this complete compressed proof:

> Write `D_i=A_i+kappa C_i` with `A_i` Hermitian and `C_i` anti-Hermitian. For real `v`, set `A(v)=sum v_iA_i` and `C(v)=sum v_iC_i`. Adjoint and trace cyclicity kill the cross term, so `q(A(v)+kappa C(v))=q(A(v))+kappa^2q(C(v))`. Moreover `q(A(v))=||A(v)||_F^2/2` and `q(C(v))=-||C(v)||_F^2/2`. Hence `v^TG_Hv=||A(v)||_F^2/2>=0`, `v^TG_Av=||C(v)||_F^2/2>=0`, and `g(kappa)=G_H-kappa^2G_A`.

Equivalently, F1.3 is applied to `A` and to the Hermitian matrix `iC`, not to `C` itself.

### E9. F3.6: state the integrated asymptotic with all used hypotheses

Replace “if `lambda` has order `n`” by

`lambda(t_*-s)=c s^n+o(s^n)` as `s down 0`, with `c>0`, two-sided nonnegativity at the base point, and finite even `n` when invoking the preceding parity theorem.

Then

`L(d)~sqrt(c)/(1+n/2)*d^(1+n/2)`.

Use `sqrt(|lambda|)` if the application permits a sign-changing eigenvalue. Keep numerical fits labelled corroboration; they are not needed in this implication.

### E10. F4.4/F4.6: close the contour premise and move a forward reference

In F4.4 add “for a contour enclosing only the `lambda` branch, with an analytic logarithm there, and `rank P=k`” before `N=k` and `Z=k log lambda`.

**Definite use-before-proof.** F4.6 states `alpha^{-1}` source-response scaling before F5.1 defines and proves that response. Delete that sentence from F4.6 and insert after F5.1:

> **Scale corollary.** With the compatibly scaled contour and branch, fixed insertion `B` obeys `dZ_{alpha C}(alpha K+tB)|_0=alpha^{-1}dZ_C(K+tB)|_0`, because the projector is unchanged and `(alpha K)^{-1}=alpha^{-1}K^{-1}`.

F4.6 then proves only projector/count/log scaling and needs no source material.

### E11. F4.5: replace the sketch by a two-line backward dependency

After E2 and F3.4, the entire no-go proof is:

> `Delta Z(y)=log(1+y/20)` has derivative `1/20` at zero, while every same-reference `f(y)=D(rho(y)||rho(0))` has `f'(0)=0`. Differentiating `Delta Z=cf` therefore gives `1/20=0`, for every real `c`.

Retain “same fixed reference,” full-rank/`C^1`, and the two-sided neighborhood. This proof does not depend on the offset speed theorem or Gaussian Schur identity.

### E12. F5: keep selected-response and Hessian hypotheses visible

In F5.1 restate finite invertibility of `K` on the selected spectrum, fixed-contour admissibility for `K+tB`, and the analytic logarithm. The proof is valid with Jordan blocks; do not add diagonalizability.

F5.2 depends on E1, not on positive eigenvalues of an arbitrary nonnormal matrix. Retain `K=K^*>0`; C2 must remain beside the theorem or in an explicitly linked counterexample appendix.

In F5.4 do not delete `Tr(dP_C[C]K^{-1}B)` from the selected second derivative. A7’s exact `K=[[2,1],[1,3]]` example distinguishes the selected coefficient `(sqrt(5)-1)/50>0` from the full-log coefficient `-1/25`; dropping the projector term is not harmless.

For F5.5, either keep the Poisson kernel as **ASSUMED FIELD-ENERGY** or include its proof with decay at infinity, spherical symmetry, and the ball-flux calculation. “Spherical symmetry away from zero” alone does not characterize the isolated Green kernel.

### E13. F6.2: prove angular numbers before the link sum and shrink CHAIN

B12 says CHAIN supplies `c_0^2=1/3` and `c_1^2=4/15`, although A12 §3 and B7 §2 prove both by elementary integration. Insert that calculation before the link sum. Replace the ledger entry by:

> **ASSUMED CHAIN-MODEL:** the angular operator, the identification `a_l=kc_l`, damping profiles, and physical meanings of `k,c_s,kappa`. The values `c_0^2=1/3`, `c_1^2=4/15`, and `c_s^2=1/3` are proved internally.

For an infinite chain retain boundedness or finite-Frobenius/convergence hypotheses; finite one- and two-rate evaluations need no infinite-sum premise.

### E14. F6.3: declare scalar damping and rename the norm

Write “let `gamma(t)>=0` be a **real scalar**” and use `dot v=-(iH+gamma Q)v`. Do not write merely `Gamma>=0`: B7 §5.1 gives `Gamma=[[2,1],[1,1]]>0`, `H=0`, `P=diag(1,0)`, `v(0)=(1,1)/sqrt(2)`, for which `E_B=0` but `A'(0)=-1`; the proposed bound fails. An operator extension needs `P Gamma Q=0` and nonnegative real damping on `Ran Q`.

Use `calN(t)=||v(t)||^2` instead of `N`, since `N` already denotes selected count. Keep the stronger intermediate bound `Adot^2<=4E_BA(calN-A)`: the final bound follows from `calN<=1`, and equality conditions remain transparent.

### E15. G0: restore convergence and measure before coefficient matching

Before G0.1’s series add `||beta R||<1` in a fixed submultiplicative norm and, if integrating, A10 P3’s uniform integrability hypothesis. Insert the actual orthonormal-frame contractions from A10 §2; “prove these by contractions” is an outline instruction, not a manuscript proof.

G0.2 uses GB only as the defined polynomial `R^2-4Ric^2+Riem^2`; no topological theorem is needed unless a variation is discarded. Keep any such variation as a separately stated boundary/compactness assumption.

In G0.3 coefficient matching must display the measure. With A10’s normalization, `ell_P^{-4}(3 beta R)` and `beta=ell_P^2/(48 pi)`, `ell_P^2=G` give `R/(16 pi G)`. Without `ell_P^{-4}` in the action, the claimed Einstein–Hilbert coefficient does not follow. This remains coefficient algebra inside **ASSUMED COV-ACTION**, not a derivation of `G` or a field equation.

### E16. G1.2: use the accepted internal zeta proof and retain root asymptotics

Replace the proposed sine-series/Parseval route by A11 §3, Lemma 2: the Bose integral follows from a nonnegative geometric series, and `zeta(2)=pi^2/6` from its displayed double-integral substitution. This removes the need to introduce and prove Fourier series and Parseval. Keep the Bose-factor and exponentially-small-tail lemmas before the asymptotic theorem.

Before both acceleration limits, include A11’s root statement: `a f_p(a/a_D)` is continuous and strictly increasing from zero to infinity, so the positive screen root is unique; `a_N->0` implies `a->0`, and `a_N->infinity` implies `a->infinity`. Only then does `f_0(t)=1-1/(4t)+O(t^-2)` imply `a-a_N->a_D/4`. Dropping this confuses an asymptotic for `f` with one for the implicit root.

### E17. G2.1: correct the Schur identity and make balance explicit

The determinant identities give, without any balance assumption,

`tau_A=tau_B+log(s_0/s_1)`, where `tau_B=log det(I-C_B)-log det C_B`.

Thus B12’s `tau_A=log(s_0/s_1)` requires the additional exact condition

`tau_B=0`, equivalently `det C_B=det(I-C_B)`.

Replace vague “interior determinant balance” by that equation. Under `0<C<I`, both Schur complements are positive and the determinant/log steps are legitimate. The general displayed identity is shorter than reconstructing the missing cancellation later.

### E18. G2: insert offset speed as proved, not as a Schur consequence

B12’s “ASSUMED / INCOMPLETE” verdict is obsolete after accepted A8. Add a separate subsection immediately after G2.1 (not inside its proof):

> Let `P=P^2=P^*` be differentiable, `E` a fixed isometry, `C=E^*PE`, and `0<C<I`. Define `tau=Tr log(I-C)-Tr log C`, `g=||Pdot||_F^2/2`, and `S=Tr[(C(I-C))^{-1}]`. Then `taudot^2<=4gS`.

Use A8 §3 verbatim or its shorter B8 determinant-route version. Both prove the trace-log derivative without assuming `[C,Cdot]=0`. Keep strict interiority: it supplies logarithms, inverses, and `S>0`. State expressly that this theorem is independent of Gaussian Schur log-odds and that `S` is an inverse-covariance trace, not an asserted entropy. Equality and saturation can go to an appendix.

The operational second-order response then becomes the next subsection. If its gap `Delta` is the usual real positive band gap, simplify its final phase formula to `4Delta^2 Re(e^{-i phi}Q)`; the `arg(Delta^2)` expression is unnecessary unless a complex gap has explicitly been introduced.

## 2. Revised dependency order

Arrows mean actual proof use, not narrative convenience.

1. **D0:** finite matrix/trace/adjoint definitions, projectors, contour records, physical premise register.
2. **F0:** Hermitian spectral resolution; Cauchy–Schwarz; projector cap; 2-by-2 positivity; positive-matrix log derivative; relative-entropy nonnegativity and stationarity.
3. **F1:** tangent equation and actual-tangent converse; full neutral signature and internal inertia lemma; orthogonal-slice positivity. Optional round trip: appendix.
4. **F2:** idempotent rank/trace; exact overlap and one-point differentiable cap criterion; reciprocity with restricted scope.
5. **F3:** resolvent continuation; diagonal selected tangent with gap; explicit moving wall; finite-step excess/proxy; finite-order and integrated-length asymptotics. Generic implicit-function/codimension discussion: optional appendix, not prerequisite.
6. **F4:** baseline, spectral Gram, wrap, geometry/spectrum independence, same-reference entropy obstruction, pure scale identities. Source scaling waits for F5.1.
7. **F5:** selected source derivative and scale corollary; positive response/tomography; selected Hessian; separately assumed static-energy bridge.
8. **F6:** global block convention; direct angular coefficients; link sum; scalar-damping population bound.
9. **G0 and G1:** independent conditional physical branches. Neither feeds the other or the finite wall theorem.
10. **G2:** Schur log-odds with explicit balance; independent offset speed theorem; operational coefficient algebra; numerical corroboration and counterexamples.

## 3. Backward audit: what each headline actually needs

| Headline | Necessary preceding material | Material it does **not** need |
|---|---|---|
| Full neutral signature | actual-tangent converse, block trace algebra, internal inertia lemma | contour calculus, Hermitian base, moving wall |
| Local cap excess | idempotent rank/trace, exact difference square, differentiability at one point | `C^2`, analyticity, orthogonal projectors, F3 contour theory |
| Exact moving wall | explicit chart algebra and circular scalar integrals | generic implicit-function/codimension theorem |
| Positive selected response | F5.1 plus Hermitian spectral resolution and `K>0` | diagonalizability of general nonnormal `K`; positive eigenvalues alone |
| Same-reference no-go | entropy nonnegativity/stationarity and explicit `log(1+y/20)` | Schur log-odds, offset speed theorem, gravity |
| Population speed bound | Hermitian `H`, rank-one orthogonal `P`, scalar nonnegative damping, normalized initial vector | arbitrary positive operator `Gamma`; long-time existence |
| Flat-screen deep scaling | screen postulates, thermal/root lemmas, circular-orbit premise | covariant branch or finite wall theorem |
| Offset speed bound | strict interior covariance and displayed definitions | Gaussian determinant balance or Schur log-odds |

## 4. Shortening that would break rigour

- Removing E3’s exponential curve leaves only a necessary tangent parametrization, not full dimension/signature.
- Removing E1 turns entropy and positive-response proofs into hidden spectral-theorem citations.
- Deleting non-isotropy or one-partner restriction in E6 overstates A4; multi-partner sums can have positive determinant.
- Replacing scalar damping by an arbitrary positive operator is false by B7’s counterexample, even when initial norm decreases.
- Replacing `K=K^*>0` by “positive eigenvalues” is false by C2 (`K=[[2,9],[0,5]]`, selected response `-1`).
- Deleting the selected-projector derivative in the Hessian can change even its sign.
- Dropping `0<C<I`, two-sided finite-order asymptotics, contour admissibility, or analytic-log branches invalidates the respective proofs; these are not stylistic hypotheses.
- Treating numerical fits, sampled inertia triples, or random speed tests as proof steps would reverse accepted status rules. They remain corroboration only.
- Removing COV-ACTION, SCREEN/THERMAL, FIELD-ENERGY, CHAIN-MODEL, or GAUSSIAN-REGION labels would promote conditional algebra to unproved physics. Conversely, angular coefficients and offset inequality are proved and must not be demoted to assumptions.

## 5. Citation/dependency cleanup

No bibliography is needed for the finite core. After these edits, use internal lemma numbers instead of appeals to “Sylvester,” “implicit function theorem,” “spectral theorem,” or “Parseval.” “Gauss–Bonnet” may remain only as the name of the explicitly defined quadratic polynomial; no topological result is invoked. “Legendre chain” may remain as a model name because its required coefficients are integrated in the paper. These changes remove hidden theorem dependencies while preserving every accepted conclusion and all independent counterexamples.
