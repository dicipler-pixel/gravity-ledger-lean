.ultramath/smxx6xie6/m9/REPORT.md

# A9 report

Proof fragment: `.ultramath/smxx6xie6/m9/proof.md`.
Numerical controls: `.ultramath/smxx6xie6/m9/checks.txt`.

## Proved

- Exact invariance $[K+cI,(K+cI)^\dagger]=[K,K^\dagger]$, hence invariance of every functional depending only on that commutator; the required scope is explicit.
- Positive semidefiniteness and the rank bound $\operatorname{rank}\Sigma\le\min(p,2m)$ for the conjugated spectral-gradient Gram form, with counterexamples to automatic rank one and to “nonreal implies bilinear indefinite.”
- The corrected two-sided finite-order lapse theorem: nonnegative order is $2m$, and $\sqrt\lambda\sim\sqrt c\,|t|^m$. Higher-order, flat, and one-sided limitations are explicit.
- Exact regional identities $C_A-C_A^2=B_AB_A^\dagger$, $N_A=\sum_{x\in A}\Pi_{xx}$, and $F_A=\|B_A\|_F^2$.
- The self-contained inequality $h(\nu)\le\sqrt2\sqrt{\nu(1-\nu)}$, yielding $S_A\le\sqrt2\|B_A\|_1$ and $F_A\le\|B_A\|_1\le\kappa_A$.
- Exact count volume under constant diagonal density, and area upper bounds under an explicit boundary-block bound, exponential kernel locality, or finite range. A conditional eigenvalue-count criterion for logarithmic corrections is also proved.

## Verification

Random orthogonal-projector checks passed: maximum compression-identity residual $1.35\times10^{-15}$; entropy/fluctuation trace-norm inequalities and the row bound held to roundoff. The lattice $\ell^1$-sphere formula was checked exactly for $d=1,\dots,4$ and $k=1,\dots,5$. No Lean was used; the proofs are analytical and fully displayed.

## Not proved

No Hamiltonian-gap-to-locality theorem, nonzero area lower bound/asymptotic coefficient, model-specific gapless $\ell^{d-1}\log\ell$ law, or printed numerical slope is claimed. No physical cosmological constant, horizon/lapse identification, or gravitational field equation follows.
