.ultramath/smxx6ypwi/m1/REPORT.md
# B1 independent audit report

## Outcome

I independently reconstructed the off-diagonal tangent decomposition, proved nondegeneracy and the neutral signature for the full real tangent space of rank-$k$ complex idempotents, and derived the pullback formula and inertia bounds for a restricted real probe space. The central Edition 8 statements in this direction are correct. Explicit exact examples show why those statements cannot be strengthened to restricted exact-half inertia or positivity away from the orthogonal slice.

Files:

* `proof.md`: self-contained zero-citation derivation and exact counterexample matrices.
* `verify_exact.py`: independent SymPy exact-arithmetic checks; no floating point and no shared code.
* `exact_output.txt`: exit-zero output, including the script SHA-256 `5db0517ef63cf943a359b7b272724357fd6a03904c7889fca7630f7b5fe040e1`.

## What was proved, and how

For an adapted basis at an idempotent $P$, write a tangent as $D=\left(\begin{smallmatrix}0&X\\Y&0\end{smallmatrix}\right)$. Direct multiplication gives

$$q(D)=\frac12\operatorname{Re}\operatorname{Tr}(D^2)=\operatorname{Re}\operatorname{Tr}(XY).$$

Testing against $Y'=X^\dagger$ or $X'=Y^\dagger$ proves nondegeneracy. The decomposition $Y=X^\dagger$ and $Y=-X^\dagger$ gives orthogonal positive and negative subspaces, each of real dimension $2k(n-k)$. Therefore

$$(n_+,n_-,n_0)=(2k(n-k),2k(n-k),0).$$

I also checked neutrality by the distinct observation $q(iD)=-q(D)$. Every formal tangent was shown to be actual by differentiating $e^{tA}Pe^{-tA}$ with $A=\left(\begin{smallmatrix}0&-X\\Y&0\end{smallmatrix}\right)$. Similarity transports the construction and preserves $q$.

For a real linear probe derivative $J:E\to T_PM$, with $D_a=J(e_a)$, the measured matrix is

$$G_{ab}=\frac12\operatorname{Re}\operatorname{Tr}(D_aD_b)
=\frac12\operatorname{Re}\operatorname{Tr}(X_aY_b+X_bY_a).$$

I proved $n_0\ge\dim\ker J$, $n_++n_-\le\operatorname{rank}J$, and $n_\pm\le2k(n-k)$. A self-contained real symmetric Gaussian-elimination argument in `proof.md` proves inertia invariance under invertible parameter congruence. On an orthonormal adapted basis of the Hermitian tangent slice, $Y=X^\dagger$, hence $q=\|X\|_F^2\ge0$, with equality only at $D=0$.

The exact script verified the $2\times2$ full inertia $(2,2,0)$ and the $3\times3$ rank-one full inertia $(4,4,0)$. It also verified the same $(4,4,0)$ after conjugation to the non-Hermitian idempotent $P=\left(\begin{smallmatrix}1&0&0\\2&0&0\\0&0&0\end{smallmatrix}\right)$, including every tangent equation and commutator realization. The arithmetic specialization $n=194,k=2$ independently gives full real tangent dimension $1536$ and signature $(768,768,0)$; the full complex matrix algebra has $75,272$ real coordinates.

## Exact counterexamples found

All use $P=\operatorname{diag}(1,0)$ unless stated otherwise.

1. **Negative tangent at a Hermitian base projector.**

   $$D=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad q(D)=-1.$$

   With $A=\left(\begin{smallmatrix}0&-1\\-1&0\end{smallmatrix}\right)$, the path $e^{tA}Pe^{-tA}$ integrates this tangent. Thus negative directions do not require non-Hermitianness of the base $P$; here the tangent is non-Hermitian.

2. **Nonzero null tangent.**

   $$D_0=\begin{pmatrix}0&i\\0&0\end{pmatrix},\qquad q(D_0)=0,\quad D_0\ne0.$$

   Its one-dimensional probe restriction has inertia $(0,0,1)$.

3. **Positive direction off the Hermitian tangent slice.**

   $$D_+=\begin{pmatrix}0&2\\1&0\end{pmatrix},\qquad q(D_+)=2.$$

   Leaving the orthogonal slice removes a guarantee; it does not force a negative or zero value.

4. **Restricted exact-half failure and definite restrictions.** Define

   $$D_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
   D_2=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\quad
   D_3=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
   D_4=\begin{pmatrix}0&i\\i&0\end{pmatrix}.$$

   The full Gram matrix is $\operatorname{diag}(1,1,-1,-1)$. The spans of $\{D_1,D_2\}$, $\{D_3,D_4\}$, and $\{D_1,D_2,D_3\}$ have respective inertias $(2,0,0)$, $(0,2,0)$, and $(2,1,0)$. An analogous exact $3\times3$ restriction with inertia $(2,1,0)$ is printed in `proof.md` and checked by the script.

## Premise list for this direction

**Proved here, with no unproved external input:**

* Finite idempotency, the range-kernel direct sum, and adaptation of a basis to $P=\operatorname{diag}(I_k,0)$.
* Differentiation of $P(t)^2=P(t)$ to obtain $PD+DP=D$.
* Both same-side vanishing identities and the off-diagonal decomposition.
* Trace cyclicity and every trace/Frobenius identity, by finite entrywise sums.
* Nondegeneracy, positive/negative dimensions, and the full neutral signature for every $0\le k\le n$.
* Actual tangency via matrix exponentials. The needed calculus is internal: the exponential power series converges absolutely on every bounded matrix disk, and termwise differentiation at zero gives $P'(0)=[A,P]$.
* Similarity invariance of $q$, the restricted Gram formula, rank/nullity bounds, and congruence invariance of inertia.
* Positive semidefiniteness and the zero-form/zero-tangent equivalence on the orthogonal-projector Hermitian tangent slice.
* Every displayed counterexample and inertia count, by exact matrix arithmetic.

**Hypotheses required for an application, not silently assumed:**

* $P$ is a finite complex idempotent of specified rank $k$; no Hermitian hypothesis is needed for the full theorem.
* The unrestricted theorem uses the entire real tangent space, with independent complex $X,Y$.
* A restricted inertia claim requires a specified real parameter space $E$, a specified real-linear derivative map $J$, and an ordered basis (or equivalent Gram matrix). If $J$ comes from a probe family, differentiability at the base point is required.
* The block identification $Y=X^\dagger$ uses an orthonormal adapted basis, an orthogonal base projector, and Hermitian tangents. Positivity itself follows from Hermitianness of $D$ alone. Nondegeneracy of a restriction additionally requires trivial kernel of $J$ and no accidental degeneracy of the pullback form.
* Numerical inertia from floating-point probes would additionally need an explicit zero/eigenvalue threshold and rank decision. No such numerical threshold is used in this exact work.

**Assumed but not proved:** none for the general algebraic statements above. The ansatz-specific numerical counts elsewhere in Edition 8 were not independently reconstructed and are not relied on.

## Edition 8 correctness audit

* The off-diagonal decomposition, unrestricted neutral signature, and warning that restricted inertia need not be neutral are correct as stated. I found no counterexample to those core statements.
* The unqualified Appendix D sentence “Every negative direction is attributable to the failure of the projector to be self-adjoint” is false as a general statement if “projector” means the base $P$. Counterexample 1 has $P=P^\dagger$ and $q(D)=-1$. **Corrected statement:** “Replacing $Y$ by $X^\dagger$ defines a positive Gram control. Negative directions in the original pairing can occur through non-Hermitian tangents even at a Hermitian base; the changed control does not by itself establish a causal attribution for any sampled negative eigenvalue.” This agrees with the more careful main-text caveat.
* Any claim of exact-half inertia for a general restricted probe space would be false; counterexample group 4 gives the correction $G=J^*q$ with data-dependent inertia. Any claim that all off-slice directions are nonpositive is likewise false by counterexamples 2 and 3.
* No gravitational field equation is claimed or implied by these trace-form calculations.
