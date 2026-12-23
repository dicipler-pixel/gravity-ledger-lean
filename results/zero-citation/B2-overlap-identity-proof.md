# Independent reconstruction: equal-trace overlap and the local cap

## Scope and route

All matrices are finite complex matrices and all parameters below are real. The argument uses only multiplication, trace, and the definition of differentiability. It does not use a contour integral, analyticity, a second derivative, or a Taylor theorem. I first prove a general two-idempotent identity, then prove that local constancy of the trace is automatic, and only then pass to a path. This removes the equal-trace hypothesis as a separate premise in the path theorem. The explicit polynomial families at the end are my independent stress tests; in particular, the null cases are not inferred from a numerical wall example.

## 1. Exact identity for two idempotents

Let $P^2=P$, $Q^2=Q$, and $\operatorname{Re}\operatorname{Tr}P=\operatorname{Re}\operatorname{Tr}Q=k$. Then

$$
\operatorname{Re}\operatorname{Tr}(PQ)
=k-\frac12\operatorname{Re}\operatorname{Tr}(Q-P)^2. \tag{A}
$$

Proof. Expanding without commuting the factors gives

$$
(Q-P)^2=Q-QP-PQ+P.
$$

For any matrices $A,B$ of compatible square sizes, direct summation gives $\operatorname{Tr}(AB)=\operatorname{Tr}(BA)$: both are $\sum_{i,j}A_{ij}B_{ji}$. Hence $\operatorname{Tr}(QP)=\operatorname{Tr}(PQ)$. Taking the trace and then the real part proves (A). No positivity or self-adjointness is used. $\square$

The real-trace hypothesis is essential to this exact real formula. If the traces are equal as complex numbers, the same display holds without taking real parts.

## 2. The local trace hypothesis is redundant on a differentiable path

Suppose $P(t)$ is idempotent for sufficiently small $t$ and is entrywise continuous at $t=0$. Every idempotent $P$ on $V$ gives

$$
V=\operatorname{im}P\oplus\ker P,
$$

because $x=Px+(x-Px)$, and if $x=Py$ also lies in $\ker P$, then $x=Px=P^2y=Py$ forces $Px=0$, hence $x=0$. Moreover $P$ is the identity on $\operatorname{im}P$ and zero on $\ker P$. Choosing bases adapted to this decomposition gives $\operatorname{Tr}P=\operatorname{rank}P$, an integer.

The trace is a polynomial in the entries, so $\operatorname{Tr}P(t)$ is continuous at zero. A continuous integer-valued function is locally constant. Thus there is a neighborhood on which

$$
\operatorname{Tr}P(t)=k=\operatorname{rank}P(0). \tag{B}
$$

Entrywise differentiability at zero supplies the required continuity. Therefore local equal real trace need not be assumed separately in Edition 8's path statement; it follows from local idempotency and differentiability at the base point.

## 3. One-point differentiability gives the exact quadratic limit

Assume the hypotheses of Section 2 and put $P=P(0)$, $Q=P(t)$, and $D=P'(0)$. By definition of the derivative,

$$
P(t)-P(0)=tD+R(t),\qquad R(t)/t\to0.
$$

Expanding the square and using continuity of finite matrix multiplication yields

$$
\frac{(P(t)-P(0))^2}{t^2}
=D^2+D\frac{R(t)}t+\frac{R(t)}tD+
\frac{R(t)}t\frac{R(t)}t\longrightarrow D^2.
$$

Combining this with (A) and (B) gives

$$
\boxed{\ \lim_{t\to0,\ t\ne0}
\frac{\operatorname{Re}\operatorname{Tr}(P(0)P(t))-k}{t^2}
=-\frac12\operatorname{Re}\operatorname{Tr}(D^2)=:-g(D,D)\ } \tag{C}
$$

and equivalently

$$
\operatorname{Re}\operatorname{Tr}(P(0)P(t))
=k-g(D,D)t^2+o(t^2). \tag{D}
$$

The definition of differentiability, rather than existence of $P''(0)$, is exactly what makes the remainder $o(t^2)$.

If $g(D,D)<0$, choose $0<\varepsilon<-g(D,D)$. For all sufficiently small nonzero $t$, the normalized excess exceeds $-g(D,D)-\varepsilon>0$. Consequently

$$
\operatorname{Re}\operatorname{Tr}(P(0)P(t))-k>0
\quad(0<|t|<\delta). \tag{E}
$$

This is genuinely two-sided. If instead the real overlap is at most $k$ on a whole punctured neighborhood, (C) forces $g(D,D)\ge0$. Nonnegativity is necessary, not sufficient.

## 4. Exact counterexamples to stronger readings

Write $E=\operatorname{diag}(1,0)$. In every family below, direct expansion gives $\operatorname{Tr}P(t)=1$, $\det P(t)=0$, $P(t)^2=P(t)$, and $P(0)=E$. Thus the base overlap is $\operatorname{Tr}(EP(t))$, the $(1,1)$ entry, and $k=1$. Each derivative and quadratic form is computed directly as $D=P'(0)$ and $g(D,D)=\frac12\operatorname{Tr}(D^2)$.

### 4.1 A negative direction really does force two-sided excess

$$
P_-(t)=
\begin{pmatrix}
1+t^2&t\\
-t-t^3&-t^2
\end{pmatrix},\qquad
D_-=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad D_-^2=-I.
$$

Here $g(D_-,D_-)=-1$ and $\operatorname{Tr}(EP_-(t))=1+t^2$, so the excess is exactly $t^2$. At $t=1$, the exact idempotent is $\left(\begin{smallmatrix}2&1\\-2&-1\end{smallmatrix}\right)$ and its overlap with $E$ is $2$. This is also an exact counterexample to applying the orthogonal-projector cap to oblique idempotents.

### 4.2 Null derivative does not decide the sign: cubic sign change

$$
P_0(t)=
\begin{pmatrix}
1+t^3&t\\
-t^2-t^5&-t^3
\end{pmatrix},\qquad
D_0=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad D_0^2=0.
$$

Thus $g(D_0,D_0)=0$, but the overlap is $1+t^3$: it exceeds the cap for $t>0$ and is below it for $t<0$. The exact matrices at $t=1$ and $t=-1$ are respectively $\left(\begin{smallmatrix}2&1\\-2&-1\end{smallmatrix}\right)$ and $\left(\begin{smallmatrix}0&-1\\0&1\end{smallmatrix}\right)$. Nonnegativity of the tangent form is therefore not sufficient for a two-sided local cap.

### 4.3 Null derivative can also give two-sided excess at fourth order

$$
P_{0+}(t)=
\begin{pmatrix}
1+t^4&t\\
-t^3-t^7&-t^4
\end{pmatrix},\qquad D_{0+}=D_0,\qquad g(D_{0+},D_{0+})=0.
$$

The overlap is $1+t^4$, strictly above the cap on both sides. Hence even a two-sided cap excess does not imply a negative tangent direction when the quadratic term vanishes.

### 4.4 Null derivative does not force any excess

$$
R(t)=\begin{pmatrix}1&t\\0&0\end{pmatrix},\qquad
R'(0)=D_0,\qquad \operatorname{Tr}(ER(t))=1.
$$

The overlap is identically at the cap. Together, Sections 4.2–4.4 show that the case $g(D,D)=0$ is genuinely undecided by the quadratic theorem.

### 4.5 Positive tangent form gives only a local, not global, cap

$$
P_+(t)=
\begin{pmatrix}
1-t^2+t^4&t\\
t-2t^3+2t^5-t^7&t^2-t^4
\end{pmatrix},\qquad
D_+=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad D_+^2=I.
$$

Now $g(D_+,D_+)=1$ and

$$
\operatorname{Tr}(EP_+(t))-1=-t^2+t^4=t^2(t^2-1).
$$

So the cap holds exactly for $|t|\le1$ and fails exactly for $|t|>1$. At $t=\sqrt2$ the exact matrix and its key properties are

$$
P_+(\sqrt2)=
\begin{pmatrix}
3&\sqrt2\\
-3\sqrt2&-2
\end{pmatrix},
\qquad P_+(\sqrt2)^2=P_+(\sqrt2),
\qquad \operatorname{Tr}(EP_+(\sqrt2))=3.
$$

The cap excess is $2$, although the base tangent form is strictly positive. A local derivative criterion therefore gives no finite-displacement onset, global cap, or cap nesting along a path.

## 5. What one-point differentiability does and does not buy

It buys continuity and constancy of rank near the base, the exact difference-square limit (C), the $o(t^2)$ expansion (D), and the two-sided sign conclusion when $g(D,D)<0$. It does not buy differentiability at other points, a second derivative, a $C^2$ Taylor formula, control of the term $o(t^2)$ at any fixed nonzero distance, a global cap, a nesting statement, or a decision when $g(D,D)=0$. The theorem concerns only the real algebraic overlap; it does not turn an oblique overlap into a probability or fidelity.

## 6. Premise ledger and comparison with Edition 8

- Finite matrix trace linearity and cyclicity: PROVED HERE by entrywise summation.
- Local idempotency: ASSUMED as the structural hypothesis.
- Entrywise differentiability at the single base point: ASSUMED as the regularity hypothesis.
- Local equal real trace: PROVED HERE from the preceding two hypotheses via the image-kernel decomposition and integer-valued trace; it may be deleted as an independent premise.
- Definition $g(D,D)=\frac12\operatorname{Re}\operatorname{Tr}(D^2)$: DEFINITION, no geometric positivity presumed.
- Orthogonality, self-adjoint tangents, analyticity, $C^2$ regularity, contour separation, and global differentiability: NOT USED.
- Orthogonal projectors are needed only for the separate elementary comparison $0\le\operatorname{Tr}(PR)\le\operatorname{rank}P$, not for (A)–(E).

I find Theorem 8 and Corollary 9 of Edition 8 correct as stated, including their necessary-not-sufficient qualification. My derivation differs by proving trace constancy before the path limit and by using exact polynomial families to exhaust the null alternatives and to give an exact finite-displacement failure after a positive quadratic start. No stronger global or null-case claim survives.
