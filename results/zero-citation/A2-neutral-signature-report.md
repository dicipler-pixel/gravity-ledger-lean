.ultramath/smxx6xie6/m10/REPORT.md
# A2 — completed proof report

The complete zero-citation fragment is in `.ultramath/smxx6xie6/m10/proof.md`.

## Proved

* Every rank-$k$ idempotent is normalized by similarity, and its full curve-tangent space is exactly the set of off-diagonal blocks $(X,Y)$. The exponential curve in Lemma 2 proves the often-omitted converse, so the dimension is genuinely $4k(n-k)$, not merely the dimension of a necessary linearized equation.
* With the manuscript's normalization $q(D)=\tfrac12\operatorname{Re}\operatorname{Tr}(D^2)$, direct block algebra gives $q(D)=\operatorname{Re}\operatorname{Tr}(XY)$.
* The invertible real coordinates $U=(X+Y^\dagger)/2$, $V=(X-Y^\dagger)/2$ give the exact identity $q=\|U\|_F^2-\|V\|_F^2$. Therefore the full form is nondegenerate with inertia $(2k(n-k),2k(n-k),0)$. For $n=194,k=2$, the dimension is $1536$ and the signature is $(768,768,0)$.
* Finite real diagonalization and Sylvester basis invariance are proved internally by completing one nonzero square at a time and characterizing the positive/negative counts by maximal definite subspaces.
* For any real-linear probe derivative $J$, the pulled-back inertia is basis-independent. If $\dim\mathcal E=m$, its triple $(p,n,z)$ satisfies $p+n+z=m$, $p+n\le\operatorname{rank}J$, $z\ge\dim\ker J$, and $p,n\le2k(n-k)$.
* The full Hermitian tangent slice at an orthogonal projector has exact inertia $(2k(n-k),0,0)$. Any $m$-direction probe into it has inertia $(\operatorname{rank}J,0,m-\operatorname{rank}J)$; consequently the conditional $97$-direction, rank-$48$ control has $(48,0,49)$.
* Explicit one-dimensional probes give positive, negative, and nonzero null restrictions. The null example has injective $J$, showing that a zero inertia count need not arise from $\ker J$.

## Not proved / required extra data

The particular numerical ansatz triples $(96,98,0)$, $(97,97,0)$, and $(96,97,1)$ are not reproduced: no explicit $194\times194$ Gram matrix or equivalent $J$ is among the supplied mathematical premises. The fragment states this limitation rather than inferring those triples from full-tangent neutrality. No gravitational action or field equation is claimed.

## Check performed

A NumPy check evaluated the key rectangular-matrix identity and inverse coordinate formulas on 400 random cases with $(n,k)=(2,1),(4,1),(4,2),(5,3)$. The largest discrepancy was $3.55\times10^{-15}$. This is a sanity check, not part of the proof. No Lean file was used.
