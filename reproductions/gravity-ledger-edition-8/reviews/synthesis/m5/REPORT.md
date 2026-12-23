# Direction D — Part II written-proof audit

## Outcome

I audited **Part II: reciprocity, moving wall, and source response** in the frozen expanded and simplified zero-citation manuscripts, and compared its mathematical content with the corresponding parts of citation-bearing E8. **My initial no-defect/no-patch outcome was wrong and is superseded.** Accepted direction-L finding **L-05** is a real defect inside Part II: Proposition R.31 omits the nonempty-selection hypothesis, and its strict inequality is literally false for an empty admissible selection. The minimal repair is to add $J\ne\varnothing$ (equivalently $P_C\ne0$). The other written-proof and numerical conclusions below are unchanged, and this remains no error-free claim for the manuscripts as a whole.

The nonempty Jordan stress control also supports the stated scope restrictions: even orthogonal full selection and a positive Jordan spectrum do not imply positive response for a nonnormal operator. Exact algebra and fresh numerical checks are in `audit_part2.py`; the revised final run passed **47/47 checks**, including **3 intentional negative controls**, and a repeat run was byte-identical.

## 1. Frozen inputs and exact Part II identity

Verified SHA-256 identities:

| input | verified SHA-256 |
|---|---|
| `results/zero-citation/single-paper-expanded.md` | `a81a9b01b9cacb93a4508702534ec412bcafb20157f5bbc2be4e792f09c98256` |
| `results/zero-citation/single-paper.md` | `8e9ba54a30bd68cd1b2b425cff876fa5406e6732473e635449819cfad6d172ef` |
| `results/edition8/e8.md` | `b210886eb263150458b21c58a41f167e525b335057f0429a5f98973f33fe229c` |

Extracting from `# Part II —` up to but excluding `# Part III —` gives:

- expanded lines **1084–2245**, simplified lines **597–1758**;
- **1162 lines and 46,234 UTF-8 bytes in each**;
- common SHA-256 `2344a717fee26ce67d2d7f125ad294bf919f3f0464ddfe0b4bb377f23b92bb0f`;
- **byte-for-byte identical content**, hence a constant line offset of 487;
- the same **39 declarations**, R.1–R.38 plus R.26A, including every proof, counterexample, equation, premise list and scope disclaimer.

Therefore simplification removes **nothing at all within Part II**. Any accepted Part II issue would affect both versions identically. This conclusion is limited to Part II, not the other parts.

PDF page references below come from the frozen PDFs' actual `pdftotext -layout` page streams. I spot-extracted expanded page 30 and simplified page 18 and confirmed both begin Part II with the same R.1 text. I did not perform rendered-image visual inspection.

## 2. Structural and E8 map

| zero-citation material | expanded lines / PDF | simplified lines / PDF | corresponding E8 material |
|---|---|---|---|
| R.1 conventions | 1086–1107 / p.30 | 599–620 / p.18 | finite-record conventions in §§1–2, PDF pp.3–4 |
| R.2 reciprocity and one-partner tangent | 1108–1332 / pp.30–34 | 621–845 / pp.18–22 | §5, Theorem 10 and Corollary 11, E8 lines 205–242 / p.7 |
| R.3 proxy positivity and nesting | 1333–1399 / p.34 | 846–912 / p.22 | §2 positivity/proxy discussion / p.4 |
| R.4 explicit moving wall | 1400–1672 / pp.35–40 | 913–1185 / pp.23–28 | §7.2, Theorem 16 and Corollaries 16A–16B, E8 lines 389–472 / pp.12–13 |
| R.5 selected trace-log response and scale | 1673–1835 / pp.40–43 | 1186–1348 / pp.28–31 | Theorem 26 / p.23; Proposition 21 / p.18; Proposition 30 / p.26 |
| R.6 positive selection and tomography | 1836–1937 / pp.43–45 | 1349–1450 / pp.31–33 | Corollaries 27–28, E8 lines 746–773 / p.23 |
| R.7 oblique obstruction and counterexamples | 1938–2044 / pp.45–47 | 1451–1557 / pp.33–35 | Counterexample 29 / p.24; R.30–R.31 are more explicit here than in E8, but R.31 requires the L-05 repair |
| R.8 second derivatives, energy, Gaussian and memory | 2045–2212 / pp.47–50 | 1558–1725 / pp.35–38 | selected-sign control in §21 / p.30 and §22, Propositions 31–33 / pp.31–33 |
| R.9 premises and exact scope | 2213–2245 / p.50 | 1726–1758 / p.38 | premise qualifications distributed through the corresponding E8 sections |

Specific checkpoints: Lemma R.19 is expanded line 1529 / PDF p.37 and simplified line 1042 / p.25; Theorem R.25 is expanded line 1755 / p.41 and simplified line 1268 / p.29; Proposition R.26A is expanded line 1822 / p.43 and simplified line 1335 / p.31; Proposition R.31 is expanded line 1969 / p.46 and simplified line 1482 / p.34; Theorem R.34 is expanded line 2047 / p.47 and simplified line 1560 / p.35; Proposition R.38 is expanded line 2183 / p.49 and simplified line 1696 / p.37.

The contour-radius difference is intentional and valid: R.14 uses radius $1/2$, whereas E8 Theorem 16 uses $0.4$. Both enclose only $2+y/10$ throughout the chart. E8 Proposition 30 also spells out the transported branch as $L_\alpha(z)=L(z/\alpha)+\log\alpha$, while R.26A says “compatibly scaled contour and branch” and displays the resulting scale laws. These are not conflicting formulas. Separately, accepted direction-L finding **L-04** classifies the zero-citation wording and omitted change-of-variables proof as underspecified and proposes its P6 clarification; my numerical scale check does not close that written-proof omission.

## 3. Written-proof reconstruction

### R.1–R.3: reciprocity, determinant and proxy

- The $B$-symmetry calculation gives the left eigenvectors and cross-orthogonality; distinct simple eigenvalues and non-isotropic normalization are explicitly premises, not hidden consequences. The two-state dual projectors satisfy the displayed nilpotent/transition algebra.
- The resolvent partial-fraction sign is correct with $\Delta=\lambda_m-\lambda_n$. Only the selected $(m,n)$ cross term survives the contour integral, yielding $D_a=u_a(E+F)$.
- From $(E+F)^2=P_m+P_n$, indeed $\mathcal Q_{ab}=u_au_b$ and $g_{ab}=\operatorname{Re}(u_au_b)$. Direct expansion gives $\det g=-(x_1y_2-y_1x_2)^2$. Counterexample R.9 legitimately uses complex-symmetric, not necessarily Hermitian, probes and obtains $\det\mathcal Q=0$ but $\det g=-1$.
- The phase-aligned specialization, the $a=0$ and $a>0$ positivity cases, and the $\Omega=0$ qualification in the strict-nesting statement are all necessary and correctly stated. I exhaustively compared the R.10 criterion with Hermitian eigensigns for all **625** integer tuples $(a,b,c,\Omega)\in\{-2,\ldots,2\}^4$, with no mismatch.

### R.4: moving wall and contour records

- The chart bounds imply $|zw|<5/32$, so $1+zw\ne0$. The column-row representation proves rank one, idempotency and complementary spectral projectors. Direct differentiation confirms R.16, the wall form (R.10), and the nonzero nilpotent tangent at the wall.
- The eigenvalue gap is $\mu-\lambda=3+y/10>0$ throughout $U$. The resolvent decomposition (R.12) was checked by multiplication, so the wall does not entail coalescence or defectiveness.
- In Lemma R.19, the outside-pole denominator is $re^{i\theta}-s$ with $s=b-2$. Thus the printed series is correct; at $b=5,\theta=0$ both the quotient and series give $-i/5$. The logarithmic Fourier series is introduced **on $\Gamma$**, not unjustifiably “on and inside $\Gamma$”.
- Direct resolvent quadrature checked $P_\Gamma=P$, $N=1$ and $Z=\log(2+y/10)$ at $y\in\{-0.2,-0.1,0,0.1,0.2\}$ for both radii $0.5$ and $0.4$.
- Exact symbolic substitution confirms (R.17)–(R.18), including the sample excess $25000/7980973>0$ at the locally positive point $y=-1/10$, $h=1/4$, and the strictly negative moving-proxy determinant. Local positivity therefore is not overextended to a global cap.

### R.5–R.7: selected source response and tomography

- The uniform Neumann expansion justifies differentiation on the fixed contour. The identity $\oint z^{-1}R_z\,dz/(2\pi i)=P_CK^{-1}$ and the integration-by-parts sign give R.25 without diagonalizability. Internal Jordan blocks are consequently within scope.
- Full selection gives the local $\log\det$ derivative; no unjustified global equality of logarithm branches is needed. R.26A's record and response scaling are consistent with a transported logarithm branch, but accepted L-04/P6 is still needed to make that branch and its proof explicit in the written manuscript.
- The Rayleigh-maximum induction in R.27 supplies the Hermitian spectral resolution used downstream. The polarization signs in (R.29) were checked on a complex Hermitian $A$ with nonzero imaginary off-diagonal entry, not only on a diagonal example.
- R.30's positive-semidefinite-kernel argument correctly proves that universal nonnegative real response forces orthogonal selection. The text expressly does **not** assert sufficiency for general $K$. R.31 is only a trace aggregate with algebraic multiplicity, not a claim that each probe response is positive. **As frozen, its final strict inequality also needs $J\ne\varnothing$; the empty-selection counterexample is in §5 below. The displayed trace equalities survive.**
- The general oblique family and R.33 are exact: $q_C(1,1)=-1$, the characteristic polynomial is $X^2-(7+2t)X+10-2t$, and the selected root has derivative $-2$.

### R.8: Hessian, energy, Gaussian and memory

- Differentiating $\operatorname{Tr}(P_CK^{-1}B)$ gives both terms in (R.33); dropping $dP_C[D]$ is valid for full selection, not a general selected cluster. A fresh nonnormal Jordan-cluster complex-step check retained and verified that projector term.
- R.35 independently differentiates to $(\sqrt5-1)/50>0$ for the selected lower eigenvalue and $-1/25$ for the full log determinant.
- The inverse-square expression in R.36 is explicitly conditional on a separately assumed energy, kernel, spatial coordinate and force definition. Its sign is correct under that convention; the source Hessian itself is not relabelled as a force.
- The general Gaussian proof is the standard finite orthogonal diagonalization of the already proved R.27. I also independently integrated a one-dimensional non-centered Gaussian and obtained the predicted normalization.
- For R.38 I checked both Duhamel equations in a scalar retained/hidden example with a nonconstant retained input, not merely the zero-time identity. The residuals vanish, $q(-i[H,P])=\operatorname{Tr}\mathcal K(0)$, and $\|[H,P]\|_F^2=2\operatorname{Tr}\mathcal K(0)$. Changing $D$ while holding $B$ fixed changes $\mathcal K(t)$ but not $\mathcal K(0)$.

## 4. New adversarial control: positive spectrum plus orthogonal selection is still insufficient

Take a small admissible contour around $2$ selecting the full spectrum of

$$
K=\begin{pmatrix}2&8\\0&2\end{pmatrix},\qquad
P_C=I,\qquad
K^{-1}=\begin{pmatrix}1/2&-2\\0&1/2\end{pmatrix}.
$$

Both eigenvalues are $2>0$, and the selection is orthogonal. For the orthonormal probes $u_\pm=(1,\pm1)^T/\sqrt2$,

$$
q_C(u_+)=-\frac12,\qquad q_C(u_+)+q_C(u_-)=1,
$$

because $q_C(u_-)=3/2$ and $\operatorname{Tr}K^{-1}=1$. This simultaneously confirms:

1. orthogonality alone is not sufficient for universal positive real response;
2. positive eigenvalues alone do not repair a nonnormal response block;
3. R.31's positive aggregate can coexist with a negative individual response.

There is no contradiction with R.29 because $K$ is not self-adjoint, and none with R.30 because orthogonality is proved only as necessary there. This **nonempty** control is an additional verification of the individual-versus-aggregate distinction; it is separate from the actual empty-selection defect next.

## 5. Accepted defect L-05: R.31 needs a nonempty selection

My original review mistakenly treated the positive aggregate as sufficient without checking whether Definition R.22 allows $J=\varnothing$. It does. This oversight invalidates my earlier no-defect/no-patch verdict, though not the trace equalities or the nonempty numerical example above.

Take

$$
K=\operatorname{diag}(2,5),\qquad
C=\{1+\tfrac14e^{i\theta}:0\le\theta\le2\pi\},
$$

with the principal logarithm on an open right-half-plane neighborhood of $\overline\Omega$, where $\Omega=\{z:|z-1|<1/4\}$. This satisfies every R.22 admissibility condition:

- $2$ and $5$ are at distances $1$ and $4$ from the center, hence outside $\overline\Omega$;
- $0$ is outside the logarithm's domain and outside $\overline\Omega$;
- no eigenvalue lies on $C$, and the principal logarithm is holomorphic on the stated neighborhood;
- $J=\sigma(K)\cap\Omega=\varnothing$ is permitted by the definition.

Both resolvent entries $(z-2)^{-1}$ and $(z-5)^{-1}$ are holomorphic on a neighborhood of $\overline\Omega$. Consequently

$$
P_C=0,\qquad Z_C=0,\qquad
\sum_iq_C(e_i)=\operatorname{Tr}(P_CK^{-1})=0
=\sum_{j\in\varnothing}\lambda_j^{-1}.
$$

The equality chain is correct, but the printed final $>0$ would assert $0>0$. This affects **both zero-citation manuscripts** at expanded lines 1969–1980/PDF p.46 and simplified lines 1482–1493/PDF p.34. It does not affect E8 merely by propagation, because E8 does not state this extra R.31 proposition.

**Required minimal repair (D-01, mapping accepted L-05/P1):** add $J\ne\varnothing$ (equivalently $P_C\ne0$) to Proposition R.31. Then all selected eigenvalues being positive real makes the nonempty sum strictly positive. Candidate text and the exact control are in `candidate_patches.md` and `audit_part2.py`. Accepted direction-L P1 also replaces the separate triangular-Jordan proof dependency with a determinant/contour argument; my clause does not duplicate or supersede that proof repair.

## 6. Checks actually run

Command:

```bash
./run_checks.sh
```

Environment: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0. No original-author scientific script and no Lean module was run.

Final results:

- **47 passed, 0 failed**, including three intentional negative controls;
- repeat output `checks-repeat.out` is byte-identical to `checks.out`;
- both have SHA-256 `04b0ff2f07e978d635ed4aa22a642f9d2037d7d7dd077fd7b51a04ba79dd5a29`;
- machine-readable results are in `observed.json`.

Numerical gates are absolute-error gates, not certified interval bounds:

| check | frozen protocol / tolerance | observed |
|---|---|---|
| moving-wall records | 10 cases, 256 trapezoid nodes, tolerance $2\times10^{-11}$ | max $P,N,Z$ errors $6.661\times10^{-16}$, $2.222\times10^{-16}$, $3.331\times10^{-16}$ |
| L-05 empty selection | $K=\operatorname{diag}(2,5)$, $C=|z-1|=1/4$, 256 nodes, tolerance $2\times10^{-11}$ | $P_C=Z_C=0$; max error $3.277\times10^{-17}$; empty sum $0\not>0$ |
| R.24 contour identity | nonnormal selected Jordan cluster, 512 nodes, tolerance $2\times10^{-11}$ | $2.223\times10^{-16}$ |
| R.25 first response | complex step $h=10^{-4}$, tolerance $2\times10^{-8}$ | $1.427\times10^{-10}$ |
| R.34 selected Hessian | complex step $h=10^{-4}$, tolerance $2\times10^{-8}$ | $6.667\times10^{-11}$ |
| R.26A scale | $\alpha=2.75$, combined tolerance $2\times10^{-8}$ | $P,Z$ errors $2.221\times10^{-16}$, $2.222\times10^{-16}$; response error $1.152\times10^{-8}$ |
| R.10 proxy | 625 exact-grid criteria vs numerical eigensigns, eigensign floor $10^{-12}$ | 0 mismatches |

The exact rational/symbolic identities, rather than these floating-point residuals, carry the algebraic verification.

## 7. Preserved failed checks and false leads

Two failed development records are retained:

1. `checks-failed-development.out` (exit 1): my harness initially used the wrong expected value $7/4$ for its new Jordan example (the correct value is $15/4$), used structural rather than expanded equality for an equivalent characteristic polynomial, and reused a SymPy symbol tuple incorrectly. These were test-code defects, not manuscript contradictions.
2. `checks-failed-textguard.out` (exit 1): my E8 text guard looked for a compact determinant spelling, while E8 actually prints $\det g(0,y)=-2y/(1-y^3)^4$ as a fraction. I corrected the guard to the actual frozen text.

A separate initial suspicion about the R.19 outside-pole sign was also wrong: it came from using $s+re^{i\theta}$ instead of $re^{i\theta}-s$. The final harness retains this as an intentional negative control; the manuscript gives $-i/5$, while the wrong denominator gives $i/7$.

## 8. Defect disposition and limited recommendation

- **Confirmed Part II source defect:** accepted **L-05**, the missing nonempty-selection hypothesis in R.31. My earlier no-defect and no-patch conclusions are expressly withdrawn and superseded.
- **Minimal source patch proposed:** **D-01** in `candidate_patches.md`, adding $J\ne\varnothing$ (equivalently $P_C\ne0$). Accepted direction-L P1 additionally addresses the proof's triangular-Jordan dependency, and accepted L-04/P6 addresses the R.26A transported-log definition/proof omission. None has been applied by me to central sources.
- **Expanded versus simplified for Part II:** no mathematical or navigational content distinction; they are byte-identical there, so L-05 affects both. The simplified file reaches Part II earlier because material elsewhere was removed, but this audit did not validate those other removals.
- **Versus E8:** the zero-citation Part II supplies fuller derivations of several statements, especially R.30 and R.37–R.38; R.31 is also extra but must be repaired as above. E8 remains the citation-bearing research comparison and makes the transported branch more explicit. This scoped observation is not a recommendation to promote either optional zero-citation artifact.

## 9. Exact limitations

I did not audit Parts 0 or I, or Parts III–VII and their appendices; E8 sections unrelated to the map above; rendered-page clipping, fonts or margins; hidden citation macros; external literature fidelity; deterministic manuscript/PDF builds; old numerical scripts; or Lean coverage. No rendered visual, external-source, build, or formal-verification claim is made. The quadratures are finite-node corroboration, not proof certificates. The general $n$-dimensional Gaussian argument was reconstructed algebraically, while the independent explicit integration was one-dimensional. All central sources remained unchanged.
