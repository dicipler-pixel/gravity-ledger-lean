.ultramath/smxxaustm/m5/REPORT.md

# REPORT — direction d7 (conditional algebra and asymptotics)

## Verdict

**ACCEPT for this direction: no demonstrated mathematical defect and no edit required.** The integrated draft can be accepted after the other directions' audits; this does not waive their scopes. WARNING: byte-identity of the current G0/G1 branch was not established. This verdict is for the 199,490-byte draft read at audit start; inspect concurrency.out and manuscript-concurrent.diff, if present, before reuse.

## Scope

I read the complete manuscript in two byte ranges and all 192 lines of `build_single_paper.py`. I independently rederived the assigned G0/G1 claims. Exact assertions and numerical corroboration are in `audit_d_algebra.py`; final output is in `audit_d_algebra.out`.

## G0 checks

- **Two-form factors.** In the ordered wedge basis, the unhalved definition gives matrix entries $2R_{ab}{}^{cd}$. Thus $\operatorname{Tr}_2A_2=2\sum_{a<b}R_{ab}{}^{ab}=R$ and $\operatorname{Tr}_2A_2^2=4\sum_{a<b,c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}=\operatorname{Riem}^2$. The half-normalized alternative gives $R/2$, $\operatorname{Riem}^2/4$, and total linear trace $5R/2$, exactly as stated.
- **Expansion and calibration.** The full sector traces are $3R$ and $Q$, and the series tail is $11ho^3/(1-ho)$. Direct algebra confirms $Q=\mathrm{GB}+5\operatorname{Ric}^2$, $eta=\ell_P^4/(48\pi G)$, and $eta=\ell_P^2/(48\pi)$ when $\ell_P^2=G$.
- **Constant sectional curvature.** Eigenvalues $R$ once, $R/4$ four times and $R/6$ six times give exactly $3$, $17/24$, and $157/432$. Independently $\operatorname{Ric}^2=R^2/4$ and $\operatorname{Riem}^2=R^2/6$, hence $Q=17R^2/12$. The product example's eigenvalue list yields coefficients $18$ and $33$, not $18$ and $51/2$.
- **Proper contour and no field equation.** For all eight subsets $S\subseteq\{0,1,2\}$, each selected complete sector contributes $-eta R$ at linear order, proving the $|S|/3$ ratio. For $\mathsf K_a(t)=(1-at)I_{11}$, differentiating $11\log(1-at)$ gives $-11a$. The inverse-metric measure and Ricci variation signs combine to the displayed $R_{\mu
u}-	frac12Rh_{\mu
u}$ coefficient, and the text correctly confines this to the linear truncation.

## G1 checks

- S2–S4 give $af=a_N$; Definition G1.2 gives $a_D=2\pi c\omega_D$ and $t=a/a_D$. S5 gives both response formulas (G1.7)–(G1.8), with $K_p=(p+1)\Gamma(p+2)\zeta(p+2)$.
- The expansion $h(u)=1-u/2+u^2/12+O(u^4)$ is correct. The tail has the stated order $Y^{p+1}e^{-Y}$, yielding $O_p(e^{-1/t})$ in (G1.10). Positivity and strict increase of $F(a)=af_p(a/a_D)$ prove the root claims.
- For $p=0$, $sf_0(s)=s-1/4+1/(36s)+O(s^{-3})$, so $a-a_N	o a_D/4=\pi^2a_0/24$. Deep inversion gives (G1.14), $a\sim r^{-2/(p+2)}$, $v\sim r^{p/(2(p+2))}$, and $v^4/(GMa_0)	o1$. The manuscript correctly separates this limit from exact $v^4=GMa_0$ under the separately postulated ideal law.
- At fixed $m$, $f_m(t)\sim e^{-1/(2mt)}/(2m^2t)$: terms after the first are at most $(m-1)h(u_2)=o(h(u_1))$. Midpoint sums prove $f_m(t)	o f_0(t)$ at fixed $t$, and the two iterated limits differ as displayed. From $x=yf_m(y)\sim e^{-1/(2my)}/(2m^2)$, logarithmic inversion gives $y\sim1/(2mL)$ and (G1.24), including $v^4	o\infty$.

## Runnable checks and status

Final `python3 audit_d_algebra.py` exited **0**. It checked the exact coefficients, all eight contour subsets, thermal moments for several $p$, and independent numerical roots/asymptotic ratios. Final output includes $s-n=0.2497229144$ at $n=100$, $0.2499972223$ at $n=10000$, and finite-mode $2mLy=0.9999983524$ at $m=3,x=10^{-6}$, $0.9999999999$ at $x=10^{-10}$. These numbers are corroboration only; the deductions above are the audit.

An initial harness run exited **1** because Python floats invalidated an exact exponent assertion. I replaced it with SymPy rational arithmetic and reran; that failure was not a manuscript counterexample. No Lean check was needed or run.

## Generator

The generator places D6 then D7 before the appendices; its integration edits do not alter the assigned G0/G1 equations. No generator edit is proposed. Determinism and verification-suite execution belong to direction G and were not duplicated.
