.ultramath/smxx6xie6/m7/REPORT.md

# A6 report

## Proved

`proof.md` derives the selected trace-log source identity
$$dZ_C[B]=\operatorname{Tr}(P_CK^{-1}B)$$
for arbitrary finite invertible $K$ and arbitrary fixed $B$, under an explicitly defined admissible contour and analytic-log branch. The proof includes the uniform resolvent expansion, trace cyclicity, integration by parts, and the direct identity $(2\pi i)^{-1}\oint z^{-1}R(z)\,dz=P_CK^{-1}$. It does not diagonalize $K$ or differentiate eigenvectors, so degeneracies and Jordan blocks are covered.

It also proves:
- the full-spectrum specialization $P_C=I$ and $dZ[B]=\operatorname{Tr}(K^{-1}B)$, independently checked by expanding $\det(I+tX)=1+t\operatorname{Tr}X+O(t^2)$;
- the finite Hermitian spectral resolution from a Rayleigh-maximum argument;
- $q_C(b)=\sum_{\lambda\in J}\lambda^{-1}\|P_\lambda b\|^2\ge0$, with nullspace exactly $\ker P_C$;
- complete probe tomography, including the sign $-2\operatorname{Im}A_{ij}$ for the probe $e_i+ie_j$, and support projection $P_C$;
- the general diagonalizable oblique response $\sum_{a\in J}\lambda_a^{-1}(b^\dagger r_a)(\ell_ab)$;
- the stated oblique counterexample: $q_C(1,1)=-1$, independently confirmed by $\lambda_-'(0)=-2$ from the exact characteristic polynomial.

## Premises and limits

Every premise is numbered in `proof.md` §7. The only background assumptions are explicitly named BC (basic contour calculus) and EV (extreme value on a finite unit sphere), each with a self-contained proof sketch. The analytic-log/contour separation and positive self-adjointness hypotheses are stated separately; positivity is not asserted without the latter.

No infinite-dimensional extension, physical calibration, spatial force, or gravitational field equation is proved. No literature citation or Lean declaration is used.

## Checks run

Exact symbolic checks passed for the oblique matrices, characteristic polynomial, and eigenvalue derivative. Independent numerical contour checks passed:
- oblique selected response: $-1.00000000017$ (exact $-1$);
- nonnormal Jordan full-log response: $1.75000000027$ (exact $7/4$);
- positive Hermitian complex-source response: $0.72360679779$, matching the spectral calculation $0.72360679775$.

The numerical checks are corroboration only, not premises of the proofs.
