.ultramath/smxx6xie6/m12/REPORT.md
# A7 report

Proved in [proof.md](proof.md), from numbered definitions P1--P7 and without citations:

1. The inverse and full log-determinant differential identities, including $\partial_s\partial_t\log\det(K+sE_i+tE_j)|_0=-G_{ij}G_{ji}=-G_{ij}^2$.
2. Unique elimination of the positive quadratic energy, $\phi_*=GJ$ and $\mathcal E_*=-J^TGJ/2$, its pair term $-q_1q_2G_{ij}$, and the position-dependent force $F_x=\tfrac12J^T(\partial_xG)J$. Conditional Poisson and Yukawa forces and the Gaussian partition identity are derived, with their physical premises kept explicit.
3. The selected simple-eigenvalue Hessian with the projector-derivative term. For $K=\begin{pmatrix}2&1\\1&3\end{pmatrix}$, exact differentiation separates the eliminated-energy Hessian $1/5$, full log-det Hessian $-1/25$, and lower-selected-log Hessian $(\sqrt5-1)/50>0$.
4. Elimination of the hidden block, yielding $\mathcal K(t)=Be^{-itD}B^\dagger$, $\mathcal K(0)=BB^\dagger$, $\|[H,P]\|_F^2=2\operatorname{Tr}\mathcal K(0)$, and $q([H,P])=-\operatorname{Tr}\mathcal K(0)$, $q(-i[H,P])=+\operatorname{Tr}\mathcal K(0)$.

Failed directions are explicitly countered: a trace-log Hessian is not a spatial force; dropping the selected-projector derivative changes even the sign; $\mathcal K(0)$ does not determine $\mathcal K(t)$; and dropping positive definiteness destroys minimization/Gaussian convergence.

[verification.txt](verification.txt) records successful exact SymPy checks of the three Hessian values and block norm/sign identities. No Lean was used. No gravitational field equation, continuum Green function, universal mass coupling, or value of $G_N$ is claimed as proved; the inverse-square statement is conditional on the listed physical premises.
