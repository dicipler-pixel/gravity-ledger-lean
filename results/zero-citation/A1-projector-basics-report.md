.ultramath/smxx6xie6/m1/REPORT.md
# A1 report

Proof fragment: `.ultramath/smxx6xie6/m1/proof.md`.

## Proved

- The finite Riesz integral is idempotent, commutes with the generator, has the stated inside/outside spectral ranges, and has trace equal to rank and to the enclosed algebraic multiplicity.
- Fixed-contour continuation: explicit resolvent estimates, continuity and Lipschitz bounds for $P$ and $L_f$, inherited $C^r$/analytic regularity, the derivative formula $\partial_iP=(2\pi i)^{-1}\oint R(\partial_iH)R\,dz$, and constancy of $N$.
- The full off-diagonal tangent decomposition and $g_{ij}=\tfrac12\operatorname{Re}\operatorname{Tr}(X_iY_j+Y_iX_j)$; the proved auxiliary relation is $(\operatorname{Re}Q_{ij}+\operatorname{Re}Q_{ji})/2=g_{ij}$.
- Positive semidefiniteness for Hermitian tangents, with nullspace exactly the kernel of the derivative map. The entire orthogonal-projector slice is identified with off-diagonal Hermitian blocks, has real dimension $2k(n-k)$, and satisfies $q(D_X)=\|X\|_F^2$.
- An exact integrable $2\times2$ counterexample showing that a Hermitian base projector alone does not imply tangent positivity: the displayed tangent has $q(D)=-1$.

## Checks actually run

Exact SymPy checks passed for idempotency, rank, derivative, and negative trace square in the counterexample. Random finite-matrix checks passed for the block decomposition and $Q$ identities. A numerical contour integral for a $2\times2$ Jordan block at $2$ plus an exterior eigenvalue recovered the spectral projector with error $2.32\times10^{-16}$. No Lean development was produced and no formal-verification claim is made.

## Premises and limits

The proof fragment contains its numbered definitions and a complete premises list. The principal named analytic assumption is scalar holomorphic contour deformation plus the winding-number integral (AC), with a self-contained proof sketch. Polynomial primary decomposition/generalized-eigenspace dimension and elementary differentiation/integration facts are also explicitly listed. The work is finite-dimensional. It does not prove the full complex-idempotent neutral signature, restricted-probe inertia, any infinite-dimensional trace result, or any gravitational field equation.
