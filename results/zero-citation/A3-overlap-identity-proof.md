# Exact idempotent overlap and the differentiable local cap criterion

This fragment is self-contained. All matrices are finite complex matrices. No self-adjointness, analyticity, second derivative, contour representation, or positivity of the trace form is assumed.

## 1. Numbered definitions and premises

**Definition 1 (idempotent).** A matrix $A\in M_n(\mathbb C)$ is idempotent if $A^2=A$. Its algebraic overlap with another idempotent $B$ is $\operatorname{Re}\operatorname{Tr}(AB)$.

**Definition 2 (difference quotient and derivative at the base point).** Let $P(t)\in M_n(\mathbb C)$ be defined for $t$ in an open real interval containing $0$, and put $P_0=P(0)$. Entrywise differentiability at $0$ means that there is $D\in M_n(\mathbb C)$ such that

$$
R(t):=\frac{P(t)-P_0}{t}\longrightarrow D\qquad(t\to0,\ t\ne0)
$$

entrywise. Equivalently, $P(t)=P_0+tD+tE(t)$ with $E(t)\to0$. No differentiability at any other point is included in this definition.

**Definition 3 (overlap, excess, and tangent quadratic form).** Along such a path define

$$
O(t):=\operatorname{Re}\operatorname{Tr}(P_0P(t)),\qquad
\mathcal E(t):=O(t)-k,
$$

where $k$ is the common local real trace when that premise is in force. For a matrix $X$, define

$$
g(X,X):=\frac12\operatorname{Re}\operatorname{Tr}(X^2).
$$

This is the quadratic form along one real path; no claim about a different restricted perturbation space is being made.

**Definition 4 (local upper cap).** The overlap has a local upper cap $k$ at $0$ if there is $\rho>0$ such that $O(t)\le k$ for every $|t|<\rho$.

**Definition 5 (little-$o$).** A scalar function $\rho(t)$ is $o(t^2)$ if $\rho(t)/t^2\to0$ as $t\to0$ through nonzero values.

The literal theorem uses the following premises.

- **P1 (finite dimension).** $P(t)\in M_n(\mathbb C)$ for a fixed finite $n$.
- **P2 (local real path).** $P(t)$ is defined for $|t|<\eta$, where $\eta>0$.
- **P3 (local idempotence).** $P(t)^2=P(t)$ for every $|t|<\eta$.
- **P4 (one-point differentiability).** $P$ is entrywise differentiable at $0$, with derivative $D$.
- **P5 (equal local real trace).** After shrinking $\eta$ if necessary, $\operatorname{Re}\operatorname{Tr}P(t)=k$ for every $|t|<\eta$, with $k$ independent of $t$.

Lemma 2 below proves that P5 is redundant under P1–P4, with $k=\operatorname{rank}P_0$.

## 2. Elementary matrix facts, proved internally

### Lemma 1 (trace cyclicity and similarity invariance)

For $A,B\in M_n(\mathbb C)$,

$$
\operatorname{Tr}(AB)=\operatorname{Tr}(BA).
$$

Consequently $\operatorname{Tr}(SAS^{-1})=\operatorname{Tr}(A)$ whenever $S$ is invertible.

**Proof.** With $A=(a_{ij})$ and $B=(b_{ij})$,

$$
\operatorname{Tr}(AB)=\sum_{i,j}a_{ij}b_{ji}
=\sum_{i,j}b_{ji}a_{ij}=\operatorname{Tr}(BA).
$$

For the second assertion, apply this to $SA$ and $S^{-1}$. $\square$

### Lemma 2 (an idempotent has integer trace, locally fixed by continuity at one point)

If $A^2=A$, then $\operatorname{Tr}A=\operatorname{rank}A\in\{0,\ldots,n\}$. Hence, under P1–P4, there is $\delta>0$ such that

$$
\operatorname{Tr}P(t)=\operatorname{Tr}P_0=\operatorname{rank}P_0
\qquad(|t|<\delta).
$$

In particular P5 holds automatically with $k=\operatorname{rank}P_0$.

**Proof.** Every vector $x$ has the decomposition

$$
x=Ax+(x-Ax),
$$

where $Ax\in\operatorname{im}A$ and $x-Ax\in\ker A$. If $x\in\operatorname{im}A\cap\ker A$, write $x=Ay$; then

$$
0=Ax=A^2y=Ay=x.
$$

Thus the underlying space is $\operatorname{im}A\oplus\ker A$. Moreover $A$ is the identity on $\operatorname{im}A$, because $A(Ax)=Ax$, and is zero on $\ker A$. Choosing bases of the two summands therefore gives a matrix similar to $\operatorname{diag}(I_r,0)$, where $r=\operatorname{rank}A$. Lemma 1 gives $\operatorname{Tr}A=r$.

Now apply this to each $P(t)$. Entrywise differentiability at $0$ implies continuity at $0$, and trace is a finite sum of diagonal entries, so

$$
\operatorname{Tr}P(t)\longrightarrow\operatorname{Tr}P_0=:r.
$$

Choose $\delta>0$ so that $|\operatorname{Tr}P(t)-r|<1/2$ for $|t|<\delta$. Both traces are integers, so their difference is an integer of absolute value less than $1/2$; it is therefore zero. $\square$

This argument uses continuity only at $0$. It does not require the path to be continuous on a whole interval.

### Lemma 3 (exact identity for any two idempotents)

For any idempotents $A,B\in M_n(\mathbb C)$,

$$
2\operatorname{Re}\operatorname{Tr}(AB)
=\operatorname{Re}\operatorname{Tr}(A+B)
-\operatorname{Re}\operatorname{Tr}\bigl((B-A)^2\bigr).
$$

If $\operatorname{Re}\operatorname{Tr}A=\operatorname{Re}\operatorname{Tr}B=k$, this becomes

$$
\operatorname{Re}\operatorname{Tr}(AB)
=k-\frac12\operatorname{Re}\operatorname{Tr}\bigl((B-A)^2\bigr).
$$

**Proof.** Idempotence gives the exact expansion

$$
(B-A)^2=B^2-BA-AB+A^2=B-BA-AB+A.
$$

Taking real traces and using Lemma 1,

$$
\begin{aligned}
\operatorname{Re}\operatorname{Tr}((B-A)^2)
&=\operatorname{Re}\operatorname{Tr}(A+B)
-\operatorname{Re}\operatorname{Tr}(AB)
-\operatorname{Re}\operatorname{Tr}(BA)\\
&=\operatorname{Re}\operatorname{Tr}(A+B)
-2\operatorname{Re}\operatorname{Tr}(AB).
\end{aligned}
$$

Rearranging proves both displayed identities. No approximation or commutation of $A$ and $B$ is used. $\square$

### Lemma 4 (the squared difference quotient converges)

Under P4, with $R(t)$ as in Definition 2,

$$
R(t)^2\longrightarrow D^2,\qquad
\operatorname{Re}\operatorname{Tr}(R(t)^2)
\longrightarrow\operatorname{Re}\operatorname{Tr}(D^2)=2g(D,D).
$$

**Proof.** Each entry of a matrix product is a finite sum of products of entries. The ordinary sum and product limit laws therefore give $R(t)^2\to D^2$ entrywise. Real trace is also a finite sum of entrywise real and imaginary parts, hence has the stated limit. $\square$

## 3. Main statements and complete proofs

### Theorem 1 (exact overlap identity and differentiable local limit)

Assume P1–P5. Then, for every $t$ in the local interval,

$$
\boxed{O(t)=k-\frac12\operatorname{Re}\operatorname{Tr}((P(t)-P_0)^2).}
$$

Moreover,

$$
\boxed{\lim_{t\to0,\ t\ne0}\frac{O(t)-k}{t^2}
=-\frac12\operatorname{Re}\operatorname{Tr}(D^2)=-g(D,D).}
$$

Equivalently,

$$
\boxed{O(t)=k-g(D,D)t^2+o(t^2).}
$$

By Lemma 2, the same conclusions follow from P1–P4 alone after setting $k=\operatorname{rank}P_0$ and shrinking the interval.

**Proof.** Apply Lemma 3 with $A=P_0$ and $B=P(t)$. This proves the first identity exactly at every local $t$.

For $t\ne0$, Definition 2 gives $P(t)-P_0=tR(t)$, and hence

$$
\frac{O(t)-k}{t^2}
=-\frac12\operatorname{Re}\operatorname{Tr}(R(t)^2).
$$

Lemma 4 now proves the displayed limit. More explicitly, define $\rho(0)=0$ and, for $t\ne0$,

$$
\rho(t):=-\frac{t^2}{2}\operatorname{Re}\operatorname{Tr}(R(t)^2-D^2).
$$

Then the exact identity rearranges to

$$
O(t)=k-g(D,D)t^2+\rho(t),
$$

and Lemma 4 says $\rho(t)/t^2\to0$. $\square$

### Corollary 1 (two-sided local cap excess and the necessary sign)

Assume P1–P5. If $g(D,D)<0$, then there is $\delta>0$ such that

$$
\boxed{O(t)>k\qquad(0<|t|<\delta).}
$$

More precisely, with $c=-g(D,D)>0$, $\delta$ can be chosen so that

$$
O(t)-k>\frac{c}{2}t^2\qquad(0<|t|<\delta).
$$

Conversely, if the overlap has a local upper cap $k$ at $0$, then $g(D,D)\ge0$. By Lemma 2, P5 can again be dropped when $k=\operatorname{rank}P_0$.

**Proof.** Put $c=-g(D,D)>0$ and $h(t)=(O(t)-k)/t^2$ for $t\ne0$. Theorem 1 gives $h(t)\to c$. Choose $\delta>0$ such that $|h(t)-c|<c/2$ whenever $0<|t|<\delta$. Then $h(t)>c/2>0$, and multiplying by $t^2>0$ proves the stronger lower bound and hence the cap excess. The interval is two-sided.

For the converse, suppose $O(t)\le k$ for $|t|<\rho$. Then $h(t)\le0$ for $0<|t|<\rho$. Its limit $-g(D,D)$ is therefore at most $0$, so $g(D,D)\ge0$. $\square$

If $g(D,D)>0$, the same limit argument gives $O(t)<k$ on some deleted two-sided neighborhood. This is a separate local statement, not a global cap theorem.

## 4. Sharpness at a null direction and scope limits

The necessary condition $g(D,D)\ge0$ is **not sufficient** for a local upper cap. Consider, for $|t|<1$,

$$
P(t)=\frac1{1-t^3}
\begin{pmatrix}
1&it\\
it^2&-t^3
\end{pmatrix},
\qquad P_0=P(0)=
\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

To verify idempotence without relying on a printed display, write

$$
u(t)=\binom{1}{it^2},\qquad v(t)=\binom{1}{it},\qquad
v(t)^Tu(t)=1-t^3.
$$

Then $P(t)=u(t)v(t)^T/(v(t)^Tu(t))$, so

$$
P(t)^2
=\frac{u(t)(v(t)^Tu(t))v(t)^T}{(v(t)^Tu(t))^2}
=P(t),
$$

and $\operatorname{Tr}P(t)=(1-t^3)/(1-t^3)=1$. Direct differentiation at $0$ gives

$$
D=\begin{pmatrix}0&i\\0&0\end{pmatrix},
\qquad D^2=0,
\qquad g(D,D)=0.
$$

Nevertheless,

$$
O(t)=\operatorname{Tr}(P_0P(t))=\frac1{1-t^3},
\qquad
O(t)-1=\frac{t^3}{1-t^3}.
$$

The denominator is positive on $(-1,1)$. Thus the excess is strictly positive for $0<t<1$ and strictly negative for $-1<t<0$. A null tangent can therefore have a one-sided cubic cap violation. The constant path $P(t)=P_0$ also has $g(D,D)=0$, but has zero excess, so no universal excess sign can be inferred at a null direction.

The example is oblique for $t\ne0$; it does not contradict the upper cap for orthogonal projectors. Nor does Theorem 1 establish a global cap, identify an exceptional spectral point, or imply any gravitational field equation. It is a local finite-dimensional overlap theorem only.

## 5. PREMISES LIST

| Item | Status and exact use |
|---|---|
| P1: finite complex matrix space | Assumed; makes traces and entrywise limits finite calculations. |
| P2: path defined on a real neighborhood of $0$ | Assumed. |
| P3: $P(t)^2=P(t)$ locally | Assumed; used in the exact overlap identity and the rank-trace calculation. |
| P4: entrywise differentiability at $0$ | Assumed; used only for $R(t)\to D$ and continuity at $0$. |
| P5: common local real trace $k$ | Assumed in the literal formulation; **proved redundant** under P1–P4 by Lemma 2, with $k=\operatorname{rank}P_0$. |
| $\operatorname{Tr}(AB)=\operatorname{Tr}(BA)$ | Proved in Lemma 1. |
| $\operatorname{Tr}A=\operatorname{rank}A$ for idempotent $A$ | Proved in Lemma 2 from a direct range–kernel decomposition. |
| Continuity of matrix products and real trace | Proved for the present use in Lemma 4 by finite entrywise sum/product limit laws. |
| Local upper cap in the converse | Not assumed; it is the hypothesis of that conditional statement only. |
| Self-adjointness, positivity, $C^1$ or $C^2$ regularity, analyticity, a Riesz contour, spectral isolation | None is assumed or used. |

There are no unproved mathematical premises beyond the explicitly listed hypotheses on the given path. The exact identity, normalized limit, little-$o$ expansion, two-sided excess, cap-necessity statement, redundancy of P5, and the null-direction counterexample are all proved above. No finite-displacement onset formula and no gravitational conclusion are claimed.
