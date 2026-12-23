# Edition 8 — what it is, what it changes, and where each change comes from

**Files.** `Gravity_Paper_Edition_8.pdf` (43 pp), `Gravity_Paper_Edition_8.html`, the source `e8.md`, the builder
`build_edition8.py` (it regenerates `e8.md` from the Edition 7 export), the bridge check `check_bridge.py` /
`check_bridge.out`, and the figures `fig1.png`, `fig2.png` (carried from Edition 7).

**Base.** Edition 7 (4 October 2026, 32 pp, Drive) — the newest pre-existing manuscript (Edition 8 is the newer one,
written here). Edition 6 (22959910) is the last deposit; Edition 7 was never deposited (see `ZENODO-CHECK.md`).

**Why an Edition 8 at all.** Edition 7 is a rewrite that dropped the 62-page deposit's empirical sections and
carries four things the audit found wanting (§8's exponent claim, Theorem 13's missing hypothesis, a "licenses"
sentence that lives only in the Zenodo description, and — the user's question — no use of the neutrino paper).
Edition 8 is Edition 7 with those four addressed and one section added. Edition 7's text is otherwise untouched.

---

## 1. New §23 — the neutrino cut, and the coupling weight in a physical model

This is the joint read the request asked for: *the gravity paper looked at together with the black-hole neutrino
paper, whose codes might help.* What the neutrino paper actually supplies is a **physical instance of the object
Edition 7 already names**.

### The dictionary (each row checked)

| this paper (Proposition 33, §22.3) | the neutrino instance (24210039 v10) |
|---|---|
| $H=H^\dagger$ on $\mathbb C^n$ | $H=k\mu$ on the Legendre chain $\ell=0,1,2,\dots$ |
| a kept spectral projector $P$ | $P=\lvert0\rangle\langle0\rvert$, the isotropic moment |
| the off-diagonal block $B=QHP$ | the density–flux link, weight $kc_0$ |
| $E_B=\operatorname{Tr}BB^\dagger=\tfrac12\|[H,P]\|_F^2$ | $k^2/3=c_s^2k^2$ |
| $q([H,P])=-E_B$, $q(-i[H,P])=+E_B$ | the two tangent signs |
| $\tfrac18\|[L,L^*]\|_F^2$ (connection energy) | $\kappa^2k^2/3$ (one link) or $\frac{k^2\kappa_1^2}{3}+\frac{4k^2}{15}(\kappa_2-\kappa_1)^2$ (two) |
| the ledger | the hidden angular moments; no closure on density, flux, stress carries them |
| the wall $\det g=0$ | **absent**: at the onset $\kappa_c=2k/\pi$ the kept-sector pole reaches the branch cut; not a $\det g$ wall |

### The three propositions added

- **Proposition 34 (the weight across a cut) [T].** For $H=H^\dagger$ and rank-one $P=|u\rangle\langle u|$,
  $Q=I-P$, $B=QHP$:
  $$E_B:=\|PHQ\|_F^2=\|QHu\|^2=\tfrac12\|[H,P]\|_F^2=\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).$$
  For $H=k\mu$, $P=|0\rangle\langle0|$: $E_B=k^2/3$, $\sqrt{E_B}=k/\sqrt3=c_sk$.
- **Proposition 35 (the link sum) [T].** For $L=A+D$ with $A$ anti-Hermitian tridiagonal and $D$ diagonal,
  $\tfrac18\|[L,L^*]\|_F^2=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2$; one rate gives $\kappa^2k^2/3$, two rates give
  $k^2\kappa_1^2/3+\tfrac{4k^2}{15}(\kappa_2-\kappa_1)^2$.
- **Proposition 36 (speed limit of the kept population) [T].** For $\dot v=-(iH+\Gamma(t)Q)v$, $\Gamma\ge0$,
  $\|v(0)\|=1$, $A=|\langle u|v\rangle|^2$: $\dot A^2\le4E_B A(1-A)$.

### The numerical check, run for this edition

`check_bridge.py` (exit 0; output in `check_bridge.out`):

- exact chain values at $L=200$, $k=1.3$: $E_B=0.563333333333334$ against $k^2/3=0.563333333333333$;
  $\tfrac12\|[H,P]\|_F^2$ and $\operatorname{Var}_{|0\rangle}(H)$ the same to machine precision;
- one rate: $\tfrac18\|[L,L^*]\|_F^2=0.276033333333333$, $\kappa^2k^2/3$ the same; two rates: $0.348140000000000$
  against the closed form;
- speed limit on integrated trajectories: the ratio reaches **1.000000** (tight at early times); on 200 random
  Hermitian $6\times6$ generators the maximum is $0.638720\le1$.

### What does **not** come across

The neutrino model is not a wall model, gives no field equation, no $G$, no $a_0$, no $\Lambda$, no horizon. $E_B$
is not a gravitational coupling: it is the same algebraic object §22.3 exhibits for any Hermitian $H$ and rank-one
$P$. (This is also what the neutrino paper says about itself: "Lean checks the finite moment model and the verdict
arithmetic; it does not check McCormick's code, the collapse runs …".)

---

## 2. §8.1 — the repaired exponent measurement, restored

Edition 7 says the deposit's `CLOCK-EXPONENT-01`/`CLOCK-WALL-01` "measure the stated model behavior" and that
they "do not make $\sqrt{|g(v,v)|}$ a physical clock". The audit showed the gate was circular: `lam = abs(w[0])`
and `ds = sqrt(abs(w[0]))` are one number and its square root, so `1.9868/2=0.99340` and `1.0308/2=0.51540`
exactly, and `2, 1` was a literal. The repair (`results/clock-repair/independent_exponent.py`) measures the
integrated arc length $L(d)$ and passes at a stated 1% tolerance:

| case | $n$ | $L(d)$ exponent | predicted $1+n/2$ | deviation |
|---|---:|---:|---:|---:|
| Hermitian (touching) | 1.9868 | 1.9956 | 1.9934 | 0.110% |
| non-Hermitian (crossing) | 1.0308 | 1.5093 | 1.5154 | 0.401% |

The script also prints the along-path $g_{tt}$ exponent ($-0.0153$, $+0.0111$): the kernel at the wall is **not**
along the approach — the configuration of the 62-page deposit's open problem 5 occurring in the gate's own model.
Limits kept: $n$ is still read from the same metric's degeneracy, so this is not an independent determination of $n$.

## 3. Theorem 13 — the selected trace its infinite extension needs

The initial 17 December wording said that a finite-rank selected projection made the trace in the full-resolvent
definition of $L_f$ exist. That is false. On $\ell^2$, $H=\operatorname{diag}(0,2,2,\ldots)$ with the
unit-circle contour has a rank-one selected projection, but
$R(z)=\operatorname{diag}(z^{-1},(z-2)^{-1},(z-2)^{-1},\ldots)$ is not trace class for any contour point.
Even the full-resolvent $L_1$ is therefore undefined.

The 22 December repair keeps the finite-matrix full-trace theorem and defines the infinite-dimensional record by
the selected trace of $PR(z)$. It states bounded-operator/operator-norm hypotheses, requires $f$ holomorphic on a
neighborhood of the contour and its interior, and proves a rank-$k$ trace-norm estimate that accounts for both the
moving resolvent and the moving projection. The selected record in the example has $\operatorname{Tr}(PR(z))=z^{-1}$
and count one. No infinite-dimensional regularization or full-resolvent trace-class assumption is introduced.

## 4. Appendix C — the "licenses" wording withdrawn

The Zenodo description of 22959910 (and 22088625) still says the object "licenses two recent programmes". No
deposited PDF contains that sentence; the full-contour identity is exact but a proper contour on the
constant-curvature spectrum keeps only $|S|/3$ of the linear Einstein term. Edition 8 says so in Appendix C.

## 5. Appendix D — a curated eleven-item recovery index

The nine original headlines remain, subject to their prior qualifications. Item 1 is now explicitly historical and
model-specific: Hermiticity and gain–loss do not impose universal orders $(2,1)$ and $(1,1/2)$. The quartic PSD
example has orders $(4,2)$, odd and flat zeros are allowed outside the minimal model, and the “only externally
testable prediction” claim is withdrawn. The related §8.1 display now uses the absolute soft eigenvalue and includes
its leading constant; no table value changes.

Two omitted numbered results are restored with their source labels rather than as new Edition 8 declarations:

- **Item 10, D3 Proposition 9:** the opposite-parity probe-selection rule, its rank-at-most-one conclusion and the
  mandatory rank pre-check. Parity alone gives neither a sign nor positive definiteness. The historical G5 numbers
  remain identified as historical, while a fresh dense-eigensystem check reproduces suppression above $10^5$ with
  implementation-sensitive parity floors; the claimed “same width” control is withdrawn because the code uses widths 0.4 and 0.3.
- **Item 11, D3 Proposition 17:** the cited curl/eta and elliptic Agmon-angle frameworks, refined eta normalization,
  restricted-angle determinant factorisation and topological-sign hypotheses. These are `[C]`, not new Lean or
  numerical results, and Theorem 13's selected finite-rank trace does not construct their regularisation.

The list is a curated recovery index, **not an exhaustive D3 census**. Historical numerical grades are not presented
as fresh reproductions.

## 6. References added

[27] the neutrino paper, Zenodo 24210039 (v10); [28] the Lean development `neutrinos-leave-lean` (87 theorems,
commit 9cd71fa, 13 Nov 2026). The 22 December restoration appends [29] Capoferri–Vassiliev, [30]
Braverman–Kappeler/Gilkey and [31] Abanov–Braverman, the original D3 references [24]–[26]. The remapping is
necessary because Edition 8 [24]–[26] already denote Bianconi and the two cluster papers.

---

## What Edition 8 is *not*

Not a re-derivation of gravity, not a claim about $G$, $a_0$ or $\Lambda$, and not a horizon identification.
Nothing in Editions 1–7 is rewritten; the changes are listed in Appendix C of the paper itself.

---

## 7. Major-fix verification — 22 December 2026

The independent m14 regression remains 111/111 main checks, 18/18 exponent checks and 23/24 fixed-base checks
(152/153 overall), with the documented alternative-method F05 mismatch retained. New independent witnesses cover
full-resolvent divergence versus the selected identity, finite-order counterexamples, parity and finite branch
algebra; at that major-fix stage they had not reproduced the historical Pöschl–Teller gate or elliptic eta theorems. The later open-parts reproduction is itemized below.

The exact original `Gravity.lean` and `GravityOverlap.lean`, the two Proposition 19 declarations and a new explicit
finite selected-resolvent regression compiled with installed Lean 4.35.0. All 32 inherited/Proposition-19 axiom
reports use only `propext`, `Classical.choice` and `Quot.sound`; targeted `leanchecker` runs and the false controls
behave as recorded in `E8-ERRATA.md`. The new regression is not Theorem 13 and proves nothing about an infinite
operator. The pinned Lean 4.33.0 workflow was not rerun locally, and a full `leanchecker Paper` process was killed
(exit 137), so only the targeted checker passes are claimed.

The generator reproduces `e8.md` byte-for-byte. The standard HTML/PDF recipes build successfully; all 45
internal HTML links resolve, no MathML conversion fallback remains, and the PDF is 43 pages. Final artifact hashes
and the 153-item logs are listed in `E8-ERRATA.md` and the unified repair report.

## 8. Open-parts closeout — all 17 confirmed minors and four suspected issues

A 16-direction Kimi K3.1 Pro swarm, followed by independent coordinator reruns, addressed every remaining ledger row.
The manuscript and generator carry matching repairs for M12-01, M1, L-01, I-M9-01, I-M9-02, I-01, I-02/M2-I2,
I-04/I-M10-01, I-07, I5, I6, I7, I10, M6-01/N1, M2-I1, N2 and N3. Proposition 36 is forward-time; Proposition 4
requires $m
e n$; constant sectional curvature is explicit; clock/shift uses the irreducible $d	imes d$ pair;
Proposition 30 transports its logarithm branch; historical inertia causation is narrowed; the nineteen wall-bearing
instances are identified; governing sources and October/November/December evidence are dated; VOTKP [10] is the
identified thin-film source; and every bibliography entry has a real callout.

The four suspected rows are resolved without overstating the evidence: scalar nonnegative finite-order zeros are
distinguished from arbitrary matrix entries (I-06); Theorem 26 invertibility is imported only for the derivative
clause (I-M10-02); the October 29-chain/60-record/119-file map reconciles to 43 December latest records as
$29+14$, with eight changed and 21 unchanged latest records (I8); and the private corpus is distinguished from
the nine-entry Edition 8 supplement without claiming a missing private manifest (I9).

**Formal closeout.** R4 and R37 now have statement-level Lean proofs at their repaired scopes, joining R8/R9/R21:
**5/38** results. `GravityRoundTrip.lean` proves the off-diagonal round trip with $m
e n$; `R37.lean` and
`R37Sharp.lean` prove the forward kept-population speed limit, its Frobenius normalization and exact sharpness. The
six-module R13 package proves 41 component/helper/control declarations, but not closed-contour Cauchy idempotence,
full $C^r$/analytic inheritance, full-trace equivalence or infinite-dimensional continuation. The integrated
production verifier audits **38 named theorem declarations** with standard-only axioms and four false-control
rejections; the fuller R4/R37/R13 audits remain separate. Local Lean 4.35.0 is used, not a local reproduction of
the pinned 4.33.0 workflow.

**Numerical closeout.** The seeded probe/draw protocol, targeted orientation and 60-digit cubic control are fresh;
the October source/probe runtime protocol remains unavailable and its decimals remain quoted history. Both FD
spreads are retained, and a non-subtractive Taylor check confirms $O(h^2)$ behavior. Appendix D adds 238/248 frozen
comparators, including 149/149 Newton/area and 23/23 inertia checks, plus 2/2 printed-rounding controls. Exact
conditioning-floor digits remain implementation-sensitive. External-neutrino arithmetic adds 71/71 main and 28/28
independent decimal checks. The original principal inventory remains **152/153**, with F05 retained; new witnesses
are not used to rewrite that denominator.

**Still open.** The roughly-120-point extended rotation search lacks a complete printed grid. Raw GR trajectories,
restart arrays and the 0.87 census are unrerun. The separate 87-theorem repository is not built. R13 and R22 remain
unformalized at statement level, and 33/38 results lack statement-level Lean proofs. Conditional gravitational
models and citations do not inherit theorem-local certificates. No blanket error-free or Palomar-grade claim is made.

## 9. Comparative-synthesis follow-up — 22 December 2026

The independent 16-direction comparison preserves E8 as the authoritative citation-bearing edition. Its one
E8-source wording repair is `two relevant Lean modules` to `two inherited Lean modules`, applied identically
to the live Markdown and generator. The optional zero-citation artifacts remain local study versions and are
not promoted over this edition. The old unified review's three stale “three formal results” narratives are
corrected to five; R13 remains partial and 33/38 results remain without statement-level Lean proofs.
