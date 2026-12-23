.ultramath/smxx6ypwi/m7/REPORT.md

# B7 report: independent neutrino-cut reconstruction

## Established

The complete argument is in `.ultramath/smxx6ypwi/m7/proof.md`.

- Proved all seven expressions for the cut weight from the residual vector $r=QHu$: $\|PHQ\|_F^2=\|r\|^2=\tfrac12\|[H,P]\|_F^2=\operatorname{Tr}BB^*=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H)$. The commutator is explicitly $\left(\begin{smallmatrix}0&-r^*\\r&0\end{smallmatrix}\right)$ and its square has diagonal blocks $-r^*r$ and $-rr^*$.
- Separated hypotheses: arbitrary orthogonal rank suffices for the block/Frobenius/trace/q identities; rank one is needed only for the residual-vector and scalar variance forms.
- Derived $c_0^2=1/3$ and $c_1^2=4/15$ by direct elementary integration, hence $E_B=k^2/3$. The identification $c_s=1/\sqrt3$ is algebra; calling it a physical sound speed is a model calibration.
- Proved the tridiagonal link sum entry by entry and substituted both rate profiles to obtain $\kappa^2k^2/3$ and $k^2\kappa_1^2/3+4k^2(\kappa_2-\kappa_1)^2/15$.
- Proved the speed limit with the corrected $+2\operatorname{Im}(\overline{\langle u|v\rangle}\langle r|w\rangle)$ derivative, and first obtained the stronger bound $\dot A^2\le4E_BA(N-A)$. Used $\|Qv\|^2=N-A\le1-A$.
- Characterized equality in the nontrivial case and exhibited an exact two-level family for which equality holds identically.

My derivation differs in organization by starting with $Hu=\alpha u+r$, retaining $N$ through the speed estimate, proving equality conditions, deriving the two angular coefficients directly, and computing link contributions as upper/lower entry pairs.

## Exact counterexamples found

All matrices and arithmetic are in `proof.md`, Section 5.

1. **Positive-operator reading of $\Gamma$ is false:** $H=0$, $\Gamma=((2,1),(1,1))$, $P=\operatorname{diag}(1,0)$, $v(0)=(1,1)^T/\sqrt2$. Here $\Gamma$ has eigenvalues $(3\pm\sqrt5)/2>0$, but $E_B=0$, $\dot A(0)=-1$, and $\dot N(0)=-2$. Thus the proposed bound reads $1\le0$ even while the norm initially decreases. Correct by taking a nonnegative scalar rate, or by requiring $P\Gamma Q=0$ and positivity of $\Gamma$ on $\operatorname{Ran}Q$.
2. **Dropping Hermiticity destroys the identity chain:** $H=((1,2),(0,3))$ gives the respective values $4,0,2,0,0,0,0$.
3. **Dropping nonnegative damping fails:** $H=\sigma_x$, $\Gamma=-1$, generator $M=((0,-i),(-i,1))$. At $t=2\pi/\sqrt3$, $v=-e^{\pi/\sqrt3}e_0$, $\dot A=0$, and the right side is negative.
4. **Dropping initial normalization fails:** $H=\sigma_x$, $\gamma=0$, $v(0)=2e_0$ gives $A=2$, $\dot A=-4$, and right side $-8$ at $t=\pi/4$.

## Edition-8 scope verdict and premises

No finite Hermitian/rank-one algebraic identity above was found false. Proposition 36 is correct under the scalar-rate reading. It is false under an arbitrary positive-operator reading, with the exact counterexample above; the damping type must be declared. The general infinite-chain form of Proposition 35 needs a finite-Frobenius/convergent-sum hypothesis, although the one- and two-rate applications have finite support and are unaffected. The full proved-versus-calibrated premise ledger is `proof.md`, Section 6. No external theorem is needed beyond the elementary facts proved inline. No gravitational conclusion is drawn.

## Independent computation

Fresh script: `.ultramath/smxx6ypwi/m7/check_b7.py`.
Exit-0 output: `.ultramath/smxx6ypwi/m7/check_b7.out`.

It verifies a non-diagonal Hermitian example, both angular coefficients, the symbolic four-node link identity, exact unitary saturation, and the counterexample arithmetic. Final line: `ALL EXACT ASSERTIONS PASSED`.

SHA-256:

- script: `fa971b1036c4d715ec13e6ac42c1f869b20b67d99b98e8909389c653ae21f97e`
- output: `3319012225112ba0b29dc3a7d75b6c7482ba06bb3a0ac8b4e93280a2d5bc35b6`

Quoted external trajectory maxima and physical collapse numbers were not recomputed and are not used in any proof here.
