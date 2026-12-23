# Exact Direction-F edits

## F-1 — REQUIRED rigour fix (self-containment; not a mathematical error)

**File:** `results/zero-citation/single-paper.md`  
**Generator/source:** make the equivalent replacement in the accepted fragment that supplies these lines, then regenerate; do not hand-edit only the generated file.  
**Location:** line 234, Section 1, Lemma 1.4 (scalar contour calculus).  
**Demonstrated issue:** the proof says “Fubini's theorem … give[s]” the rectangle identity. No earlier statement or proof of that result occurs. The theorem name is not itself a citation, but the unreduced invocation falls short of the stated fully derived standard.

**Exact old text (lines 234–239):**

```markdown
*Proof.* For a rectangle $R$, Fubini's theorem and the one-variable fundamental theorem give
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Indeed, applying the same calculation to $P\,dx+Q\,dy$ proves the rectangle identity $\oint(P\,dx+Q\,dy)=\iint(Q_x-P_y)\,dx\,dy$; substituting $h\,dz=(u+iv)(dx+i\,dy)$ gives the displayed formula. Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations.
```

**Exact replacement:**

```markdown
*Proof.* Let $R=[a,b]\times[c,d]$ and let $P,Q$ be $C^1$ on a neighborhood of $R$. Parametrizing the four oriented sides and applying the one-variable fundamental theorem on each slice give
$$
\oint_{\partial R}P\,dx+Q\,dy
=\int_c^d\!\!\int_a^b Q_x(x,y)\,dx\,dy
-\int_a^b\!\!\int_c^d P_y(x,y)\,dy\,dx.
$$
Each iterated integral here equals the corresponding rectangle Riemann integral. Indeed, uniform continuity makes the values on a sufficiently fine cell differ by less than any prescribed $\varepsilon$; thus an arbitrary rectangular Riemann sum is approximated by one using paired slice samples, and that double sum can be evaluated successively. Consequently
$$
\oint_{\partial R}P\,dx+Q\,dy=\iint_R(Q_x-P_y)\,dx\,dy.
$$
Substituting $P=h$ and $Q=ih$, equivalently $h\,dz=(u+iv)(dx+i\,dy)$, gives
$$
\oint_{\partial R}h(z)\,dz=2i\iint_R\partial_{\bar z}h(x+iy)\,dx\,dy,
\qquad \partial_{\bar z}h=\tfrac12(\partial_x+i\partial_y)h.
$$
Holomorphy means $\partial_{\bar z}h=0$, so the integral around a rectangle in $O$ vanishes. Subdividing a homotopy rectangle into sufficiently small rectangles, each lying in a disk contained in $O$, and cancelling common edges proves homotopy invariance; approximation of piecewise-$C^1$ boundary maps by polygonal maps handles the boundary parametrizations.
```

The replacement proves exactly the rectangle identity used by the existing proof and leaves the remainder of Lemma 1.4 unchanged.

## Other findings

No other REQUIRED or OPTIONAL edit is warranted by Direction F. In particular, do **not** delete the eponymous mathematical terminology or the physical non-derivation appendices: they are not citations, and they prevent overclaims.

## Acceptance after edits

After F-1 is applied to the source fragment and the deterministic paper is regenerated, **accept from Direction F**. There is no FATAL/math-error finding in this audit.
