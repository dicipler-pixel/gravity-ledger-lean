# Simplification memo — S4 notation unification

## Scope and outcome

I read the accepted proof fragments and `B12-zero-citation-outline-proof.md` forward from the definitions and backward from the displayed identities. At the final check, `.ultramath/smxx9eo4p/m1` through `m8` contained no assembly artifacts, so there was no assembled prose beyond B12 to audit. The edits below apply to whichever A/B proof the assembly keeps; duplicate proofs should not be edited independently.

The manuscript can use one finite-core notation with three mandatory changes:

1. reserve $B=QHP$ for the **lower-left** cut block and convert A7's opposite convention simultaneously;
2. reserve $q,g,g_{ij}$ for the tangent form and rename the source response $q_C$ and the reciprocity form $B$;
3. separate contour count $N_C$, kept-state norm $\mathscr N$, screen slots $N_A^{\rm scr}$, regional count $N_{\mathcal R}^{\rm reg}$; separate scalar damping $\gamma$, a contour $\Gamma$, and the Euler gamma function $\Gamma_{\rm E}$.

No theorem below is promoted from an assumption. All changes are renames or direct block algebra.

## 1. Drop-in global notation preamble

Insert this after the finite-dimensional definitions and before any theorem. It replaces the notation parts of B12 D0.1 and local duplicate definitions.

> Unless a symbol is explicitly introduced as a dummy index or integration variable, the following conventions hold throughout. For $X,Y\in M_n(\mathbb C)$,
> $$q(X):=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2),\qquad
> g(X,Y):=\tfrac12\operatorname{Re}\operatorname{Tr}(XY).$$
> Thus $q(X)=g(X,X)$. For a projector path, $D_i:=\partial_iP$ and $g_{ij}:=g(D_i,D_j)$; for $v\in\mathbb R^m$, $g(v,v):=\sum_{ij}v_iv_jg_{ij}=q(\sum_i v_iD_i)$. The word *metric* means this form only. The spacetime metric remains $h_{\mu\nu}$.
>
> A positively oriented admissible contour is denoted by $C$ in a general definition and by $\Gamma$ when one fixed contour is named. Define
> $$P_C(K):=\frac1{2\pi i}\oint_C(zI-K)^{-1}\,dz,$$
> $$N_C(K):=\frac1{2\pi i}\oint_C\operatorname{Tr}(zI-K)^{-1}\,dz,\qquad
> Z_C(K):=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(zI-K)^{-1}\,dz,$$
> with the same analytic-logarithm branch and admissibility hypotheses as in the source theorem. Write $P_\Gamma,N_\Gamma,Z_\Gamma$ when $C=\Gamma$. An unsubscripted $Z$ is not a global symbol. In a section with only one fixed $\Gamma$, $N$ and $Z$ may be introduced once as abbreviations for $N_\Gamma$ and $Z_\Gamma$, but not reused for a norm or another record.
>
> For an orthogonal cut, $Q:=I-P$ and $B:=QHP$. In the ordered decomposition $\operatorname{Ran}P\oplus\operatorname{Ran}Q$,
> $$H=\begin{pmatrix}H_{PP}&B^\dagger\\B&H_{QQ}\end{pmatrix}.$$
> The cut weight is $E_B:=\|PHQ\|_F^2=\|B^\dagger\|_F^2$. General source directions are $V,W$, never $B,C$; the rank-one source response is $\chi_C(b):=dZ_C(K+tbb^\dagger)/dt|_{0}$. Source charges are $\mathsf q_1,\mathsf q_2$.
>
> For the boundary-offset theorem, let $\mathsf C(t)$ be the reduced covariance and define
> $$\tau(t):=\operatorname{Tr}\log(I-\mathsf C(t))-\operatorname{Tr}\log\mathsf C(t),\qquad
> S(t):=\operatorname{Tr}[(\mathsf C(t)(I-\mathsf C(t)))^{-1}].$$
> Here $0<\mathsf C<I$, $S$ is an inverse-covariance weight, and neither $\tau$ nor $S$ is thereby thermodynamic entropy. The covariant action is $\mathcal S_{\rm cov}[h]$ and regional von Neumann entropy is $\mathcal S_{\mathcal R}^{\rm ent}$.
>
> In kept-population dynamics, $A(t):=\langle v|Pv\rangle$ and $\mathscr N(t):=\|v(t)\|^2$; scalar damping is $\gamma(t)\ge0$. An operator used only to test a stronger damping claim is $\mathscr G$. The Euler gamma function is written $\Gamma_{\rm E}(s):=\int_0^\infty x^{s-1}e^{-x}\,dx$. Screen slots are $N_A^{\rm scr}$, regional selected count is $N_{\mathcal R}^{\rm reg}$, and contour count remains $N_C$.
>
> Eigenvalues and spectral branches are $\lambda,\lambda_j$. A nonnegative finite-order line-element branch is $\sigma(t)$, and an optional lapse identification is $\mathfrak N(t)=\sqrt{\sigma(t)}$. The curvature-action expansion parameter is $\beta$; do not introduce $\beta$ for inverse temperature or a damping coefficient. Elapsed memory time is $s$, not $\tau$.

### Single-table quick reference

| Symbol | Unique primary meaning | Explicitly excluded meaning |
|---|---|---|
| $q$ | quadratic tangent form $\tfrac12\operatorname{Re}\operatorname{Tr}X^2$ | source response or source charge |
| $g,g_{ij}$ | tangent bilinear form and its Gram entries | spacetime metric, inverse stiffness, entropy |
| $E_B$ | cut weight $\|PHQ\|_F^2$ | a second convention based on the upper-right block |
| $Z_C$ | selected contour trace-log | action, entropy, or an unrelated logarithm |
| $\tau$ | signed covariance log-odds | elapsed memory time |
| $S$ | inverse-covariance weight in $\dot\tau^2\le4gS$ | action or entropy |
| $P_C$ | selected contour projector | reduced covariance |
| $K$ | operator under study; in the energy model its SPD stiffness specialization | compact parameter set or hidden Hamiltonian block |
| $D_i$ | $\partial_iP$ | hidden diagonal block or chain diagonal |
| $B$ | $QHP$, the lower-left block | upper-right block, bilinear symmetry form, source direction |
| $\Gamma$ | a named contour | scalar/operator damping or Euler gamma function |
| $A$ | kept population $\langle v|Pv\rangle$ | spatial region or retained Hamiltonian block |
| $N,N_C$ | selected count (use $N_C$ whenever anything else is present) | state norm, lapse, screen count |
| $\lambda$ | eigenvalue/spectral value | line-element branch or equality multiplier |
| $\beta$ | curvature expansion/calibration parameter | inverse temperature |

Auxiliary anti-clash names are $Q=I-P$, $\mathsf C$ for covariance, $\mathsf B$ for the complex bilinear form in reciprocity, $\mathscr N$ for state norm, $\chi_C$ for source response, and $\mathcal R$ for a spatial region. If raw $Q_{ij}=\operatorname{Tr}(PD_iD_j)$ and $\widehat Q$ are retained, rename them $\mathsf Q^{\rm raw}_{ij}$ and $\widehat{\mathsf Q}$ so that neither is confused with $Q=I-P$ or A10's curvature polynomial $\mathcal Q_{\rm curv}$.

## 2. Exact clash/edit ledger

Line numbers refer to the accepted files in `results/zero-citation/`.

| Location | Collision | Exact edit |
|---|---|---|
| A1 lines 27–29; A2 lines 15–23; A3 lines 25–30, 216 | $g_{ij}$, $b(D,E)$, and $g(X,X)$ duplicate the same form | Use the preamble's $q,g,g_{ij}$. In A2 replace $b$ by $g$, $G_{ab}$ by $g^J_{ab}$, and $q_J(v)=q(Jv)$. In A3 replace $g(X,X)$ by $q(X)$ and $c=-g(D,D)$ by $c=-q(D)$. |
| A1 line 30; A4 lines 52–67; A10 line 61; B12 D0.1 | $Q$ is complement, raw tensor/proxy, and curvature density | Use $Q=I-P$, $\mathsf Q^{\rm raw}_{ab}$, $\widehat{\mathsf Q}$, and $\mathcal Q_{\rm curv}=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2$. |
| A1 line 32 | $K$ is a compact parameter set | Replace that set by $\Theta\subset\mathbb R^m$ throughout RH. |
| A2 line 72 and line 114 | Earlier-paper theorem numbers occur in titles | Delete respectively `; Theorem 6 restated internally` and `; Corollary 7 restated internally`. Retain only the new internal numbering. |
| A4 lines 18–68 and throughout | $B$ is an invertible complex bilinear form, conflicting with $QHP$; $\Omega$ duplicates the later $\omega$ | Replace the reciprocity bilinear form and every induced condition $B=B^T,H^TB=BH,V_a^TB=BV_a,\ell_j=BR_j$ by $\mathsf B=\mathsf B^T,H^T\mathsf B=\mathsf BH,V_a^T\mathsf B=\mathsf BV_a,\ell_j=\mathsf BR_j$. Use $\omega$ for the proxy imaginary entry. Do **not** alter $B=QHP$ elsewhere. |
| A5 D4–D5; B12 F3.4 | Unsubscripted $N,Z$, $\Log$ versus $\log$, and contour radii $1/2$ versus $0.4$ | Write $N_\Gamma,Z_\Gamma$ and $\log$ with the stated right-half-plane branch. Use A5's radius $1/2$ everywhere. On $|y|<1/4$, $2+y/10\in(1.975,2.025)$ and $5+y/5\in(4.95,5.05)$, so this common radius changes no conclusion. |
| A6 Definitions 3–4 and §§4–6; B12 F5.1–F5.4 | $q_C$ clashes with $q$; source $B$ clashes with $QHP$; second source $C$ clashes with the contour | Replace $q_C$ by $\chi_C$, the source family $K+tB$ by $K+tV$, and second directions $B,C$ by $V,W$. Thus $dZ_C[V]=\operatorname{Tr}(P_CK^{-1}V)$ and $d^2Z_C[V,W]=\operatorname{Tr}\{dP_C[W]K^{-1}V-P_CK^{-1}WK^{-1}V\}$. Preserve the projector term. |
| A7 Definition 5, P7, §5, line 358; B12 F6.1 | A7's $B$ is upper-right; global $B=QHP$ is **lower-left** | Use the simultaneous conversion in §3 below. Do not perform sequential text substitutions. Rename $A,D$ blocks $H_{PP},H_{QQ}$ and memory elapsed time $\tau$ by $s$. |
| A7 Definition 1; B12 F5.5 | $G=K^{-1}$ can be mistaken for the tangent metric | Retain $G=K^{-1}$ only inside the energy model and repeat `entries of the inverse stiffness, not a spacetime or tangent metric`. Replace source charges $q_i$ by $\mathsf q_i$. |
| A8 Definitions 1–2 and §§3–4 | $C$ also names a contour; $S$ is elsewhere action/entropy; $g$ looks newly defined | Rename reduced covariance $\mathsf C$ and set $W=-(\mathsf C(I-\mathsf C))^{-1}$, $S=\operatorname{Tr}[(\mathsf C(I-\mathsf C))^{-1}]$. Add `on this Hermitian tangent, $g:=q(\dot P)=\tfrac12\|\dot P\|_F^2$`. Keep $\mathcal S_{\rm cov}$ and $\mathcal S_{\mathcal R}^{\rm ent}$ distinct. |
| A8 equality statement | Equality multiplier $\lambda$ could be read as an eigenvalue | Replace the real multiplier by $r\in\mathbb R$ and $H_\lambda$ by $H_r$; no algebra changes. |
| A9 Definitions 2–4 and §§5–6 | $B_{ij}$ is a bilinear cousin; $B_A$ a cross-boundary block; $A$ a region; $N_A,S_A$ have other meanings | Use $\Sigma^{\rm bil}_{ij}$ for $\sum w_k\operatorname{Re}(a_{ki}a_{kj})$, $\mathcal R$ for region, $\mathsf X_{\mathcal R}=P_{\mathcal R}\Pi Q_{\mathcal R}$, $N_{\mathcal R}^{\rm reg}=\operatorname{Tr}C_{\mathcal R}$, and $\mathcal S_{\mathcal R}^{\rm ent}$. Replace $B_AB_A^\dagger$ by $\mathsf X_{\mathcal R}\mathsf X_{\mathcal R}^\dagger$ and trace norms correspondingly. |
| A9 Definition 3 and P2 | $\lambda(t)$ is not an eigenvalue here; $N(t)$ is not a count | Replace by $\sigma(t)=ct^r+o(|t|^r)$, $ds=\sqrt{\sigma(t)}|dt|$, and $\mathfrak N(t)=\sqrt{\sigma(t)}$. Preserve the finite-order hypotheses exactly. |
| A10 Definitions 3–4 and §7 | $S[h]$ is an action, $Q$ a curvature density, $S$ also a selected sector set | Use $\mathcal S_{\rm cov}[h]$, $\mathcal Q_{\rm curv}$, and $J\subseteq\{0,1,2\}$ for the selected sector set. Keep $K=I-\beta\mathbb R$ and $Z_C$ unchanged. |
| A11 throughout; B12 G1 | $N_A$ is not contour count; $\Gamma(p+2)$ is not a contour | Replace screen $N_A$ by $N_A^{\rm scr}$ in every screen-energy equation and premise table. Replace $\Gamma(p+2)$ by $\Gamma_{\rm E}(p+2)$ after defining it once. |
| A12 P1, Theorem 1, orientation check; B7 §1; B11 §4 | These already have the correct block convention | Keep them as the canonical version; do not import A7's old displays. |
| A12 P4, §6, premise table; B11 §4 | $\Gamma$ is scalar damping and $N$ a norm | Replace scalar $\Gamma(t)$ by $\gamma(t)$ and $N(t)=\|v\|^2$ by $\mathscr N(t)$. Then $\dot{\mathscr N}=-2\gamma\|Qv\|^2$ and $\|Qv\|^2=\mathscr N-A\le1-A$. |
| B7 §4–§5 | Mixed $\gamma/\Gamma$ usage; positive operator $\Gamma$ counterexample | Keep scalar $\gamma$ everywhere. In §5.1 rename the positive matrix to $\mathscr G=\begin{pmatrix}2&1\\1&1\end{pmatrix}$ and state $P\mathscr GQ\ne0$. In §5.3 write $\gamma=-1$. The counterexample must remain. |
| B12 F3.3 | $D_i=A_i+\kappa C_i$ reuses $A,C$ | Write $D_i=X_i+\kappa Y_i$ with $X_i^\dagger=X_i$, $Y_i^\dagger=-Y_i$, and replace $G_H,G_A$ by $G_{\rm H},G_{\rm aH}$. |
| B12 F6.2 | $L=A+D$ conflicts with kept population and tangent $D_i$ | Use $L=\mathcal A+D_{\rm ch}$ as in A12 and entries $d_\ell$ of $D_{\rm ch}$. The link formula is unchanged. |

For duplicate B1–B11 fragments, apply the same dictionary only if that fragment supplies text retained by the assembler. In particular B7's stronger intermediate inequality $\dot A^2\le4E_BA(\mathscr N-A)$ is worth retaining before the final $1-A$ bound.

## 3. Compressed, orientation-safe replacement for A7 §5 and B12 F6.1

The following is a complete proof of the convention and its signs. It can replace both repeated commutator calculations.

> **Cut convention and signs.** Let $H=H^\dagger$, $P=P^2=P^\dagger$, $Q=I-P$, and $B=QHP$. In the order $\operatorname{Ran}P\oplus\operatorname{Ran}Q$,
> $$H=\begin{pmatrix}H_{PP}&B^\dagger\\B&H_{QQ}\end{pmatrix},\qquad
> C:=[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix},$$
> because $HP-PH$ has upper-right $-B^\dagger$ and lower-left $B$. Consequently
> $$C^2=\begin{pmatrix}-B^\dagger B&0\\0&-BB^\dagger\end{pmatrix}.$$
> Since $\operatorname{Tr}(B^\dagger B)=\operatorname{Tr}(BB^\dagger)$ in the finite setting (and under the stated finite-rank/trace hypotheses otherwise),
> $$E_B=\|B^\dagger\|_F^2=\operatorname{Tr}(BB^\dagger),\qquad
> q(C)=-\operatorname{Tr}(BB^\dagger)=-E_B,\qquad q(-iC)=E_B,$$
> and $\|C\|_F^2=-\operatorname{Tr}C^2=2E_B$. For rank one $P=|u\rangle\langle u|$ and unit $u$, additionally $B=|QHu\rangle\langle u|$ and $E_B=\|QHu\|^2=\operatorname{Var}_u(H)$; these last two equalities are not asserted for an arbitrary-rank cut.
>
> **Memory equations in the same convention.** The retained-hidden equations are
> $$i\dot x=H_{PP}x+B^\dagger y,\qquad i\dot y=Bx+H_{QQ}y.$$
> With $U(t)=e^{-itH_{QQ}}$, variation of constants gives
> $$y(t)=U(t)y_0-i\int_0^tU(t-s)Bx(s)\,ds.$$
> Hence
> $$\dot x(t)=-iH_{PP}x(t)-iB^\dagger U(t)y_0-\int_0^t\mathcal K(t-s)x(s)\,ds,$$
> $$\mathcal K(s):=B^\dagger e^{-isH_{QQ}}B,\qquad \mathcal K(0)=B^\dagger B.$$
> Therefore $\operatorname{Tr}\mathcal K(0)=\operatorname{Tr}(B^\dagger B)=\operatorname{Tr}(BB^\dagger)=E_B$, and the commutator formulas above give $\|[H,P]\|_F^2=2\operatorname{Tr}\mathcal K(0)$.

This conversion removes no hypothesis and no conclusion. It deletes only the second independent expansion of the same two off-diagonal blocks.

## 4. Remaining hidden earlier-paper references: exact deletions

A local sweep found no URL, DOI, arXiv, `\cite`, or bibliography marker in the accepted proof files. It did find backward references that must not enter a zero-citation single paper:

* A12 lines 121, 178, 228: rename the headings to `Theorem 1 (all forms of the cut weight)`, `Theorem 2 (the link sum and its two evaluations)`, and `Theorem 3 (speed limit of the kept population)`; delete `Proposition 34/35/36` everywhere in retained prose and numerical captions.
* A6 line 63: replace `## 4. Theorem 26: the complete selected source derivative` by `## 4. The complete selected source derivative`.
* A2 lines 72 and 114: delete the earlier theorem/corollary numbers as specified above.
* B2 lines 42, 172, 182; B3 lines 8, 101, 109; B4 line 269; B6 line 241; B9 lines 5, 165: delete Edition-8 comparison/audit paragraphs from the manuscript. If a mathematical correction in one is needed, state it directly with its internal proof, without naming the old edition or its theorem numbers.
* B12 lines 7, 347, 526: remove all `Edition 8` clauses. At line 347 use `This ordered block convention is used throughout; the internal orientation check C3 verifies it.` At line 526 use `The upper-right-entry and QHP conventions are not interchangeable; this paper uses only B=QHP.`
* Remove leading `.ultramath/.../proof.md` provenance lines (for example A6 line 1 and B12 line 1) from manuscript body text. They are assembly artifacts, not mathematical statements.
* Unsourced `historical` numerical triples and maxima (notably B11 §§2 and 4) are not made self-contained by the word `historical`: either supply the exact matrices/script/output in the computational appendix or delete them.

B12 G2.1 line 461 needs a conditional replacement, not a proof-status trick. If A8 §§1–3 are imported in full before G2.1, replace the old-edition paragraph by:

> With $\mathsf C$ as above, $g=q(\dot P)=\tfrac12\|\dot P\|_F^2$, and $S=\operatorname{Tr}[(\mathsf C(I-\mathsf C))^{-1}]$, the internal offset theorem proves $\dot\tau^2\le4gS$ under $0<\mathsf C<I$ and orthogonal projector motion. Here $S$ is not asserted to be entropy.

If that full proof is not imported, leave the module explicitly **ASSUMED / INCOMPLETE**; changing notation alone does not prove it.

## 5. Where renaming or compression would break rigour

1. **Never swap $B$ and $B^\dagger$ sequentially.** A temporary global replace destroys the conversion. Use the simultaneous block rewrite in §3.
2. **Do not replace $q(X)$ by $\tfrac12\|X\|_F^2$ generally.** They agree for Hermitian tangents, including A8, but differ on general complex-idempotent tangents. The neutral-signature and negative-tangent counterexamples depend on this distinction.
3. **The variance form of $E_B$ is rank-one and Hermitian only.** B7 §5.2 is an exact failure when Hermiticity is dropped; keep it.
4. **Trace rearrangements need their scope.** $\operatorname{Tr}(B^\dagger B)=\operatorname{Tr}(BB^\dagger)$ is immediate in finite dimensions. In infinite dimensions retain A12's finite-rank hypotheses or add explicit trace-class hypotheses; do not infer them from boundedness alone.
5. **$S$ is positive only because $0<\mathsf C<I$.** Singular covariance requires a new argument. Calling $S$ entropy would be a new physical premise, not a simplification.
6. **The positive-operator damping example is not contradictory.** The theorem uses scalar $\gamma(t)Q$. The matrix $\mathscr G$ has $P\mathscr GQ\ne0$, so the discarded damping term enters $\dot A$. Do not delete the example after renaming it.
7. **$\chi_C$ need not be positive in the oblique case.** Positivity and tomography still require $K=K^\dagger>0$; C2 remains necessary. The projector term in the selected Hessian cannot be compressed away.
8. **Contour abbreviations do not remove branch hypotheses.** Every $Z_C$ still needs an admissible contour and a specified analytic logarithm. The common moving-wall radius $1/2$ is justified by the explicit spectral intervals above.
9. **Screen and regional counts are not contour counts.** Their area/volume statements retain their separate physical or locality premises. No area law follows from using one letter $N$.
10. **The finite-order branch rename changes no regularity.** Two-sided $\sigma\ge0$ still forces even first nonzero order and positive leading coefficient; flat smooth zeros remain outside the theorem.
11. **Internal cross-references must be renumbered only after assembly.** Deleting old proposition numbers must not delete the lemmas themselves or turn an assumed physical input into a proved one.
