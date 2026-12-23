# Neutral signature of the complex-idempotent tangent space, and inertia of probe restrictions

## 1. Definitions and premises

All matrices below are finite. The only inner product used on $\mathbb C^n$ is the standard one, and $A^\dagger$ means its conjugate transpose. For rectangular matrices of the same shape, write
$$\langle A,B\rangle_F=\operatorname{Tr}(AB^\dagger),\qquad \|A\|_F^2=\operatorname{Tr}(AA^\dagger).$$

**Definition 1 (the rank-$k$ idempotent orbit).** For integers $0\le k\le n$, put $P_0=\operatorname{diag}(I_k,0_{n-k})$ and
$$\mathcal M_{n,k}=\{P\in M_n(\mathbb C):P^2=P,\ \operatorname{rank}P=k\}.$$
Equivalently, as proved in Lemma 1, $\mathcal M_{n,k}=\{SP_0S^{-1}:S\in GL_n(\mathbb C)\}$.

**Definition 2 (curve tangent space).** At $P\in\mathcal M_{n,k}$,
$$T_P\mathcal M_{n,k}=\{\dot P(0):P(t)\text{ is a smooth curve in }\mathcal M_{n,k},\ P(0)=P\}.$$
This curve definition avoids assuming any manifold theorem. Lemma 2 identifies this set explicitly and shows that it is a real vector space.

**Definition 3 (trace form).** For $D,E\in T_P\mathcal M_{n,k}$, define
$$b(D,E)=\frac12\operatorname{Re}\operatorname{Tr}(DE),\qquad q(D)=b(D,D)=\frac12\operatorname{Re}\operatorname{Tr}(D^2).$$
Finite trace cyclicity gives $\operatorname{Tr}(DE)=\operatorname{Tr}(ED)$, so $b$ is a symmetric real bilinear form.

**Definition 4 (probe restriction).** A *probe space* is a finite-dimensional real vector space $\mathcal E$ together with a real-linear map $J:\mathcal E\to T_P\mathcal M_{n,k}$. Its pulled-back form and Gram matrix in a basis $(e_a)$ are
$$q_J(v)=q(Jv),\qquad G_{ab}=\frac12\operatorname{Re}\operatorname{Tr}\big((Je_a)(Je_b)\big).$$
Thus $q_J(v)=v^{\mathsf T}Gv$ in the associated coordinates.

**Definition 5 (inertia triple).** The inertia of a symmetric real bilinear form is $(n_+,n_-,n_0)$: the numbers of $+1$, $-1$, and $0$ entries in any diagonal congruence normal form. Lemma 5 proves that these numbers are well defined and invariant under an invertible real change of basis.

**Premises.**

* **P1.** $n,k$ are integers with $0\le k\le n$, and $P\in\mathcal M_{n,k}$.
* **P2.** All tangent vectors are curve tangents in the sense of Definition 2.
* **P3.** For restriction statements, $\mathcal E$ is finite-dimensional over $\mathbb R$ and $J$ is real-linear. Neither injectivity nor surjectivity is assumed unless stated.
* **P4.** Statements about Hermitian or anti-Hermitian slices are made at $P=P_0$ (equivalently, after choosing an orthonormal basis at an orthogonal projector).

No positivity, normality, self-adjointness, or Riesz-contour hypothesis is needed for the unrestricted signature theorem.

## 2. Normalization and the exact tangent space

**Lemma 1 (normalization).** Every $P\in\mathcal M_{n,k}$ has the form $P=SP_0S^{-1}$. Moreover, $\mathcal M_{n,k}$ is one similarity orbit.

*Proof.* Since $P^2=P$, every $x$ has the unique decomposition
$$x=Px+(I-P)x\in\operatorname{Ran}P+\ker P.$$
Uniqueness follows because $x\in\operatorname{Ran}P\cap\ker P$ implies $x=Px=0$. Choose bases of the $k$-dimensional range and the $(n-k)$-dimensional kernel. In their concatenation, $P$ is $P_0$. This supplies $S$. If $P_1=S_1P_0S_1^{-1}$ and $P_2=S_2P_0S_2^{-1}$, then $P_2=(S_2S_1^{-1})P_1(S_2S_1^{-1})^{-1}$. $\square$

**Lemma 2 (every formal off-diagonal tangent is an actual curve tangent).** If $P=SP_0S^{-1}$, then
$$T_P\mathcal M_{n,k}=
\left\{S\begin{pmatrix}0&X\\Y&0\end{pmatrix}S^{-1}:
X\in M_{k,n-k}(\mathbb C),\ Y\in M_{n-k,k}(\mathbb C)\right\}. \tag{1}$$
In particular,
$$\dim_{\mathbb R}T_P\mathcal M_{n,k}=4k(n-k). \tag{2}$$

*Proof.* Conjugating a curve by the constant matrix $S^{-1}$ reduces necessity to $P=P_0$. Differentiating $P(t)^2=P(t)$ at $t=0$ gives $P_0D+DP_0=D$. If $D=\left(\begin{smallmatrix}A&X\\Y&B\end{smallmatrix}\right)$, this equation reads
$$\begin{pmatrix}2A&X\\Y&0\end{pmatrix}
=\begin{pmatrix}A&X\\Y&B\end{pmatrix},$$
so $A=B=0$.

For sufficiency, let $\Delta=\left(\begin{smallmatrix}0&X\\Y&0\end{smallmatrix}\right)$ be arbitrary and set
$$C=\begin{pmatrix}0&-X\\Y&0\end{pmatrix},\qquad P(t)=Se^{tC}P_0e^{-tC}S^{-1}.$$
This is a smooth curve in $\mathcal M_{n,k}$ based at $P$. A direct block multiplication gives $[C,P_0]=CP_0-P_0C=\Delta$, and hence $\dot P(0)=S\Delta S^{-1}$. This proves (1). The two blocks have $k(n-k)$ complex entries each, hence (2). $\square$

The endpoint cases are included: if $k=0$ or $k=n$, the tangent space is $\{0\}$ and all signature counts are zero.

## 3. Exact diagonalization of the unrestricted form

**Lemma 3 (similarity invariance and block evaluation).** In the notation of (1), for $D=S\left(\begin{smallmatrix}0&X\\Y&0\end{smallmatrix}\right)S^{-1}$,
$$q(D)=\operatorname{Re}\operatorname{Tr}(XY). \tag{3}$$

*Proof.* Trace is invariant under constant similarity. At $P_0$,
$$D^2=\begin{pmatrix}XY&0\\0&YX\end{pmatrix}.$$
For rectangular matrices, direct summation gives
$$\operatorname{Tr}(XY)=\sum_{a,b}X_{ab}Y_{ba}=\operatorname{Tr}(YX).$$
Therefore $\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)=\operatorname{Re}\operatorname{Tr}(XY)$. $\square$

**Theorem 1 (neutral signature; Theorem 6 restated internally).** Under P1–P2, $q$ is nondegenerate on the full real tangent space and, with $r=k(n-k)$, its inertia is
$$\boxed{(n_+,n_-,n_0)=(2r,2r,0)=(2k(n-k),2k(n-k),0).} \tag{4}$$
Its real dimension is $4k(n-k)$.

*Proof.* By Lemmas 1–3, it suffices to work on pairs $(X,Y)$ with $q=\operatorname{Re}\operatorname{Tr}(XY)$. Define
$$U=\frac{X+Y^\dagger}{2},\qquad V=\frac{X-Y^\dagger}{2}. \tag{5}$$
These are real-linear coordinates, with inverse
$$X=U+V,\qquad Y=(U-V)^\dagger=U^\dagger-V^\dagger. \tag{6}$$
Now
$$XY=(U+V)(U^\dagger-V^\dagger)
=UU^\dagger-VV^\dagger+VU^\dagger-UV^\dagger.$$
Let $z=\operatorname{Tr}(UV^\dagger)$. Then $\operatorname{Tr}(VU^\dagger)=\overline z$, so
$$\operatorname{Tr}(VU^\dagger-UV^\dagger)=\overline z-z$$
is purely imaginary. Taking real parts of traces therefore yields the exact identity
$$q(D)=\|U\|_F^2-\|V\|_F^2. \tag{7}$$
There was no approximation or suppression of a mixed term in this step.

In the real coordinates consisting of the real and imaginary parts of every entry of $U$ and $V$, (7) says
$$q=\sum_{a,b}\big((\operatorname{Re}U_{ab})^2+(\operatorname{Im}U_{ab})^2
-(\operatorname{Re}V_{ab})^2-(\operatorname{Im}V_{ab})^2\big). \tag{8}$$
Each sum has $r$ complex entries. Thus the bilinear form has coordinate matrix $\operatorname{diag}(I_{2r},-I_{2r})$ in these coordinates. This simultaneously proves nondegeneracy and the exact count (4). $\square$

**Immediate exact size check.** For $n=194$ and $k=2$, $r=384$. Hence the unrestricted tangent dimension is $1536$ and its signature is $(768,768,0)$. For comparison, $M_{194}(\mathbb C)$ itself has real dimension $2\cdot194^2=75,272$; that number is not the tangent dimension.

**Remark (indefiniteness is not degeneracy).** A nonzero $D$ can satisfy $q(D)=0$ even though the full bilinear form is nondegenerate. For example, at $n=2,k=1$, $X=1,Y=i$ gives $q=\operatorname{Re}i=0$. The nondegeneracy assertion concerns $b(D,E)$ for all $E$, not the absence of isotropic vectors.

## 4. Invariance under probe basis changes, proved without an external inertia theorem

**Lemma 5 (finite real diagonalization and Sylvester invariance).** Every symmetric bilinear form $q$ on a finite-dimensional real vector space $V$ has a basis in which its matrix is $\operatorname{diag}(I_p,-I_m,0_z)$. The numbers $p,m,z$ are independent of the basis. An invertible real basis change $G\mapsto A^{\mathsf T}GA$ leaves them unchanged.

*Proof.* First construct a diagonal form by induction on $\dim V$. If the associated bilinear form $B$ is zero, every basis works. If $B\ne0$, there is a $v$ with $q(v)=B(v,v)\ne0$: otherwise polarization
$$2B(x,y)=q(x+y)-q(x)-q(y)$$
would force $B=0$. Put $W=\{w:B(v,w)=0\}$. The decomposition
$$x=\left(x-\frac{B(v,x)}{q(v)}v\right)+\frac{B(v,x)}{q(v)}v$$
shows $V=W\oplus\operatorname{span}\{v\}$, and the two summands are $B$-orthogonal. Scale $v$ so that $q(v)=\pm1$ and apply the induction hypothesis to $W$. Reordering the diagonal entries gives the required form.

To prove invariance, let $V_+$ be the span of the $p$ positive diagonal coordinates. It is a $p$-dimensional subspace on which $q$ is positive definite. If $W$ is any subspace on which $q$ is positive definite, project $W$ to $V_+$ by discarding all nonpositive diagonal coordinates. If $w\in W$ is in the kernel of this projection, then $q(w)\le0$, so positive definiteness forces $w=0$. The projection is injective on $W$, whence $\dim W\le p$. Consequently $p$ is the maximum dimension of a positive-definite subspace and is basis-independent. Applying the same argument to $-q$ proves that $m$ is basis-independent, and $z=\dim V-p-m$.

If $A$ is invertible and $q'(v)=q(Av)$, then $A$ identifies positive- and negative-definite subspaces for $q'$ with those for $q$, preserving their dimensions. In coordinates this is exactly $G'=A^{\mathsf T}GA$. $\square$

## 5. Restricted probe spaces

**Theorem 2 (restriction has its own inertia; Corollary 7 restated internally).** Under P1–P3, $q_J=J^*q$ is a symmetric real form. Its inertia is unchanged by an invertible real change of basis of $\mathcal E$, but it need not be the full tangent-space inertia. More precisely, if $\dim\mathcal E=m$ and the restricted inertia is $(p,n,z)$, then
$$p+n+z=m,\qquad p+n\le\operatorname{rank}J,\qquad z\ge\dim\ker J, \tag{9}$$
and $p,n\le2k(n-k)$. In the coordinates (5), the restricted form is exactly
$$q_J(v)=\|U(Jv)\|_F^2-\|V(Jv)\|_F^2. \tag{10}$$

*Proof.* Symmetry follows from trace cyclicity. Formula (10) is just (7) composed with $J$. If $K=\ker J$, then $K$ lies in the radical of $q_J$, which proves $z\ge\dim K$. Descending to $\mathcal E/K$ gives a form whose nondegenerate quotient has dimension $p+n$, so $p+n\le\dim(\mathcal E/K)=\operatorname{rank}J$. The bounds $p,n\le2r$ follow because positive- and negative-definite subspaces of a restriction map injectively under $J$ and remain definite on the full tangent space; Theorem 1 bounds their dimensions by $2r$. Finally, Lemma 5 proves invariance under an invertible real basis change. $\square$

Neither restriction nor a nontrivial kernel is needed to change the signature: the following exact slices show all three possibilities. At $P=P_0$, write $D(X,Y)=\left(\begin{smallmatrix}0&X\\Y&0\end{smallmatrix}\right)$ and again put $r=k(n-k)$, assuming $r>0$.

**Proposition 1 (Hermitian probe slice: exact positive count).** The real space
$$\mathcal H=\{D(X,X^\dagger):X\in M_{k,n-k}(\mathbb C)\}$$
has $\dim_{\mathbb R}\mathcal H=2r$, consists of Hermitian tangents, and
$$q(D(X,X^\dagger))=\|X\|_F^2.$$
Thus its inertia is $\boxed{(2r,0,0)}$. More generally, if $\dim\mathcal E=m$ and $J(\mathcal E)\subseteq\mathcal H$, then
$$\boxed{(n_+,n_-,n_0)=(\operatorname{rank}J,0,m-\operatorname{rank}J).} \tag{11}$$
In particular, a $97$-direction Hermitian probe for which $\operatorname{rank}J=48$ has inertia $(48,0,49)$.

*Proof.* The identity $D(X,X^\dagger)^\dagger=D(X,X^\dagger)$ is direct block conjugate transposition. Equation (3) gives $q=\operatorname{Re}\operatorname{Tr}(XX^\dagger)=\|X\|_F^2$. This form is positive definite on $\mathcal H$. On a restriction into $\mathcal H$, $q_J(v)=0$ if and only if $Jv=0$. Moreover, if $q_J(v)=0$ and $b_J$ is the associated bilinear form, then for every $w$ and every real $t$,
$$0\le q_J(w+tv)=q_J(w)+2t\,b_J(w,v),$$
which forces $b_J(w,v)=0$. Hence the radical is exactly $\ker J$. The induced map from $\mathcal E/\ker J$ to $J(\mathcal E)$ is an isomorphism, and the form on this quotient is positive definite. Its dimension is $\operatorname{rank}J$, proving (11). $\square$

**Proposition 2 (negative and nonzero null one-dimensional probes).** For any fixed $X_0\ne0$:

1. On $\mathbb R\,D(X_0,-X_0^\dagger)$, $q(tD)=-t^2\|X_0\|_F^2$, so the inertia is $(0,1,0)$.
2. On $\mathbb R\,D(X_0,iX_0^\dagger)$, the derivative map is injective and the tangent is nonzero for $t\ne0$, but
   $$q(tD)=\operatorname{Re}\big(it^2\|X_0\|_F^2\big)=0,$$
   so the inertia is $(0,0,1)$.
3. On $\mathbb R\,D(X_0,X_0^\dagger)$, the inertia is $(1,0,0)$.

*Proof.* Substitute each pair into (3). $\square$

Thus even an injective probe derivative can have a zero inertia direction. The zero count need not come only from $\ker J$, although Theorem 2 gives the universal lower bound $z\ge\dim\ker J$.

## 6. What the exact counts do and do not say

1. The neutral pair $(2r,2r)$ belongs to the *unrestricted* real tangent space of all rank-$k$ complex idempotents. It is not a claim that an arbitrary low-dimensional physical ansatz has equally many positive and negative directions.
2. For a $194$-direction probe, Theorem 2 only forces $p+n+z=194$ together with the other general bounds. Numerical triples such as $(96,98,0)$, $(97,97,0)$, or $(96,97,1)$ require the explicit $194\times194$ real Gram matrix (or an equivalent exact specification of $J$). They are not derivable from the unrestricted signature theorem alone.
3. Proposition 1 does prove the Hermitian-control count $(48,0,49)$ from the explicit premises $m=97$, $J(\mathcal E)\subseteq\mathcal H$, and $\operatorname{rank}J=48$. Without those premises, that triple is also numerical data rather than a theorem.
4. No eigenvalue computation, spacetime interpretation, gravitational action, or gravitational field equation is used or implied here.

## 7. Premises list and proof status

| Premise/result | Used for | Status in this fragment |
|---|---|---|
| P1: finite $n$, $0\le k\le n$, $P^2=P$, $\operatorname{rank}P=k$ | All main results | Assumed; finite range/kernel normalization proved in Lemma 1 |
| P2: curve-tangent definition | Identification (1) and dimension (2) | Assumed as a definition; both inclusions proved in Lemma 2 |
| Finite trace cyclicity, including rectangular blocks | Symmetry and (3) | Proved by the displayed finite sum |
| Real-linear coordinate change $(X,Y)\leftrightarrow(U,V)$ | Exact diagonalization (7)–(8) | Proved by formulas (5)–(6) |
| Diagonalization and Sylvester invariance | Definition of inertia and basis independence | Proved completely in Lemma 5; not imported |
| P3: finite real $\mathcal E$ and real-linear $J$ | Theorem 2 | Assumed |
| P4: orthogonal base for Hermitian/anti-Hermitian block slices | Propositions 1–2 | Assumed only for those propositions |
| $m=97$, Hermitian range, $\operatorname{rank}J=48$ | The specialized count $(48,0,49)$ | Explicit conditional premises; implication proved |
| Explicit numerical Gram matrices for ansatz-specific triples $(96,98,0)$, etc. | Reproducing those particular measurements | **Not supplied and not proved here** |

There are no hidden smoothness assumptions beyond smooth curves in Definition 2, no external citations, and no unproved premise in the unrestricted signature theorem or the general restriction theorem.
