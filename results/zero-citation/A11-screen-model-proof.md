# A11 — Self-contained spectral-screen fragment

## 1. Scope, definitions, and physical premises

All parameters below are strictly positive unless stated otherwise. The symbol $O_p$ means that the implied constant may depend on the fixed exponent $p$, but not on $t$. Asymptotic equivalence $X\sim Y$ means $X/Y\to1$.

**Definition 1 (screen variables).** Let $r$ be a spherical areal radius, $M$ a source mass, and $a$ the magnitude of the inward acceleration of a test body. Define
$$
a_N:=\frac{GM}{r^2}.
$$

**Premise P1 (areal slot count; assumed physics).** The number of accessible screen slots at radius $r$ is
$$
N_A=\frac{4\pi r^2c^3}{G\hbar}.
$$

**Premise P2 (screen energy balance and inertia; assumed physics).** The screen response obeys
$$
Mc^2=\frac12N_Ak_BT\,f(T),
$$
and $a$ is the acceleration entering the ordinary inertial response of a test mass. No derivation of either statement from an operator trace is assumed.

**Premise P3 (acceleration–temperature relation; assumed physics).**
$$
k_BT=\frac{\hbar a}{2\pi c}.
$$

**Definition 2 (cutoff scales).** Given a positive frequency cutoff $\omega_D$, define
$$
T_D:=\frac{\hbar\omega_D}{k_B},\qquad
a_D:=\frac{2\pi ck_BT_D}{\hbar}=2\pi c\omega_D,
\qquad t:=\frac{T}{T_D}.
$$
Premise P3 also gives $T/T_D=a/a_D$, hence $t=a/a_D$.

**Premise P4 (continuum thermal spectrum; assumed physics).** For a fixed real $p\ge0$, the physical mode density and response energy are
$$
\rho_p(\omega)=(p+1)N_A\frac{\omega^p}{\omega_D^{p+1}},
\qquad 0\le\omega\le\omega_D,
$$
and
$$
U(T)=\frac12\int_0^{\omega_D}\rho_p(\omega)
       \frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\qquad f_p(T):=\frac{2U(T)}{N_Ak_BT}.
$$
Away from the cutoff, $\rho_p$ is zero. This is a continuum model, not a property of a finite screen chart.

**Premise P5 (universal cutoff; separate assumed physics).** When a source-independent acceleration scale is claimed, $\omega_D$, and consequently $T_D$ and $a_D$, are independent of $M$ and $r$.

**Premise P6 (circular nonrelativistic orbit; assumed physics).** Outside a compact spherical source, a circular orbit of radius $r$ and speed $v$ satisfies $v^2/r=a$.

**Premise P7 (finite midpoint spectrum; separate assumed approximation).** For the finite-mode comparison, replace the flat continuum by $m$ equal-weight modes
$$
\omega_j=\frac{j-\tfrac12}{m}\omega_D,\qquad j=1,\ldots,m,
$$
so that, with $h(u):=u/(e^u-1)$ and $h(0):=1$,
$$
f_m(t):=\frac1m\sum_{j=1}^m h(u_j),
\qquad u_j:=\frac{\hbar\omega_j}{k_BT}=\frac{j-\tfrac12}{mt}.
$$

Only elementary real analysis is used mathematically: exponential Taylor expansion, integration by substitution and parts, termwise integration of nonnegative series, and convergence of midpoint Riemann sums. The nontrivial evaluation $\zeta(2)=\pi^2/6$ is proved below rather than assumed.

## 2. The screen equation and its exact Newtonian specialization

**Theorem 1 (screen algebra).** Premises P1–P3 imply
$$
\boxed{a\,f(T)=a_N.}\tag{1}
$$
In particular, if $f\equiv1$ is additionally imposed, then $a=a_N=GM/r^2$ exactly.

**Proof.** Substitute P1 and P3 into P2:
$$
\begin{aligned}
Mc^2
&=\frac12\frac{4\pi r^2c^3}{G\hbar}
  \frac{\hbar a}{2\pi c}f(T)
 =\frac{r^2c^2}{G}a f(T).
\end{aligned}
$$
Cancelling $c^2$ and rearranging gives $a f(T)=GM/r^2$. The second assertion is immediate. $\square$

This is dimensional and algebraic bookkeeping. The value of $G$ is already present in P1; it is not predicted by (1).

## 3. Three analytic lemmas

**Lemma 1 (the Bose factor).** The continuous function
$$
h(u)=\frac{u}{e^u-1}\quad(u>0),\qquad h(0)=1
$$
satisfies $0<h(u)\le1$, is strictly decreasing, and obeys
$$
h(z)=1-\frac z2+O(z^2)\qquad(z\downarrow0).\tag{2}
$$
For every $u\ge1$,
$$
h(u)\le2e^{-u/2}.\tag{3}
$$

**Proof.** Since $e^u\ge1+u$, we have $h(u)\le1$. Differentiating the numerator condition gives
$$
h'(u)=\frac{e^u-1-ue^u}{(e^u-1)^2}.
$$
If $q(u)=e^u-1-ue^u$, then $q(0)=0$ and $q'(u)=-ue^u<0$, so $h'<0$ for $u>0$. Taylor expansion yields
$$
\frac{e^z-1}{z}=1+\frac z2+O(z^2),
$$
whose reciprocal gives (2). Finally, for $u\ge1$, $1-e^{-u}\ge1-e^{-1}>1/2$, hence $h(u)\le2ue^{-u}$. The elementary inequality $u\le e^{u/2}$ (the minimum of $e^{u/2}/u$ for $u>0$ is $e/2>1$) gives (3). $\square$

**Lemma 2 (Bose–zeta integral, including a proof of the Basel value).** For $s>1$ define
$$
\Gamma(s):=\int_0^\infty x^{s-1}e^{-x}\,dx,
\qquad \zeta(s):=\sum_{n=1}^\infty n^{-s}.
$$
Then for every $p\ge0$,
$$
C_p:=\int_0^\infty\frac{u^{p+1}}{e^u-1}\,du
=\Gamma(p+2)\zeta(p+2).\tag{4}
$$
In particular $C_0=\pi^2/6$.

**Proof.** For $u>0$,
$$
\frac1{e^u-1}=\sum_{n=1}^\infty e^{-nu}.
$$
All terms are nonnegative, so termwise integration is justified. The substitution $x=nu$ gives
$$
\int_0^\infty u^{p+1}e^{-nu}\,du
=n^{-(p+2)}\Gamma(p+2).
$$
Summing over $n$ proves (4).

It remains to evaluate $\zeta(2)$ without quoting it. Let
$$
S:=\{(x,y):0<x<1,\ 0<y<1\},\qquad
\Delta:=\{(u,v):u>0,\ v>0,\ u+v<\pi/2\}.
$$
On $\Delta$, put
$$
x=\frac{\sin u}{\cos v},\qquad y=\frac{\sin v}{\cos u}.
$$
Since $u+v<\pi/2$, both $x$ and $y$ are less than $1$. Conversely, for $(x,y)\in S$, the unique $u,v\in(0,\pi/2)$ determined by
$$
\cos^2u=\frac{1-x^2}{1-x^2y^2},\qquad
\cos^2v=\frac{1-y^2}{1-x^2y^2}
$$
satisfy $\sin u=x\cos v$, $\sin v=y\cos u$, and $u+v<\pi/2$. Thus the substitution is a bijection from $\Delta$ to $S$. Its Jacobian is
$$
\frac{\partial(x,y)}{\partial(u,v)}
=1-\frac{\sin^2u\,\sin^2v}{\cos^2u\,\cos^2v}
=1-x^2y^2.
$$
Consequently, expanding a nonnegative geometric series term by term,
$$
\begin{aligned}
\sum_{n=0}^\infty\frac1{(2n+1)^2}
&=\iint_S\frac{dx\,dy}{1-x^2y^2}\\
&=\iint_\Delta du\,dv
=\frac12\left(\frac\pi2\right)^2
=\frac{\pi^2}{8}.
\end{aligned}
$$
Splitting $\zeta(2)$ into odd and even terms gives
$$
\zeta(2)=\frac{\pi^2}{8}+\frac14\zeta(2),
$$
so $\zeta(2)=\pi^2/6$. Since $\Gamma(2)=1$, $C_0=\zeta(2)=\pi^2/6$. $\square$

**Lemma 3 (exponentially small cutoff tail).** For fixed $p\ge0$, put
$$
J_p(Y):=\int_0^Y\frac{u^{p+1}}{e^u-1}\,du.
$$
Then, as $Y\to\infty$,
$$
0\le C_p-J_p(Y)=O_p\!\left(Y^{p+1}e^{-Y}\right).\tag{5}
$$

**Proof.** For $u\ge Y\ge1$, $e^u-1\ge(1-e^{-1})e^u$. Therefore
$$
0\le C_p-J_p(Y)
\le(1-e^{-1})^{-1}\int_Y^\infty u^{p+1}e^{-u}\,du.
$$
Write $q=p+1>0$ and $I_q(Y)=\int_Y^\infty u^qe^{-u}du$. For $Y\ge2q$, integration by parts gives
$$
I_q(Y)=Y^qe^{-Y}+qI_{q-1}(Y)
\le Y^qe^{-Y}+\frac qY I_q(Y)
\le Y^qe^{-Y}+\frac12I_q(Y).
$$
Thus $I_q(Y)\le2Y^qe^{-Y}$, proving (5). $\square$

## 4. Continuum thermal response

**Theorem 2 (exact response and both limits).** Under P4, with $t=T/T_D$,
$$
\boxed{f_p(t)=(p+1)t^{p+1}\int_0^{1/t}
\frac{u^{p+1}}{e^u-1}\,du.}\tag{6}
$$
Equivalently,
$$
f_p(t)=(p+1)\int_0^1x^p h(x/t)\,dx.\tag{7}
$$
Moreover:

1. $0<f_p(t)<1$ for finite $t>0$, and $f_p$ is strictly increasing.
2. As $t\to\infty$,
$$
f_p(t)=1-\frac{p+1}{2(p+2)t}+O(t^{-2}).\tag{8}
$$
3. As $t\to0$, with $C_p$ as in Lemma 2,
$$
\boxed{f_p(t)=(p+1)C_p t^{p+1}+O_p(e^{-1/t}).}\tag{9}
$$
In particular,
$$
f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1},
\qquad
f_0(t)=\frac{\pi^2}{6}t+O(e^{-1/t}).\tag{10}
$$

**Proof.** First note that P4 normalizes the density:
$$
\int_0^{\omega_D}\rho_p(\omega)d\omega=N_A.
$$
In the definition of $f_p$, substitute $u=\hbar\omega/(k_BT)$. Since
$$
\frac{\hbar\omega_D}{k_BT}=\frac{T_D}{T}=\frac1t,
$$
collecting powers of $k_BT$ and $\hbar$ gives (6). Alternatively, put $x=\omega/\omega_D$ in the original integral; then $\hbar\omega/(k_BT)=x/t$, and (7) follows.

For (7), $0<h(x/t)<1$ for $x>0$, so $0<f_p<1$. If $t$ increases, $x/t$ decreases, and Lemma 1 says that $h(x/t)$ strictly increases; hence $f_p$ strictly increases. Using (2) uniformly for $0\le x\le1$,
$$
\begin{aligned}
f_p(t)
&=(p+1)\int_0^1x^p\left(1-\frac{x}{2t}
  +O(x^2t^{-2})\right)dx\\
&=1-\frac{p+1}{2(p+2)t}+O(t^{-2}),
\end{aligned}
$$
which is (8).

Finally, (6), Lemma 2, and Lemma 3 give
$$
\begin{aligned}
f_p(t)
&=(p+1)t^{p+1}\left[C_p+O_p\left(t^{-(p+1)}e^{-1/t}\right)\right]\\
&=(p+1)C_pt^{p+1}+O_p(e^{-1/t}).
\end{aligned}
$$
This proves (9), and (10) follows from $C_0=\pi^2/6$. $\square$

**Corollary 1 (existence and uniqueness of the acceleration root).** Fix $p\ge0$ and $a_D$. For every $a_N>0$, the equation
$$
a f_p(a/a_D)=a_N\tag{11}
$$
has exactly one positive solution $a$. The solution tends to $0$ as $a_N\to0$ and to $\infty$ as $a_N\to\infty$.

**Proof.** The function $a\mapsto f_p(a/a_D)$ is positive and strictly increasing by Theorem 2. Hence $a\mapsto af_p(a/a_D)$ is strictly increasing. Its limit at $a=0$ is zero by (9), and its limit at infinity is infinity because $f_p\to1$. This gives existence and uniqueness.

For the last assertions, write $F(a)=af_p(a/a_D)$. If $a\ge\varepsilon>0$, then $F(a)\ge F(\varepsilon)>0$. Thus $F(a)=a_N$ forces $a<\varepsilon$ once $a_N<F(\varepsilon)$, proving $a\to0$ as $a_N\to0$. Conversely $f_p<1$ implies $a_N=F(a)<a$, so $a>a_N$ and hence $a\to\infty$ as $a_N\to\infty$. $\square$

## 5. Newtonian branch of the flat continuum

Taking $f=1$ is the exact specialization proved in Theorem 1. The actual flat thermal spectrum has the following more precise high-acceleration statement.

**Theorem 3 (high-acceleration Newtonian limit and additive offset).** Let $p=0$, and let $a$ be the unique root of (11). As $a_N/a_D\to\infty$,
$$
\frac a{a_N}\to1,
\qquad
\boxed{a-a_N\longrightarrow\frac{a_D}{4}.}\tag{12}
$$
More precisely, $a-a_N=a_D/4+o(a_D)$ as $a_N/a_D\to\infty$. If one defines $a_0:=6a_D/\pi^2$, the limiting offset is $\pi^2a_0/24$.

**Proof.** Put $s=a/a_D$ and $n=a_N/a_D$. Equation (11) is $n=sf_0(s)$. Corollary 1 gives $s\to\infty$ when $n\to\infty$. By (8) with $p=0$,
$$
f_0(s)=1-\frac1{4s}+O(s^{-2}),
$$
so
$$
n=sf_0(s)=s-\frac14+O(s^{-1}).
$$
Therefore $s-n=1/4+O(s^{-1})$. Multiplying by $a_D$ proves the second part of (12), and $a/a_N=s/n\to1$ follows. Finally $a_D/4=(\pi^2a_0/6)/4=\pi^2a_0/24$. $\square$

Thus the continuum model approaches inverse-square acceleration relatively, but its finite high-acceleration correction approaches a nonzero additive constant. The exact statement $a=a_N$ requires the additional simplification $f=1$; it is not the finite-$T$ Bose response.

For a purely numerical unit conversion, stipulating $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$ gives
$$
a_D=\frac{\pi^2a_0}{6}=1.9739208802\times10^{-10}\,\mathrm{m\,s^{-2}},
$$
$$
\frac{a_D}{4}=4.9348022005\times10^{-11}\,\mathrm{m\,s^{-2}},
\qquad
T_D=\frac{\hbar a_D}{2\pi ck_B}=8.0042758621\times10^{-31}\,\mathrm K.
$$
These are conversions of an assumed scale, not predictions or measurements.

## 6. Deep low-acceleration asymptote

**Theorem 4 (general spectral exponent).** Fix $p\ge0$, $a_D$, and the source parameters entering $a_N$. As $a_N/a_D\to0$, the unique positive root of (11) satisfies
$$
\boxed{a\sim\left(\frac{a_D^{p+1}a_N}{K_p}\right)^{1/(p+2)},
\qquad K_p:=(p+1)\Gamma(p+2)\zeta(p+2).}\tag{13}
$$
If $a_N=GM/r^2$ with $M$ and $a_D$ fixed and $r\to\infty$, then
$$
a\propto r^{-2/(p+2)}.
$$
Under P6,
$$
v\propto r^{p/[2(p+2)]},
\qquad
v^4\sim\left(\frac{a_D^{p+1}}{K_p}\right)^{2/(p+2)}
(GM)^{2/(p+2)}r^{2p/(p+2)}.\tag{14}
$$

**Proof.** Corollary 1 gives $a\to0$, hence $t=a/a_D\to0$. Divide (11) by $a$ and use (9):
$$
\frac{a_N}{a}=f_p(t)\sim K_pt^{p+1}
=K_p\left(\frac a{a_D}\right)^{p+1}.
$$
Thus $a_N\sim K_pa^{p+2}/a_D^{p+1}$, which is (13). Substituting $a_N=GM/r^2$ gives the displayed radial acceleration law. Since $v^2=ar$, $v^2\propto r^{p/(p+2)}$, and taking square roots and fourth powers gives (14). $\square$

**Corollary 2 (flat density: deep square-root law and asymptotically flat speed).** For $p=0$, $K_0=\pi^2/6$. Define
$$
\boxed{a_0:=\frac{6a_D}{\pi^2}.}\tag{15}
$$
Then, as $a_N/a_D\to0$,
$$
\boxed{a\sim\sqrt{a_0a_N}=\frac{\sqrt{GMa_0}}{r}.}\tag{16}
$$
Under P6,
$$
\boxed{v^4\sim GMa_0.}\tag{17}
$$
If one replaces the full response by the idealized exact deep law $f(a)=a/a_0$, then (16) and $v^4=GMa_0$ hold exactly. If P5 also holds, $a_0$ is source-independent; without P5 the derived scale is $6a_D(M,r)/\pi^2$, not a universal constant.

**Proof.** This is Theorem 4 with $p=0$, since $a_D/K_0=6a_D/\pi^2=a_0$. For a circular orbit, $v^4=(ar)^2$ and $(ar)^2\sim a_0a_Nr^2=GMa_0$. The exact-law assertion follows by direct substitution. $\square$

**Counterexample 1 (a nonzero density exponent does not give flat rotation).** For $p=1$,
$$
K_1=2\Gamma(3)\zeta(3)=4\zeta(3),
\qquad f_1(t)\sim4\zeta(3)t^2.
$$
Theorem 4 therefore gives
$$
a\sim\left(\frac{a_D^2GM}{4\zeta(3)}\right)^{1/3}r^{-2/3},
\qquad v\propto r^{1/6}.
$$
Thus the mere presence of a thermal cutoff is insufficient: the flat low-frequency exponent $p=0$ is essential within this family.

## 7. Finite positive-frequency modes and the order of limits

**Theorem 5 (finite-mode caveat).** Under P7, let $f_m$ be the finite midpoint response and let $f_0$ be the $p=0$ continuum response. Then:

1. For every fixed $m$ and all sufficiently small $t>0$,
$$
0<f_m(t)\le2e^{-1/(4mt)},
\qquad
\frac{f_m(t)}t\le\frac2t e^{-1/(4mt)}.\tag{18}
$$
Consequently $f_m(t)/t\to0$ exponentially as $t\to0$.
2. For every fixed $t>0$,
$$
\lim_{m\to\infty}f_m(t)=f_0(t).\tag{19}
$$
3. The two orders of limits differ:
$$
\boxed{
\lim_{m\to\infty}\lim_{t\to0}\frac{f_m(t)}t=0,
\qquad
\lim_{t\to0}\lim_{m\to\infty}\frac{f_m(t)}t=\frac{\pi^2}{6}.
}\tag{20}
$$

**Proof.** The smallest dimensionless frequency is $u_1=1/(2mt)$. If $t\le1/(2m)$, then $u_1\ge1$. Since $h$ is decreasing and positive, Lemma 1 gives
$$
0<f_m(t)\le h(u_1)\le2e^{-u_1/2}=2e^{-1/(4mt)},
$$
which proves (18) and the first assertion.

For fixed $t>0$, define $\varphi_t(x)=h(x/t)$ on $[0,1]$. It is continuous, including at $x=0$ because $h(0)=1$. Formula (7) for $p=0$ says $f_0(t)=\int_0^1\varphi_t(x)dx$, while
$$
f_m(t)=\frac1m\sum_{j=1}^m
\varphi_t\left(\frac{j-\tfrac12}{m}\right)
$$
is its midpoint Riemann sum. For completeness, uniform continuity implies that for every $\varepsilon>0$ there is $\delta>0$ such that $|\varphi_t(x)-\varphi_t(y)|<\varepsilon$ whenever $|x-y|<\delta$. On each midpoint interval of length $1/m<\delta$,
$$
\left|\int_{(j-1)/m}^{j/m}\varphi_t(x)dx
-\frac1m\varphi_t\left(\frac{j-\tfrac12}{m}\right)\right|
<\frac{\varepsilon}{m}.
$$
Summing over $j$ proves (19).

For each fixed $m$, the inner limit in the first expression of (20) is zero by (18). For each fixed $t$, the inner limit in the second expression is $f_0(t)/t$ by (19), and Theorem 2 gives $f_0(t)/t\to\pi^2/6$. $\square$

**Consequence for the strict deep branch.** A fixed finite $m$ does not retain the coefficient $\pi^2/6$ required by Corollary 2: its low-$t$ response is $o(t)$, indeed exponentially smaller than $t$. Hence one cannot take $t\to0$ first at finite $m$ and then obtain the strict continuum square-root law by taking $m\to\infty$. The displayed order $m\to\infty$ at fixed $t>0$, followed by $t\to0$, does retain it. A joint limit requires separately specified control; neither a low-gap spectrum nor a zero-frequency mechanism follows from the screen algebra.

**Numerical check (not part of the proof).** Direct evaluation of the formulas gives
$$
\frac{f_{10}(0.01)}{f_0(0.01)}=0.2062262804244\ldots,
\qquad
\frac{f_{100}(0.01)}{f_0(0.01)}=0.9873348520447\ldots,
$$
and
$$
\frac{f_{100}(0.001)}{f_0(0.001)}=0.2062262804244\ldots.
$$
The near-equality of the first and third ratios to the displayed digits is a numerical fact, not asserted as an exact finite-sum identity.

## 8. PREMISES LIST and exact logical status

| Premise or ingredient | Status in this fragment | Where used |
|---|---|---|
| P1: $N_A=4\pi r^2c^3/(G\hbar)$ | **Assumed physical input** | Theorem 1; inserts $G$ and area scaling |
| P2: $Mc^2=\tfrac12N_Ak_BTf$ and ordinary inertia | **Assumed physical input** | Theorem 1 and acceleration interpretation |
| P3: $k_BT=\hbar a/(2\pi c)$ | **Assumed physical input** | Theorem 1 and $t=a/a_D$ |
| P4: normalized $\rho_p$ and half-weight Bose response energy | **Assumed physical input** | Theorems 2–5 |
| P5: $\omega_D$ independent of source and radius | **Assumed only for universality** | Universal $a_0$ in Corollary 2 |
| P6: $v^2/r=a$ for a circular orbit | **Assumed orbital mechanics** | Equations (14), (17), and the $p=1$ counterexample |
| P7: finite equal-weight midpoint modes | **Assumed separate approximation** | Theorem 5 |
| Density normalization $\int\rho_p=N_A$ | **Proved** from P4 | Theorem 2 |
| Bose–zeta integral (4) | **Proved** by a nonnegative series expansion | Theorem 2 |
| $\zeta(2)=\pi^2/6$ | **Proved** in Lemma 2 by an explicit double-integral substitution | $K_0$, $a_0$, and (20) |
| Tail and Taylor estimates | **Proved** in Lemmas 1 and 3 | Both asymptotic branches |
| Midpoint-sum convergence | **Proved** from uniform continuity | Theorem 5 |
| Standard exponential calculus, integration by substitution/parts, and nonnegative termwise integration | **Elementary mathematical premises; every invocation displayed** | Lemmas 1–3 and Theorem 2 |

## 9. What is not proved

1. No microscopic operator is constructed that realizes P1–P5 or P7. In particular, neither $G$ nor a numerical $a_0$ is derived.
2. No entropy, horizon, Lorentzian metric, gravitational field equation, covariant conservation law, light-deflection law, or relativistic completion follows from these calculations.
3. The full flat-density response is not an arbitrary prescribed interpolation function. Its high-acceleration limit has the additive offset in Theorem 3, and its deep square-root law is asymptotic rather than an exact identity for all accelerations.
4. A source-dependent cutoff does not yield a universal $a_0$; a $p=1$ spectrum does not yield asymptotically flat circular speeds; and a fixed finite set of strictly positive midpoint frequencies loses the strict low-temperature continuum coefficient.
5. The numerical evaluations above check formulas only. They are not observational tests and are not used in any proof.

Accordingly, the proved result is a conditional theorem about the explicitly postulated screen equations. It is not a derivation of gravitation from a trace-log or from a finite projector theorem.
