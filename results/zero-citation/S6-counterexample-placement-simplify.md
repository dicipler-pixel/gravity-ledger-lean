.ultramath/smxx9fwyz/m7/simplify.md
# S6 simplification memo: counterexamples without duplication or scope drift

## 1. Exact main-text edits

### M1 — Merge the negative-tangent and oblique-cap examples after F1.3/F2.1

**Keep** the following single display, based on B10 C1/C3 (the algebraically simplest version), immediately after the exact-overlap corollary. **Do not also transcribe** B1 section 4's $D_3$ path, B2 section 4's negative family, B10 C1 and C3 as separate examples, or B12 section 12 C1. Those versions scale the same tangent by $-2$ or repeat the same off-diagonal calculation.

> **Scope check: an orthogonal base is not enough.** For $|t|<1$, put
> $$
> P(t)=\frac1{1-t^2}\begin{pmatrix}1&t\\-t&-t^2\end{pmatrix}
> =\frac{(1,-t)^T(1,t)}{1-t^2}.
> $$
> The column-row factorization gives $P(t)^2=P(t)$ and $\operatorname{Tr}P(t)=1$. Although $P(0)=\operatorname{diag}(1,0)$ is orthogonal,
> $$
> D=P'(0)=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad D^2=-I,\qquad q(D)=-1,
> $$
> and $\operatorname{Tr}(P(0)P(t))-1=t^2/(1-t^2)>0$ for $t\ne0$. There is no contradiction with orthogonal-family positivity: $D$ is not self-adjoint and $P(t)$ is oblique for $t\ne0$.

This replaces both a negative-tangent counterexample and a two-sided cap-violation counterexample. Retain only the sentence “the full tangent form remains neutral” near F1.2; this example is not evidence against that theorem.

**Required wording correction in B10 section 1:** replace “Non-self-adjointness of $P$ alone is neither necessary nor sufficient for a negative restricted eigenvalue” by:

> Hermiticity of the base alone does not certify positivity of a probe form. Positivity is guaranteed on the self-adjoint tangent slice; each non-self-adjoint probe must be checked separately.

The deleted “not sufficient” clause is unsafe without specifying a proper restricted probe: on the **full** tangent space, every idempotent with $0<k<n$ has the proved neutral signature, hence negative directions.

### M2 — Keep the determinant example beside F2.2, but make the scope inseparable

Every statement of $\det g\le0$ must carry the qualifier **“for the reciprocal, single-partner, two-probe real trace form.”** Do not detach it as a property of the manuscript's general $g$.

Immediately after the identity
$$
g=\operatorname{Re}(uu^T),\qquad \det g=-[\operatorname{Im}(\bar u_1u_2)]^2\le0,
$$
keep A4 equations (22)–(23), compressed as follows:

> The inequality need not be equality. In the fully admissible model $B=I$, $H=\operatorname{diag}(1,0)$, $R_m=e_1$, $R_n=e_2$,
> $$
> V_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
> V_2=\begin{pmatrix}0&i\\i&0\end{pmatrix},
> $$
> one has $u=(1,i)$, $\mathcal Q=uu^T$, $\det\mathcal Q=0$, but
> $g=\operatorname{diag}(1,-1)$ and $\det g=-1$. Thus the complex tensor is rank one while the real trace form is indefinite.

Keep the one-line common-phase corollary ($u_a=e^{i\theta}r_a\Rightarrow g=\cos(2\theta)rr^T$), since it gives the precise additional hypothesis under which $\det g=0$ follows.

After the $2\times2$ proxy criterion, retain the one-line example $g=\operatorname{diag}(0,-1)$, $\Omega=0$: it satisfies $4\det g=\Omega^2=0$ but is not positive semidefinite because the $g_{22}\ge0$ hypothesis fails. This is a check on the criterion, not a counterexample to it.

### M3 — Keep the moving wall in the main text and explicitly separate it from M2

F3.4 is itself the essential non-implication “metric wall $\not\Rightarrow$ exceptional point or singular contour record”; do not move its matrix family to an appendix. After $\det g(0,y)=-2y/(1-y^3)^4$, add:

> Here $\det g$ is positive for $y<0$. This does not conflict with F2.2: the present two-parameter oblique idempotent chart is not the reciprocal single-partner two-probe summand assumed there.

Retain $H=(2+y/10)P+(5+y/5)(I-P)$ and the positive gap $3+y/10$ in the main proof; deleting the generator would leave only a metric calculation and would not establish the claimed non-implication. The finite-step excess and the separate $\widehat Q$ boundary can move to the appendix, with one main-text sentence pointing to them.

### M4 — Keep the positive-operator $\Gamma$ example beside the speed theorem

The theorem must say either “$\gamma(t)\ge0$ is scalar” or invoke the corrected block hypotheses in C3 below. Retain B7 section 5.1 in the main text, shortened to:

> Positivity of an arbitrary operator damping symbol is insufficient. Take $H=0$, $P=\operatorname{diag}(1,0)$, $Q=I-P$,
> $$
> \Gamma=\begin{pmatrix}2&1\\1&1\end{pmatrix},\qquad v(0)=\frac1{\sqrt2}(1,1)^T.
> $$
> Then $\Gamma>0$ (its eigenvalues are $(3\pm\sqrt5)/2$), $E_B=0$, and $\dot v(0)=-\Gamma Qv(0)=-v(0)$. Hence $\dot A(0)=-1$ and $\dot N(0)=-2$, while the asserted bound would read $1\le0$. The failed algebraic premise is $P\Gamma Q\ne0$, not norm decrease.

This is outside the scalar-damping theorem. It also explains why the theorem cannot be broadened merely by replacing the scalar symbol with a positive matrix.

### M5 — Retain two other central scope checks in place

1. **Oblique source response:** after F5.2/F5.3, keep B12 C2. The displayed $K=\left(\begin{smallmatrix}2&9\\0&5\end{smallmatrix}\right)$, $P_C=\left(\begin{smallmatrix}1&-3\\0&0\end{smallmatrix}\right)$, $b=(1,1)^T$ give $b^\dagger P_CK^{-1}b=-1$ despite spectrum $\{2,5\}$. State in the same paragraph that F5.2 assumes Hermitian $K>0$, so there is no contradiction.
2. **Block orientation:** keep B12 C3 with the global convention in F6.1, not as a detached appendix example. It is a consistency check on notation: $B=QHP$ gives $[H,P]=\left(\begin{smallmatrix}0&-B^\dagger\\B&0\end{smallmatrix}\right)$ and square $\operatorname{diag}(-B^\dagger B,-BB^\dagger)$; upper-right $B$ would reverse the sign.

The exact saturation trajectory for the scalar speed bound is sharpness, not a counterexample. One sentence with $H=\sigma_x$, $\gamma=0$, $v(0)=e_0$, $A=\cos^2t$ suffices; random trials belong only in the numerical appendix.

## 2. Appendix: one table instead of repeated “failed extension” sections

Create **Appendix S: Scope and hypothesis tests**. Keep each row's exact matrices once and delete parallel prose retellings from B1/B2/B7/B10/B12.

| Test | Exact data and conclusion | Why no stated theorem fails |
|---|---|---|
| Restricted inertia | At $P=\operatorname{diag}(1,0)$, $D(x,y)=\left(\begin{smallmatrix}0&x\\y&0\end{smallmatrix}\right)$ has $q=\operatorname{Re}(xy)$. Display the four vectors with $(x,y)=(1,1),(i,-i),(1,-1),(i,i)$, giving $G=\operatorname{diag}(1,1,-1,-1)$; the first three-span gives $(2,1,0)$. The first two-span gives $(2,0,0)$; $D(i,0)$ gives $(0,0,1)$. | Exact-half neutrality is proved only for the full tangent space. |
| Positive direction off the Hermitian slice | $D(2,1)$ has $q=2>0$. | Leaving the self-adjoint slice removes a guarantee; it does not force negativity. |
| Non-nested oblique cap sets | $P_s=\left(\begin{smallmatrix}1+s&1+s\\-s&-s\end{smallmatrix}\right)$, $R=\operatorname{diag}(1,0)$: $P_s^2=P_s$, $\operatorname{Tr}(RP_s)=1+s$. With $s=\tfrac12\sin\theta$, the cap set is $\sin\theta\le0$. | The cap and any nesting claim for projectors require orthogonality; no oblique nesting theorem is stated. |
| Partner sum | $u^{(1)}=(1,0)^T$, $u^{(2)}=(0,1)^T$ are real and give $g=u^{(1)}u^{(1)T}+u^{(2)}u^{(2)T}=I$, $\det g=1$. | F2.2 selects exactly one partner; this algebraic extension lies outside P3. |
| Finite-step wall excess | Quote F3.5's $h^2(2y+h)/[(1-y^3)(1-(y+h)^3)]$ and, if a numerical illustration is wanted, $25000/7980973>0$. | Local positivity is not a global cap or nesting assertion. |
| Non-Hermitian cut identities | $H=\left(\begin{smallmatrix}1&2\\0&3\end{smallmatrix}\right)$ gives the ordered values $(4,0,2,0,0,0,0)$ from B7 section 5.2. | The full identity chain assumes $H=H^*$. |
| Negative damping | Keep B7 section 5.3's $M=\left(\begin{smallmatrix}0&-i\\-i&1\end{smallmatrix}\right)$ and $(M-I/2)^2=-3I/4$; at $t=2\pi/\sqrt3$, $A>1$, $\dot A=0$, while the formal right side is negative. | The theorem assumes $\gamma\ge0$. |
| Initial normalization | With $H=\sigma_x$, $\gamma=0$, $v(0)=2e_0$, at $t=\pi/4$: $A=2$, $\dot A^2=16$, $4E_BA(1-A)=-8$. | The theorem assumes $\|v(0)\|=1$ to obtain $N\le1$. |
| Hessian versus force | Keep B10's $K(r)$ display once, with $-\partial_s\partial_tZ=G_{12}^2$ and the separate energy-bridge calculation. | A source Hessian is not itself a radial-force theorem. |
| Baseline, lapse, area wording | Compress B12 C4–C6 to three sentences: scalar-shift invariance is not nonexistence of functionals; $\Sigma(t)=t^2$ is only a Gram example; $K=\operatorname{diag}(2,3)$ has $N=2,Z=\log6$ but no region law. | These delimit broad headlines, not the proved invariance, finite-order, or contour statements. |

Do not reproduce the exponent-fit material in this appendix: it is numerical corroboration, not a counterexample or a proof of an integer vanishing order.

## 3. Compressed operator-$\Gamma$ generalization (optional replacement)

If operator damping is desired, replace B7's informal “Corrected operator hypothesis” paragraph by this complete statement and proof:

> **Operator version.** Suppose $P\Gamma(t)Q=0$ and $\operatorname{Re}\langle w|\Gamma(t)|w\rangle\ge0$ for every $w\in\operatorname{Ran}Q$. Then the speed bound in Theorem 3 remains valid. Indeed, with $w=Qv$,
> $$
> \langle Pv|\Gamma Qv\rangle=\langle Pv|P\Gamma Qv\rangle=0,
> $$
> so damping still cancels from $\dot A$. Also $P\Gamma w=0$, hence $\Gamma w\in\operatorname{Ran}Q$ and
> $$
> \langle v|\Gamma Qv\rangle=\langle w|\Gamma w\rangle.
> $$
> Therefore $\dot N=-2\operatorname{Re}\langle w|\Gamma w\rangle\le0$. The rest of the scalar proof is unchanged. A Hermitian block-diagonal $\Gamma=P\Gamma P+Q\Gamma Q$ with $Q\Gamma Q\ge0$ is sufficient.

Do not shorten this to “$\Gamma\ge0$”: M4 refutes precisely that weakening. Do not delete the norm-loss step when compressing the scalar proof; without $N\le1$, the final factor $1-A$ is unjustified.

## 4. Final consistency checklist

- The negative tangent has $P(0)=P(0)^\dagger$ but $D\ne D^\dagger$; never state that base Hermiticity alone implies positivity.
- The same canonical $P(t)$ is oblique away from zero; its overlap excess does not touch the orthogonal-projector cap.
- $\det g\le0$ appears only with the reciprocal single-partner qualifier. The moving wall and partner-sum examples otherwise look like counterexamples.
- $\det g=0$ is not synonymous with positive semidefiniteness; retain diagonal-entry hypotheses in the proxy criterion.
- The moving wall's $\det g=0$ coexists with separated eigenvalues; do not insert an implication from a metric wall to an exceptional point.
- Positive $\Gamma$ is not enough: enforce scalar damping or $P\Gamma Q=0$ plus dissipativity on $\operatorname{Ran}Q$.
- Negative damping, unnormalized initial data, non-Hermitian $H$, non-Hermitian $K$, and restricted probe spaces must remain explicitly outside the corresponding theorem hypotheses.
- Label C4–C6 and the exponent discussion as wording/model limitations or computations, never as proofs of additional physical claims.

These edits shorten the manuscript by removing repeated matrix verifications while preserving every independent scope distinction and every theorem hypothesis.
