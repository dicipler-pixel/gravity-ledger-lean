.ultramath/smxx6ypwi/m6/REPORT.md

# B9 report

## Established independently

`proof.md` contains the complete self-contained fragment.

* Proved $[K+zI,(K+zI)^\dagger]=[K,K^\dagger]$ for every complex $z$, and hence invariance of **every** functional depending only on that commutator. This is stronger than invariance of one norm.
* Proved positivity and the real-kernel formula for the conjugated spectral-gradient Gram form directly from $\|Av\|^2$.
* Proved that every two-sided smooth nonnegative scalar with a finite-order zero has even order. Applied to a fixed-direction Gram quadratic form identified with squared lapse, this excludes a simple (non-extremal-type) zero, but not zeros of order four or higher.
* Derived conditional lattice-point/Riemann-sum asymptotes: count has a volume term, and raw trace-log generically also has a volume term $\ell^d\int_\Omega\log\rho$. A trace-log area law therefore needs an additional subtraction or cancellation and further spectral hypotheses.

## Exact counterexamples found

All matrices and assertions are also checked symbolically in `verify.py`.

* Non-scalar insertion: $K_\lambda=\begin{pmatrix}\lambda&1\\0&0\end{pmatrix}$ has $[K_\lambda,K_\lambda^\dagger]=\begin{pmatrix}1&-\lambda\\-\lambda&-1\end{pmatrix}$ and half squared Frobenius norm $1+\lambda^2$ for real $\lambda$. Scalar-insertion blindness does not extend to arbitrary insertions.
* Paired spectrum: gradients $(1,i)$ and $-(1,i)$ give conjugated $\Sigma=2I$, so spectral pairing alone does not force real rank one. Their unconjugated form is $T=\operatorname{diag}(2,-2)$, an exact indefinite counterexample to positivity without conjugation.
* Entrywise zero-order reading: $A(t)=\begin{pmatrix}t&t^2\\0&t^2\end{pmatrix}$ gives $\Sigma(t)=\begin{pmatrix}t^2&t^3\\t^3&2t^4\end{pmatrix}$, with $\det\Sigma=t^6$. This is two-sided smooth and positive semidefinite, but its off-diagonal zero has odd order three.
* Missing two-sided lapse premise: on $t\geq0$, $A(t)=(\sqrt t)$ gives the Gram squared lapse $N^2(t)=t$, a simple zero. Differentiability at the boundary is exactly what fails.
* Universal trace-log-area reading: $H_\ell=2I_{\ell^d}$ has $N_\ell=\ell^d$ and $Z_\ell=\ell^d\log2$. In particular $H_2=2I_4$ in dimension two has count four and trace-log $4\log2$. Unit-mode augmentation changes count while leaving trace-log fixed; positive scaling leaves count fixed while changing trace-log.

## Premise list

`proof.md` section 4 separates proved statements, conditional derivations, and assumptions. The essential extra premises are: scalar-only insertion and commutator-only dependence for the $\Lambda$ exclusion; existence of spectral derivatives; exact lapse identification, two-sided smoothness, finite order, and the simple-zero definition of non-extremality; and, for area/numerical claims, the operator, observable/subtraction, log branch, boundary conditions, spectral asymptotics, ultraviolet regime, and raw fitting data.

## Edition 8 corrections

* Proposition 18 is correct, but Appendix D item 5 needs “solely of the commutator” and “scalar identity insertion only”; it does not constrain other physical $\Lambda$ couplings.
* Proposition 19's positivity is correct. Its even-order wording must concern nonnegative fixed-direction quadratic forms, not arbitrary matrix entries.
* Appendix D item 6 is false without the two-sided/finite-order/lapse-identification qualifications; the corrected statement is in `proof.md` section 2.4.
* Appendix D item 4's headline is not a universal raw-trace identity. The printed slopes were not numerically reproduced here and should remain model-specific numerical claims, not deductions from the finite propositions.

## Verification

Ran `python3 verify.py | tee verify.out`; exit status was zero and the final line is `ALL EXACT B9 CHECKS PASSED`.

* `verify.py` SHA-256: `49e73b33bbc0d1ddf9bffe336347d0c3284372059f8a5689bf3e2312137b64ed`
* `verify.out` SHA-256: `2abfa3dfaea42dbad4635645e6c26c02ca83093f92264e5ba5d9e066fd8183ff`

No Lean development was needed. No gravitational field equation or physical lapse identification is claimed, and the manuscript's lattice slopes were not independently rerun.
