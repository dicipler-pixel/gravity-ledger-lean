.ultramath/smxxaustm/m2/edits.md

# Exact edits — Direction B

## E-B1 — REQUIRED rigour fix (domain misstatement; non-fatal to the lemma)

**Integrated file:** `results/zero-citation/single-paper.md`, line **1094**, Lemma **R.19**, immediately before (R.15).  
**Accepted-source location for regeneration:** `results/zero-citation/D3-reciprocity-wall-source-paper_part.md`, line **484**.

Replace exactly:

```tex
On and inside $\Gamma$,
```

with:

```tex
On $\Gamma$,
```

The proof only uses the expansion on the contour. If an interior statement is desired instead, retain “On and inside $\Gamma$” only after replacing $(r/2)^me^{im\theta}$ in (R.15) by $((\zeta-2)/2)^m$ and rewriting the Fourier multiplication argument separately on $\Gamma$; the one-line contour-only edit is simpler and sufficient.

## Explicitly retain the current contour series

**Do not alter** `single-paper.md:1087-1090` or D3 source lines 477–480. With $\zeta=2+re^{i\theta}$ and $s=b-2$,

$$
\zeta-b=re^{i\theta}-s,
$$

so the manuscript's display

$$
\frac{d\zeta}{\zeta-b}
=-\frac{ir}{s}\sum_{n=0}^\infty(r/s)^ne^{i(n+1)\theta}\,d\theta
$$

is correct. At $b=5$, $r=1/2$, $\theta=0$, the actual quotient and the summed printed series are both $-i/5$. The initially proposed coefficient edit is withdrawn.

## Acceptance after edit

After E-B1, Direction B has **no outstanding defect**. The integrated draft is acceptable with respect to the assigned Riesz/resolvent, reciprocity determinant, proxy, moving-wall/contour-record, and first/second source-response audit. This is not a substitute for the other seven audit directions.
