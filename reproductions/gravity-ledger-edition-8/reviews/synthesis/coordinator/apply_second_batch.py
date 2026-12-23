from pathlib import Path

BASE = Path('.scratch/synthesis-integration/repo/results/zero-citation')

def replace(name, old, new, count=1):
    path = BASE / name
    text = path.read_text()
    found = text.count(old)
    assert found == count, (name, old[:140], found, count)
    path.write_text(text.replace(old, new))

# Make the implicit nonnegative terms in the restored relative-entropy proof explicit.
replace('D5-offset-entropy-paper_part.md',
'''where (15) was used in the last equality. This proof does not assume that $\\rho$ and $\\sigma$ commute. If $D(\\rho\\Vert\\sigma)=0$, equality holds in every nonnegative scalar term in (17). Thus $w_{ia}>0$ implies $p_i=s_a$ by the equality case of Lemma 3.''',
'''where (15) was used in the last equality. This proof does not assume that $\\rho$ and $\\sigma$ commute. If $D(\\rho\\Vert\\sigma)=0$, equality must hold in every scalar inequality used to obtain (17); hence each nonnegative term $w_{ia}(p_i\\log(p_i/s_a)-p_i+s_a)$ vanishes. Thus $w_{ia}>0$ implies $p_i=s_a$ by the equality case of Lemma 3.''')

# L-05: strict positivity needs a nonempty selected spectrum. Replace the Jordan-basis proof.
replace('D3-reciprocity-wall-source-paper_part.md',
'''**Proposition R.31 (one positive scalar aggregate).** If all selected eigenvalues $\\lambda_j$ are positive real, counted algebraically, then for every orthonormal basis $\\{e_i\\}$,''',
'''**Proposition R.31 (one positive scalar aggregate).** If the selected set $J$ is nonempty and all selected eigenvalues $\\lambda_j$ are positive real, counted algebraically, then for every orthonormal basis $\\{e_i\\}$,''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''**Proof.** The first equality is expansion of a trace in an orthonormal basis. The second follows by restricting to the invariant selected range. The trace of an inverse triangular Jordan block is the sum of inverse diagonal entries; nilpotent strictly triangular terms have zero diagonal. $\\square$''',
'''**Proof.** The first equality is expansion of a trace in an orthonormal basis. The second follows by restricting to the invariant selected range. To evaluate that trace, put $\\chi(z)=\\det(zI-K)$ and write $\\chi(z)=c\\prod_a(z-\\lambda_a)$, with one linear factor for each eigenvalue counted with algebraic multiplicity. The permutation expansion used in Proposition R.26 gives
$$
\\operatorname{Tr}R_z=\\frac{\\chi'(z)}{\\chi(z)}=\\sum_a\\frac1{z-\\lambda_a}.
$$
Lemma R.24 and linearity of trace then give
$$
\\begin{aligned}
\\operatorname{Tr}(P_CK^{-1})
&=\\frac1{2\\pi i}\\oint_C z^{-1}\\frac{\\chi'(z)}{\\chi(z)}\\,dz\\\\
&=\\frac1{2\\pi i}\\sum_a\\oint_C\\frac{dz}{z(z-\\lambda_a)}
=\\sum_{\\lambda_a\\text{ selected}}\\lambda_a^{-1}.
\\end{aligned}
$$
The last step uses only the scalar contour evaluations in Definition R.22: a selected simple pole at $\\lambda_a$ contributes $1/\\lambda_a$ after summing residues at $0$ and $\\lambda_a$, and an excluded pole contributes zero. No eigenvalue is zero because $K$ is invertible. Since the selected set is nonempty and every selected eigenvalue is positive real, this sum is strictly positive. Individual rank-one responses may nevertheless be negative or nonreal, so this scalar aggregate is not a positive response measure. $\\square$''')

# C-04/L-P2: close the nilpotent-trace step without triangularization.
replace('integration-supplements.md',
'''*Proof.* Since $\\lambda I$ commutes with $X$, the convergent Taylor series of $f$ gives the finite sum. For every $r\\geq1$, $X^r$ is again nilpotent, so all its eigenvalues are zero and $\\operatorname{Tr}X^r=0$. Only the term $f(\\lambda)I_d$ contributes to the trace. The coefficient is the matrix dimension $d$, not generally the nilpotence order $m$. $\\square$''',
'''*Proof.* Since $\\lambda I$ commutes with $X$, the convergent Taylor series of $f$ gives the finite sum. For every $r\\geq1$, $X^r$ is again nilpotent. To prove that a nilpotent $Y$ is traceless without triangularization, put $p(t)=\\det(I+tY)$. For sufficiently large $m$, the finite geometric identity
$$
(I+tY)\\sum_{j=0}^{m-1}(-tY)^j=I
$$
shows that $p(t)$ times another scalar polynomial is $1$, so $p$ is constant. Direct permutation expansion of $\\det(I+tY)$ has linear coefficient $\\operatorname{Tr}Y$, which is therefore zero. Applying this argument to $Y=X^r$ gives $\\operatorname{Tr}X^r=0$. Only the term $f(\\lambda)I_d$ contributes to the trace. The coefficient is the matrix dimension $d$, not generally the nilpotence order $m$. $\\square$''')

# H1/L-P6: transported branch plus the actual contour substitution and explicit inverse scope.
replace('integration-supplements.md',
'''With $\\alpha>0$, use the transported logarithm $\\ell_\\alpha(z)=\\ell(z/\\alpha)+\\log\\alpha$ on $\\alpha U_C$, not an independently chosen branch. Then $Z_{\\alpha C}(\\alpha K)=k(\\log\\lambda+\\log\\alpha)$. For the following response assertion, require $K(q)$ to be invertible, as in Definition R.22. For a fixed insertion $B$,
$$
dZ_{\\alpha C}(\\alpha K+tB)\\big|_{t=0}
=\\alpha^{-1}dZ_C(K+tB)\\big|_{t=0}.
$$

*Proof.* The exact resolvent is $R_z=P/(z-\\lambda)+Q/(z-\\mu)$, and $\\operatorname{Tr}P=k$; the contour evaluations give the first three records. Scaling leaves $P$ and its tangent geometry unchanged and multiplies $K^{-1}$ by $\\alpha^{-1}$. The response formula in Theorem R.25 then gives the final identity. Projector geometry alone supplies no physical energy or acceleration scale. $\\square$''',
'''With $\\alpha>0$, use the scaled contour $\\alpha C$ and the transported logarithm branch
$$
\\ell_\\alpha(z)=\\ell(z/\\alpha)+\\log\\alpha,
\\qquad z\\in\\alpha U_C,
$$
not an independently chosen branch. Then $Z_{\\alpha C}(\\alpha K)=k(\\log\\lambda+\\log\\alpha)$. If $K(q)$ is also invertible, so that Theorem R.25 applies, a fixed insertion $B$ obeys
$$
dZ_{\\alpha C}(\\alpha K+tB)\\big|_{t=0}
=\\alpha^{-1}dZ_C(K+tB)\\big|_{t=0}.
$$

*Proof.* The exact resolvent is $R_z=P/(z-\\lambda)+Q/(z-\\mu)$, and $\\operatorname{Tr}P=k$; the contour evaluations give the first three records. Scaling leaves $P$ and its tangent geometry unchanged. With $w=z/\\alpha$,
$$
(\\alpha wI-\\alpha K)^{-1}d(\\alpha w)=(wI-K)^{-1}dw,
\\qquad \\ell_\\alpha(\\alpha w)=\\ell(w)+\\log\\alpha.
$$
Thus contour substitution gives $P_{\\alpha C}(\\alpha K)=P_C(K)$ and
$$
Z_{\\alpha C}(\\alpha K)=Z_C(K)+(\\log\\alpha)\\operatorname{Tr}P_C
=Z_C(K)+k\\log\\alpha.
$$
Under the additional invertibility hypothesis, $(\\alpha K)^{-1}=\\alpha^{-1}K^{-1}$ and Theorem R.25 give the final identity. Projector geometry alone supplies no physical energy or acceleration scale. $\\square$''')

# L-P3: replace the improper-integral differentiation with the finite contour proof.
replace('D5-offset-entropy-paper_part.md',
'''*Proof.* For every scalar $a>0$,
$$
\\log a=\\int_0^\\infty\\left(\\frac1{1+s}-\\frac1{a+s}\\right)\\,ds.
$$
The corresponding spectral formula defines $\\log A$. Differentiating the resolvent gives
$$
\\frac d{dt}(A+sI)^{-1}
=-(A+sI)^{-1}\\dot A(A+sI)^{-1}.
$$
Taking traces and using trace cyclicity yields
$$
\\frac d{dt}\\operatorname{Tr}\\log A
=\\int_0^\\infty\\operatorname{Tr}\\big((A+sI)^{-2}\\dot A\\big)\\,ds
=\\operatorname{Tr}(A^{-1}\\dot A),
$$
because $\\int_0^\\infty(A+sI)^{-2}\\,ds=A^{-1}$. On a compact time interval, continuity and strict positivity give uniform positive bounds on the eigenvalues of $A$ and uniform resolvent bounds. The resulting $O((1+s)^{-2})$ domination justifies differentiation under the integral. The same formula shows that $A\\mapsto\\log A$ is differentiable on positive matrices. $\\square$''',
'''*Proof.* Fix $t_0$ and choose a positively oriented contour $C$ in the open right half-plane enclosing every eigenvalue of $A(t_0)$. Continuity of $A$ and the uniform resolvent estimate in Lemma R.23 keep $C$ admissible for $A(t)$ near $t_0$. Use the principal logarithm. The finite spectral resolution and scalar contour evaluations give
$$
\\log A(t)=\\frac1{2\\pi i}\\oint_C\\Log z\\,(zI-A(t))^{-1}dz,
\\qquad \\operatorname{Tr}\\log A(t)=Z_C(A(t)).
$$
If $B=A'(t_0)$, then $A(t)=A(t_0)+(t-t_0)B+o(|t-t_0|)$. The uniform resolvent expansion therefore yields
$$
(zI-A(t))^{-1}=R_z+(t-t_0)R_zBR_z+o(|t-t_0|)
$$
uniformly on $C$, where $R_z=(zI-A(t_0))^{-1}$. Integration gives differentiability of the matrix logarithm along the path. Taking traces and applying the integration-by-parts calculation in Theorem R.25 to the full spectrum gives
$$
\\left.\\frac d{dt}\\operatorname{Tr}\\log A(t)\\right|_{t_0}
=\\operatorname{Tr}(A(t_0)^{-1}B).
$$
Trace cyclicity, not commutativity of $A$ and $A'$, is used. The matrix-valued contour expansion also proves the differentiability assertion used for relative entropy below. $\\square$''')

# L-P5/P4: elementary tail arguments instead of unexpanded monotone-convergence invocations.
replace('D7-screen-model-paper_part.md',
'''The interchange of sum and integral is valid by taking increasing partial sums of nonnegative functions; their common supremum is the integral of the supremum. Splitting the convergent series into odd and even indices yields''',
'''For $0<r<1$ let $S_r=(0,r)^2$. On $S_r$ the tail after $N$ terms of $\\sum_{n\\geq0}(xy)^{2n}$ is at most $r^{4N+4}/(1-r^4)$, so the geometric series may be integrated term by term:
$$
\\iint_{S_r}\\frac{dx\\,dy}{1-x^2y^2}
=\\sum_{n=0}^\\infty\\frac{r^{2(2n+1)}}{(2n+1)^2}.
$$
For each fixed $N$, the remaining numerical tail is bounded by $\\sum_{n=N+1}^\\infty(2n+1)^{-2}$, independently of $r$. Let $r\\uparrow1$ and then $N\\to\\infty$. The finite-$N$ sums converge termwise, while both tails are uniformly small. Consequently the improper integral over $S$ equals $\\sum_{n=0}^\\infty(2n+1)^{-2}$. The improper change of variables is understood by applying the smooth change on each $S_r$ and its preimage, then taking the same limit; the Jacobian printed above is positive on the interior. Splitting the convergent series into odd and even indices yields''')
replace('D7-screen-model-paper_part.md',
'''All terms are nonnegative. Integrating increasing partial sums and then taking their supremum therefore permits termwise integration. The substitution $x=nu$ gives''',
'''For $N\\geq1$ put
$$
R_N(u)=\\frac{u^{p+1}e^{-(N+1)u}}{1-e^{-u}},
\\qquad \\frac{u^{p+1}}{e^u-1}=\\sum_{n=1}^N u^{p+1}e^{-nu}+R_N(u).
$$
For $0<u<\\delta$,
$$
0\\leq R_N(u)\\leq\\frac{u^{p+1}}{e^u-1}\\leq u^p,
\\qquad \\int_0^\\delta R_N(u)\\,du\\leq\\frac{\\delta^{p+1}}{p+1}.
$$
For $u\\geq\\delta$,
$$
0\\leq R_N(u)\\leq e^{-N\\delta}\\frac{u^{p+1}e^{-u}}{1-e^{-\\delta}},
$$
whose integral over $[\\delta,\\infty)$ is at most $C_\\delta e^{-N\\delta}$ with finite $C_\\delta$. First choose $\\delta$ small and then $N$ large; therefore $\\int_0^\\infty R_N(u)\\,du\\to0$. Thus the finite-sum identity may be passed to the limit without invoking monotone convergence. The substitution $x=nu$ gives''')

# C-02: arbitrary selected clusters do not add; full spectra or compatible union selections do.
replace('D8-neutrino-cut-paper_part.md',
'''Selected trace-logs and spectral counts do not by themselves define spatial regions, volumes, or areas. Both records are additive under direct sums; adjoining a unit-eigenvalue block changes the count but leaves the trace-log unchanged,''',
'''Selected trace-logs and spectral counts do not by themselves define spatial regions, volumes, or areas. For full-spectrum records, or when a direct-sum contour and logarithm branch select precisely the union of compatibly selected summand clusters, both records are additive under direct sums: the eigenvalues of $H\\oplus K$ are the union of those of $H$ and $K$, including multiplicity, so the counts add and the logarithms sum. Adjoining a unit-eigenvalue block changes the count but leaves the trace-log unchanged,''')
replace('build_single_paper.py',
'''Lemmas 4.2 and 4.1 of Part I. The direct-sum and scaling identities behind''',
'''Lemmas 4.2 and 4.1 of Part I. The full-spectrum direct-sum and scaling identities behind''')

# C-03: make expanded roadmap labels name their actual Part I targets.
roadmap = {
'**Definition 1.1.** Adapted block form': '**Definitions 1.1 and 1.3 of Part I.** Adapted block form',
'**Theorem 1.2 — Riesz projector. PROVED HERE.**': '**Theorem 1.5 of Part I — Riesz projector. PROVED HERE.**',
'**Theorem 1.3 — Fixed-contour continuation. PROVED HERE.**': '**Theorem 1.6 of Part I — Fixed-contour continuation. PROVED HERE.**',
'**Lemma 1.4 — Nilpotent block traces. PROVED HERE.**': '**Lemma 1.5A of Part I — Nilpotent block traces. PROVED HERE.**',
'**Theorem 2.1 — Exact tangent space. PROVED HERE.**': '**Lemmas 2.2 and 2.3 of Part I — Exact tangent space. PROVED HERE.**',
'**Theorem 2.2 — Neutral unrestricted signature. PROVED HERE.**': '**Theorem 2.4 of Part I — Neutral unrestricted signature. PROVED HERE.**',
'**Theorem 2.3 — Probe restrictions and orthogonal slice. PROVED HERE.**': '**Theorems 3.3 and 3.5–3.6 of Part I — Probe restrictions and orthogonal slice. PROVED HERE.**',
'**Counterexample 2.4 — Base self-adjointness is insufficient. PROVED HERE.**': '**Example 3.4 and Counterexample 3.7 of Part I — Restricted probes and base self-adjointness. PROVED HERE.**',
'These examples are placed immediately after Theorem 2.3, not in a causal discussion of sampled inertia.': 'These examples are placed immediately after the probe and orthogonal-slice theorems, not in a causal discussion of sampled inertia.',
'**Theorem 3.1 — Exact overlap identity. PROVED HERE.**': '**Theorem 4.3 of Part I — Exact overlap identity. PROVED HERE.**',
'**Corollary 3.2 — Local cap criterion. PROVED HERE.**': '**Theorem 4.3 of Part I, local cap criterion. PROVED HERE.**',
}
for old, new in roadmap.items():
    replace('D1-paper-skeleton-paper_part.md', old, new)
replace('D1-paper-skeleton-paper_part.md',
'''Sections 9 and 10 are mutually independent conditional branches. Reproducible computations and optional operational models come last and cannot feed backward into the mathematical proofs.''',
'''Sections 9 and 10 are developed as separate conditional branches, and this manuscript derives neither from the other. Reproducible computations and optional operational models come last and cannot feed backward into the mathematical proofs.''')

# C-05: explicitly delimit manuscript non-use rather than metalogical independence.
for name, count in [('D1-paper-skeleton-paper_part.md', 1), ('build_single_paper.py', 2)]:
    replace(name,
'''The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. $\\square$''',
'''The explicit moving wall only computes a two-parameter matrix family; it supplies neither set of physical premises. This is a dependency statement about the present manuscript, not a model-theoretic independence theorem. $\\square$''', count=count)

# L-P7: retain a precise residual dependency disclosure in both modes.
residual = '''The manuscript is citation-free, but citation-free is not by itself a proof that every standard mathematical ingredient has been derived. Proposition R.37 still uses nonnegative two-dimensional integration and polar change of variables for the Gaussian integral, and Lemma 1.4 still uses general planar contour-deformation and winding facts. These are mathematical library dependencies, distinct from the explicitly registered physical premises. They must either be proved internally or explicitly delimited as standard-mathematics premises before the manuscript is described as strictly self-contained.'''
replace('D1-paper-skeleton-paper_part.md',
'''These are the remaining elementary proof-completion tasks; no citation may replace them.''',
'''These are the remaining elementary proof-completion tasks; no citation may replace them.

''' + residual)
replace('build_single_paper.py',
'''The finite proofs use only the hypotheses
printed with their statements; no literature citation is used to fill a step.''',
residual)

# The subtitle and local scope language must match that disclosure.
replace('build_single_paper.py',
'''## A self-contained derivation without literature citations''',
'''## A citation-free derivation with explicit mathematical and physical premises''')
replace('build_single_paper.py',
'''## Fully expanded edition — a self-contained derivation without literature citations''',
'''## Fully expanded edition — a citation-free derivation with explicit mathematical and physical premises''')
replace('D5-offset-entropy-paper_part.md',
'''No unproved external mathematical theorem is needed in this section.''',
'''No literature citation is used in this section. The residual standard contour/deformation toolkit is registered as a mathematical dependency in Part 0, not as a physical premise.''')

# H2: clarify the screen comparison and conditional scale conversions in Appendix B.
replace('build_single_paper.py',
'''From the repository root, the suite is reproduced by:''',
'''The screen script's comparison column uses only the separately stipulated
function-to-function comparison $R(X)=X/(1-e^{-\\sqrt X})$; it is neither a
galaxy data set nor a derived empirical law. Its $a_0$ value is a stipulated
physical input and its printed $\\hbar$ is truncated. The resulting scale
conversions are conditional numerical substitutions, not exact physical predictions.

From the repository root, the suite is reproduced by:''')

# H3: include all late supplements in the local proof recaps.
replace('D2-operators-tangent-paper_part.md',
'''- Idempotency, commutation, spectral range separation, and rank/trace of the finite Riesz integral; fixed-contour continuity, Lipschitz estimates, inherited regularity, differentiation, analyticity, and constancy of the enclosed count.''',
'''- Idempotency, commutation, spectral range separation, and rank/trace of the finite Riesz integral; fixed-contour continuity, Lipschitz estimates, inherited regularity, differentiation, analyticity, and constancy of the enclosed count.
- Nilpotent block functional traces, with matrix dimension distinguished from nilpotence order (Lemma 1.5A).''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''6. The general selected first source derivative, its full-spectrum determinant specialization, and the uniform resolvent expansion used to justify differentiation.''',
'''6. The general selected first source derivative, its full-spectrum determinant specialization, the uniform resolvent expansion used to justify differentiation, and the geometry/selected-record scale corollary (Proposition R.26A).''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''10. The algebraic completion of the square for the separately assumed quadratic energy.''',
'''10. The algebraic completion of the square for the separately assumed quadratic energy.
11. The finite Gaussian normalization (Proposition R.37) and the eliminated-hidden-block and zero-time memory identities (Proposition R.38).''')
replace('D4-stress-baselines-paper_part.md',
'''7. Exact count volume when constant diagonal density is supplied; area upper bounds when the boundary-row bound, exponential locality, or finite range is supplied; and the conditional intermediate-eigenvalue criterion for logarithmic upper and lower bounds.''',
'''7. Exact count volume when constant diagonal density is supplied; area upper bounds when the boundary-row bound, exponential locality, or finite range is supplied; and the conditional intermediate-eigenvalue criterion for logarithmic upper and lower bounds.
8. The determinant phase-wrap statement and its $d\\ge3$ root-of-unity example (Proposition 4.12A).''')
replace('D5-offset-entropy-paper_part.md',
'''6. Quantum relative-entropy nonnegativity from the scalar logarithm inequality and spectral overlaps: Lemma 3 and Theorem 3.''',
'''6. Quantum relative-entropy nonnegativity and its equality case from the scalar logarithm inequality and spectral overlaps: Lemma 3 and Theorem 3.''')
replace('D5-offset-entropy-paper_part.md',
'''8. The same-reference no-go, the explicit different-reference derivative, and the diagonal quadratic expansion: Theorem 5 and Propositions 2–3.''',
'''8. The same-reference no-go, the explicit different-reference derivative, and the diagonal quadratic expansion: Theorem 5 and Propositions 2–3.
9. The general regional Schur identity and its exact balanced specialization (Theorem 0.1A).''')
replace('D1-paper-skeleton-paper_part.md',
'''6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, and record/geometry independence.''',
'''6. The explicit moving wall, its fixed-contour records, finite-step excess, distinct proxy boundary, record/geometry independence, and the compatible-transport scale corollary.''')

# H4: register response-implementation premises without disturbing simplified DRIVE removal.
response_entry = '''**RESPONSE-IMPLEMENTATION:** realizable calibrated probes are required only for operational tomography; Proposition R.38 separately stipulates its exact retained/hidden equations and any physical memory realization. The polarization, variation-of-constants, and zero-time identities are proved independently of those realizations.'''
replace('D1-paper-skeleton-paper_part.md',
'''8. **GAUSSIAN-REGION:** the physical state and region split. The Schur identity additionally needs the displayed determinant balance; the offset inequality itself does not.
9. **DRIVE:**''',
'''8. **GAUSSIAN-REGION:** the physical state and region split. The Schur identity additionally needs the displayed determinant balance; the offset inequality itself does not.
9. ''' + response_entry + '''
10. **DRIVE:**''')
replace('D1-paper-skeleton-paper_part.md',
'''10. **DATA:** every numerical input''',
'''11. **DATA:** every numerical input''')
replace('D3-reciprocity-wall-source-paper_part.md',
'''5. **Physical energy interpretation:** the quadratic energy, physical inner product and units, source calibration, spatial Green kernel, meaning of $r$, and force identification in Proposition R.36 are additional assumptions. None is derived from matrix response theory.''',
'''5. **Physical energy interpretation:** the quadratic energy, physical inner product and units, source calibration, spatial Green kernel, meaning of $r$, and force identification in Proposition R.36 are additional assumptions. None is derived from matrix response theory.
6. ''' + response_entry)
replace('build_single_paper.py',
'''        "9. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.\\n10. **DATA:**",
        "9. **DATA:**",''',
'''        "10. **DRIVE:** any retained driven two-band model, conjugate arm, phase matching, and laboratory realization.\\n11. **DATA:**",
        "10. **DATA:**",''')

print('second-batch source edits applied')
