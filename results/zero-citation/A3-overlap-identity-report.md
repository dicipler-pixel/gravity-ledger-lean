.ultramath/smxx6xie6/m3/REPORT.md

# REPORT — A3: exact overlap and differentiable local cap excess

**Proof fragment:** `.ultramath/smxx6xie6/m3/proof.md`

## Proved

1. For arbitrary finite complex idempotents $A,B$, proved
   $$2\operatorname{Re}\operatorname{Tr}(AB)=\operatorname{Re}\operatorname{Tr}(A+B)-\operatorname{Re}\operatorname{Tr}((B-A)^2),$$
   with the stated equal-real-trace specialization $\operatorname{Re}\operatorname{Tr}(AB)=k-\tfrac12\operatorname{Re}\operatorname{Tr}((B-A)^2)$.
2. For a locally idempotent matrix path differentiable **only at the base point**, proved
   $$\lim_{t\to0,\,t\ne0}\frac{O(t)-k}{t^2}=-\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)=-g(D,D),$$
   together with the exact remainder formula and $O(t)=k-g(D,D)t^2+o(t^2)$.
3. If $g(D,D)<0$, proved two-sided strict excess on a deleted neighborhood, with the quantitative consequence $O(t)-k>\tfrac12(-g(D,D))t^2$ after shrinking the neighborhood. Proved that a local upper cap forces $g(D,D)\ge0$.
4. Proved internally that the separate local equal-real-trace premise is redundant: an idempotent has integer trace $\operatorname{Tr}A=\operatorname{rank}A$, and continuity at the base point fixes that integer locally. The argument needs neither global path continuity nor a second derivative.
5. Supplied and checked an explicit rank-one oblique example with $D^2=0$ but excess $t^3/(1-t^3)$. Thus $g(D,D)=0$ does not decide the cap: this example has positive excess for $t>0$ and negative excess for $t<0$, while a constant path has zero excess.

## Premises

The proof uses only finite dimension, a real path defined near $0$, local idempotence, and entrywise differentiability at $0$. The literal equal-trace formulation is also retained, but that premise is proved redundant. Trace cyclicity, rank-trace evaluation, similarity invariance, and every limit step are proved in the fragment. Self-adjointness, positivity, $C^1$/$C^2$ regularity, analyticity, a contour representation, and spectral isolation are not used. The complete premise-status table is §5 of `proof.md`.

## Verification and limitations

An independent SymPy exact calculation returned zero for $P(t)^2-P(t)$, trace $1$, $D=\left(\begin{smallmatrix}0&i\\0&0\end{smallmatrix}\right)$, $D^2=0$, and excess series $t^3+O(t^6)$ for the null-direction example. This calculation checks the example; the written arguments are the proofs. No Lean formalization was performed.

Not proved: a global overlap cap, a sufficient criterion at a null direction, a finite-displacement onset formula, or any gravitational statement. The result is strictly the local finite-dimensional overlap theorem and its corollary.
