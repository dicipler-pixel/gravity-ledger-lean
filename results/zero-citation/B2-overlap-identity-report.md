.ultramath/smxx6ypwi/m4/REPORT.md

# B2 result

## Established

I independently proved the exact identity for any two finite idempotents with equal real trace, then derived the normalized quadratic overlap limit from entrywise differentiability at one base point. A negative tangent value $g(D,D)$ forces strict cap excess on both sides; an upper local cap forces $g(D,D)\ge0$. I also proved that local equal real trace is redundant: idempotency plus continuity at the base makes the integer-valued rank/trace locally constant. No second derivative, analyticity, contour hypothesis, or positivity premise is needed.

The complete self-contained argument is in `proof.md`. Fresh exact SymPy checks are in `verify_overlap.py`, with exit-0 output in `verify_overlap.out`; all idempotency, derivative, overlap, and finite-step assertions passed.

## Counterexamples found

All are rank-one $2\times2$ idempotents based at $E=\operatorname{diag}(1,0)$; exact matrices and calculations are displayed in `proof.md`.

1. $P_-(t)=((1+t^2,t),(-t-t^3,-t^2))$ has $g=-1$ and overlap $1+t^2$, confirming two-sided excess and refuting an oblique orthogonal-cap interpretation.
2. $P_0(t)=((1+t^3,t),(-t^2-t^5,-t^3))$ has $g=0$ but excess $t^3$, so nonnegative tangent form does not imply a two-sided local cap.
3. $P_{0+}(t)=((1+t^4,t),(-t^3-t^7,-t^4))$ has $g=0$ and excess $t^4>0$ on both sides, so two-sided excess need not come from a negative quadratic direction.
4. $R(t)=((1,t),(0,0))$ has $g=0$ and overlap identically $1$, so null quadratic form does not force excess.
5. $P_+(t)=((1-t^2+t^4,t),(t-2t^3+2t^5-t^7,t^2-t^4))$ has $g=+1$, excess $t^2(t^2-1)$, cap exactly for $|t|\le1$, and failure for $|t|>1$. At $t=\sqrt2$ it is exactly $((3,\sqrt2),(-3\sqrt2,-2))$, idempotent, with overlap $3$ and excess $2$. Thus positive local quadratic behavior gives no global cap, onset, or nesting.

## Premise list

PROVED HERE: trace cyclicity; rank/trace local constancy; exact overlap identity; difference-square limit; two-sided negative-direction excess; necessary nonnegativity under a local cap.

ASSUMED: finite complex matrices, local idempotency, and entrywise differentiability at the single base point. Local equal real trace may be removed as a separate assumption. Orthogonal-projector hypotheses belong only to the separate elementary cap comparison, not to the oblique theorem.

## Edition 8 audit

Theorem 8 and Corollary 9 are correct as printed. I found no false statement in their actual scope. The stronger statements that nonnegativity is sufficient, that $g=0$ decides the excess, or that positive local behavior controls finite displacement are false, with the exact counterexamples above. My route differs by eliminating the equal-trace premise explicitly and by classifying null and global behavior with new polynomial examples rather than relying on a wall computation or a $C^2$ expansion.
