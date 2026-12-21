# Edition 8 — what it is, what it changes, and where each change comes from

**Files.** `Gravity_Paper_Edition_8.pdf` (36 pp), `Gravity_Paper_Edition_8.html`, the source `e8.md`, the builder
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

## 3. Theorem 13 — the hypothesis its trace needs

Edition 7 states "finite contour continuation" with no finite-dimensional hypothesis (its proof uses the factor
$n$). Edition 8 reads: "Let $H(t)\in M_n(\mathbb C)$ (finite-dimensional; in infinite dimension assume in addition
that the enclosed spectral projection has finite rank, so that the trace in $L_f$ exists)." This is the G16 flag.

## 4. Appendix C — the "licenses" wording withdrawn

The Zenodo description of 22959910 (and 22088625) still says the object "licenses two recent programmes". No
deposited PDF contains that sentence; the full-contour identity is exact but a proper contour on the
constant-curvature spectrum keeps only $|S|/3$ of the linear Einstein term. Edition 8 says so in Appendix C.

## 5. Appendix D — the nine results that lived only in the 62-page deposit, recorded

Restated with their numbers (and the one caveat: the PLATEAU-02 pass tests only volume fraction and count slope;
the printed $F$ and $S$ slopes 2.129 and 2.199 are not in its test): the falsifiable test (§9.3), the two horizon
lapses, Newton from the ledger kernel ($4\pi rG(r)=1.001$ at $r=8$; $4\pi rG(r)\to1$ in the continuum; Yukawa masses 0.238/0.716, 2D $-0.1600$), count-volume
/ trace-log-area (slopes 2.000 and 3.019; Widom linearity 0.71%/0.20%), Lemma 11, Lemma 18/Cor 19, Prop 20's
inertia measurement ((48,0,49), (29,31,0), (58,0,2)), the rotation experiment (slope 1.000 against 1.00±0.15, wall
absent), the instrumentation numbers ($W\le1.14\times10^{-7}$ against 1.37×10⁻⁷ floor; $|\det g|\le8.88\times10^{-16}$).

## 6. References added

[27] the neutrino paper, Zenodo 24210039 (v10); [28] the Lean development `neutrinos-leave-lean` (87 theorems,
commit 9cd71fa, 13 Nov 2026).

---

## What Edition 8 is *not*

Not a re-derivation of gravity, not a claim about $G$, $a_0$ or $\Lambda$, and not a horizon identification.
Nothing in Editions 1–7 is rewritten; the changes are listed in Appendix C of the paper itself.
