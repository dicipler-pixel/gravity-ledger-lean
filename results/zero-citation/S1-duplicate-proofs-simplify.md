# Concrete simplification memo (S1)

## 1. Editorial rule and audit basis

Use **one full proof in the main text + one sharpness appendix + one computational appendix**. Do not retain an “independent reconstruction” as a second proof of the same statement. A numerical rerun is corroboration, not another proof. Line references below are to `results/zero-citation/` files as accepted. B12 is a skeleton, not text to concatenate with the fragments.

The assembly member directories were empty when inspected. Thus these edits target the accepted fragments and `B12-zero-citation-outline-proof.md`; later ASSEMBLY output needs the same keep/drop map applied to it.

## 2. Exact merge/delete map

### 2.1 Foundations and tangent geometry

- **Contour foundation:** keep `A1-projector-basics-proof.md:42-107` (spectral projector and continuation) as the single general resolvent module. Keep its proposition at `133-141` relating $\operatorname{Re}Q$ to $g$, and the exact orthogonal-slice identification at `151-165` if that stronger statement is used.
- **Delete as duplicates:** A1 `108-132` (off-diagonal decomposition) and `143-150` (positivity) once B1 is inserted; A1 `166-181` repeats the negative-at-a-Hermitian-base example. Do not repeat A1's scalar contour premise in A6/B4: cite the internal section, not literature.
- **Neutral signature:** use `B1-neutral-signature-proof.md:5-84` as the main proof. It is shorter than A2, proves nondegeneracy directly, and includes the exponential curve showing that every formal tangent is actual. Import only A2 `123-133` for the exact rank-$J$ Hermitian-probe formula. Move B1 `86-134` to the sharpness appendix. Delete A2 `35-119` and `135-143` as duplicate proofs/examples; delete its audit/premise prose from the paper.
- **Reciprocity:** A4 is the full proof; B12 `145-155` is only its sketch. Keep A4 and delete the sketch after assembly. Keep A4's determinant counterexample and proxy-nesting qualifications; do not replace them with the one-transition determinant formula.

### 2.2 Exact overlap identity

Use `B2-overlap-identity-proof.md:7-84` verbatim in mathematical content: exact two-idempotent identity, integer trace/local constancy from continuity at the base, then the one-point derivative limit. Delete `A3-overlap-identity-proof.md:46-220`; it proves the same four steps more expansively.

Replace A3 `222-269` and B2 `86-166` by the single compressed exhibit in §4 below. It preserves B2's five independent behaviours and makes A3's rational cubic example unnecessary (B2's polynomial cubic example establishes the same null-case phenomenon). Keep B10 `106-116` separately: alternating cap-respecting intervals/non-nesting is a different counterexample.

Delete B2 `168-182` and all “Edition 8/Theorem 8/Corollary 9” comparisons from manuscript text. Retain only the scope sentence: one-point differentiability gives no second derivative, fixed-distance onset, global cap, nesting, or decision at $q(D)=0$.

### 2.3 Moving wall

Use `B3-moving-wall-proof.md:5-92` as the main proof and its `93-99` only in the computational appendix. Its column–row derivative factorization replaces A5's longer block calculation, and its series integration is self-contained.

Delete `A5-moving-wall-proof.md:39-214` as duplicate material, but import one sentence from A5 `49-57`: at $y=0$ the chart is Hermitian, whereas on $x=0,y\ne0$ it is oblique; hence this is not a wall in an orthogonal-projector family. Delete both fragments' audit/failed-direction prose after converting genuine scope restrictions into one remark.

**Unify on B3/B12's circle:** centre $2$, radius $2/5=0.4$. A5's radius $1/2$ is also valid, but retaining both creates a false discrepancy in contour data and numerical scripts. With radius $0.4$, retain $Z=\log(2+y/10)$, $Z'(y)=1/(20+y)$, $N=1$, and the gap $3+y/10>0$.

B11 `8-39` is another duplicate derivation plus quadrature. Keep only its independently obtained finite-step value $25000/7980973$ as a computational check, not a second wall proof.

### 2.4 Offset speed and entropy obstruction

- Move A8 `36-61` (trace-log derivative and real Hilbert–Schmidt Cauchy–Schwarz) to the common elementary lemmas; B7 also uses the latter.
- Use B8 `12-59` for the offset bound, equality generator, one-mode defect, and saturation, **after repairing B8 line 25** to
  $$\tau=\log\det(I-C)-\log\det C.$$
  Its present “$-\log C$ in determinant form” is type-incorrect.
- Use A8 `224-234`, not B8 `74-80`, for the no-go: “there is no **real $c$**, including $c=0$, such that $\Delta Z=cf$ on a two-sided neighbourhood.” This is stronger and avoids switching between $\Delta Z=cf$ and $a\Delta Z=f$.
- Keep B8 `82-100`: one diagonal quadratic check and the genuinely different fixed-reference counterexample with derivative $\log(2/5)/490\ne0$. Move both to the sharpness appendix.
- Delete A8 `63-223` and `236-273` after the above imports; they repeat B8's proof and expansion. Numerical output in A8/B8 belongs only in the computational appendix.

**Dependency correction:** B12 `451-461` must no longer call this module “ASSUMED / INCOMPLETE.” Place the complete offset theorem immediately before the same-reference entropy theorem. It is independent of the Gaussian Schur identity; do not derive one from the other.

### 2.5 Neutrino cut and kept population

Use `B7-neutrino-cut-proof.md:15-175` as the single main proof. It includes the arbitrary-rank block identities, elementary angular integration, finite-chain link sum, stronger norm-resolved estimate $\dot A^2\le4E_BA(N-A)$, and saturation. Put all four hypothesis-removal counterexamples at `177-228` in the sharpness appendix: arbitrary positive operator damping, non-Hermitian $H$, negative damping, and unnormalised initial data.

Delete `A12-neutrino-cut-proof.md:61-287` as the longer finite/infinite duplicate. B7's finite-chain statement is the safe default. If an infinite-chain extension is genuinely needed, add only A12's extended-nonnegative-sum qualification (`17-24`, `46-51`, `184-198`) as a separately stated corollary; do not reproduce the proof, and do not silently assert finite Frobenius norm.

B10 `194-228` and B11 `107-134` repeat the same speed proof. Keep only B10's damped exact equality-at-one-time example if desired, and the scripts as corroboration. B7's two-level equality on an interval is the main sharpness example.

### 2.6 Screen model

Use `B6-screen-model-proof.md:7-202`: screen algebra, response formula, high/low asymptotics, root uniqueness, orbit exponents, additive offset, quadratic-density counterexample, and finite-midpoint deep asymptotic. Delete `A11-screen-model-proof.md:65-408` as duplicate analysis. B6 additionally proves the finite-spectrum deep law, which A11 does not; retain it.

For $\zeta(2)$, keep only B6 `84-99`, adding the one-line derivation of the polynomial coefficients from the imaginary binomial sum and the elementary proof of $\sin x<x<\tan x$ on $(0,\pi/2)$. Do not also include A11's double-integral substitution. Rename “Basel value” to “evaluation of $\zeta(2)$.”

Keep B6 `204-216` only as numerical corroboration. Delete its `241-243` audit verdict and A11's duplicate premise/audit lists. Preserve the distinction $v^4\sim GMa_0$ for the full thermal response versus $v^4=GMa_0$ only under the separately postulated ideal deep law.

### 2.7 Source insertion and Hessians

- Keep A6 `42-141` for the first derivative, full-spectrum specialization, internally proved Hermitian spectral resolution, positive response, and tomography. Its Lemma 1 supplies the contour evaluation that B4 `29` merely calls “holomorphic functional calculus.” Keep A6 `30-40` only in the common analytic foundation, not again here.
- Delete B4 `16-73` as the less self-contained duplicate. Delete B4's “proof sketch to include” ledger after the corresponding full A6 proofs are inserted.
- Keep B4 `75-113`: accretivity forces an orthogonal spectral projector, and the scalar aggregate trace survives obliquity. Keep B4 `114-141` as the general two-parameter oblique family. Evaluate both exact instances at `143-161` in one displayed table, not two proofs. A6 `145-152` may remain as one general diagonalizable-response formula; delete A6 `154-175` because its $a=3,\lambda=2,\mu=5$ example is already an instance of B4's family.
- For the general selected second derivative, keep B4 `163-173`. Then use A7 `181-273` for the simple-eigenvalue derivation and the single exact two-level comparison of eliminated-energy, full-log, and selected-log Hessians. Delete B4 `175-223` and `229-244`, which duplicate that calculation and completing the square. Keep B4 `225-227` as the scope warning. B10 `120-150` is a distinct radial counterexample: preserve it in the appendix, since it shows why an $r^{-2}$ Hessian is not an $r^{-2}$ force.

### 2.8 Curvature coefficient

Use B5 `19-59` for sector traces, then A10 `153-189` for the norm-convergent logarithm and explicit remainder bound. Continue with B5 `67-111` for the algebraic GB regrouping, normalization, and constant-**sectional**-curvature check. This avoids B5's less precise branch-only big-$O$ sentence while avoiding A10's duplicate sector calculation.

Delete A10 `84-149`, `191-230`, and `232-295` after those imports. Keep A10 `297-391`: proper-selection deficit, underdetermination of a derivative by a background value, and the explicitly conditional leading variation. Keep B5 `46-56` (independent exact family) and `113-137` (half-normalization and constant-scalar counterexamples) in appendices. No exact field equation may be inferred from the retained expansion.

### 2.9 Stress, baselines, and regional records

- Keep B9 `9-46` for scalar-shift blindness and the non-scalar-insertion counterexample; delete A9 `54-75`.
- Keep A9 `79-92` for the **weighted** Gram form and rank bound. Use B9 `61-80` for paired-spectrum rank two and loss of positivity without conjugation; A9 `94-109` can be reduced to one line evaluating the unpaired $(1,i)$ example if both witnesses are wanted.
- Keep A9 `113-135` for the finite-order/two-sided lapse statement and its one-sided, flat, higher-order fences. Add B9 `92-98`: $\Sigma_{12}=t^3$ proves that an entrywise “all zeros have even order” reading is false. Delete B9 `82-110` otherwise.
- Keep B9 `112-139` for raw trace-log volume asymptotics under explicit Riemann-sum hypotheses. Then keep A9 `137-250` for regional projector algebra, entropy/fluctuation bounds, locality, and conditional logarithmic counts. These are related but not duplicates; present them as “raw trace-log” followed by “regional covariance.”
- Move A9 `252-258`, B9 `135-137`, B9's non-scalar example, and the odd-entry example to the sharpness appendix. Remove both Edition-8 correction sections.

### 2.10 Adversarial/numerical fragments and B12

B10/B11 are not extra chapters. Extract B10 `106-116` (non-nesting), `120-150` (Hessian versus force), and `181-192` (finite-order integrated length, with numerical rows marked corroboration). Extract B11 `68-79`: a non-Hermitian base with positive restricted inertia, the converse fence to the negative-tangent example. Other B10/B11 algebra repeats the selected main proofs and should be dropped.

Delete historical numerical triples, $\kappa_*$, random-sample maxima, and unreproduced fits unless the exact matrices/raw data are supplied. B11 `81`, `148-163` explicitly marks several as unverified; dimensional consistency is not reproduction. Where rounded inputs are printed, B11's $0.402533984\%$ calculation must be used, or the unrounded inputs behind $0.401\%$ supplied.

Once full proofs are inserted, B12 should remain only as the table of contents and premise register. Delete its duplicate proof sketches rather than placing them before or after the full proofs.

## 3. Required B12 dependency and statement repairs

1. Line 13: replace `D0 → … → F6 → F7 → F8 → F9 → G0 …` by `D0 → F0 → F1 → F2 → F3 → F4 → F5 → F6 → G0/G1 → G2 → appendices`; no F7–F9 sections exist.
2. D0.2 line 49: `F8.4` → `F5.5`; line 50: `F9.2` → `F6.2`.
3. D0 line 34: “For a real parameter $q$” → “For real coordinates $x^i$”; $q$ is already the quadratic form.
4. F1.2 lines 103-107: $X\in M_{k,n-k}$ but $Y\in M_{n-k,k}$, not the same shape. After conjugation by $S$, include $S(\cdot)S^{-1}$ or state that the display is in the adapted basis.
5. F2.1 lines 133-139: under equal **real** traces, print only
   $$\operatorname{Re}\operatorname{Tr}\Delta^2=2k-2\operatorname{Re}\operatorname{Tr}(P_0P_t).$$
   The complex equation with a real $k$ requires the stronger hypothesis $\operatorname{Tr}P_0=\operatorname{Tr}P_t=k$.
6. F4.5 lines 251-257: use the minimum/difference-quotient proof. If differentiating directly, include $d\operatorname{Tr}(\rho\log\rho)=\operatorname{Tr}(\dot\rho(\log\rho+I))$ and $\operatorname{Tr}\dot\rho=0$; the displayed cancellation of only $\log\rho-\log\rho_0$ omits that step.
7. F6.2 lines 356-360: mark $c_0^2=1/3$ and $c_1^2=4/15$ **proved internally** by B7/B6-style angular integration. ASSUMED CHAIN now covers only the physical model, damping law, and interpretation.
8. G1.2 line 437: delete the proposed Fourier/Parseval route and insert the actual B6 proof. G0.3 line 404: “constant curvature” → “constant sectional curvature.”
9. G2.1 lines 461 and ledger line 553: replace “offset incomplete” by a reference to the complete internal offset theorem. Keep only the physical Gaussian identification assumed.
10. Delete F3.2's uncited implicit-function-theorem route unless its proof is included. It is unnecessary for the exact wall, which directly computes the determinant and transversality.

## 4. Compressed overlap counterexample fragment (checked)

The following replaces roughly 140 lines across A3/B2 without losing any of B2's five alternatives.

> **One family exhibiting all higher-order alternatives.** For a real polynomial $b$, define
> $$P_b(t)=\begin{pmatrix}1+t^2b(t)&t\\-tb(t)-t^3b(t)^2&-t^2b(t)\end{pmatrix},\qquad E=\operatorname{diag}(1,0).$$
> Direct multiplication gives $P_b^2=P_b$, while $\operatorname{Tr}P_b=1$ and $P_b(0)=E$. Moreover
> $$D_b:=P_b'(0)=\begin{pmatrix}0&1\\-b(0)&0\end{pmatrix},\qquad D_b^2=-b(0)I,$$
> so $q(D_b)=-b(0)$, and the exact base excess is
> $$\operatorname{Tr}(EP_b(t))-1=t^2b(t).$$
> The choices $b=1,t,t^2,0,-1+t^2$ give, respectively: negative tangent and two-sided excess $t^2$; null tangent and cubic sign-changing excess $t^3$; null tangent and two-sided quartic excess $t^4$; null tangent with identically zero excess; and positive tangent with excess $-t^2+t^4=t^2(t^2-1)$, hence a local but not global cap (it fails for $|t|>1$). Thus negativity forces quadratic excess, but a null tangent decides no higher-order sign and positive tangency gives no finite-distance onset.

No Taylor theorem is used in this exhibit. All five matrices and claims follow from the three displayed identities.

## 5. Unified notation table and clashes

| Symbol | Single manuscript meaning | Required disambiguation |
|---|---|---|
| $q(D)$ | $\tfrac12\operatorname{Re}\operatorname{Tr}D^2$ | Never use $q$ for a parameter; use $x^i$. |
| $g(D,E)$ | $\tfrac12\operatorname{Re}\operatorname{Tr}(DE)$ | Offset scalar $g$ is this form evaluated on $\dot P$, since $P$ is Hermitian there. |
| $g_{ij}$ | $g(D_i,D_j)$ | “Metric” means this form, never automatically a spacetime metric. |
| $E_B$ | $\|PHQ\|_F^2$ | Equals the other cut-weight forms only under the stated Hermitian/orthogonal hypotheses. |
| $Z_C$ | Selected trace-log for contour $C$ | $Z$ without subscript only after the contour is fixed. |
| $\tau$ | $\operatorname{Tr}\log(I-C)-\operatorname{Tr}\log C$ | Do not call it thermodynamic entropy by definition. |
| $S$ | $\operatorname{Tr}[C(I-C)]^{-1}$ | Write the action as $\mathscr S[h]$ to avoid $S[h]$ clashing with this weight. |
| $P_C$ | Selected spectral projector | $P$ alone is the local generic idempotent; $Q=I-P$ locally. |
| $K$ | Finite operator whose resolvent is used | Curvature sectional constant should be $\kappa_{\rm sec}$ where both occur. |
| $D_i$ | $\partial_iP$ | Use $\mathsf D$ for the diagonal chain damping matrix. |
| $B$ | **Always $QHP$, the lower-left block** | Generic source directions become $V,W$, not $B,D$. |
| $\Gamma$ | Admissible contour | Scalar damping is $\gamma(t)\ge0$; arbitrary operator damping is a separate hypothesis. |
| $A$ | $P_CK^{-1}$ in source-response sections | Use $A_{\rm pop}(t)$ for kept population and $\mathcal A$ for the anti-Hermitian chain matrix. |
| $N$ | Selected algebraic count $\operatorname{Tr}P_C$ | Use $N_v(t)=\|v(t)\|^2$ for norm and $N_A$ for screen slots. |
| $\lambda$ | Local scalar eigenvalue/spectral branch | Use $\lambda(t)$ explicitly for a soft branch; $\mu$ is the second wall eigenvalue. |
| $\beta$ | Curvature-action expansion/calibration parameter | It is an input calibration, not a derived gravitational constant. |

With the ordered decomposition $\operatorname{Ran}P\oplus\operatorname{Ran}Q$, enforce
$$H=\begin{pmatrix}A_H&B^\dagger\\B&D_H\end{pmatrix},\qquad [H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix},\qquad [H,P]^2=\operatorname{diag}(-B^\dagger B,-BB^\dagger).$$
Here $A_H,D_H$ are block names, not the source-response $A$ or chain $\mathsf D$. B12 C3's upper-right-$B$ example must remain as a warning, never as an alternative convention.

## 6. Where shortening would break rigour

- **Tangents:** do not delete the exponential-curve sufficiency step; $PD+DP=D$ alone characterizes formal tangents until integrability is shown.
- **Overlap:** keep local idempotency, continuity at the base, and one-point differentiability. Equal real trace is removable only because integer trace is locally constant. Do not infer a cap at $q=0$ or global nesting from a local limit.
- **Wall:** keep $a\ne0$, the complementary idempotents, the exact resolvent, gap estimate, right-half-plane/log branch, and circular series evaluation. A spectral gap alone neither gives positivity nor evaluates $Z_C$.
- **Offset:** keep orthogonality of $P$, the fixed isometry, strict $0<C<I$, real equality scalar, differentiability, and **same fixed reference**. B8's determinant correction is mandatory. Do not shorten $N_v\le1$ to an unstated norm bound.
- **Source:** keep contour/log admissibility and uniform resolvent control. Positive eigenvalues alone do not imply positive response. Do not drop $dP_C[W]$ from the second derivative.
- **Population:** keep $H=H^\dagger$, orthogonal rank-one $P$ for residual/variance forms, scalar $\gamma\ge0$ (or the proved block-operator alternative), and $\|v(0)\|=1$. B7's positive-operator-$\Gamma$ example shows exactly why “positive damping” is insufficient without $P\Gamma Q=0$.
- **Screen:** the slot/energy/temperature laws and circular-orbit rule remain physical inputs. Keep $p=0$, continuum/order-of-limits control, and source-independent cutoff for universal flat speed. Do not turn asymptotic $\sim$ into exact equality.
- **Curvature:** keep the unhalved two-form contraction, full eleven-dimensional trace for the coefficient $3R$, “constant sectional,” remainder/branch hypotheses, and boundary conditions for any discarded variation. A proper selected contour need not retain $3R$.
- **Counterexamples:** negative $q$ at an orthogonal base uses a non-Hermitian tangent, so it does not contradict orthogonal-family positivity. The wall has $\det g\le0$ only on $y\ge0$ along $x=0$ (positive for $y<0$), and it does not contradict a positive restricted metric elsewhere. State these scopes beside the examples.

## 7. Zero-citation scrub

The accepted Markdown scan found no actual `arXiv`, DOI, URL, `\cite`, or bibliography entry. The remaining hidden dependencies are editorial or named unproved routes:

1. Remove first-line `.ultramath/...` provenance paths, all “Edition 8,” “old/printed/source presentation,” first-person audit prose, and old-number headings: A2 `72,114`; A6 `63`; A12 `121,178,228`; B2 `182`; B3 `109`. Rename results by content, not by Proposition 8/16/26/34/35/36.
2. A2 `100`: “Sylvester invariance” → “invariance of inertia,” retaining B1's Gaussian-elimination proof. B12 `115`: same replacement. No name is needed after the proof is present.
3. B4 `29,261`: delete “holomorphic functional calculus evaluates…” and use A6's proved identity $z^{-1}R=RK^{-1}-z^{-1}K^{-1}$ followed by integration.
4. A10 `367`: “Jacobi's identity” → “the determinant differential,” with the characteristic-polynomial derivation already shown. “Einstein–Hilbert coefficient” may be renamed “linear curvature coefficient.”
5. B12 `175`: remove the unproved implicit-function-theorem assertion (see §3.10). B12 `437,556`: remove the proposed Fourier/Parseval citation route and use B6's included proof. B12's GB is explicitly defined algebraically; do not invoke a topological theorem without stating it as an assumption or proving it.
6. Rename “Basel value” and optionally “Legendre chain” to “$\zeta(2)$ evaluation” and “angular chain”; the functions and coefficients are defined and computed internally. Ordinary terms such as Hermitian or Frobenius are terminology, not citations; every invoked theorem still needs its included proof.

Numerical hashes and code links authenticate computations only; they are not mathematical citations or proof substitutes. Physical values $G,a_0,a_D,T_D$, screen laws, action calibration, and matter/force identifications remain explicitly named inputs.
