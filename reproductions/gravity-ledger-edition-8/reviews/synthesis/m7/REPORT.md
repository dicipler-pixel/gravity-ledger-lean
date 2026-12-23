# Direction G — Covariant coefficients and spectral-screen models

## Verdict

**One local mathematical repair is needed in both zero-citation manuscripts; the remaining reviewed G0/G1 arguments passed.** Definition G0.5 permits an arbitrary analytic logarithm, but Theorem G0.4's equation (G0.15) and Theorem G0.5's displayed background value require the branch analytic at $1$ and normalized by $\log 1=0$. The full-contour comparison must also use that same branch in $Z_{\mathrm{all}}$ and $\operatorname{Tr}\log\mathsf K$. A one-paragraph source patch is supplied. This is not a fatal defect in the sector coefficients or the screen model.

Parts VI and VII are **byte-identical** in expanded and simplified form. Thus neither version has an advantage within this direction, and the same defect and patch apply to both. The current citation-bearing E8 remains preferable for source/provenance and stability context. The zero-citation text provides substantially fuller elementary derivations, but this is not a recommendation to promote either optional artifact.

## Frozen inputs and exact locations

The task hashes and page counts were independently confirmed: expanded Markdown `a81a9b01…56`, expanded PDF `8e83e9bc…08` (103 pp); simplified Markdown `8e9ba54a…ef`, simplified PDF `fac077a1…50` (91 pp); zero-citation generator `99cd2f23…b9`; E8 Markdown `b210886e…9c` and E8 generator `1257f9d8…f2` (43 pp). Full hashes are in `checks.out` and the task's frozen list.

| Material | Expanded | Simplified | Current E8 |
|---|---|---|---|
| Covariant coefficient branch | Part VI, lines 3728–4273; PDF pp. 81–90 | Part VI, lines 3241–3786; PDF pp. 69–78 | §13, lines 615–639; Proposition 23, PDF p. 19 |
| Conditional screen branch | Part VII, lines 4277–4768; PDF pp. 90–100 | Part VII, lines 3790–4281; PDF pp. 78–88 | §14, lines 641–701; Propositions 24–25, PDF pp. 20–21 |
| Defect: branch definition | line 3817, PDF p. 82 | line 3330, PDF p. 70 | No exact G0.15/G0.5 analogue in E8 |
| Defect: (G0.15), G0.5 and full-contour comparison | lines 4126–4167, PDF p. 87 | lines 3639–3680, PDF p. 75 | E8 only gives the general “no field equation from $Z_C$ alone” caveat |

PDF locations were obtained by running `pdftotext -layout` directly on the three actual PDFs, not by inferring pages from source-line ratios; see `map_part_g.py` and `pages.out`. Repeated hits in `pages.out` are premise-list or contents references. The table lists body pages.

Extraction hashes prove exact section identity:

- Part VI: `aad685ccbcb6a90311e2cd1eff2b3344ab93642988c5e0a611733ae7d1012999` in both.
- Part VII: `e242805013cc259979e6acd05e88966d204bcf31791884e83ac0197af0b4ae14` in both.

Consequently, simplification removed **nothing at all** from these two parts: no premise, equation, proof, counterexample, or downstream dependency differs there.

## Required repair G-01: logarithm-branch normalization

### Counterexample under the literal hypotheses

On the right half-plane, choose the analytic logarithm
$$\ell(z)=\operatorname{Log}z+2\pi i,$$
where $\operatorname{Log}$ is principal. It satisfies $e^{\ell(z)}=z$, so it is admissible under Definition G0.5 as written, but $\ell(1)=2\pi i$.

For Theorem G0.5, $C$ is the circle of radius $1/2$ about $1$ and $\mathsf K_a(0)=I_{11}$. The residue calculation gives
$$Z_C(I_{11})=\frac1{2\pi i}\oint_C\ell(z)\frac{11}{z-1}\,dz=11\ell(1)=22\pi i,$$
not the displayed $0$. The derivative $-11a$ remains correct, and all paths still share one background value; only the claimed value zero and the clean statement as written fail.

More seriously, select only sector $0$ in Theorem G0.4 and use the same shifted branch. Since $\lambda_0=1-\beta R$,
$$-Z_C(\mathsf K)=-\ell(\lambda_0)
=\beta R-2\pi i+O((\beta R)^2),$$
whereas (G0.15) asserts $\beta R+O((\beta R)^2)$. The nonzero constant is not $O(\beta^2)$. For the full 11-dimensional selection, the corresponding constant is $-22\pi i$. This also shows why the following full-contour comparison must explicitly use the same branch as the power-series trace-log.

`verify_part_g.py` reproduces the one-sector residual $1.8\times10^{-15}-6.28318530717958648i$ at $\beta=10^{-8}$, $R=6$; the real residue is the expected quadratic numerical error. These lines are deliberately labelled `DEFECT REPRODUCED`, not hidden among passes.

### Minimal repair and why it is sufficient

Use `candidate-D6-log-branch.patch`. It changes only the paragraph at source `results/zero-citation/D6-einstein-leading-paper_part.md` line 90. The patched paragraph requires:

1. every fixed branch in Theorem G0.4 to be analytic at $1$ and satisfy $\log1=0$;
2. the full-contour comparison to use this same branch in both expressions;
3. Theorem G0.5 to use the branch with $\log1=0$.

Then analyticity gives $\ell(1-z)=-z+O(z^2)$, so each complete sector contributes $\beta R+O((\beta R)^2)$ and the existing residue proof yields (G0.15). Also $Z_C(I_{11})=11\ell(1)=0$, while the derivative calculation is unchanged. No equation or other section needs rewriting. `patch --dry-run` succeeds; `D6-einstein-leading-paper_part.patched.md` is a member-local preview. I did not modify the generator, central sources, or PDFs, and I did not rebuild after this candidate patch.

## Written-proof audit

### Part VI / E8 Proposition 23

| Statement | Independent assessment |
|---|---|
| G0.1–G0.2: sector traces | **Pass.** The ordered-pair basis has $(A_2E^{cd})_{ab}=2R_{ab}{}^{cd}$, so the factors 2 and 4 are correct. Direct code evaluated $A_1,A_2$ and all contractions for 20 random Gauss-form algebraic curvature tensors with metric $\operatorname{diag}(-1,1,1,1)$. It confirmed $\operatorname{Tr}A_1=R$, $\operatorname{Tr}A_1^2=\operatorname{Ric}^2$, $\operatorname{Tr}A_2=R$, and $\operatorname{Tr}A_2^2=\operatorname{Riem}^2$ at $2\times10^{-10}$ tolerance. This tests indefinite-signature signs, not only constant curvature. |
| Remark G0.1: half-normalized alternative | **Pass.** Halving $A_2$ gives traces $R/2$ and $\operatorname{Riem}^2/4$, hence total linear trace $5R/2$, not $3R$. |
| Theorem G0.1: expansion and remainder | **Pass.** Trace of the convergent series gives $3\beta R+\beta^2Q/2$. For $m\ge3$, $|\operatorname{Tr}(\beta^m\mathbb R^m/m)|\le11\rho^m$; summing yields $11\rho^3/(1-\rho)$. The uniform norm and finite-volume hypotheses suffice for the integrated $O(|\beta|^3)$ statement. |
| Corollary G0.1 and Theorem G0.2 | **Pass.** $Q=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2=\mathrm{GB}+5\operatorname{Ric}^2$ is pointwise algebra. Exact substitution confirms $\beta=\ell_P^4/(48\pi G)$ and its $\ell_P^2=G$ specialization. The text correctly declines to delete integrated GB or infer a full field equation. |
| Theorem G0.3: constant sectional curvature | **Pass.** $A_0=R$, $A_1=(R/4)I_4$, $A_2=2\kappa I_6=(R/6)I_6$. The three logarithm coefficients are exactly $3$, $17/24$, and $157/432$. Independently $\operatorname{Ric}^2=R^2/4$ and $\operatorname{Riem}^2=R^2/6$, giving $Q=17R^2/12$. |
| Example G0.1: constant scalar curvature is insufficient | **Pass.** Direct construction of the product with $\kappa=1,2$ produced sector eigenvalues $(6;1,1,2,2;2,0,0,0,0,4)$. Its linear/quadratic coefficients are $18$ and $33$; the constant-sectional formula at $R=6$ gives $18$ and $51/2$. |
| Theorem G0.4 | **G0.14 passes; G0.15 needs G-01.** The resolvent residues and sector multiplicities are correct. The linear-deficit ratio is correct after normalizing the branches as above. |
| Theorem G0.5 | **Needs G-01 only for the displayed zero.** The residue derivative is $-11a$ for every shifted branch, so the underdetermination argument itself survives. |
| Lemma G0.3 and Theorem G0.6 | **Pass.** The inverse-metric variation gives $\delta\sqrt{-h}=-\tfrac12\sqrt{-h}\,h_{\mu\nu}\delta h^{\mu\nu}$. In normal coordinates the stated Palatini identity and its contracted divergence follow with the displayed signs. Compact support removes the divergence term, leaving $(R_{\mu\nu}-\tfrac12Rh_{\mu\nu})\delta h^{\mu\nu}$. The text correctly varies only the linear truncation, not the full trace-log. |

Relative to E8, the zero-citation version retains the same $3\beta R$, $Q$, beta calibration, and constant-curvature quadratic check. It usefully adds the norm-controlled remainder, cubic coefficient, product counterexample, contour deficit, and explicit variation. E8 additionally retains citations and the imported completion's tensor/constraint stability warnings. Neither the zero-citation coefficient calculation nor this audit establishes a healthy covariant theory.

### Part VII / E8 Propositions 24–25

| Statement | Independent assessment |
|---|---|
| Theorem G1.1: screen algebra | **Pass.** Substitution gives $Mc^2=r^2c^2a f(T)/G$, hence $af=a_N=GM/r^2$. Exact Newtonian recovery is correctly restricted to the separate $f=1$ assumption. |
| Lemma G1.2: thermal factor | **Pass.** $q'(u)=-ue^u$ proves strict decrease. Evenness of $h(u)+u/2$ excludes the cubic term; exact series gives $h(u)=1-u/2+u^2/12+O(u^4)$. Since $1-e^{-u}>1/2$ and $u\le e^{u/2}$ for $u\ge1$, $h(u)\le2e^{-u/2}$. |
| Lemma G1.3: $\zeta(2)$ | **Pass.** The displayed $(u,v)\mapsto(x,y)$ inverse formulas are correct, its Jacobian is $1-x^2y^2$, and $u+v<\pi/2$ follows from $x,y<1$. Nonnegative monotone integration justifies the sum/integral exchange; the area is $\pi^2/8$, yielding $\zeta(2)=\pi^2/6$. No external evaluation is smuggled in. |
| Lemma G1.4: thermal integral and tail | **Pass.** Positive termwise integration gives $C_p=\Gamma(p+2)\zeta(p+2)$. For $q=p+1$, integration by parts and $Y\ge2q$ give $I_q(Y)\le2Y^qe^{-Y}$, which proves the stated tail order. Numerical quadrature independently gave $C_0=\pi^2/6$ and $C_1=2\zeta(3)$ to 40-digit agreement. |
| Theorem G1.5: response and asymptotics | **Pass.** Both integral representations follow from $x=\omega/\omega_D$ and $u=\hbar\omega/(k_BT)$. Normalization, strict monotonicity, and $0<f_p<1$ are proved correctly. Uniform expansion in $x/t$ gives the displayed $t^{-1},t^{-2},O_p(t^{-4})$ terms; the cutoff tail gives $f_p=K_pt^{p+1}+O_p(e^{-1/t})$. Thirty independent $x/u$ quadrature pairs at five $p$ and six $t$ values agreed to 35-digit `mpmath` comparison tolerance. |
| Theorem G1.6: positive root | **Pass.** $F(a)=af_p(a/a_D)$ is continuous and strictly increasing from $0$ to $\infty$, so its inverse exists and is continuous. The two endpoint arguments are valid. |
| Theorem G1.7: high branch | **Pass.** $n=sf_0(s)=s-1/4+1/(36s)+O(s^{-3})$ implies $a-a_N\to a_D/4=\pi^2a_0/24$. Independently solved roots gave $s-n=0.2497229144447414593$, $0.2499972222916644368$, and $0.2499999722222291667$ at $n=10^2,10^4,10^6$. |
| Theorem G1.8 and Corollary G1.9: deep branch | **Pass.** Inverting $a_N\sim K_pa^{p+2}/a_D^{p+1}$ gives the stated exponent. For $a_N=GM/r^2$, $v^2=ar\propto r^{p/(p+2)}$. For $p=0$, $a\sim\sqrt{a_0a_N}$ and $v^4/(GMa_0)\to1$; exact equality is correctly confined to the separately postulated $f=a/a_0$. Sampled roots for $p=0,1,2$ converged to the general asymptote. |
| Proposition G1.10: $p=1$ | **Pass.** $K_1=4\zeta(3)$, $a\propto r^{-2/3}$, and $v\propto r^{1/6}$. A positive finite-cutoff density therefore need not give flat speeds. |
| Theorem G1.11: finite modes and limit order | **Pass.** The lowest mode gives the exponential upper bound. For $m\ge2$, all later terms are $O((m-1)h(3u_1))=o(h(u_1))$, proving $f_m\sim e^{-1/(2mt)}/(2m^2t)$. Uniform continuity proves midpoint convergence at fixed $t$. Thus the iterated limits are respectively $0$ and $\pi^2/6$. Convergence at four fixed $m$ values passed. |
| Corollary G1.12: finite-root logarithmic law | **Pass.** Taking logarithms of $x\sim(2m^2)^{-1}e^{-1/(2my)}$ gives $1/(2my)=L+o(1)$, hence $y\sim1/(2mL)$. Substitution into $v^4=a^2r^2$ gives the stated expression and divergence. Independent roots at $x=10^{-10}$ for $m=1,2,5$ matched $1/(2mL)$ to better than $10^{-8}$ relative error. |

Independent midpoint computation also reproduced E8's printed comparisons without running its scripts:

- $t=0.01,m=10$: $f_m/f_0=0.20622628042442$ (E8: $0.20623$).
- $t=0.01,m=100$: $0.98733485204471$ (E8: $0.98734$).
- $t=0.001,m=100$: $0.20622628042442$ (E8: $0.20623$).

The premise ledger is accurate: S1–S5 are physical inputs, S6 is needed only for universality across sources, and S7 only for orbit statements. The finite midpoint spectrum is explicitly a separate approximation. The zero-citation text does not claim a metric, lensing law, observed galaxy fit, numerical value of $a_0$, or a derivation of the screen from finite projector theory. E8's whole-curve empirical-fit table and figure are not needed for these asymptotic proofs and are not reviewed here as observational evidence.

## Public primary-source fidelity

Two public sources already cited by E8 were fetched successfully; no unpublished manuscript content was sent to the web.

1. **Pereira, arXiv:2607.18518v1**, <https://arxiv.org/html/2607.18518v1>: §III.1 gives the constant-curvature two-form eigenvalue $2K$ and $\operatorname{Tr}_2\mathcal R=12K=R$, $\operatorname{Tr}_2\mathcal R^2=24K^2=\operatorname{Riem}^2$. Appendix G explicitly derives the same no-extra-$1/2$ contractions. This confirms that the manuscripts' unhalved convention is faithful to the source used by E8, not an internally convenient but incompatible normalization.
2. The same source, §II.5, defines the principal matrix logarithm by $\operatorname{Log}I=0$ and states that compatible local scalar/matrix branches satisfy $\log1=0$. This directly supports G-01: the zero-citation expansion dropped a convention that matters to its new contour statements.
3. **Bianconi, arXiv:2408.14391v7**, <https://arxiv.org/html/2408.14391v7>, equation (35), records the scalar/one-form/two-form curvature direct sum. The detailed numerical two-form convention was checked in Pereira rather than inferred from this structural equation.

Exact extracted equations and scope notes are in `external-source-notes.out`. These checks establish convention/source fidelity only. They do not validate the imported physical action, its entropy interpretation, stability, or observations.

## Reproduction and artifacts

Run from this member directory:

```bash
python3 verify_part_g.py
python3 map_part_g.py
patch --dry-run -d /workspace/nucleus/work/projects/p-c1e505a297654d9388d6156053fc0ec1/repo \
  -p1 < candidate-D6-log-branch.patch
```

- `checks.out`: exact final output, including all positive checks, intentional defect reproduction, patch dry-run, versions, and artifact hashes.
- `verify_part_g.py`: independently written symbolic, tensor, quadrature, root, and branch-counterexample checks; it executes no original-author scientific script.
- `map_part_g.py`, `pages.out`: actual PDF page counts and body locations.
- `external-source-notes.out`: public-source equations and logarithm conventions.
- `candidate-D6-log-branch.patch`: one-paragraph candidate repair.
- `D6-einstein-leading-paper_part.patched.md`: member-local patched-source preview, not a promoted manuscript.
- `failed-checks.out`: preserved development failures and dispositions.

Environment: Python 3.12.14, NumPy 2.5.3, SymPy 1.14.0, mpmath 1.3.0, Poppler `pdftotext` 26.01.0. Numerical checks support the written derivations; they are not presented as proofs by themselves.

## Coverage limits and direction-specific recommendation

I reviewed every definition, theorem, proof, counterexample, and premise/scope list in Parts VI–VII and compared these branches with current E8. I did **not** visually inspect rendered pages, rerun deterministic whole-manuscript builds, audit Lean coverage, or review other manuscript parts; those belong to other directions. I did not independently validate the physical screen premises or the observational RAR material, and I did not assess the external papers' own stability claims.

For a citation-bearing research edition, use current E8 for provenance and stability context. For self-contained study of these calculations, expanded and simplified are exactly equivalent here; apply G-01 to either before treating the contour statements as proved. Any broader preference between the 103-page and 91-page versions must come from the other directions' structural and visual findings.
