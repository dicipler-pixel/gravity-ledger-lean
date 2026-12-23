# Direction F — neutrino-cut written-proof audit

## Verdict

**Changes requested: two independent one-token source repairs.** The core cut, link, forward norm-loss, speed-limit, equality and saturation arguments are correct in the audited scope. Example 8.19 nevertheless contains a real defective displayed solution in **both** zero-citation versions, and the expanded Part 0 summary contains an undefined lowercase damping symbol. Neither defect requires changing a theorem statement or any downstream scalar value.

- **Both versions:** replace $Qu$ by $QHu$ in Example 8.19. As printed, $Qu=0$ and the displayed path does not solve the stated Hamiltonian evolution. The corrected path does, and the claimed counterexample values survive.
- **Expanded only:** replace $\gamma$ by $\Gamma$ in the Part 0 norm-loss summary.
- **Current E8:** Propositions 34–36 agree with the valid core arguments and contain neither typo. E8 is less explicit about signed $k$ and infinite-chain hypotheses; the zero-citation body handles those points better.

The expanded and simplified **Part V bodies are byte-identical after their common heading**. Thus simplification removes no Part V proof, definition, counterexample, premise or equation. The expanded version alone has the additional Part 0 summary typo.

## Frozen inputs and exact locations

| Input | SHA-256 | Audited neutrino material |
|---|---|---|
| Expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` | Part 0 lines 424–475; Part V lines 3255–3727 |
| Simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` | Part V lines 2768–3240 |
| Expanded PDF | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` | relevant text extraction on pp. 14, 73–80 |
| Simplified PDF | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` | relevant text extraction on pp. 61–68 |
| Current E8 | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` | section 23, Propositions 34–36 at lines 1114, 1124, 1135 |

Actual statement pages are: expanded Theorem 8.3 p. 73, Lemma 8.6 p. 74, Theorem 8.9 p. 75, Theorem 8.13 p. 77, Propositions 8.14–8.15 p. 78, Examples 8.16–8.19 p. 79; simplified pp. 61, 62, 63, 65, 66 and 67 respectively. These are page-separated `pdftotext -layout` checks, **not** a full visual/layout review. See `evidence/source-pdf-locations.out`.

## Finding F1 — Example 8.19 displays the wrong vector (both versions)

**Locations.** Expanded Markdown line 3695 / PDF p. 79; simplified Markdown line 3208 / PDF p. 67; generator input `D8-neutrino-cut-paper_part.md` line 441.

The example takes
$$
u=(1,0)^T,\qquad H=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
P=|u\rangle\langle u|,\qquad \Gamma=0,\qquad v(0)=2u.
$$
It prints
$$
v_{\rm printed}(t)=2\cos t\,u-2i\sin t\,Qu.
$$
But $Qu=0$, so this is only $v_{\rm printed}(t)=(2\cos t,0)^T$. Direct substitution into the required equation $\dot v=-iHv$ gives
$$
\dot v_{\rm printed}+iHv_{\rm printed}
=(-2\sin t,\;2i\cos t)^T,
\qquad
\|\dot v_{\rm printed}+iHv_{\rm printed}\|^2=4.
$$
The printed path also has $N=4\cos^2t$, although evolution under this Hermitian $H$ with $\Gamma=0$ preserves the initial $N=4$. It therefore cannot be the claimed solution.

**Minimal repair.** Since $QHu=(0,1)^T$ when $\omega=1$, change only `Q u` to `QHu`:
$$
v(t)=2\cos t\,u-2i\sin t\,QHu
=(2\cos t,\,-2i\sin t)^T.
$$
Now $\dot v+iHv=0$, $v(0)=2u$, $N=4$, $E_B=1$ and $A=4\cos^2t$. At $t=\pi/4$,
$$
A=2,\qquad \dot A=-4,\qquad \dot A^2=16,\qquad
4E_BA(1-A)=-8,
$$
so the intended counterexample is fully restored. The scalar values printed in the frozen text were already correct; the defective vector formula is what must change. Until then, the ledger phrase “all removed-hypothesis counterexamples” is not literally justified by the displayed example.

The old D8 checker does not test this displayed vector against the ODE; its passing output therefore does not cover F1. My independent script deliberately retains the failing control and verifies the repair exactly.

## Finding F2 — lowercase $\gamma$ in the expanded front summary

**Locations.** Expanded Markdown line 465 / PDF p. 14; generator input `D1-paper-skeleton-paper_part.md` line 451. The simplified build omits this duplicate proof summary and is unaffected.

The assumptions name a scalar $\Gamma(t)$, and body equation (8.5) correctly uses $\Gamma$, but the summary prints
$$
\dot N=-2\gamma\|Qv\|^2\le0.
$$
No local $\gamma$ is defined. Replace $\gamma$ by $\Gamma(t)$, or minimally by $\Gamma$ to match the body notation. The candidate patch uses $\Gamma$, a case-only one-token correction.

## Theorem-by-theorem audit

### Definitions 8.1–8.2 and Lemmas 8.1–8.2

The finite-rank trace and Frobenius conventions are sufficient for the later rank-at-most-two commutators. For $B=|w\rangle\langle u|$ with $\|u\|=1$, the claimed products $BB^\dagger=|w\rangle\langle w|$ and $B^\dagger B=\|w\|^2P$ are correct, as is $\operatorname{Tr}|x\rangle\langle y|=\langle y|x\rangle$. The inner-product proof subtracts the orthogonal projection of $x$ onto $y$ and obtains both Cauchy–Schwarz and the stated nonzero-$y$ equality case. No hidden saturation hypothesis is imported.

### Theorem 8.3 and Remark 8.4 — all cut-weight forms

With $w=QHu$ and $h=\langle u|H|u\rangle$, the proof correctly obtains $B=|w\rangle\langle u|$, $PHQ=B^\dagger$ and
$$
C=[H,P]=B-B^\dagger,\qquad C^2=-BB^\dagger-B^\dagger B.
$$
Consequently $\operatorname{Tr}C^2=-2E_B$, $\|C\|_F^2=2E_B$, $q(C)=-E_B$ and $q(-iC)=E_B$. Self-adjointness gives $\|Hu\|^2=h^2+\|w\|^2$, hence the variance identity. The block orientation is consistent throughout. The finite arbitrary-rank subidentity follows from the same block calculation and does not overclaim the rank-one residual or scalar variance forms.

An exact symbolic general $2\times2$ Hermitian check made all seven expressions equal $a^2+b^2$. A separate fresh 72-case complex Hermitian sample, dimensions $2$ through $7$, had maximum discrepancy $1.598721\times10^{-14}$ (tolerance $10^{-10}$).

### Lemma 8.6 and Corollary 8.7 — angular coefficients and signed $k$

The normalization $dx/2$ yields $\frac12\int x^2=1/3$ and $\frac12\int x^4=1/5$. The displayed orthogonality, norms and two polynomial recurrences are correct. Thus $c_0^2=1/3$ and $c_1^2=4/15$ exactly. The zero-citation corollary correctly states
$$
\sqrt{E_B}=|k|/\sqrt3
$$
for real $k$, and only removes the absolute value after explicitly adding $k\ge0$. This is more precise than E8 line 1120, whose $k/\sqrt3$ display relies on the conventional nonnegative-wavenumber reading. The physical sound-speed and measured-wavenumber interpretations are correctly left as model calibration.

### Theorem 8.9 and Corollaries 8.10–8.11 — link sum and rates

The bounded-operator hypotheses make $L$ and its commutator well-defined on the infinite chain; the entrywise extended Frobenius reading handles infinite energy. The algebra is
$$
[L,L^\dagger]=2[\mathcal A,D],\qquad
[\mathcal A,D]_{mn}=\mathcal A_{mn}(D_n-D_m).
$$
The upper and lower entries on link $\ell$ are $-ia_\ell\Delta_\ell$ and $+ia_\ell\Delta_\ell$. Each link therefore contributes $2a_\ell^2\Delta_\ell^2$, and the factor $1/8$ gives exactly the printed sum. Purely imaginary diagonal entries cancel. Only link 0 contributes in the one-rate profile and links 0,1 in the two-rate profile, yielding the printed $1/3$ and $4/15$ terms without an infinite-support convergence issue.

An exact four-state symbolic check with arbitrary links, real damping and imaginary diagonal passed. A fresh 70-case finite random sample had maximum error $1.421085\times10^{-14}$ (tolerance $10^{-10}$). The infinite identity was audited by the written finite-partial-sum argument, not claimed as numerically tested on an infinite chain. E8 Proposition 35 has the same formula but is less explicit about boundedness and the extended-valued reading; the zero-citation statement is the more careful version.

### Definition 8.12 and Theorem 8.13 — forward norm loss and speed limit

Every sign and factor in (8.1)–(8.5) checks out. In particular, with $z=\langle Pv|H|v\rangle$,
$$
\dot A=2\operatorname{Re}(-iz)=2\operatorname{Im}z,
$$
and the real kept-diagonal term leaves
$$
z_{\rm cross}=\overline\alpha\,\langle QHu|Qv\rangle.
$$
Cauchy–Schwarz gives the stronger bound $4E_BA(N-A)$. Independently,
$$
\dot N=-2\Gamma\|Qv\|^2\le0,
\qquad N(t)=1-2\int_0^t\Gamma(s)\|Qv(s)\|^2ds\le1.
$$
Thus $N-A\le1-A$ and the final bound follows. This correctly uses **forward** time and the initial unit norm; it does not assume instantaneous normalization. The damping must be scalar (or satisfy the separately stated block-operator conditions), because a general positive $\Gamma$ can contribute directly to $\dot A$.

Three fresh deterministic RK4 trajectories, including zero, smooth positive and piecewise positive scalar rates, were sampled at 6,003 times. Against tolerance $2\times10^{-8}$, both bound excesses were zero to printed precision, maximum $N-1$ excess was $2.220\times10^{-15}$, $A$-range excess was zero, and the derivative-identity error was zero. These are checks, not substitutes for the proof.

### Propositions 8.14–8.15 — equality and saturation

The degenerate cases $E_B=0$, $A=0$ and $A=1$ are handled correctly. For $E_B>0$ and $0<A<1$, final equality requires and is implied by
$$
N=1,\qquad Qv=\lambda QHu,\qquad
\operatorname{Re}(\overline\alpha\lambda)=0,\qquad
|\lambda|^2E_B=1-A.
$$
These are exactly saturation of the norm-loss step, Cauchy–Schwarz, the imaginary-part estimate and the norm identity, respectively. As an independent sufficiency construction, for any nonzero $\alpha$ with $A=|\alpha|^2\in(0,1)$ choose
$$
\lambda=i\alpha\sqrt{\frac{1-A}{E_BA}}.
$$
Then $\overline\alpha\lambda$ is purely imaginary, $|\lambda|^2E_B=1-A$ and $v=\alpha u+\lambda QHu$ has $N=1$. A complex numerical instance saturated the bound to $2.220\times10^{-16}$.

The two-level family $v=(\cos\omega t,-i\sin\omega t)^T$ gives $A=\cos^2\omega t$ and exact equality at every time, including degenerate times. The symbolic residual of the saturation identity was exactly zero.

### Examples 8.16–8.18 — hypothesis boundaries

- **8.16:** $\Gamma Qv(0)=v(0)$, so $\dot v(0)=-v(0)$. The exact values $E_B=0$, $\dot A(0)=-1$, $\dot N(0)=-2$ refute the proposed $1\le0$ even with positive $\Gamma$. The separate extension under $P\Gamma Q=0$ and nonnegative real discarded-block form is valid.
- **8.17:** for the non-self-adjoint triangular $H$, the seven displayed quantities are exactly $4,0,2,0,0,0,0$. This correctly shows that positive eigenvalues and triangular form do not repair the identity chain.
- **8.18:** $(M-\frac12I)^2=-\frac34I$ is exact. At $t=2\pi/\sqrt3$, the exponential is $-e^{\pi/\sqrt3}I$, so $A=e^{2\pi/\sqrt3}>1$, $Qv=0$, $\dot A=0$ and the final right side is negative. The counterexample is valid.
- **8.19:** F1 above is the sole failed displayed derivation found in this theorem-by-theorem audit; the one-token repair is independently verified.

### Premises and physical scope

The local ledger accurately distinguishes proved operator algebra from the stipulated chain identification $a_\ell=kc_\ell$, scalar damping law and physical meanings of $k,c_s,\kappa_i$. The section does not claim to derive neutrino transport, a continuum limit, numerical collapse values, a pole threshold or any gravitational result. No additional physical premise is needed for the finite proofs above.

## Comparison with repaired E8

| Zero-citation result | E8 counterpart | Comparison |
|---|---|---|
| Theorem 8.3 / Remark 8.4 | Proposition 34, line 1114 | Same cut identities and signs; zero version supplies more elementary trace detail and arbitrary-rank scope. |
| Lemma 8.6 / Corollary 8.7 | section 23.1, lines 1112–1120 | Same $1/3$ value; zero version proves $4/15$ internally and explicitly handles real signed $k$. |
| Theorem 8.9 / Corollaries 8.10–8.11 | Proposition 35, line 1124 | Same formulas; zero version states bounded and extended-valued infinite-chain hypotheses more carefully. |
| Theorem 8.13 | Proposition 36, line 1135 | Same final bound and forward norm-loss argument; zero version also states the stronger $N-A$ bound. |
| Propositions 8.14–8.15 | no equally detailed written counterpart in section 23 | Additional correct equality analysis and exact saturation family in the zero-citation body. |
| Examples 8.16–8.19 | absent as a written set in section 23 | Useful added hypothesis delimitation, but Example 8.19 needs F1. |

For this narrow purpose, the simplified zero-citation version has the same full Part V proof content as the expanded version and one fewer front-summary typo. This is not a global recommendation or promotion of an optional artifact. E8 remains free of F1/F2 but is less self-contained and less explicit in the two scope points noted above.

## Candidate patch and validation

`candidate-patches/part-v-minimal-source-fixes.patch` changes only the two generator inputs:

1. `D8-neutrino-cut-paper_part.md`: `Q u` $\to$ `QHu`;
2. `D1-paper-skeleton-paper_part.md`: `\gamma` $\to$ `\Gamma`.

The patch passed dry-run and actual application in a private source copy (`evidence/candidate-patch-validation.out`). Both generator modes then built twice deterministically in an isolated private tree. Patched outputs differed from the frozen outputs **only** in the intended one replacement for simplified and two for expanded (`evidence/candidate-build-validation.out`). Predicted post-patch Markdown hashes are:

- simplified `b35309b21aa116122e9dcaed7963886b0573781dbb58b01779283e99378bde7a`;
- expanded `978841c1a9f515dfe0d4fd2f78bf99dcdd5d4d9e40ccd6a0233e47c29fb4774b`.

These are **candidate**, not current, identities. No central source, frozen output, PDF, manifest, Git state or other member file was changed. Patched PDFs were not built; after any coordinator integration, both PDFs and the ordinary gates still need regeneration and review.

## Reproduction and retained failures

Run from this member directory:

```bash
python3 scripts/audit_part_v.py 2>&1 | tee checks.out
```

Final result: **21 passed, 1 intentional expected failure, 0 unexpected failures**. The expected failure is precisely the printed Example 8.19 ODE test. Frozen targets and tolerances are printed in `checks.out`. NumPy was 2.5.3 and SymPy 1.14.0 under Python 3.12.14. A second complete run exited 0 and compared byte-for-byte equal to `checks.out`; see `evidence/reproduction.out` and `evidence/checks-rerun.out`.

The first development run had one unexpected failure caused by my checker using a plain SymPy dot product instead of the Hermitian residual norm. That log is retained verbatim as `evidence/checks-development-fail-01.out`; I corrected the checker and reran it rather than hiding the failure. No original-author scientific script or old verification script was executed.

## Limits of this audit

- Scope is the neutrino-cut body, its expanded Part 0 summary, premises and E8 section 23 counterparts; no claim is made about other Parts.
- No Lean coverage or axiom claim is made here; Direction J owns formal coverage.
- No original S8/D8/final-audit suite was rerun; Direction K owns that reproduction. The numerical checks here are newly written and independent.
- Only relevant PDF text extraction and page identity were checked. Full rendered-page visual/layout review belongs to Directions M/N and was not performed here.
- Infinite-chain validity rests on the audited bounded/extended-sum proof, not numerical simulation. Physical transport and observational claims were neither derived nor tested.
