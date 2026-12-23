# Independent derivation: complex-idempotent tangent neutrality and probe inertia

All matrices below are finite. Inertia is ordered as $(n_+,n_-,n_0)$. There are no external premises or references in this fragment.

## 1. Definitions and tangent algebra

Fix $P\in M_n(\mathbb C)$ with $P^2=P$ and $\operatorname{rank}P=k$. A differentiable idempotent path $P(t)$ through $P=P(0)$ has $D=P'(0)$ satisfying

$$PD+DP=D.$$

Indeed, differentiate $P(t)^2=P(t)$ at zero. The associated real symmetric form is

$$q(D)=\frac12\operatorname{Re}\operatorname{Tr}(D^2),\qquad
b(D,E)=\frac12\operatorname{Re}\operatorname{Tr}(DE).$$

The polarization identity is $q(D+E)-q(D)-q(E)=2b(D,E)$, using $\operatorname{Tr}(DE)=\operatorname{Tr}(ED)$; the latter follows by expanding both traces as finite sums.

Left-multiplying the tangent equation by $P$ gives $PDP=0$. Applying the same argument to the idempotent $I-P$, whose tangent is $-D$, gives $(I-P)D(I-P)=0$. Consequently

$$D=X_P+Y_P,\qquad X_P=PD(I-P),\quad Y_P=(I-P)DP.$$

No Hermitian hypothesis was used.

## 2. Full tangent space: nondegeneracy and neutral signature

Every finite idempotent gives the internal direct sum $\mathbb C^n=\operatorname{Ran}P\oplus\ker P$: $z=Pz+(z-Pz)$, and a vector in the intersection obeys $z=Pz=0$. Choose any basis adapted to this splitting. Then

$$P=\begin{pmatrix}I_k&0\\0&0\end{pmatrix},\qquad
D=\begin{pmatrix}0&X\\Y&0\end{pmatrix},$$

where $X$ and $Y$ are independent complex matrices of shapes $k\times(n-k)$ and $(n-k)\times k$. Direct multiplication gives

$$q(D)=\operatorname{Re}\operatorname{Tr}(XY),\qquad
b(D,D')=\frac12\operatorname{Re}\operatorname{Tr}(XY'+X'Y). \tag{1}$$

**Nondegeneracy.** If $X\ne0$, choose $X'=0$ and $Y'=X^\dagger$; then $2b(D,D')=\|X\|_F^2>0$. If $Y\ne0$, choose $X'=Y^\dagger$ and $Y'=0$; then $2b(D,D')=\|Y\|_F^2>0$. Thus only $D=0$ pairs to zero with every tangent.

**Signature.** Define the real subspaces

$$\mathcal P=\{(X,Y):Y=X^\dagger\},\qquad
\mathcal N=\{(X,Y):Y=-X^\dagger\}.$$

On them, respectively,

$$q=\|X\|_F^2,\qquad q=-\|X\|_F^2.$$

Each has real dimension $2k(n-k)$. They span the whole tangent space because

$$U=\frac{X+Y^\dagger}{2},\qquad V=\frac{X-Y^\dagger}{2}$$

give $X=U+V$ and $Y=U^\dagger-V^\dagger$. Their intersection is zero. Equation (1) also shows that the two summands are $b$-orthogonal: the mixed trace is $(-a+\overline a)/2$ for $a=\operatorname{Tr}(UV^\dagger)$, hence has real part zero. Therefore

$$\boxed{(n_+,n_-,n_0)=(2k(n-k),\,2k(n-k),\,0).}$$

For $k=0$ or $k=n$, the tangent space and form are zero, and the formula remains valid.

A second, independent neutrality check uses multiplication by $i$: $q(iD)=-q(D)$. Once nondegeneracy is known, this real-linear automorphism identifies positive and negative maximal subspaces, forcing $n_+=n_-$.

### Every formal tangent is an actual tangent

At the adapted $P$, put

$$A=\begin{pmatrix}0&-X\\Y&0\end{pmatrix},\qquad P(t)=e^{tA}Pe^{-tA}.$$

Then $P(t)^2=P(t)$ and $P'(0)=[A,P]=D$. At an arbitrary idempotent $P=SP_0S^{-1}$, conjugating this construction by $S$ proves the same statement. Similarity also preserves $q$, since $\operatorname{Tr}((SDS^{-1})^2)=\operatorname{Tr}(D^2)$. Thus the signature theorem concerns the actual manifold tangent space, not just solutions of a necessary linear equation.

## 3. Restricted probe spaces

Let $E$ be a real finite-dimensional parameter space and let $J:E\to T_PM$ be real linear. For a basis $e_a$ of $E$, write $D_a=J(e_a)$. The measured matrix is

$$G_{ab}=b(D_a,D_b),\qquad q(Jv)=v^{T}Gv.$$

In adapted coordinates, with $D_a$ determined by $(X_a,Y_a)$,

$$G_{ab}=\frac12\operatorname{Re}\operatorname{Tr}(X_aY_b+X_bY_a). \tag{2}$$

The following conclusions are immediate.

* $n_0\ge\dim\ker J$, and $n_++n_-\le\operatorname{rank}J$.
* A positive or negative subspace of $E$ on which $q$ is definite injects under $J$. Hence $n_+\le2k(n-k)$ and $n_-\le2k(n-k)$.
* There is no exact-half law for $G$. Definiteness, indefiniteness, and nonzero nullity all occur in the explicit examples below.
* On the **orthogonal-projector tangent slice**, $P=P^\dagger$ and $D=D^\dagger$. Choose an orthonormal adapted basis; then $Y=X^\dagger$ and $q(D)=\|X\|_F^2=\frac12\|D\|_F^2\ge0$. Equality gives $D=0$. The block identity $Y=X^\dagger$ uses both hypotheses. For positivity itself, $D=D^\dagger$ alone already gives $q=\frac12\|D\|_F^2\ge0$. Dropping Hermitianness of $D$ removes this general guarantee; it does not make every remaining direction negative.

For completeness, here is a self-contained proof that an invertible parameter change preserves inertia. If $v=Cw$ with $C$ invertible, then $G' = C^TGC$. The nullity is unchanged. A positive subspace of maximal dimension maps to one of the same dimension, and similarly for a negative subspace. Real symmetric Gaussian elimination supplies the required decomposition: if a diagonal coefficient is nonzero, complete its square and induct on the remaining variables; if all diagonal coefficients vanish but $G_{12}\ne0$, use $u=x_1+x_2$, $w=x_1-x_2$, so $2G_{12}x_1x_2=G_{12}(u^2-w^2)/2$, complete squares, and induct. This produces independent coordinates in which $q$ is a sum of positive squares, negative squares, and zeros. Maximality then gives the dimension equality and congruence invariance without invoking any external result.

## 4. Exact $2\times2$ tests and counterexamples

Take $P=\operatorname{diag}(1,0)$. Every tangent is $D(x,y)=\left(\begin{smallmatrix}0&x\\y&0\end{smallmatrix}\right)$, with $q=\operatorname{Re}(xy)$. Define

$$D_1=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
D_2=\begin{pmatrix}0&i\\-i&0\end{pmatrix},\quad
D_3=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
D_4=\begin{pmatrix}0&i\\i&0\end{pmatrix}.$$

Equation (2) gives, exactly,

$$G(D_1,D_2,D_3,D_4)=\operatorname{diag}(1,1,-1,-1).$$

Thus the unrestricted inertia is $(2,2,0)$, as the theorem predicts. These are not merely formal tangents: for each $D_r=D(x_r,y_r)$, the matrix $A_r=\left(\begin{smallmatrix}0&-x_r\\y_r&0\end{smallmatrix}\right)$ satisfies $[A_r,P]=D_r$.

The same four matrices give restricted counterexamples:

* $\operatorname{span}_{\mathbb R}\{D_1,D_2\}$ has $G=\operatorname{diag}(1,1)$ and inertia $(2,0,0)$.
* $\operatorname{span}_{\mathbb R}\{D_3,D_4\}$ has $G=-I_2$ and inertia $(0,2,0)$.
* $\operatorname{span}_{\mathbb R}\{D_1,D_2,D_3\}$ has $G=\operatorname{diag}(1,1,-1)$ and inertia $(2,1,0)$, refuting an exact-half rule for restrictions.
* $D_3$ alone is a negative tangent at the **Hermitian** point $P$, with $q(D_3)=-1$. It refutes attributing negative directions to non-Hermitianness of the base projector. Here $D_3$ is non-Hermitian; the base is not.
* $D_0=\left(\begin{smallmatrix}0&i\\0&0\end{smallmatrix}\right)$ is nonzero, integrable, and has $q(D_0)=0$. Its one-dimensional restriction has inertia $(0,0,1)$.
* $D_+=\left(\begin{smallmatrix}0&2\\1&0\end{smallmatrix}\right)$ is off the Hermitian tangent slice but has $q(D_+)=2>0$. Hence “off the orthogonal slice” means loss of a positivity guarantee, not automatic negativity or nullity.

The exact negative path for $D_3$ can be written without any matrix-exponential calculation. For $P_t=e^{tA_3}Pe^{-tA_3}$ with $A_3=\left(\begin{smallmatrix}0&-1\\-1&0\end{smallmatrix}\right)$, $P_0=P$ is Hermitian and $P'(0)=[A_3,P]=D_3$. This is a non-unitary similarity path, so it does not belong to the orthogonal-projector family even though its base point does.

## 5. Exact $3\times3$ full-space and oblique tests

Let $P_0=\operatorname{diag}(1,0,0)$. For $j\in\{1,2\}$, let $D^{(j)}(x,y)$ have $(0,j)$ entry $x$, $(j,0)$ entry $y$, and all other entries zero. The eight vectors

$$\begin{aligned}
&D^{(1)}(1,1),\ D^{(1)}(i,-i),\ D^{(2)}(1,1),\ D^{(2)}(i,-i),\\
&D^{(1)}(1,-1),\ D^{(1)}(i,i),\ D^{(2)}(1,-1),\ D^{(2)}(i,i)
\end{aligned}$$

are a real basis of the full eight-real-dimensional tangent space. Equation (2) gives

$$G=\operatorname{diag}(1,1,1,1,-1,-1,-1,-1),$$

so the inertia is exactly $(4,4,0)$.

The restriction to $D^{(1)}(1,1),D^{(2)}(1,1),D^{(1)}(1,-1)$ instead has matrix $\operatorname{diag}(1,1,-1)$, again giving $(2,1,0)$ inside an ambient neutral space.

Finally, test a base that is not Hermitian. Put

$$S=\begin{pmatrix}1&0&0\\2&1&0\\0&0&1\end{pmatrix},\qquad
P=SP_0S^{-1}=\begin{pmatrix}1&0&0\\2&0&0\\0&0&0\end{pmatrix}.$$

Then $P^2=P$, $P\ne P^\dagger$, and conjugating all eight basis vectors by $S$ gives a full tangent basis with the same exact Gram matrix and inertia $(4,4,0)$. The companion script checks all matrix equations, Gram entries, tangent equations, and commutator realizations symbolically.

## 6. Audit outcome and differences in approach

The unrestricted signature statement, the off-diagonal decomposition, and the assertion that restrictions have their own inertia are correct under the printed finite-dimensional hypotheses. No counterexample to those statements was found. What is false is any stronger assertion that a restricted probe form must be exactly neutral, that every direction off the orthogonal slice is nonpositive, or that negative directions require a non-Hermitian base projector. The exact matrices above defeat those strengthenings.

This derivation differs from the edition's displayed route in three ways: nondegeneracy is proved directly by testing with $Y'=X^\dagger$ or $X'=Y^\dagger$; neutrality is independently cross-checked by $q(iD)=-q(D)$; and the restricted inertia discussion is based on explicit diagonal Gram matrices, including an oblique $3\times3$ similarity test. The numerical ansatz-specific inertia counts elsewhere in the edition are not derived here, because their probe basis and derivative map are not specified by the general theorem alone.
