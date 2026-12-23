# Direction E — Part III, regional identities, entropy, and offset speed limit

## Verdict

**One new local REQUIRED rigour issue in two arc-length locations, one expanded exponent-domain omission independently confirmed, and two expanded-only content reductions confirmed.** Corollary 4.4.1 integrates a function that its stated hypotheses do not require to be measurable or integrable; expanded Part 0 Theorem 6.3 has the same gap and also omits $n>0$. The displayed asymptotics are correct once these domain clauses are added. Minimal source candidates are supplied and validated. These are not fatal defects in the main regional, offset, saturation, or entropy results.

The detailed Part III and offset/entropy Part IV bodies are **byte-identical** in expanded and simplified. The corollary's rigour patch is therefore needed in both, while the summary's combined $n>0$/integrability patch is expanded-only. Related expanded Part 0 material additionally proves the full relative-entropy equality case and explicitly states repeated-direct-sum additivity. Simplified does not retain those two results in full, although neither is needed by a downstream proof. It is therefore not a strictly duplicate-only reduction. Apart from these disclosed qualifications, the assigned written derivations are sustained; no hidden physical identification or E8 mismatch was found. This is not a blanket verdict on the rest of the manuscripts.

## 1. Frozen inputs and exact scope

Verified source identities:

| Input | SHA-256 |
|---|---|
| Expanded Markdown | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| Simplified Markdown | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| Current E8 Markdown | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |
| Expanded PDF, 103 pp. | `8e83e9bc86ce15fe761169eb3cac1e03e4f702c4da8104b63ae48faae27c5908` |
| Simplified PDF, 91 pp. | `fac077a1b017d285e493c7e7610fba37158ec67d62a61a8cd8806549dcf64c50` |
| Current E8 PDF, 43 pp. | `7b469062da560fd0312ed2ea047459a1f883faaca0bcbb9fb4c8aebb78133e30` |

The extraction from the Part III heading through the text immediately before Part V has SHA-256 `ad92e94f4eaec08e27cb522938a1afccb7cb7afd694f4b1f677f01a502fb13af` in both zero-citation versions.

| Material | Expanded Markdown | Simplified Markdown | Expanded PDF | Simplified PDF |
|---|---:|---:|---:|---:|
| Complete assigned extract | 2246–3254 | 1759–2767 | 51–71 | 39–59 |
| Part III, §§4.1–4.3 | 2250–2417 | 1763–1930 | 51–54 | 39–42 |
| Part III, §4.4, finite order/lapse | 2418–2466 | 1931–1979 | 55 | 43 |
| Part III, §4.5, raw records | 2467–2503 | 1980–2016 | 56 | 44 |
| Part III, §§4.6–4.9, regional records | 2504–2751 | 2017–2264 | 57–61 | 45–49 |
| Offset part, definitions and lemmas | 2752–2874 | 2265–2387 | 62–63 | 50–51 |
| Offset bound, defect, saturation | 2875–3078 | 2388–2591 | 64–67 | 52–55 |
| Relative entropy and no-go | 3079–3218 | 2592–2731 | 67–70 | 55–58 |
| Premises and scope | 3219–3254 | 2732–2767 | 70–71 | 58–59 |

The line mapping is exactly `expanded line = simplified line + 487` throughout the extract. PDF page references were independently obtained with `pdftotext -layout`, form-feed page splitting, and whitespace-normalized exact anchors; see `pages.tsv`, `map_pages.py`, and `run_page_mapping.sh`. These are text-structural checks, not a visual-layout verdict.

### 1.1 Related expanded Part 0 content not retained in simplified

The byte-identity statement above is deliberately restricted to the detailed bodies. Direct inspection of related front matter confirms two reductions, also independently mapped in Direction B's `.ultramath/smxz9bl8j/m4/REPORT.md`:

1. **Relative-entropy equality case.** Expanded Part 0 Theorem 7.4, lines 406–411/PDF p. 13, proves $D(\rho\Vert\sigma)=0\iff\rho=\sigma$. The shared detailed Theorem 3 (expanded lines 3089–3123/PDF p. 68; simplified 2602–2636/PDF p. 56) states only nonnegativity and $D(\rho\Vert\rho)=0$. The expanded proof is correct: equality in (17) makes every nonnegative summand zero, so $w_{ia}>0$ implies $p_i=s_a$ by Lemma 3. Hence $\sigma u_i=p_iu_i=\rho u_i$ for a basis $\{u_i\}$, proving $\sigma=\rho$. This is a substantive content loss in simplified, but Theorems 4–5 need only positivity and stationarity, so the no-go is unaffected. Direction B supplies `candidate-relative-entropy-equality.patch`.
2. **Repeated-direct-sum identities.** Expanded Lemma 0.3, lines 108–112/PDF p. 5, gives $N_m=mN$ and $Z_m=mZ$. Shared Theorem 4.5 displays only $H\oplus I_r$ and scalar multiples. Both Appendices A.4 assert general direct-sum additivity (expanded line 4807/PDF p. 102; simplified 4320/PDF p. 90), and simplified lines 85–87 point to Theorem 4.5 for direct-sum identities. The general identity is true and follows immediately from the eigenvalue union with multiplicity,
   $$
   N(H\oplus H')=N(H)+N(H'),\qquad Z(H\oplus H')=Z(H)+Z(H'),
   $$
   then by induction for repeated copies. Its absence is a smaller proof/content gap, not a false raw-record theorem or a downstream break. Direction B supplies `candidate-direct-sum-additivity.patch`.

These two candidate patches belong to Direction B and are not duplicated here. Their arguments were checked independently for this comparison. They should be transferred to unique generator inputs if accepted, rather than maintained only as generated-output edits.

3. **Expanded-only exponent-domain omission, cross-checked with Direction O.** Expanded Theorem 6.3, lines 331–334/PDF p. 11 (source `D1-paper-skeleton-paper_part.md:317`), omits $n>0$. Taking $n=-4$ and $\lambda(t_*-\tau)=\tau^{-4}$ makes its premise exact but gives $L(d)=\int_0^d\tau^{-2}\,d\tau=+\infty$, not the printed law. Direction O's positivity repair is necessary. The same statement also needs E-01's integrability clause; `candidate-expanded-summary-integrability.patch` combines both in one source sentence and `summary-patch-validation.out` verifies the one-line change. Simplified omits this duplicate summary.

## 2. Finding E-01: missing integrability premise in Corollary 4.4.1 and expanded Theorem 6.3

**Severity:** REQUIRED local rigour fix; the main finite-order parity theorem and the exponent itself remain valid.

**Locations:**

- accepted body source `results/zero-citation/D4-stress-baselines-paper_part.md:198–212`;
- expanded `single-paper-expanded.md:2443–2456`, PDF p. 55;
- simplified `single-paper.md:1956–1969`, PDF p. 43;
- expanded-only summary `single-paper-expanded.md:331–334`, PDF p. 11, with accepted source `D1-paper-skeleton-paper_part.md:317`.

The corollary says only “Under the hypotheses of Lemma 4.3” and defines
$$
L(d)=\int_{-d}^0\sqrt{\lambda(t)}\,dt.
$$
Lemma 4.3 supplies nonnegativity and a pointwise finite-order expansion, not measurability or integrability. A smooth-path phrase occurs in the separate Theorem 4.4, not in this corollary's inherited hypotheses.

An explicit counterexample to well-definedness is in `COUNTEREXAMPLES.md`. In brief, choose nonmeasurable $E_k\subset I_k=(-2^{-k},-2^{-k-1})$ for every $k\geq0$ and put $E=\bigcup_kE_k$, so $E$ remains nonmeasurable on every interval $(-d,0)$. Then
$$
\lambda(t)=t^2\bigl(1+t\mathbf 1_E(t)\bigr)
$$
is two-sided nonnegative and satisfies $\lambda(t)=t^2+o(|t|^2)$, so Lemma 4.3 applies with $m=1$. Yet measurability of $\sqrt\lambda$ on $(-d,0)$ would make some $E_k$ measurable, so the displayed Lebesgue integral is undefined for every $0<d<1$. The finite-order asymptotic does not solve this domain problem.

**Minimal patch:** `candidate-integrability.patch` changes only the corollary's opening sentence to:

> Under the hypotheses of Lemma 4.3, assume additionally that $\sqrt{\lambda}$ is Lebesgue integrable on $[-d_0,0]$ for some $d_0>0$. For $0<d\leq d_0$, define ...

The patch passed `patch --dry-run` against the accepted source and was applied to an own-directory copy; `patch-validation.out` records exactly one changed paragraph. No central file was edited. For expanded Theorem 6.3, `candidate-expanded-summary-integrability.patch` additionally incorporates Direction O's necessary $n>0$ clause and requires integrability of $\sqrt{|\lambda|}$ on $[t_*-d_0,t_*]$; its dry run and one-line own-copy change are in `summary-patch-validation.out`.

With that premise, write $\sqrt\lambda=\sqrt c\,|t|^m(1+\varepsilon(t))$ and $\eta(d)=\sup_{-d\leq t\leq0}|\varepsilon(t)|\to0$. Then the integration error is bounded by $\sqrt c\,\eta(d)d^{m+1}/(m+1)$, proving
$$
L(d)=\frac{\sqrt c}{m+1}d^{m+1}(1+o(1)).
$$
This agrees with E8 §8.1's one-sided exponent $1+n/2$ when $n=2m$. The corollary is only repeated in scope summaries; no later algebraic result depends on it, so the patch has no downstream mathematical cost.

## 3. Independent written-proof audit

### 3.1 Stress, scalar baselines, gradients, and finite order — verified

- **Theorem 4.1 and Examples 4.1–4.2.** Expansion of $(K+zI)(K^\dagger+\bar zI)$ and its reverse cancels every $z$-dependent term. The non-scalar example really has $C(K_\lambda)=\bigl(\begin{smallmatrix}1&-\lambda\\-\lambda&-1\end{smallmatrix}\bigr)$ and $\Phi=1+\lambda^2$. The theorem's commutator-only restriction is necessary and honestly stated.
- **Theorem 4.2 and Examples 4.3–4.6.** For real $v$, $v^T\Sigma v=\|Av\|^2$, giving positivity, the stated real kernel, and rank at most $\min(p,2m)$ when the columns are viewed in $\mathbb C^m\simeq\mathbb R^{2m}$. The single-gradient example gives $\Sigma=I_2$, and the paired-gradient example gives $\Sigma=2I_2$; both have real rank two. The unconjugated form can be indefinite but need not be. For the entry-parity example, direct computation gives $\det\Sigma=t^6$; independent symbolic eigenvalue series have orders $2$ and $4$, while $\Sigma_{12}=t^3$ has odd order.
- **Lemma 4.3 and Theorem 4.4.** Dividing by $|t|^r$ gives opposite one-sided signs for odd $r$, contradicting two-sided nonnegativity. Hence $r=2m$, $c>0$, and the square-root asymptotic follows. A nonzero positive limiting factor $\chi$ changes only $c$ to $\chi_0c$. The one-sided $t^{1/2}$ example and the flat-zero caveat correctly delimit the result.
- **Corollary 4.4.1.** Correct after Finding E-01's integrability patch; no exponent or normalization correction is needed.

### 3.2 Raw and regional records — verified

- **Theorems 4.5–4.6.** Adjoining $I_r$ adds $r$ unit eigenvalues and zero logarithms; scaling adds $n\log s$ to the trace-log. The general direct-sum identity and repeated-copy formulas are also correct by the eigenvalue union, but are not displayed in the shared body; see §1.1 for the expanded/simplified qualification. The conditional volume formula is just the assumed Riemann-sum asymptotic multiplied by $\ell^d$; it is not presented as an unconditional area law.
- **Lemma 4.7.** Projection algebra gives
  $$
  C_A-C_A^2=P\Pi Q\Pi P=B_AB_A^\dagger.
  $$
  Therefore $0\leq C_A\leq I$, $N_A=\sum_{x\in A}\Pi_{xx}$, and $F_A=\|B_A\|_F^2$. Finite dimension of $A$ makes all subsequent traces and trace norms legitimate even on an infinite lattice.
- **Lemma 4.8 and Theorem 4.9.** For $u=-\tfrac12\log t$, $2u\leq2\sinh u$ gives $-\log t\leq t^{-1/2}-t^{1/2}$. Applying this at $\nu$ and $1-\nu$ yields $h(\nu)\leq\sqrt2\sqrt{\nu(1-\nu)}$. Nonzero singular values $s_j$ of $B_A$ correspond to $\nu(1-\nu)=s_j^2$, hence
  $$
  S_A\leq\sqrt2\|B_A\|_1,\qquad F_A=\sum s_j^2\leq\sum s_j=\|B_A\|_1,
  $$
  where $s_j\leq1$ because $B_A$ is a product of projections. The rank-one row decomposition proves $\|B_A\|_1\leq\kappa_A$.
- **Corollary 4.9.1 and Theorem 4.12.** $\ker B_AB_A^\dagger=\ker B_A^\dagger$ gives the intermediate-eigenvalue rank count. The bounds $h\leq\log2$, $\nu(1-\nu)\leq1/4$, and $h(\nu)\geq h(\delta)$ on $[\delta,1-\delta]$ give all stated upper and lower count criteria.
- **Theorems 4.10–4.11 and Corollary 4.11.1.** The diagonal count is immediate. For the cube, $r(x)=1+\min_i\{x_i,\ell-1-x_i\}$ is the exact $\ell^1$ distance to the complement, and at most $2d\ell^{d-1}$ points lie at each fixed $r$. The lattice-sphere formula
  $$
  N_d(k)=\sum_j\binom dj2^j\binom{k-1}{j-1}
  $$
  gives polynomial growth, so $\sqrt{T(r)}$ is summable with the stated exponential factor. This proves an $\ell^{d-1}$ bound independent of $\ell$. In the finite-range case only the boundary shell contributes rows, giving the stated rank bounds and coefficients.
- **Proposition 4.12A.** Multiplicativity gives $\det R=1$; principal phases sum to an integer multiple of $2\pi$ when $-1$ is excluded. The clock-shift relation gives $R=e^{2\pi i/d}I$, $w=1$ for $d\geq3$, and $\|R-I\|_F^2/d=4\sin^2(\pi/d)$. The $d=2$ branch-cut exclusion is correct.

### 3.3 Regional Schur identity and offset speed limit — verified

- **Theorem 0.1A (expanded PDF p. 63; simplified p. 51).** Block elimination gives $\det C=s_1\det C_B$ and $\det(I-C)=s_0\det(I-C_B)$. Hence
  $$
  \tau(C)=\tau(C_B)+\log(s_0/s_1)
  $$
  without balance. The shorter residual formula holds exactly under $\det C_B=\det(I-C_B)$. This preserves the repaired scope: inverse-block memory does not disappear.
- **Lemmas 1–2.** Resolvent differentiation and trace cyclicity prove $d\operatorname{Tr}\log A=\operatorname{Tr}(A^{-1}\dot A)$ without commuting $A$ and $\dot A$. The Hermitian Hilbert–Schmidt equality case is real linear dependence.
- **Theorem 1 (expanded PDF p. 64; simplified p. 52).** The derivative chain is
  $$
  \dot\tau=\operatorname{Tr}(W\dot C)=\operatorname{Tr}(F\dot P)=\operatorname{Tr}(T\dot P).
  $$
  With $Q=I-P$, $T=PFQ+QFP$, and the orthogonal crossing blocks yield
  $$
  \|T\|_F^2=2\operatorname{Tr}(PF^2-PFPF)
  =2\operatorname{Tr}(CW^2-CWCW)=-2\operatorname{Tr}W=2S.
  $$
  Hilbert–Schmidt therefore gives $\dot\tau^2\leq4gS$, with equality exactly when $\dot P=\lambda T$ for real $\lambda$. Strict interiority gives $S>0$, so $T\neq0$. Finally
  $$
  H_\lambda=i\lambda[T,P],\qquad -i[H_\lambda,P]=\lambda[[T,P],P]=\lambda[P,[P,T]]=\lambda T,
  $$
  and $H_\lambda$ is Hermitian. The unitary-motion formula $g=\|PHQ\|_F^2$ follows from the two crossing blocks.
- **Proposition 1 and Theorem 2.** In one accessible mode, $|b|^2=c(1-c)=r$ and $2\operatorname{Re}(\bar b\dot b)=(1-2c)\dot c$ reduce the defect exactly to $4(\operatorname{Im}\bar b\dot b)^2/r^2$. It vanishes exactly for $\dot b=\mu b$ with real $\mu$. For the saturation family, direct multiplication gives
  $$
  C_\sigma=\tfrac12(1-\sigma\sin2\Omega t)I_m,\quad
  S=\frac{4m}{\cos^22\Omega t},\quad g=m\Omega^2,\quad
  \dot\tau=\frac{4\sigma m\Omega}{\cos2\Omega t},
  $$
  so equality holds on every strictly interior interval. Premise S1 is exactly $\cos(2\Omega t)\neq0$.

### 3.4 Relative entropy and the same-reference obstruction — verified

- **Theorem 3.** The internal Lemma R.27 supplies both spectral resolutions, so no external spectral theorem is smuggled in. The overlap $w_{ia}=|\langle u_i|v_a\rangle|^2$ is doubly stochastic, and
  $$
  D(\rho\Vert\sigma)=\sum_{i,a}w_{ia}p_i\log(p_i/s_a)
  \geq\sum_{i,a}w_{ia}(p_i-s_a)=0.
  $$
  No commutativity of $\rho$ and $\sigma$ is used. The stronger equality characterization proved in expanded Part 0 is also valid by the summand argument in §1.1, but is not stated in the shared detailed Theorem 3.
- **Theorems 4–5.** Same-reference entropy is nonnegative and zero at $y=0$, so an existing two-sided derivative vanishes there. The current Theorem 5 proof correctly separates $c=0$ from $c\neq0$: in the latter case the supposed identity itself makes $f$ differentiable. Thus it does not repeat the older defect of assuming differentiability for an arbitrary path. The linear record has derivative $1/20$, yielding the contradiction.
- **Propositions 2–3 (expanded PDF pp. 69–70; simplified pp. 57–58).** Exact differentiation confirms
  $$
  D'(\rho(y)\Vert\sigma)|_0=\frac{\log(2/5)}{490},\qquad
  f_{\rm diag}(y)=\frac{y^2}{98000}+O(y^3),\qquad f_{\rm diag}''(0)=\frac1{49000}.
  $$
  The different-reference example is used only as a scope caveat, not as an alternative physical identity.

## 4. Mapping to repaired citation-bearing E8

| Zero-citation material | Current E8 counterpart | Comparison |
|---|---|---|
| Lemma 4.3, Theorem 4.4, Corollary 4.4.1 | Proposition 17, E8 Markdown 481–495, PDF p. 14; arc length §8.1, 499–514 | Same parity and $1+n/2$ arc-length exponent. E8's continuous metric setting supplies the regularity left implicit in the zero-citation corollary. |
| Theorem 4.1 | Proposition 18, E8 517–525, PDF p. 15 | Same scalar-shift invariance and physical scope caveat. |
| Theorem 4.2 and entry-parity example | Proposition 19 and following paragraph, E8 527–537, PDF p. 15 | Same positivity, unconjugated caveat, rank control, and $t^3$ entry versus even scalar/eigenvalue orders. |
| Proposition 4.12A | Proposition 20, E8 539–555, PDF p. 16 | Same determinant, $d\geq3$ winding and norm formulas. E8 adds a separate $\delta+b^2$ estimate and citation context. |
| Theorem 0.1A | E8 §18, especially 821–839, PDF p. 25 | E8 displays the balanced specialization; the zero-citation version also proves the general $\tau(C_B)$ term. |
| Theorems 3–5 and Proposition 3 | Proposition 22, E8 597–613, PDF p. 18 | Same positivity/stationarity obstruction and exact $1/98000$, $1/49000$ coefficients. Zero-citation Theorem 5 also excludes multiplier zero explicitly. |
| Regional bounds and offset speed/saturation | No equally detailed current-E8 statement located | These are additional self-contained derivations in the zero-citation manuscripts, not contradicted by E8. E8's shorter scope is not counted as a defect. |

E8 Proposition 22 restricts to a differentiable density path where needed; the zero-citation no-go proof is broader but valid because of its case split. Both versions distinguish selected trace-log, ordinary relative entropy, and physical entropy.

## 5. Premise and self-containment audit within scope

The following remain **assumptions**, not derived universal physics: the literal $N^2=\lambda$ identification; lattice-point and Riemann-sum asymptotics; an orthogonal regional projector and finite region; constant diagonal density; exponential locality or finite range; intermediate-eigenvalue counts; strict $0<C<I$; full-rank finite density matrices; and the explicit $\Delta Z=\log(1+y/20)$ comparison record. All are visible in the premise lists.

No hidden literature callout is needed for the assigned proofs. The Hermitian spectral resolution is proved internally as Lemma R.27. Relative entropy follows from the scalar logarithm inequality, the Schur identity from block elimination, and the area estimates from explicit lattice sums. Gaussian regional-state meaning, thermodynamic meaning of $\tau$ or $S$, horizon interpretations, area coefficients, and gravitational dynamics are expressly not inferred. The no-go is limited to the stated ordinary same-reference functional and a constant multiplier.

## 6. Fresh deterministic checks

Command, run in this member directory:

```bash
python3 -u audit_part3.py 2>&1 | tee checks.out
python3 -u audit_part3.py > rerun.out 2>&1
cmp -s checks.out rerun.out
```

Environment and targets: Python with NumPy `2.5.3`, SymPy `1.14.0`, seed `1200316`; default absolute tolerance $2\times10^{-9}$ and relative tolerance $2\times10^{-8}$. Special finite-difference tolerances are recorded in the script: trace-log derivative $2\times10^{-8}$ absolute/$2\times10^{-7}$ relative, and entropy stationarity $2\times10^{-7}$ absolute. Regional inequality checks allow at most $10^{-9}$ numerical slack; these are numerical corroboration, not certified proofs.

Final result: **3,088/3,088 assertions passed**, with counts:

| Harness component | Assertions |
|---|---:|
| Frozen identities/structure | 16 |
| Exact symbolic examples and coefficients | 12 |
| Scalar shifts/raw records | 48 |
| Gram and scalar entropy | 231 |
| Regional identities/bounds | 734 |
| Lattice and finite range | 400 |
| Phase wrap | 85 |
| Schur/trace-log derivative | 128 |
| General offset/equality generator | 600 |
| One-mode defect | 80 |
| Exact saturation families | 384 |
| Noncommuting relative entropy | 364 |
| Intentional nearby-false controls | 6 |

The rerun was byte-identical. `determinism.out` records script hash `cb48c093bc7aa7413399eb3f7b7a396ef5fe7c795f51bb720fc418e8a68cd90b` and output hash `cbee99e60757ff2625ff34bc9eeee7a26f3f0391b929164aef36999de502456e`.

Two harness-development failures are preserved rather than hidden:

1. `development-failure-01.out`: a random covariance approached the excluded boundary too closely; the sampler was changed to reject near-boundary instances.
2. `development-failure-02.out` and `.meta`: the tuple $(n,m,\operatorname{rank}P)=(6,3,4)$ made generic Premise S1 impossible because $\operatorname{rank}(I-P)=2<m$, forcing eigenvalue $1$ in $C$. The 300-second rejection-loop timeout was stopped, and the test tuple was corrected to $(6,3,3)$. This is a harness setup issue, not a manuscript counterexample; the rank argument is recorded in `COUNTEREXAMPLES.md`.

`pdf-extraction.out` also preserves an intentional nonzero `pdftotext` result when given Markdown instead of PDF. That wrong-input control is not a source defect. The initial long-anchor page-map miss caused by a PDF line wrap is preserved in `pages-initial-long-anchor.out`; whitespace normalization fixed it, and all anchors now map.

Final deliverable validation passed **43/43 checks** in `final-validation.out`. An initial validator-only failure is preserved in `development-validation-failure-01.out` and `.meta`: its literal omitted the thousands separator in the report's correct `3,088/3,088` count. The literal was corrected; no mathematical record changed. A later manifest command also failed because default `rg --files` ignored this hidden member tree; `manifest-failure-01.meta` records that command, and the corrected `--hidden --no-ignore` enumeration produced `SHA256SUMS`.

## 7. Scope-limited comparison recommendation

For the **shared detailed proof body**, simplified is sufficient and shorter: its Part III/IV text is identical to expanded and its stated downstream proofs remain intact. It is not a strictly duplicate-only reduction because of the two content qualifications in §1.1. Expanded has the fuller mathematical/dependency roadmap, including the relative-entropy equality case, but its frozen Theorem 6.3 summary is defective until the combined exponent/integrability patch is applied; this prevents an unqualified “expanded as frozen” reading recommendation. For citation-bearing scholarly provenance and literature context, current E8 is the appropriate version, but it does not reproduce the full regional area-bound and offset-speed derivations. These are purpose-specific comparisons, not promotion of either optional zero-citation artifact.

## 8. Files and exact limitations

Principal files:

- `REPORT.md`: this verdict and proof audit;
- `COUNTEREXAMPLES.md`: explicit integrability counterexample and negative controls;
- `candidate-integrability.patch`, `candidate-expanded-summary-integrability.patch`, both validation logs, and patched own-copy fragments;
- `audit_part3.py`, `checks.out`, `rerun.out`, `determinism.out`, and both development-failure logs;
- `map_pages.py`, `run_page_mapping.sh`, `pages.tsv`, `pdf-extraction.out`, and extracted PDF text;
- `validate_deliverable.py`, `final-validation.out`, and preserved validation-failure records.

Not done: no whole-manuscript verdict; no comprehensive audit of Parts 0–II (only the related Part 0 passages in §1.1 were checked), the neutrino cut, covariant/screen branches, or operational appendices; no Lean coverage claim or Lean compilation; no deterministic full-generator rebuild or PDF rerender after the candidate patch; no visual clipping/font/layout assessment; no external literature/novelty assessment; no observational or institutional-grade claim. The candidate patch was dry-run and applied only to an own-directory fragment, not integrated or rebuilt. Numerical random tests corroborate the written deductions but do not replace them.
