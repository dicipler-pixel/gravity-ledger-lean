# Independent reconstruction of the moving wall

## Scope and route

All matrix operations below are over the complex numbers, and $x,y$ are real with $|x|,|y|<1/4$. Start only from
$$z=x+iy,\qquad w=x+iy^2,\qquad
P=\frac1a\begin{pmatrix}1&w\\z&zw\end{pmatrix},\qquad a=1+zw,$$
and $g_{ij}=\tfrac12\operatorname{Re}\operatorname{Tr}(D_iD_j)$, $D_i=\partial_iP$. This argument differs from the Edition 8 proof display: it factors the two parametric derivatives into nilpotent column-row products, and it obtains the contour record from an explicit resolvent and elementary power-series integration rather than invoking functional calculus.

## 1. Projector algebra

Put $u=(1,z)^T$ and $v=(1,w)$. Then $P=uv/a$ and $vu=a$. Since $|zw|<1$ on the parameter box, $a\ne0$, and
$$P^2=\frac{u(vu)v}{a^2}=P,\qquad \operatorname{Tr}P=\frac{vu}a=1.$$
Thus $Q=I-P$ is also idempotent, $PQ=QP=0$, and $\operatorname{Tr}Q=1$.

## 2. Tangent traces and the exact wall

Let $e_2=(0,1)^T$. Direct differentiation and the column-row factorization give
$$P_z=\frac{cv}{a},\quad c=e_2-\frac wau,\qquad vc=0,$$
$$P_w=\frac{ur}{a},\quad r=e_2^T-\frac zav,\qquad ru=0.$$
Consequently $P_z^2=P_w^2=0$. Also
$$P_zP_w=\frac{cr}{a},\qquad
rc=1-\frac{2zw}{a}+\frac{zw}{a}=\frac1a,$$
so cyclicity of the two-dimensional trace yields
$$\operatorname{Tr}(P_zP_w)=\operatorname{Tr}(P_wP_z)=\frac1{a^2}.$$
Because $\partial_x=\partial_z+\partial_w$ and $\partial_y=i(\partial_z+2y\partial_w)$,
$$\operatorname{Tr}D_x^2=\frac2{a^2},\qquad
\operatorname{Tr}(D_xD_y)=\frac{i(1+2y)}{a^2},\qquad
\operatorname{Tr}D_y^2=-\frac{4y}{a^2}.$$
On $x=0$ we have $a=1-y^3$, which is real and positive. Taking real parts therefore gives
$$g(0,y)=\frac1{(1-y^3)^2}\begin{pmatrix}1&0\\0&-2y\end{pmatrix},
\qquad \det g(0,y)=-\frac{2y}{(1-y^3)^4}.$$
Hence $g$ is positive definite for $y<0$, positive semidefinite of rank one at $y=0$, and indefinite of signature $(1,1)$ for $y>0$. Moreover $\partial_y\det g(0,0)=-2$, so this is a transverse crossing, not a tangential touch.

The null direction at the wall is not a stationary direction of the chart:
$$D_y(0,0)=iP_z(0,0)=\begin{pmatrix}0&0\\i&0\end{pmatrix}\ne0,
\qquad D_y(0,0)^2=0.$$
Thus any stronger assertion that a null tangent of $g$ must vanish is false for complex idempotents.

## 3. The moving generator has no exceptional point

Define
$$\lambda=2+\frac y{10},\qquad \mu=5+\frac y5,\qquad H=\lambda P+\mu Q.$$
On range $P$, $H$ acts by $\lambda$; on range $Q$, it acts by $\mu$. These are complementary one-dimensional spaces, and
$$\mu-\lambda=3+\frac y{10}>0$$
throughout the box. The generator is therefore diagonalizable with two separated eigenvalues for every $x,y$ under consideration. There is no coalescence and no defective eigenvalue, hence no exceptional point.

For an exact counterexample family on the wall-crossing line, put $a_s=1-s^3$. Then
$$P(0,s)=\frac1{a_s}\begin{pmatrix}1&is^2\\is&-s^3\end{pmatrix},$$
and
$$H(0,s)=\begin{pmatrix}
5+s/5-(3+s/10)/a_s&-i(3+s/10)s^2/a_s\\
-i(3+s/10)s/a_s&5+s/5+(3+s/10)s^3/a_s
\end{pmatrix}.$$
At $s=0$ this is exactly $H(0,0)=\operatorname{diag}(2,5)$, while $\det g(0,0)=0$. Its eigenvalues remain $2$ and $5$, and the contour record below remains analytic. This exact matrix family refutes each general implication “$\det g=0$ implies an exceptional point” and “$\det g=0$ implies a singular contour record.”

## 4. Exact contour count and trace-log, without a functional-calculus premise

For $\zeta\notin\{\lambda,\mu\}$, define
$$R(\zeta)=(\zeta I-H)^{-1}=\frac{P}{\zeta-\lambda}+\frac{Q}{\zeta-\mu}.$$
The second equality follows by multiplication: $(\zeta I-H)P=(\zeta-\lambda)P$, similarly for $Q$, and $P+Q=I$. In particular
$$\operatorname{Tr}R(\zeta)=\frac1{\zeta-\lambda}+\frac1{\zeta-\mu}.$$

Use the positively oriented circle $C$ with $\zeta(\theta)=2+\tfrac25e^{i\theta}$. On the stated box,
$$|\lambda-2|=\frac{|y|}{10}<\frac1{40}<\frac25,\qquad
|\mu-2|=3+\frac y5>3-\frac1{20}>\frac25.$$
Also $\operatorname{Re}\zeta\ge\tfrac85$ on and inside $C$, so the principal logarithm is analytic there.

The only contour facts needed can be proved directly. For $b$ inside $C$, expand uniformly
$$\frac1{\zeta-b}=\sum_{m\ge0}\frac{(b-2)^m}{(\zeta-2)^{m+1}}.$$
For $b$ outside $C$, expand instead
$$\frac1{\zeta-b}=-\sum_{m\ge0}\frac{(\zeta-2)^m}{(b-2)^{m+1}}.$$
Explicit integration of $(\zeta-2)^m$ around the circle gives zero unless $m=-1$, in which case it gives $2\pi i$. This proves the two resolvent integrals. For the logarithm, use on $C$ the absolutely and uniformly convergent Taylor series
$$\operatorname{Log}\zeta=\operatorname{Log}2+\sum_{n\ge1}\frac{(-1)^{n+1}}n\left(\frac{\zeta-2}{2}\right)^n.$$
Multiplying by the two resolvent expansions and integrating term by term, only the power $(\zeta-2)^{-1}$ survives. The inside term evaluates the same Taylor series at $\lambda$, while the outside term has no negative power. Therefore
$$\frac1{2\pi i}\oint_C R(\zeta)\,d\zeta=P,$$
$$N=\frac1{2\pi i}\oint_C\operatorname{Tr}R(\zeta)\,d\zeta=1,$$
$$Z=\frac1{2\pi i}\oint_C\operatorname{Log}(\zeta)\operatorname{Tr}R(\zeta)\,d\zeta
=\operatorname{Log}(2+y/10).$$
These formulas hold for $y<0$, $y=0$, and $y>0$ alike. In particular $Z(0)=\log2$ and
$$Z'(y)=\frac1{20+y}>0,$$
so the trace-log genuinely changes across the wall. The projector also genuinely moves because $D_y(0,0)\ne0$. Meanwhile $N$ is exactly constant.

At the numerical test points the exact values are
$$\begin{array}{c|c|c|c|c}
y&\det g&(\lambda,\mu)&N&Z\\ \hline
-1/5&\frac{2/5}{(126/125)^4}>0&(99/50,124/25)&1&\log(99/50)\\
0&0&(2,5)&1&\log2\\
1/5&-\frac{2/5}{(124/125)^4}<0&(101/50,126/25)&1&\log(101/50)
\end{array}$$
with determinant values approximately $0.387451960619$, $0$, and $-0.413060154087$, and trace-logs approximately $0.683096844706$, $0.693147180560$, and $0.703097511413$.

## 5. Independent computation

`wall_check.py` uses fresh SymPy assertions for the idempotency, tangent traces, wall matrix, nonzero wall tangent, spectral identities, and resolvent decomposition. Separately, it solves the $2\times2$ resolvent system at every node of a 2048-node midpoint rule on $C$; it does not insert the integrated answer into that quadrature. All assertions passed and the process exited zero. At $y=-0.2,0,0.2$, the largest projector-quadrature error was $6.67\times10^{-16}$, the largest count error was $1.78\times10^{-15}$, and the largest trace-log error was $1.12\times10^{-15}$. Full values are in `wall_check.out`.

SHA-256:
- `wall_check.py`: `a9908ca865ef6ee697a312e66390fab54df056a586a5117884402dff80246e6b`
- `wall_check.out`: `afe2378c9c5ef0cae54e552a9689a89200c02796c5c720cc39687016670dd456`

## 6. Premise ledger and Edition 8 verdict

**PROVED HERE:** nonvanishing of $a$; idempotency and rank; all tangent traces; the determinant and its three sign regimes; transversality; nonzero null tangent; diagonalizability and spectral separation; the explicit resolvent; contour inclusion; analyticity of the chosen logarithm; and all three contour integrals. The needed circular-contour identities are proved by the displayed uniformly convergent expansions.

**ASSUMED:** no additional spectral, Hermiticity, normality, positivity, exceptional-point, or functional-calculus hypothesis. The parameter box, the circle $C$, and the principal branch are data of the statement. Ordinary real and complex arithmetic, finite matrix trace, and elementary convergence of the displayed power series are the only background operations.

**Not established by this example:** any gravitational field equation, any relation between this chart wall and a spacetime horizon, or any general claim that an arbitrary trace-log is regular at every metric wall.

**Edition 8 verdict:** no false statement was found in Theorem 16 or in its count and trace-log conclusions. The exact counterexamples above concern stronger implications that Theorem 16 itself does not make.
