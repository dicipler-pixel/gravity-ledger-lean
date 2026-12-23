# Simplification memo — S2: minimal premise set

Date: 21 Dec 2026. Scope: accepted `results/zero-citation/` fragments, principally A1, A3, A6, B2, B3 and B12, plus the ASSEMBLY outputs available during this audit. The relevant additional ASSEMBLY use is m4 §4.2: an arbitrary function $f(C(K))$ needs **no** regularity for scalar-shift invariance. The parallel directory was still changing; no unseen section is presumed audited.

## 1. Decisions at a glance

| Item | Exact decision | Reason |
|---|---|---|
| Equal local real trace in the overlap **path** theorem | **Delete as an independent premise.** Derive it from local idempotence and continuity at the base. | An idempotent has integer trace; one-point continuity makes that integer locally constant. |
| Equal real trace in the standalone **two-idempotent** specialization | **Retain**, unless the formula is rewritten using $\tfrac12\operatorname{Re}\operatorname{Tr}(A+B)$. | Two unrelated idempotents need not have equal rank. Redundancy on a path does not remove the hypothesis from the two-matrix formula. |
| Differentiability at the single base point | **Retain; do not strengthen.** It is exactly the condition $\Delta=tD+o(t)$ used by the quadratic limit. No neighborhood $C^1$, $C^2$, analyticity, or second derivative is needed. | Without it, the displayed $D$ and its quadratic limit need not exist. |
| A1 **AC** and A6 **BC** | **Replace the named assumptions by one proved internal scalar-contour lemma.** Use the same lemma in both places. | Both are currently premises with sketches, not complete proofs. The finite paper can prove the required calculus internally. |
| Polynomial primary decomposition in A1 | **Delete from the proof of the algebraic count.** Use invariant blocks and characteristic polynomials. Keep generalized-eigenspace interpretation only as a separate corollary with its own proof. | Primary decomposition is unnecessary for (8); the present last paragraph also leaves an inclusion-to-equality step dependent on it. |
| Holomorphy of $f$ in A1 fixed-contour regularity | **Weaken to continuity on $\Gamma$.** Retain holomorphy only when spectral/functional-calculus meaning is asserted, and retain a genuine holomorphic branch for $Z=L_{\log}$. | Estimate (14), integration, and differentiation in the external parameter use only $C_f=\sup_\Gamma|f|<\infty$. |

No physical premise is discharged by these edits.

## 2. Exact edits: overlap and one-point regularity

### 2.1 Replace A3/B2/B12's path formulation

Keep the general exact identity, but state it first without an equal-trace premise:

$$
2\operatorname{Re}\operatorname{Tr}(AB)
=\operatorname{Re}\operatorname{Tr}(A+B)
-\operatorname{Re}\operatorname{Tr}((B-A)^2),
\qquad A^2=A,\quad B^2=B.
$$

Only after this display, specialize to $\operatorname{Re}\operatorname{Tr}A=\operatorname{Re}\operatorname{Tr}B=k$. Then use the following compressed replacement for A3 Lemma 2, Theorem 1 and the repeated qualifications in Corollary 1 (equivalently for B2 §§2–3 and B12 F2.1).

> **Lemma (rank-trace and local constancy).** If $A^2=A$, then $V=\operatorname{im}A\oplus\ker A$, since $x=Ax+(x-Ax)$ and a common element $x=Ay$ satisfies $x=Ax=A^2y=Ay=0$ when $Ax=0$. On these summands $A=I\oplus0$; hence $\operatorname{Tr}A=\operatorname{rank}A\in\mathbb Z$. If $P(t)$ is idempotent near $0$ and continuous at $0$, choose $\delta>0$ so that $|\operatorname{Tr}P(t)-\operatorname{Tr}P(0)|<1/2$ for $|t|<\delta$. Both traces are integers, so they coincide. Thus their common value is $k=\operatorname{rank}P(0)$.
>
> **Theorem (minimal local overlap statement).** Let $P(t)$ be a finite-matrix path defined and idempotent near $0$, and suppose it is differentiable at $0$, with $D=P'(0)$. Put $P_0=P(0)$, $k=\operatorname{rank}P_0$ and $O(t)=\operatorname{Re}\operatorname{Tr}(P_0P(t))$. After shrinking the neighborhood,
> $$O(t)=k-\tfrac12\operatorname{Re}\operatorname{Tr}((P(t)-P_0)^2),$$
> and
> $$O(t)=k-q(D)t^2+o(t^2),\qquad q(D)=\tfrac12\operatorname{Re}\operatorname{Tr}(D^2).$$
> Consequently $q(D)<0$ gives strict excess on a deleted two-sided neighborhood, while a two-sided local upper cap $O(t)\le k$ forces $q(D)\ge0$.
>
> **Proof.** The lemma gives local common trace $k$. Apply the exact identity with $A=P_0$, $B=P(t)$. Differentiability at $0$ says $P(t)-P_0=tD+o(t)$; finite sum/product limit laws therefore give $(P(t)-P_0)^2=t^2D^2+o(t^2)$. Division by $t^2$ proves the expansion. If $c=-q(D)>0$, choose a deleted neighborhood on which $(O(t)-k)/t^2>c/2$; this gives $O(t)-k>ct^2/2$. Under a cap the same quotient is nonpositive, so its limit $-q(D)$ is nonpositive. $\square$

Then make these deletions:

* A3 P5: delete from the list of literal path premises and change “Assume P1–P5” to the minimal statement above. Delete the later sentences “By Lemma 2, P5 can again be dropped”; the theorem now already has the weaker hypotheses.
* A3 §5 and B2 §6: move “local equal real trace” from ASSUMED to PROVED in the path ledger. Do not mark the equal-trace clause of the standalone two-idempotent formula redundant.
* B12 F2.1: replace “may be retained for convenience or derived” by “is derived in the preceding rank-trace lemma and is not a separate path premise.” Put that lemma before F2.1, not after it.

This removes repeated proofs without touching the independent null and finite-displacement counterexamples.

### 2.2 Why the base derivative cannot be deleted

For a concrete control, let

$$
P(t)=\frac12\begin{pmatrix}
1+\cos|t|&\sin|t|\\
\sin|t|&1-\cos|t|
\end{pmatrix}.
$$

It is a rank-one orthogonal projector for every $t$, continuous at $0$, and $O(t)=\tfrac12(1+\cos|t|)=\cos^2(t/2)\le1$. Nevertheless $(P(t)-P(0))/t$ has no two-sided limit because its off-diagonal entries are $\sin|t|/(2t)$. Thus continuity, idempotence and even a valid cap do not supply the derivative appearing in the theorem. A one-sided variant could use separate $D_+$ and $D_-$, but that is a different formulation. Conversely, differentiability **at the base alone** is sufficient; replacing it by $C^1$ on a neighborhood would be an unnecessary strengthening.

## 3. Exact edits: regularity of $f$ and RH

In A1 Definition 4, replace “If $f$ is holomorphic on a neighborhood of $\overline\Omega$, also define” by:

> If $f$ is continuous on $\Gamma$, define $L_{f,\Gamma}$ by the same entrywise/Riemann-sum contour integral. When $f$ extends holomorphically to a neighborhood of $\overline\Omega$, call it a holomorphic scalar record. The definitions $N=L_{1,\Gamma}$ and $Z=L_{\log,\Gamma}$ are unchanged; the latter still requires the specified holomorphic logarithm on a neighborhood of $\overline\Omega$.

Replace the last two sentences of RH and the opening of Theorem 2 by:

> For continuity and Lipschitz assertions, $K$ is compact, $H:K\to M_n(\mathbb C)$ has the corresponding regularity, and one fixed finite-length admissible contour remains resolvent-free. For local $C^r$ or analytic assertions, work on a parameter neighborhood on which $H$ has that regularity. For every assertion about $L_f$, the fixed scalar $f$ need only be continuous on $\Gamma$. Connectedness of $K$ is used only for constancy of the integer $N(t)$.

The existing proof needs no new step: continuous $f$ on compact $\Gamma$ supplies $C_f<\infty$, and (14) follows exactly as printed. The resolvent derivative and Neumann-series arguments are in the external parameters only; no derivative of $f$ is used. Retain the trace/spectral evaluation $N=L_1$ and all logarithmic branch discipline.

**Do not overapply this weakening.** A6's selected trace-log, B3's explicit logarithm calculation, and any assertion $L_f=\operatorname{Tr}f(H)$ still need their stated holomorphic/branch hypotheses. B3's direct circle expansions independently prove its particular count and trace-log and need no general AC lemma. In ASSEMBLY m4 Theorem 4.1, do not add continuity or measurability of $f$: substitution into an arbitrary function is all that scalar-shift invariance uses. The screen response $f(T)$ in A11 is a separate model input; the algebraic identity $af(T)=a_N$ uses no regularity, but any later monotonicity/asymptotic claim must retain the hypotheses proved or assumed for that particular response.

## 4. Replace AC/BC by an internal lemma

### 4.1 Structural edit

Insert “Scalar contour lemma” before A1 Theorem 1 (or in a mathematical appendix placed before all contour applications in the reading order). Delete the labels **ASSUMPTION AC** and **Background Premise BC** and their two overlapping proof sketches. Replace “By AC” and “by BC” by “by the scalar contour lemma.” In A1 §7 and A6's premise ledger, move scalar contour calculus from “assumed” to “proved in the scalar contour lemma.”

Use this statement:

> **Scalar contour lemma.** Let $h$ be complex differentiable on an open $O\subset\mathbb C$.
> 1. Its piecewise-$C^1$ contour integral is invariant under a homotopy in $O$ with fixed endpoints, and under a homology of closed contours in $O$.
> 2. For a closed piecewise-$C^1$ contour $\Gamma$ and $a\notin\Gamma$, $\nu_\Gamma(a)=(2\pi i)^{-1}\oint_\Gamma(z-a)^{-1}dz$ is an integer, locally constant in $a$. It is zero on the unbounded component and is $1$ inside a positively oriented Jordan contour. On a circle this also follows by direct parametrization.
> 3. If $h$ is rational with poles off $\Gamma$, partial fractions give $\oint_\Gamma h(z)dz=2\pi i\sum_a c_{a,-1}\nu_\Gamma(a)$, where $c_{a,-1}$ is its simple-pole coefficient at $a$. Integration by parts holds on each $C^1$ piece.

### 4.2 Compressed proof fragment

For (1), first prove the triangle estimate. If $T$ and its interior lie in $O$, divide it into four similar triangles and choose a quarter $T_1$ for which $|\int_{\partial T_1}h|\ge4^{-1}|\int_{\partial T}h|$. Iterate to obtain $T_n$ with perimeter and diameter scaled by $2^{-n}$ and $|\int_{\partial T_n}h|\ge4^{-n}|\int_{\partial T}h|$. Let $z_0$ be the common point of the closures. Complex differentiability gives $h(z)=h(z_0)+h'(z_0)(z-z_0)+\varepsilon(z)(z-z_0)$ with $\varepsilon(z)\to0$. The affine part has a primitive, so its closed integral vanishes. Estimating the remainder on $T_n$ gives
$$|\int_{\partial T}h|\le \sup_{z\in T_n}|\varepsilon(z)|\,\operatorname{length}(T)\,\operatorname{diam}(T)\longrightarrow0.$$
Triangulating a polygon therefore gives zero integral around its boundary. On any disk contained in $O$, $F(z)=\int_{[z_0,z]}h(\zeta)d\zeta$ consequently satisfies $F'=h$: apply the triangle result to $F(z+w)-F(z)-\int_{[z,z+w]}h$ and use continuity of $h$ at $z$. A primitive makes the integral of $h$ along a path in that disk depend only on its endpoints.

For a piecewise-$C^1$ homotopy, cover its compact image by finitely many disks in $O$. Subdivide the parameter square so finely that each cell's image lies in one disk. The integral around each cell is zero; adding cell integrals cancels common edges and leaves only the difference of the initial and final path integrals, the fixed-end terms cancelling. This proves (1) without invoking Green's formula or a stronger area-integral theorem.

For (2), parametrize $\Gamma$ on $[0,1]$, put $\eta_a(t)=\int_0^t\gamma'(s)(\gamma(s)-a)^{-1}ds$, and observe that $(\gamma-a)e^{-\eta_a}$ is constant. Since $\gamma(1)=\gamma(0)$, $e^{\eta_a(1)}=1$; hence $\eta_a(1)=2\pi i m$ with $m\in\mathbb Z$. The integral depends continuously on $a$ off $\Gamma$, so the integer is constant on each component. It tends to zero as $|a|\to\infty$, proving zero on the unbounded component. For a geometrically defined positively oriented Jordan contour, add the local crossing computation: at a boundary point with nonzero tangent, rotate and translate so the local contour is the real axis traversed left-to-right with the domain above it. Direct integration on a short symmetric segment, and continuous dependence of the remaining integral, show that the winding number jumps by $1$ from the lower to the upper side. Connectivity of the inside component and the outside value zero give the value $1$. If “positively oriented” is instead defined by winding number $+1$, say so and omit this crossing paragraph.

For (3), complex partial fractions write $h=p(z)+\sum_{a,m\ge1}c_{a,-m}(z-a)^{-m}$. Polynomial terms and terms with $m\ge2$ have explicit primitives on $\mathbb C\setminus\{a\}$, so their closed integrals vanish. The $m=1$ terms give the displayed formula. Parametrized product differentiation proves integration by parts, with endpoint terms cancelling on a closed contour.

**Rigour warning.** The current A1 Green-formula paragraph and A6 deformation paragraph are only sketches. Merely changing their labels from “assumed” to “proved” would not be justified. Include the bisection, disk-cover and winding arguments above (or an equally complete proof), or leave AC/BC explicitly assumed. The rational case in (3) is sufficient for the resolvent algebra; the general holomorphic homotopy statement is needed only where arbitrary holomorphic contour deformation is retained.

## 5. Remove primary decomposition from A1's count proof

Retain A1's proof of idempotency, invariance and (7). Replace the final paragraph of Theorem 1, beginning “For $\lambda\in\Omega$, invertibility …,” by:

> Put $V_+=\operatorname{Ran}P$, $V_-=\ker P$, and $H_\pm=H|_{V_\pm}$. In a basis adapted to $V=V_+\oplus V_-$, $H=H_+\oplus H_-$ and $P=I_{V_+}\oplus0$. Hence $\operatorname{Tr}P=\operatorname{rank}P=\dim V_+$ and $\chi_H=\chi_{H_+}\chi_{H_-}$, where $\chi$ denotes characteristic polynomial. By (7), the roots of $\chi_{H_+}$ are precisely $\sigma_{\rm in}$, while no root of $\chi_{H_-}$ lies in $\sigma_{\rm in}$. Root multiplicities therefore add, and
> $$\sum_{\lambda\in\sigma_{\rm in}}m_{\rm alg}(\lambda,H)
> =\sum_{\lambda\in\sigma_{\rm in}}m_{\rm alg}(\lambda,H_+)
> =\deg\chi_{H_+}=\dim V_+=\operatorname{Tr}P.$$
> Linearity of trace under the finite contour integral gives $N=L_{1,\Gamma}=\operatorname{Tr}P$. $\square$$

This uses only determinant multiplicativity on block-diagonal matrices and the complex root/multiplicity bookkeeping already implicit in the definition of $m_{\rm alg}$. It does **not** use generalized-eigenspace decomposition.

Move the sentence “$\operatorname{Ran}P$ is the sum of the generalized eigenspaces for $\sigma_{\rm in}$” out of the main theorem. If that interpretation is wanted, retain it as a corollary after a separately proved primary-decomposition lemma: factor an annihilating polynomial into coprime powers $(z-\lambda)^{r_\lambda}$; polynomial Bézout (proved by the Euclidean algorithm) splits $V$ into $\ker(H-\lambda I)^{r_\lambda}$, exactly as A1's existing sketch describes. A basis adapted to the kernel flag of $H-\lambda I$ on each summand makes that block triangular with constant diagonal $\lambda$, proving its dimension is the algebraic multiplicity. Do not use the corollary to prove (8), and do not leave complex polynomial splitting implicit if the paper claims every algebraic ingredient from first principles.

Delete “Polynomial primary decomposition” from A1 §7's required-premises table. Optionally add one row: “Generalized-eigenspace interpretation — optional corollary, not used for $N$ or any later regularity result.”

## 6. Dependency order after the edits

Use this forward order:

1. Finite trace cyclicity; rank-trace lemma.
2. Exact two-idempotent identity; minimal one-point overlap theorem; counterexamples.
3. Scalar contour lemma (with winding computation).
4. Riesz idempotency and invariant-block spectra; characteristic-polynomial count.
5. Continuous-$f$ definition and fixed-contour regularity; constancy of $N$ using connectedness only at this last step.
6. Holomorphic/logarithmic records and their branch hypotheses; direct-circle examples may alternatively be proved independently, as in B3.

Reading backwards: source response needs the scalar contour and resolvent lemmas, not primary decomposition; overlap needs no contour at all; regularity of $L_f$ needs no Cauchy formula; $Z$ does need its branch. These separations should be stated at section openings so later physical sections cannot accidentally inherit stronger mathematical premises.

## 7. Final minimal ledger and unsafe shortcuts

The finite local overlap theorem assumes only: finite matrices, a path defined near $0$, local idempotence, and differentiability at $0$. The contour continuation theorem assumes: a common resolvent-free finite contour, the asserted regularity of $H$, compactness where a uniform estimate is required, continuity of fixed $f$ on the contour, and connectedness only for global constancy of $N$. A logarithmic record additionally assumes its explicitly defined holomorphic branch.

Shortcuts that would break rigour:

* deleting equal real trace from the unrelated two-idempotent specialization without changing its formula;
* deleting the base derivative while retaining $D$ or the normalized quadratic limit;
* replacing one-point differentiability by a global $C^1/C^2$ assumption and claiming this is minimal;
* dropping holomorphy/branch conditions from $Z$ or from a functional-calculus evaluation merely because (14) works for continuous $f$;
* adding regularity to ASSEMBLY m4's arbitrary commutator-only $f$;
* relabeling AC/BC as proved while retaining only their existing sketches;
* proving the generalized-eigenspace range statement merely from the two spectral inclusions, or silently retaining primary decomposition after deleting it from the ledger;
* using B3's direct-circle computation as a proof for arbitrary Jordan contours.

All new references above are internal section/lemma references. No literature citation, external theorem citation, numerical corroboration, or physical identification is introduced. No Lean formalization was run; these are manuscript-level algebraic and analytic proofs, not a claim of kernel verification.
