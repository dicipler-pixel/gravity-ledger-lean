.ultramath/smxx6ypwi/m12/REPORT.md

# B12 — zero-citation outline

## What was established

`proof.md` is the assembly skeleton in dependency order. It defines the finite operator objects first, then gives proof routes for the tangent signature, exact overlap, reciprocity, contour continuation, moving wall, clock/stress statements, entropy obstruction, source response, static-energy bridge, cut identities, speed bound, conditional curvature coefficients, thermal screen limits, and Gaussian log-odds. Every item is marked PROVED HERE, ASSUMED, COMPUTED HERE, or REMOVE. The final ledger separates the finite mathematics from the physical premises.

The independent derivations use: positive and negative tangent subspaces $(U,U^\dagger)$ and $(U,-U^\dagger)$; the exact difference-square overlap identity; scalar convexity for relative-entropy positivity; a second-resolvent integral for source response; and $N=\|v\|^2\leq1$, $\|Qv\|^2=N-A\leq1-A$ for the kept-population estimate. The latter has the required $\dot A=2\operatorname{Im}(\overline{\langle u|v\rangle}\langle u|Hv\rangle)$ sign. No Lean was used and no formal-verification claim is made.

`checks.py` is a fresh exact SymPy and deterministic NumPy check. `checks.out` records exit-zero output. It verifies the exact negative tangent at an orthogonal base, the negative oblique response, both commutator conventions, the rational finite-step wall excess, the $17/24$ constant-curvature coefficient, and 400 speed-bound samples.

## Counterexamples found or independently reconstructed

All matrices and computations are in `proof.md`, section 12:

1. **C1:** $P(t)=(1-2t^2)^{-1}\begin{pmatrix}1&-2t\\t&-2t^2\end{pmatrix}$ is idempotent, $P(0)$ is orthogonal, and $q(P'(0))=-2$. Thus a self-adjoint base alone does not imply tangent positivity or causally explain restricted inertia.
2. **C2:** $K=\begin{pmatrix}2&9\\0&5\end{pmatrix}$, $P_C=\begin{pmatrix}1&-3\\0&0\end{pmatrix}$, $b=(1,1)^T$ give $b^\dagger P_CK^{-1}b=-1$ despite eigenvalues $2,5$.
3. **C3:** for $H=\begin{pmatrix}0&i\\-i&0\end{pmatrix}$ and $P=\operatorname{diag}(1,0)$, using upper-right $B$ in the cut-$B$ block formula gives $-[H,P]$. The corrected global convention is $B=QHP$, $H=\begin{pmatrix}A&B^\dagger\\B&D\end{pmatrix}$, $[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix}$, with square $\operatorname{diag}(-B^\dagger B,-BB^\dagger)$.
4. **C4:** a constant functional of $[K,K^\dagger]$ refutes the literal “no functional can carry $\Lambda$” headline. The valid theorem is invariance under $K\mapsto K+cI$.
5. **C5:** $\Sigma(t)=t^2$ from spectral gradient $a(t)=t$ shows what the Gram calculation proves; it does not define a spacetime lapse without additional structure.
6. **C6:** full-spectrum $K=\operatorname{diag}(2,3)$ gives $N=2$, $Z=\log6$ with no region or area; direct sums scale both records. No universal count-volume/trace-log-area theorem follows.

The moving-wall calculation also gives the exact positive finite-step excess $25000/7980973$ on its locally positive side, disproving any global cap or nesting extrapolation from local positivity.

## Edition 8 corrections required by this assembly

* Unify the two incompatible meanings of $B$ as in C3. Read in isolation, the upper-right-$B$ commutator can be consistent; concatenating it with the later $QHP$ definition is not.
* Delete the appendix sentence attributing every negative restricted direction to failure of the base projector to be self-adjoint; C1 refutes that general attribution.
* Replace the scalar-baseline headline by exact baseline-shift blindness.
* Replace the unqualified non-extremal-lapse and count/area headlines by model-specific statements with their spatial, regularity, and scaling hypotheses.
* Treat the offset inequality $\dot\tau^2\leq4gS$ as incomplete in Edition 8: the necessary joint dynamics and definitions are not stated there. It must not be presented as a consequence of the Gaussian Schur identity.
* Preserve the inertia convention $(n_+,n_-,n_0)$; $(54,0,6)$ has six zeros and zero negatives.
* The source Hessian is a susceptibility. An inverse-square force requires the separate static energy, Poisson kernel, and source calibration.

## Premise list

**Proved internally by the proposed full write-up:** all finite matrix, contour, wall, entropy, response, commutator, speed, coefficient, thermal-algebra, and Schur-complement statements listed in the dependency skeleton. Classical details that must be written out rather than cited are the four-dimensional quadratic contraction and any boundary variation, the Fourier/Parseval evaluation of $\zeta(2)$, and the Poisson-kernel distribution calculation.

**Assumed:** COV-ACTION and its normalizations; COV-COMPLETION for matter, variation, conservation, lensing, and propagation; SCREEN and THERMAL laws; FIELD-ENERGY and universal source calibration; CHAIN coefficients and physical dictionary; GAUSSIAN-REGION hypotheses; DATA for every retained numerical or observational statement. The finite theory supplies none of the physical scales $G$, $a_0$, or $\Lambda$, and no gravitational field equation follows from a trace-log alone.

## Files

* `proof.md` — complete zero-citation assembly skeleton, proof sketches, counterexamples, and premise ledger.
* `checks.py` — independent exact and numerical checks.
* `checks.out` — successful output.

## Verification output and hashes

C1 D = [[0, -2], [1, 0]] ; q(D) = -2
C2 PC K^-1 = [[1/2, -3/2], [0, 0]] ; response = -1
C3 [H,P] = [[0, -I], [-I, 0]] ; upper-B formula = [[0, I], [I, 0]] ; cut-B formula = [[0, -I], [-I, 0]]
wall finite-step excess = 25000/7980973 = 0.00313245014110435
constant-curvature expansion through beta^2 = 17*R**2*beta**2/24 + 3*R*beta
speed-limit worst sampled ratio = 0.643411732782 (200 generators, two norms)
ALL EXACT AND NUMERICAL CHECKS PASSED
b4afc509716034ea4bf9aa6df1f25173ffdddf911e3c441022c24f11be269579  proof.md
536ccf73bf745d8c3d955837a672d197d810e04d1d75a5b9bbf5b2db8ee3ec87  checks.py
2270b7d51935999a424340d9d62bc567a779aacb1840e9828113dcb768ea247b  checks.out
