# S7 simplification memo: one premise ledger, with proof status preserved

## Scope and audit snapshot

This memo covers premise-ledger compression, not the separate proof-body, notation, or dependency audits. I read the premise/status sections of all accepted proof fragments A1–A12 and available B fragments, the full B12 assembly skeleton, and the B8/B10 numerical reports. In the parallel ASSEMBLY swarm, the available manuscript text at the final check was `smxx9eo4p/m4/paper_part.md` (stress/records) and `smxx9eo4p/m7/paper_part.md` (screen); `m3/REPORT.md` was available but its referenced `paper_part.md` was not yet present. Thus the edits to m4 and m7 below are section-level edits; the m3 edit is a constraint to apply when its text lands.

No manuscript or Lean file was edited. No numerical script or Lean check was rerun for this documentary audit.

## 1. Global restructuring: one register, local hypotheses beside theorems

### Edit 1 — replace B12 D0.2 and B12 §13, not merely one of them

B12 D0.2 and §13 state the same physical dependencies twice, with drift between the versions. Replace both by the single register in §2 below, placed after the finite-operator definitions. Delete the duplicate “Still explicitly assumed” list. Move only its final warning about not inferring a gravitational field equation to the conclusion.

Keep theorem-specific mathematical hypotheses in the theorem statements. Do **not** replace them by a global sentence such as “all operators are positive and all paths are smooth.” In particular, the following are local hypotheses, not physical postulates:

- finite dimension, rank, idempotency, orthogonality, and one-point differentiability;
- fixed-contour admissibility, a holomorphic logarithm branch, and uniform resolvent bounds;
- positive self-adjointness for positive source response, and simplicity/non-isotropy where used;
- differentiability of the orthogonal-projector path and strict $0<C<I$ for the offset theorem;
- full rank for the relative-entropy statements;
- self-adjoint $H$, orthogonal rank-one $P$, scalar nonnegative damping, a differentiable solution, and $\|v(0)\|=1$ for the population bound;
- the displayed lattice-point/Riemann-sum, constant-diagonal, locality/finite-range, and intermediate-eigenvalue-count hypotheses in m4 Theorems 4.6 and 4.10–4.12.

This separation removes repeated “premises list” sections without making theorems stronger.

### Edit 2 — compress the two available ASSEMBLY sections

**m4 `paper_part.md`, §4.8.** Delete the seven-item “Proved in this section” recap: every item already appears in a theorem statement. Replace the entire “Assumed for the corresponding application” table by this sentence and four-item use map:

> All conclusions above are conditional on the hypotheses printed in their definitions and theorems. In particular: Theorem 4.1 uses only scalar identity insertion and no direct parameter argument in $f$; Theorem 4.4 uses the literal lapse identification, a two-sided domain, and finite order; Theorem 4.6 uses its displayed lattice-point and Riemann-sum asymptotes; Theorems 4.10–4.12 use respectively constant diagonal density, the stated boundary-row/locality/range hypothesis, and the stated intermediate-eigenvalue counts. None of these application identifications is derived from the algebra.

Retain §4.9, since it records logical fences rather than repeating premises. In Definition/Theorem 4.6, make the positivity explicit: write “let $\rho:\overline\Omega\to(0,\infty)$ and use the real logarithm” before the Riemann-sum hypothesis. Shortening must not leave `log ρ` dependent on an unstated branch or sign.

**m7 `paper_part.md`, G1.1 and G1.8.** Group S1–S4 under the single name **SCREEN**, rename S5 **THERMAL**, S6 **UNIVERSAL-CUTOFF**, and S7 **ORBIT**. Keep the finite midpoint spectrum as the separately named **FINITE-MIDPOINT** model, not as a consequence of THERMAL. In G1.8, delete the first eight rows, which repeat G1.1 verbatim, and replace them by:

> The model inputs are SCREEN, THERMAL, and, only where explicitly invoked, UNIVERSAL-CUTOFF, ORBIT, and FINITE-MIDPOINT. All subsequent rows of this table are proved consequences of those inputs, not additional premises.

Keep the proved-status rows for the screen equation, thermal lemmas, response/root theorem, and finite-mode obstruction. They carry real information; the repeated physical equations do not.

**m3.** Its report already correctly makes positive response conditional on $K=K^\dagger>0$ and the force bridge conditional on extra physics. When the text lands, use **FIELD-ENERGY**, **GREEN-KERNEL**, and **NEWTON-CALIBRATION** below rather than introducing another P1–P7 list. Physical tomography also requires calibrated probe access; the finite polarization identities do not.

### Edit 3 — merge only genuinely repeated proof/ledger material

These merges preserve every independent counterexample:

| Material | Keep once | Replace the other occurrence(s) |
|---|---|---|
| $\zeta(2)=\pi^2/6$ | m7 Lemma G1.3, a complete direct double-integral proof | A11 Lemma 2, B6’s repeated evaluation, and B12’s proposed Fourier/Parseval digression; cite the internal lemma |
| Angular values $c_0^2=1/3$, $c_1^2=4/15$ | A12 §3’s explicit orthonormal functions and four elementary integrals (or the shorter equivalent B7 calculation) | B12 F6.2’s assertion that CHAIN “supplies” the values and B11’s classification of them as assumed |
| Relative-entropy nonnegativity | B8 §2’s scalar inequality plus doubly stochastic spectral-overlap calculation, including equality | B12 F0.3 and A8 Lemmas 3–4 as duplicate manuscript proofs; retain A8/B8’s different-reference counterexample |
| Quadratic static-energy elimination | A7 Theorem 2’s completing-the-square proof | Any repeated completion-of-square proof in the m3/B4 energy bridge; retain the distinct selected-Hessian and susceptibility calculations |
| Finite Hermitian spectral resolution | One preliminary proof using maximization on the unit sphere and induction | A6 EV, B4 item 4, and A7’s duplicate spectral-theorem proof sketch |
| Scalar contour calculus | One preliminary lemma covering closed integration by parts, rational deformation, and the winding integral | A1 AC, A6 BC, and B4’s repeated proof sketches |

Do not merge the finite and infinite-chain statements silently: the latter needs boundedness/domain or extended-value convergence language. Do not merge the same-reference entropy theorem with the different-reference counterexample.

## 2. Ready-to-paste unified model-assumption register

The following is the proposed single front-matter register. It deliberately contains only actual model inputs; mathematical hypotheses remain with their theorems.

> ### Model assumptions and their scope
>
> The finite operator results use only the hypotheses printed with each theorem. The following assumptions belong to separate conditional interpretations. None is derived from a projector, trace-log, or commutator identity.
>
> **COV-ACTION.** Give a four-dimensional Lorentzian manifold $(M,h)$, integration domain $\mathcal D$, and curvature conventions. On $\Lambda^0\oplus\Lambda^1\oplus\Lambda^2$, define $\mathbb R=A_0\oplus A_1\oplus A_2$ by $A_0=R$, $(A_1\omega)_\mu=R_\mu{}^\nu\omega_\nu$, and the **unhalved** full contraction $(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd}$. Stipulate
> $$S[h]=-\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h]).$$
> Assume the stated logarithm/series domain, $\|\beta\mathbb R\|<1$ for the local expansion, and a uniform integrability hypothesis when integrating the remainder. For **COV-CALIBRATION**, use $c=\hbar=1$ and $\beta=\ell_{\mathrm P}^4/(48\pi G)$; the further identification $\ell_{\mathrm P}^2=G$ gives $\beta=\ell_{\mathrm P}^2/(48\pi)$. These are calibration choices, and $G$ is not predicted. Dropping the integrated quadratic $\mathrm{GB}$ term additionally requires **GB-VARIATION**: compactly supported variations, or an explicit boundary condition, under which its integrated variation vanishes or remains a fixed boundary contribution. No full Einstein equation, matter equation, conservation law, lensing law, or propagation result is asserted without further input.
>
> **SCREEN.** In a compact spherical exterior with fixed enclosed $M$ and no other accelerations, let $a$ be ordinary inertial test-body acceleration and $a_N=GM/r^2$. Postulate
> $$N_A=\frac{4\pi r^2c^3}{G\hbar},\qquad Mc^2=\tfrac12N_Ak_BTf(T),\qquad k_BT=\frac{\hbar a}{2\pi c}.$$
> The first law inserts $G$; the algebra does not derive it.
>
> **THERMAL.** For fixed real $p\ge0$ and $\omega_D>0$, postulate $\rho_p(\omega)=(p+1)N_A\omega^p/\omega_D^{p+1}$ on $[0,\omega_D]$, zero outside, and
> $$U=\tfrac12\int_0^{\omega_D}\rho_p(\omega)\frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,\qquad f_p=\frac{2U}{N_Ak_BT}.$$
> Define $T_D=\hbar\omega_D/k_B$, $a_D=2\pi c\omega_D$, and $t=T/T_D=a/a_D$. **UNIVERSAL-CUTOFF**, used only for a source-independent $a_0$, says that $\omega_D$ is independent of $M,r$. **ORBIT**, used only for circular-speed statements, says $v^2/r=a$ in this exterior. **FINITE-MIDPOINT** is the separate approximation $\omega_j=(j-\tfrac12)\omega_D/m$, $j=1,\dots,m$, with equal weights.
>
> **FIELD-ENERGY.** For real symmetric positive-definite $K$, postulate that the physical static energy is $\mathcal E(\phi;J)=\tfrac12\phi^TK\phi-J^T\phi$ and that the field is eliminated by minimization. Position derivatives are taken with calibrated sources $J$ fixed, with any self-energy subtraction specified separately. For a radial example, **GREEN-KERNEL** separately supplies either $G(r)=1/(4\pi r)$ or $G(r)=e^{-mr}/(4\pi r)$. A Newtonian interpretation additionally requires **NEWTON-CALIBRATION**: $q_i=\sqrt{4\pi G_N}\,m_i$, universal mass coupling, compatible energy units, a physical separation coordinate, and the stated inertial force law.
>
> **CHAIN-MODEL.** On the explicitly constructed angular chain, set $a_\ell=kc_\ell$ and specify either $D=-\kappa Q$ or $D=\operatorname{diag}(0,-\kappa_1,-\kappa_2,-\kappa_2,\ldots)$. The interpretations of $k$ as physical wavenumber, $c_s$ as radiation sound speed, $\kappa,\kappa_1,\kappa_2$ as physical damping rates, and the displayed evolution as a linearized neutrino collision model are modelling assumptions. In contrast, $c_0^2=1/3$, $c_1^2=4/15$, and the algebraic definition $c_s=1/\sqrt3$ are proved internally. The speed inequality separately retains its mathematical hypotheses $H=H^\dagger$, orthogonal rank-one $P$, real nonnegative scalar damping, a differentiable solution, and unit initial norm.
>
> **GAUSSIAN-REGION.** For the Gaussian log-odds interpretation only, postulate a number-conserving Gaussian regional state, its one-particle correlation operator, a fixed accessible isometry $E$, the region split, and the invertibility needed by the Schur complements. The matrix theorem itself needs only the finite operator hypotheses $C=E^\dagger PE$ and $0<C<I$. No identification of $\tau$ or $S$ with gravitational or thermodynamic entropy follows.
>
> **OPERATIONAL-DRIVE.** If G2.2 is retained, postulate its simple nonresonant two-band Hamiltonian, isolated gap $\Delta$, weak periodic drive, perturbative convergence/conditioning hypotheses, and a physically available conjugate arm $C=e^{i\phi}\overline B$ with the stated phase matching. The second-order coefficient and phase identity are algebra under these assumptions, not an exact finite-amplitude law or an observation.
>
> **DATA policy.** This is an editorial requirement, not a physical axiom. Every retained numerical table must include its raw input, deterministic algorithm, grid/tolerances, code, and expected output. Otherwise delete the table. Symbolic or rational evaluation can be a proof; floating-point residuals, random tests, quadrature, and fitted exponents are corroboration.

If the operational-drive or memory module is omitted from the final outline, omit its assumption too. If A7’s retained-hidden memory derivation is restored, it needs its own explicit model equation $i\dot x=Ax+By$, $i\dot y=B^\dagger x+Dy$; it must not be covered retroactively by CHAIN-MODEL.

## 3. Use map and two necessary status corrections

| Register item | Only places it is needed |
|---|---|
| COV-ACTION / COV-CALIBRATION | G0 coefficient algebra and normalization |
| GB-VARIATION | Only if the integrated $\mathrm{GB}$ term is discarded |
| SCREEN | G1.1–G1.2 and the acceleration interpretation |
| THERMAL | G1.3–G1.7 response, root, and asymptotic results |
| UNIVERSAL-CUTOFF | Universality of $a_0$ across sources, not a fixed-source limit |
| ORBIT | Every $v$, $v^4$, or circular-speed statement |
| FIELD-ENERGY / GREEN-KERNEL / NEWTON-CALIBRATION | F5.5/m3 energy bridge, radial kernel example, and Newtonian wording respectively |
| CHAIN-MODEL | Physical chain dictionary and damping profiles in F6; not the angular integrals or matrix inequalities |
| GAUSSIAN-REGION | Physical interpretation of G2.1, not the bare Schur algebra or offset inequality |
| OPERATIONAL-DRIVE | G2.2 only |
| DATA policy | G2.3 and any numerical appendix |

### Correction A — the offset inequality is proved, not “ASSUMED / INCOMPLETE”

B12 G2.1 and §13 still say that the separate offset speed law is incomplete “as printed.” That was an audit of the old source, not the status of the accepted A8/B8 proofs. Replace the whole B12 G2.1 warning paragraph by:

> The offset inequality is independent of the Schur-complement identity. Let $P$ be a differentiable orthogonal-projector path, $E$ a fixed isometry, $C=E^\dagger PE$, and $0<C<I$. Define $\tau=\operatorname{Tr}(\log(I-C)-\log C)$, $g=\tfrac12\|\dot P\|_F^2$, and $S=\operatorname{Tr}[C(I-C)]^{-1}$. Then $\dot\tau^2\le4gS$, with equality exactly when $\dot P=\lambda T$ for real $\lambda$ and $T$ as defined in the offset lemma. The proof is the determinant/block-lift argument in the offset section. Neither the inequality nor its saturation is a consequence of the Gaussian Schur identity.

Delete “ASSUMED / INCOMPLETE” and “additionally incomplete” from B12 §13. This does not promote an assumption: A8 §§1–4 and B8 §§1–2 supply the proof.

### Correction B — angular coefficients and constant-curvature spectrum

- B12 F6.2: replace “ASSUMED CHAIN sets $a_\ell=kc_\ell$ and supplies $c_0^2=1/3$, $c_1^2=4/15$” by “CHAIN-MODEL sets $a_\ell=kc_\ell$; the angular-chain calculation above proves $c_0^2=1/3$ and $c_1^2=4/15$.”
- B11 §6’s audit ledger should not be copied into the manuscript with “constant-curvature sector spectrum” and “Legendre chain coefficients” marked assumed. A10/B5 prove the sector spectrum on a **constant-sectional-curvature** background, and A12/B7 prove the two angular coefficients. The geometric background and the physical chain identification remain inputs.

Also fix B12 D0.2’s stale references `F8.4` and `F9.2` to the actual energy and chain sections (`F5.5` and `F6.2` in that skeleton).

## 4. Numerical and physical values: proof, input, or corroboration

### Exact mathematics under stated definitions (not empirical inputs)

- Full tangent inertia $(2k(n-k),2k(n-k),0)$. The specialized $(48,0,49)$ is exact only with $m=97$, Hermitian range, and $\operatorname{rank}J=48$. D0’s $(54,0,6)$ is merely an example of inertia notation.
- Moving-chart formulas $\det g(0,y)=-2y/(1-y^3)^4$, $N=1$, $Z=\log(2+y/10)$, and finite-step excess $25000/7980973$ at $y=-1/10,h=1/4$. The box, eigenvalue coefficients, and contour radius are chosen example data, not measurements. A5 uses radius $1/2$ and B12 uses $0.4$; both are admissible, but use $1/2$ throughout to match A5/B3 and their checks.
- $\Delta Z(y)=\log(1+y/20)$; relative-entropy expansion $y^2/98000+O(y^3)$ and $D''(0)=1/49000$ for the displayed diagonal family.
- Exact source witnesses $(\sqrt5-1)/50$ and $-1/25$. In A7, $0.2$ and $-0.04$ are exact decimal rationals; approximately $0.02472136$ is a numerical evaluation and should be replaced in a proof display by its exact closed form.
- Sector multiplicities $1,4,6$ and coefficients $3$, $17/24$, $157/432$; the identity $Q=\mathrm{GB}+5\operatorname{Ric}^2$. The coefficient $1/(16\pi G)$ is exact **conditional on COV-ACTION and COV-CALIBRATION**, not a measurement or prediction.
- $\zeta(2)=\pi^2/6$, $a_0:=6a_D/\pi^2$, the high-acceleration limit $a-a_N\to a_D/4=\pi^2a_0/24$, and the low-response exponents. For the full thermal response, $v^4/(GMa_0)\to1$ is asymptotic; equality belongs only to the separately postulated ideal deep law.
- $c_0^2=1/3$, $c_1^2=4/15$, $c_s=1/\sqrt3$, and the offset bound $\dot\tau^2\le4gS$. At the arbitrary test values $k=1.2,\kappa=0.7,\kappa_2=0.3$, the values $0.48,0.2352,0.29664$ are exact rational arithmetic, but the test values themselves are not physical data.

### Physical/calibration inputs, never theorems

- $G$ or $G_N$, $\ell_P^2=G$, $\beta=\ell_P^4/(48\pi G)$, and units $c=\hbar=1$; no numerical value of $G$ is derived.
- $M,r,m$ in the Yukawa kernel, source charges/masses, and the source calibration $q_i=\sqrt{4\pi G_N}m_i$.
- $\omega_D,T_D,a_D$, their universality, and the density exponent $p$. The stipulated $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ is an input. Consequently $a_D=1.97392088022\times10^{-10}\,\mathrm{m\,s^{-2}}$, offset $4.93480220054\times10^{-11}\,\mathrm{m\,s^{-2}}$, and $T_D=8.00427586211\times10^{-31}\,\mathrm K$ are conditional numerical conversions, not independent proofs. They are absent from current m7 and should stay out of its main text.
- The physical meanings of $a$, $v$, $c_s$, $k$, and the damping rates; the continuum spectrum, circular-orbit law, and finite-midpoint approximation.

### Numerical corroboration only

- Contour quadrature errors, floating-point eigensystems, symbolic/numeric residuals, random inequality ratios, and early-time saturation ratios.
- The six screen table rows, grid extremum $-0.07953860422$ dex, and finite-mode ratios $0.2062262804$, $0.9873348520$, $0.2062262804$. The comparison function $X/(1-e^{-\sqrt X})$ is separately stipulated, not derived.
- Integrated-length fits and residuals. The finite-order relation $L(d)\sim Cd^{1+n/2}$ is a theorem; the decimals are fits from the same metric and do not prove an integer order or a clock interpretation.
- The historical random-sample maxima $0.638720$ and fresh $0.507073$ are sample-dependent and should be omitted from the main manuscript.

For the exponent table, use B10’s regenerated unrounded inputs and its reported $0.110250\%$ and $0.400751\%$ deviations, with its script and grid, or omit the percentages. Do not mix those rows with B11’s percentages computed from rounded decimals ($0.110364202\%$ and $0.402533984\%$). B11’s statement that the fits were not regenerated applies to B11’s run, not to B10’s independent run.

### Remove unless accompanied by their raw specification

Unspecified ansatz-specific inertia triples (including $(96,98,0)$ and related examples), the fixed-probe $\kappa_*$ wall, instrument floors, lattice kernels, count/area fitted slopes, collapse thresholds, and any historical sample extreme. The five triples in B12 G2.3 require exact sampled matrices and $J$; the general signature theorem does not supply them. Say “twenty points,” not “roughly one hundred twenty,” for the printed rotation computation. No simulation is an observational test.

## 5. Hidden-citation and manuscript-voice cleanup

These are internal dependencies or edition references, not acceptable final-paper cross-references:

1. Remove provenance first lines such as `.ultramath/smxx6ypwi/...` from every fragment incorporated into the paper.
2. Delete “Edition 8,” “source presentation,” “old,” and “historical” comparisons from theorem text. Rename A2’s “Theorem 6 restated internally” and A12’s “Proposition 34/35/36” headings to descriptive local titles. Move B9 §5’s “Proposition 18/19, Appendix D” audit to the editorial memo, not the manuscript.
3. Replace “by Sylvester’s law,” “holomorphic functional calculus evaluates,” and “the finite real spectral theorem” by references to the internal lemmas listed in §1. Mathematical eponyms are not themselves literature citations, but using them to avoid a proof is a hidden dependency.
4. Keep $\mathrm{GB}$ in the expansion unless GB-VARIATION is explicitly stated and proved/assumed. Use the existing direct $\zeta(2)$ proof rather than adding an unproved Fourier/Parseval citation. Either include the Poisson-kernel distribution argument in full or retain GREEN-KERNEL as an explicit assumption; do not call the kernel a consequence of finite matrix algebra.
5. B12’s dependency string and final ledger must not call unwritten modules F7–F9. Use the actual local labels when the register is inserted.

A final premise-relevant notation guard: use $\gamma(t)$ for scalar damping and reserve $\Gamma(s)$ for the special function in THERMAL; likewise do not infer shared assumptions from the repeated letters $S$ (action, entropy, offset factor) or $B$ (source, cut block, regional block). These are local objects, not premises to be merged.

## 6. Compression that would break rigour

Do not delete or globalize away any of the following:

- the analytic logarithm branch and fixed-contour admissibility (invertibility alone is insufficient);
- positive **self-adjointness** for the positive source response (positive eigenvalues of a nonnormal matrix are insufficient);
- strict $0<C<I$, orthogonality of $P$, the real equality coefficient, and the same-reference condition in the offset/entropy results;
- nonnegative scalar damping and unit initial norm in the population bound;
- constant-sectional, rather than merely constant-scalar, curvature in the $1,4,6$ spectrum check;
- UNIVERSAL-CUTOFF for universal $a_0$, ORBIT for $v^4$, and the asymptotic qualifier for the full thermal response;
- the projector-derivative term in the selected second source derivative;
- the unhalved two-form contraction and the full eleven-dimensional trace in COV-ACTION;
- finite/infinite-chain domain and convergence qualifications;
- DATA raw inputs when presenting decimals as reproducible computations.

The safe compression is therefore structural: one model register, one proof of each elementary ingredient, terse local hypotheses, and a strict three-way status label — **proved exactly**, **stipulated input**, or **numerical corroboration**.