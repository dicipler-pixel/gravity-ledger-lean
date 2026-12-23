.ultramath/smxx6ypwi/m5/REPORT.md

# B3 report: moving wall, contour count, and trace-log

## Established independently

Starting from the definitions of $P$, $g$, and the scalar contour record, I proved:

1. $P^2=P$ and $\operatorname{Tr}P=1$ on the full stated parameter box.
2. By factoring $P_z$ and $P_w$ into nilpotent column-row products,
   $$g(0,y)=(1-y^3)^{-2}\operatorname{diag}(1,-2y),\qquad
   \det g(0,y)=-2y(1-y^3)^{-4}.$$
   Thus the form is positive definite for $y<0$, rank-one semidefinite at $y=0$, and indefinite for $y>0$. The crossing is transverse because $\partial_y\det g(0,0)=-2$.
3. The wall tangent is nonzero:
   $$D_y(0,0)=\begin{pmatrix}0&0\\i&0\end{pmatrix},\qquad D_y(0,0)^2=0.$$
4. $H=\lambda P+\mu(I-P)$ is diagonalizable throughout the box, with separated eigenvalues $\lambda=2+y/10$ and $\mu=5+y/5$; their separation is $3+y/10$. No exceptional-point hypothesis or generic codimension argument is needed.
5. The explicit resolvent is
   $$(\zeta I-H)^{-1}=P/(\zeta-\lambda)+(I-P)/(\zeta-\mu).$$
   Direct power-series integration around the stated circle proves, on both sides and at the wall,
   $$\frac1{2\pi i}\oint R=P,\qquad N=1,\qquad Z=\operatorname{Log}(2+y/10).$$
   In particular $Z(0)=\log2$ and $Z'(y)=1/(20+y)>0$, so $Z$ genuinely moves while $N$ stays fixed.

The argument is self-contained in `proof.md`; unlike the source's proof display, it uses nilpotent tangent factors and proves the required circular-contour identities by uniformly convergent expansions rather than appealing to functional calculus.

## Exact counterexamples found

For $a_s=1-s^3$, the exact moving matrix
$$H(0,s)=\begin{pmatrix}
5+s/5-(3+s/10)/a_s&-i(3+s/10)s^2/a_s\\
-i(3+s/10)s/a_s&5+s/5+(3+s/10)s^3/a_s
\end{pmatrix}$$
has eigenvalues $2+s/10$ and $5+s/5$. At $s=0$ it is exactly $\operatorname{diag}(2,5)$, although $\det g=0$. This family refutes the general claims “metric wall implies exceptional point” and “metric wall implies singular count or trace-log.” The nonzero nilpotent $D_y(0,0)$ above refutes “null trace-form tangent implies zero chart tangent.” These stronger claims are not asserted by Edition 8.

## Fresh numerical verification

`wall_check.py` was written independently, run with exit status zero, and its raw output saved as `wall_check.out`. It combines symbolic assertions with direct 2048-node resolvent quadrature. At $y=-0.2,0,0.2$:

- exact determinants: $0.3874519606187053$, $0$, $-0.41306015408691305$;
- eigenvalue separations: $2.98$, $3.00$, $3.02$;
- count: $1$ at all three points, maximum quadrature error $1.78\times10^{-15}$;
- trace-log: $0.6830968447064438$, $0.6931471805599453$, $0.7030975114131134$, maximum quadrature error $1.12\times10^{-15}$;
- maximum projector-quadrature error: $6.67\times10^{-16}$.

SHA-256:
- `wall_check.py`: `a9908ca865ef6ee697a312e66390fab54df056a586a5117884402dff80246e6b`
- `wall_check.out`: `afe2378c9c5ef0cae54e552a9689a89200c02796c5c720cc39687016670dd456`

## Premise list

**PROVED HERE:** chart regularity, idempotency and rank, all tangent traces, the determinant/sign transition, transversality, nonzero null tangent, spectral separation and diagonalizability, explicit resolvent, contour inclusion, logarithm analyticity, and the exact projector/count/trace-log integrals.

**ASSUMED:** no extra spectral or geometric theorem. The parameter box, fixed circle, and principal logarithm are stated data. Only finite matrix algebra, trace cyclicity, differentiation, and elementary power-series convergence are used. Numerical quadrature is corroboration, not a premise.

## Edition 8 correctness and scope

I found no false statement in Theorem 16 or in its count and trace-log assertions, so no correction to that theorem is indicated. The example does not derive a gravitational field equation, identify the chart wall with a horizon, or prove regularity of arbitrary trace-logs at arbitrary metric walls.

## Files

- `.ultramath/smxx6ypwi/m5/proof.md` — complete independent derivation and premise ledger.
- `.ultramath/smxx6ypwi/m5/wall_check.py` — fresh symbolic and direct-contour script.
- `.ultramath/smxx6ypwi/m5/wall_check.out` — exit-zero raw numerical output.
