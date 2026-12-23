# G1. Conditional spectral-screen model

This section is an independent conditional branch. It starts with explicitly postulated screen and thermal laws, not with the finite-projector results. All dimensional constants and all response functions are defined below. Throughout, $r,M,G,c,\hbar,k_B,\omega_D$ are positive, the density exponent $p$ is real and satisfies $p\geq0$, and $O_p$ allows its implicit constant to depend on $p$ but not on the dimensionless temperature.

## G1.1. Variables and modelling premises

**Definition G1.1 (screen variables).** In a spherical exterior region, let $r$ be areal radius, $M$ the enclosed source mass, $a>0$ the magnitude of the inward test-body acceleration, and define the Newtonian comparison acceleration
$$
a_N:=\frac{GM}{r^2}.
$$

**Premise S1 (spherical exterior and inertia; assumed physics).** The source is compact and spherical, $M$ is fixed in the exterior limit under consideration, and $a$ is the acceleration in the ordinary inertial response of a test body. Other accelerations are absent. This premise also supplies the interpretation of $a_N$; it is not derived from an operator.

**Premise S2 (areal slot count; assumed physics).** The number of accessible screen slots at radius $r$ is
$$
N_A=\frac{4\pi r^2c^3}{G\hbar}.
$$

**Premise S3 (screen energy balance; assumed physics).** The screen response energy obeys
$$
Mc^2=\frac12N_Ak_BT\,f(T).
$$

**Premise S4 (acceleration–temperature relation; assumed physics).**
$$
k_BT=\frac{\hbar a}{2\pi c}.
$$

**Definition G1.2 (cutoff scales).** For a positive cutoff frequency $\omega_D$, define
$$
T_D:=\frac{\hbar\omega_D}{k_B},\qquad
a_D:=\frac{2\pi ck_BT_D}{\hbar}=2\pi c\omega_D,\qquad
t:=\frac{T}{T_D}.
$$
Premise S4 gives $t=T/T_D=a/a_D$.

**Premise S5 (continuum thermal spectrum; assumed physics).** The physical mode density is zero for $\omega<0$ and $\omega>\omega_D$; for $0\leq\omega\leq\omega_D$,
$$
\rho_p(\omega)=(p+1)N_A\frac{\omega^p}{\omega_D^{p+1}}.
$$
The response energy and dimensionless response are
$$
U(T)=\frac12\int_0^{\omega_D}\rho_p(\omega)
 \frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\qquad f_p(T):=\frac{2U(T)}{N_Ak_BT}.
$$
This is a continuum model, not a statement about a finite operator or a finite screen chart.

**Premise S6 (universal cutoff; separate assumed physics).** Whenever a source-independent acceleration scale is asserted, $\omega_D$, hence $T_D$ and $a_D$, is independent of $M$ and $r$.

**Premise S7 (circular nonrelativistic orbit; separate assumed physics).** A circular orbit of radius $r$ and speed $v$ in the exterior of Premise S1 satisfies $v^2/r=a$.

**Definition G1.3 (finite midpoint comparison spectrum).** For the separate finite-mode comparison, replace the flat continuum by $m$ equal-weight modes
$$
\omega_j=\frac{j-\tfrac12}{m}\omega_D,\qquad j=1,\ldots,m,
$$
and define
$$
f_m(t):=\frac1m\sum_{j=1}^m h(u_j),\qquad
u_j:=\frac{\hbar\omega_j}{k_BT}=\frac{j-\tfrac12}{mt},
$$
where $h(u)=u/(e^u-1)$ for $u>0$ and $h(0)=1$. The use of this finite spectrum is an additional modelling approximation, not a consequence of Premise S5.

## G1.2. The screen equation

**Theorem G1.1 (screen algebra and exact inverse-square specialization).** Premises S2–S4 imply
$$
\boxed{a\,f(T)=a_N=\frac{GM}{r^2}.}\tag{G1.1}
$$
If one additionally imposes $f\equiv1$, then $a=GM/r^2$ exactly. Under the continuum premise S5, equation (G1.1) becomes
$$
a f_p(a/a_D)=a_N.\tag{G1.2}
$$

*Proof.* Substitution gives
$$
Mc^2
=\frac12\frac{4\pi r^2c^3}{G\hbar}
 \frac{\hbar a}{2\pi c}f(T)
=\frac{r^2c^2}{G}a f(T).
$$
Cancellation proves (G1.1). The specialization $f=1$ is immediate, and (G1.2) uses $t=a/a_D$ from Definition G1.2. $\square$

The constant $G$ was inserted in Premise S2. Equation (G1.1) neither predicts $G$ nor supplies a spacetime field equation.

## G1.3. Elementary analytic lemmas

**Lemma G1.2 (thermal factor).** The continuous function
$$
h(u)=\frac{u}{e^u-1}\quad(u>0),\qquad h(0)=1
$$
has the following properties.

1. $0<h(u)\leq1$, with strict inequality for $u>0$, and $h$ is strictly decreasing.
2. Its expansion at zero is
$$
h(u)=1-\frac u2+\frac{u^2}{12}+O(u^4).\tag{G1.3}
$$
3. For every $u\geq1$,
$$
0<h(u)\leq2e^{-u/2}.\tag{G1.4}
$$
4. As $u\to\infty$, $h(u)\sim ue^{-u}$.

*Proof.* Since $e^u>1+u$ for $u>0$, $0<h(u)<1$ there. Differentiation gives
$$
h'(u)=\frac{q(u)}{(e^u-1)^2},\qquad q(u)=e^u-1-ue^u.
$$
Because $q(0)=0$ and $q'(u)=-ue^u<0$ for $u>0$, $q(u)<0$, so $h$ is strictly decreasing.

For the expansion, the analytic extension satisfies
$$
h(-u)=\frac{-u}{e^{-u}-1}=\frac{ue^u}{e^u-1}=h(u)+u.
$$
Thus $h(u)+u/2$ is even. Direct reciprocal expansion of
$$
\frac{e^u-1}{u}=1+\frac u2+\frac{u^2}{6}+\frac{u^3}{24}+O(u^4)
$$
therefore gives (G1.3); evenness excludes a cubic term after the displayed linear term.

If $u\geq1$, then $1-e^{-u}\geq1-e^{-1}>1/2$, so
$$
h(u)=\frac{ue^{-u}}{1-e^{-u}}<2ue^{-u}.
$$
Finally $u\leq e^{u/2}$, because $e^{u/2}/u$ has minimum $e/2>1$ on $u>0$. This proves (G1.4). The last assertion follows from $e^u-1\sim e^u$. $\square$

**Definition G1.4 (the two special functions used below).** For $s>1$, define
$$
\Gamma(s):=\int_0^\infty x^{s-1}e^{-x}\,dx,
\qquad
\zeta(s):=\sum_{n=1}^{\infty}n^{-s}.
$$
The first integral converges because $x^{s-1}$ is integrable near zero and $x^{s-1}e^{-x/2}$ is bounded at infinity. The series converges by comparison with $\int_1^\infty x^{-s}\,dx$. Integration by parts gives $\Gamma(2)=1$ and $\Gamma(3)=2$.

**Lemma G1.3 (internal evaluation of $\zeta(2)$).**
$$
\zeta(2)=\frac{\pi^2}{6}.
$$

*Proof.* Let
$$
S=(0,1)^2,\qquad
\Delta=\{(u,v):u>0,\ v>0,\ u+v<\pi/2\},
$$
and on $\Delta$ put
$$
x=\frac{\sin u}{\cos v},\qquad y=\frac{\sin v}{\cos u}.
$$
Since $u+v<\pi/2$, both coordinates lie in $(0,1)$. Conversely, for $(x,y)\in S$, the numbers $u,v\in(0,\pi/2)$ uniquely determined by
$$
\cos^2u=\frac{1-x^2}{1-x^2y^2},\qquad
\cos^2v=\frac{1-y^2}{1-x^2y^2}
$$
satisfy $\sin u=x\cos v$ and $\sin v=y\cos u$. These equations and $x,y<1$ imply $\sin u<\cos v$ and $\sin v<\cos u$, hence $u+v<\pi/2$. Thus the substitution is a bijection $\Delta\to S$. Its Jacobian is
$$
\frac{\partial(x,y)}{\partial(u,v)}
=\frac{\cos u}{\cos v}\frac{\cos v}{\cos u}
-\frac{\sin u\sin v}{\cos^2v}
 \frac{\sin u\sin v}{\cos^2u}
=1-x^2y^2>0.
$$
Expanding the nonnegative geometric series and integrating its finite partial sums gives
$$
\begin{aligned}
\sum_{n=0}^{\infty}\frac1{(2n+1)^2}
&=\sum_{n=0}^{\infty}\iint_S x^{2n}y^{2n}\,dx\,dy\\
&=\iint_S\frac{dx\,dy}{1-x^2y^2}
=\iint_\Delta du\,dv
=\frac12\left(\frac\pi2\right)^2=\frac{\pi^2}{8}.
\end{aligned}
$$
For $0<r<1$ let $S_r=(0,r)^2$. On $S_r$ the tail after $N$ terms of $\sum_{n\geq0}(xy)^{2n}$ is at most $r^{4N+4}/(1-r^4)$, so the geometric series may be integrated term by term:
$$
\iint_{S_r}\frac{dx\,dy}{1-x^2y^2}
=\sum_{n=0}^\infty\frac{r^{2(2n+1)}}{(2n+1)^2}.
$$
For each fixed $N$, the remaining numerical tail is bounded by $\sum_{n=N+1}^\infty(2n+1)^{-2}$, independently of $r$. Let $r\uparrow1$ and then $N\to\infty$. The finite-$N$ sums converge termwise, while both tails are uniformly small. Consequently the improper integral over $S$ equals $\sum_{n=0}^\infty(2n+1)^{-2}$. The improper change of variables is understood by applying the smooth change on each $S_r$ and its preimage, then taking the same limit; the Jacobian printed above is positive on the interior. Splitting the convergent series into odd and even indices yields
$$
\zeta(2)=\frac{\pi^2}{8}+\frac14\zeta(2),
$$
which proves the claim. $\square$

**Lemma G1.4 (thermal integral and cutoff tail).** For fixed $p\geq0$, define
$$
C_p:=\int_0^\infty\frac{u^{p+1}}{e^u-1}\,du,
\qquad
J_p(Y):=\int_0^Y\frac{u^{p+1}}{e^u-1}\,du.
$$
Then $C_p$ is finite,
$$
C_p=\Gamma(p+2)\zeta(p+2),\tag{G1.5}
$$
and, as $Y\to\infty$,
$$
0\leq C_p-J_p(Y)=O_p\!\left(Y^{p+1}e^{-Y}\right).\tag{G1.6}
$$
In particular $C_0=\pi^2/6$ and $C_1=2\zeta(3)$.

*Proof.* Near zero the integrand is asymptotic to $u^p$, and (G1.4) supplies an integrable tail, so $C_p$ is finite. For $u>0$,
$$
\frac1{e^u-1}=\sum_{n=1}^{\infty}e^{-nu}.
$$
For $N\geq1$ put
$$
R_N(u)=\frac{u^{p+1}e^{-(N+1)u}}{1-e^{-u}},
\qquad \frac{u^{p+1}}{e^u-1}=\sum_{n=1}^N u^{p+1}e^{-nu}+R_N(u).
$$
For $0<u<\delta$,
$$
0\leq R_N(u)\leq\frac{u^{p+1}}{e^u-1}\leq u^p,
\qquad \int_0^\delta R_N(u)\,du\leq\frac{\delta^{p+1}}{p+1}.
$$
For $u\geq\delta$,
$$
0\leq R_N(u)\leq e^{-N\delta}\frac{u^{p+1}e^{-u}}{1-e^{-\delta}},
$$
whose integral over $[\delta,\infty)$ is at most $C_\delta e^{-N\delta}$ with finite $C_\delta$. First choose $\delta$ small and then $N$ large; therefore $\int_0^\infty R_N(u)\,du\to0$. Thus the finite-sum identity may be passed to the limit without invoking monotone convergence. The substitution $x=nu$ gives
$$
\int_0^\infty u^{p+1}e^{-nu}\,du
=n^{-(p+2)}\Gamma(p+2),
$$
and summing over $n$ proves (G1.5).

For the tail, when $u\geq Y\geq1$,
$$
e^u-1\geq(1-e^{-1})e^u.
$$
Consequently
$$
0\leq C_p-J_p(Y)
\leq(1-e^{-1})^{-1}I_{p+1}(Y),
\qquad I_q(Y):=\int_Y^\infty u^qe^{-u}\,du.
$$
For $q=p+1$ and $Y\geq2q$, integration by parts and $1/u\leq1/Y$ give
$$
I_q(Y)=Y^qe^{-Y}+qI_{q-1}(Y)
\leq Y^qe^{-Y}+\frac qY I_q(Y)
\leq Y^qe^{-Y}+\frac12I_q(Y).
$$
Thus $I_q(Y)\leq2Y^qe^{-Y}$, proving (G1.6). The two special values use $\Gamma(2)=1$, $\Gamma(3)=2$, and Lemma G1.3. $\square$

## G1.4. Exact continuum response and its two limits

**Theorem G1.5 (response formula, monotonicity, and asymptotics).** Premise S5 implies
$$
\boxed{f_p(t)=(p+1)t^{p+1}\int_0^{1/t}
 \frac{u^{p+1}}{e^u-1}\,du}\tag{G1.7}
$$
and, equivalently,
$$
f_p(t)=(p+1)\int_0^1x^p h(x/t)\,dx.\tag{G1.8}
$$
The response is continuous, strictly increasing, and satisfies $0<f_p(t)<1$ for every finite $t>0$. Moreover,
$$
f_p(t)=1-\frac{p+1}{2(p+2)t}
+\frac{p+1}{12(p+3)t^2}+O_p(t^{-4})
\qquad(t\to\infty),\tag{G1.9}
$$
and, with $K_p:=(p+1)C_p$,
$$
\boxed{f_p(t)=K_pt^{p+1}+O_p(e^{-1/t})}
\qquad(t\downarrow0).\tag{G1.10}
$$
In particular,
$$
f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1},
\qquad
f_0(t)=\frac{\pi^2}{6}t+O(e^{-1/t}).\tag{G1.11}
$$

*Proof.* First,
$$
\int_0^{\omega_D}\rho_p(\omega)\,d\omega
=(p+1)N_A\int_0^1x^p\,dx=N_A.
$$
In the definition of $f_p$, put $u=\hbar\omega/(k_BT)$. The upper endpoint is $1/t$, and collecting the powers of $\hbar\omega_D/(k_BT)$ gives (G1.7). Alternatively, $x=\omega/\omega_D$ gives (G1.8) directly. The apparent endpoint singularity in (G1.7) is removable by Lemma G1.2.

For $x>0$, $0<h(x/t)<1$, proving $0<f_p<1$. Increasing $t$ strictly decreases $x/t$, and strict decrease of $h$ therefore strictly increases the integrand on a set of positive measure. This proves strict monotonicity; continuity follows by using (G1.4) to control large $x/t$ and uniform continuity of $h$ on bounded intervals.

For large $t$, $0\leq x/t\leq1/t$ whenever $0\leq x\leq1$. Thus (G1.3) may be inserted uniformly into (G1.8), and
$$
\begin{aligned}
f_p(t)
&=(p+1)\int_0^1x^p\left(1-\frac{x}{2t}
+\frac{x^2}{12t^2}+O(x^4t^{-4})\right)dx\\
&=1-\frac{p+1}{2(p+2)t}
+\frac{p+1}{12(p+3)t^2}+O_p(t^{-4}).
\end{aligned}
$$
For small $t$, equations (G1.7), (G1.5), and (G1.6) give
$$
\begin{aligned}
f_p(t)
&=(p+1)t^{p+1}\left[C_p
+O_p\!\left(t^{-(p+1)}e^{-1/t}\right)\right]\\
&=K_pt^{p+1}+O_p(e^{-1/t}).
\end{aligned}
$$
Lemma G1.4 supplies the special values in (G1.11). $\square$

**Theorem G1.6 (existence and uniqueness of the positive root).** Fix $p\geq0$ and $a_D$. For every $a_N>0$, equation (G1.2) has exactly one positive solution $a$. This solution is continuous in $a_N$, tends to zero as $a_N/a_D\to0$, and tends to infinity as $a_N/a_D\to\infty$.

*Proof.* Define $F(a)=af_p(a/a_D)$. Theorem G1.5 shows that $F$ is continuous and strictly increasing, being the product of two positive strictly increasing functions. Equation (G1.10) gives $F(a)\to0$ as $a\to0$, while $f_p\to1$ gives $F(a)\to\infty$ as $a\to\infty$. Hence $F$ is a bijection from $(0,\infty)$ to itself, which proves existence, uniqueness, and continuous dependence.

For the limiting assertions, if $a\geq\varepsilon>0$, strict monotonicity gives $F(a)\geq F(\varepsilon)>0$. Thus $F(a)=a_N<F(\varepsilon)$ forces $a<\varepsilon$. Conversely $f_p<1$ gives $a_N=F(a)<a$, so $a_N\to\infty$ forces $a\to\infty$. $\square$

**Definition G1.5 (flat-spectrum acceleration scale).** For $p=0$, define
$$
\boxed{a_0:=\frac{a_D}{K_0}=\frac{6a_D}{\pi^2}.}\tag{G1.12}
$$
This is a definition in terms of the postulated cutoff. Premise S6 is additionally required to regard $a_0$ as universal across sources.

## G1.5. High-acceleration branch and its additive offset

**Theorem G1.7 (relative inverse-square recovery and nonzero offset).** Let $p=0$ and let $a$ be the unique root of (G1.2). As $a_N/a_D\to\infty$,
$$
\frac a{a_N}\longrightarrow1,
\qquad
\boxed{a-a_N\longrightarrow\frac{a_D}{4}
=\frac{\pi^2a_0}{24}.}\tag{G1.13}
$$

*Proof.* Put $s=a/a_D$ and $n=a_N/a_D$, so $n=sf_0(s)$. Theorem G1.6 gives $s\to\infty$ as $n\to\infty$. Specializing (G1.9) to $p=0$ gives
$$
f_0(s)=1-\frac1{4s}+\frac1{36s^2}+O(s^{-4}),
$$
and hence
$$
n=sf_0(s)=s-\frac14+\frac1{36s}+O(s^{-3}).
$$
Therefore $s-n=1/4+O(s^{-1})$. Multiplication by $a_D$ proves the offset, and $s/n\to1$ proves relative recovery. Finally $a_D=\pi^2a_0/6$ by Definition G1.5. $\square$

Thus exact equality $a=a_N$ belongs to the separate simplification $f=1$, not to the finite-temperature flat continuum response.

## G1.6. Deep branch and circular speeds

**Theorem G1.8 (general deep asymptote).** Fix $p\geq0$, $a_D$, and the source parameters in $a_N$. As $a_N/a_D\to0$, the unique positive root satisfies
$$
\boxed{a\sim\left(\frac{a_D^{p+1}a_N}{K_p}\right)^{1/(p+2)}},
\qquad K_p=(p+1)\Gamma(p+2)\zeta(p+2).\tag{G1.14}
$$
If $a_N=GM/r^2$ with $GM$ and $a_D$ fixed and $r\to\infty$, then
$$
a\sim\left(\frac{a_D^{p+1}GM}{K_p}\right)^{1/(p+2)}
 r^{-2/(p+2)}.\tag{G1.15}
$$
Under Premise S7,
$$
v^2=ar\propto r^{p/(p+2)},\qquad
v\propto r^{p/(2(p+2))},\tag{G1.16}
$$
where the proportionality constants are fixed by (G1.15).

*Proof.* Theorem G1.6 gives $a\to0$, hence $t=a/a_D\to0$. Divide (G1.2) by $a$ and use (G1.10):
$$
\frac{a_N}{a}=f_p(t)\sim K_p\left(\frac a{a_D}\right)^{p+1}.
$$
Thus $a_N\sim K_pa^{p+2}/a_D^{p+1}$. Taking the positive power proves (G1.14), and substituting $a_N=GM/r^2$ gives (G1.15). The orbit assertions follow from $v^2=ar$. $\square$

**Corollary G1.9 (flat spectrum: exact status of the fourth-power relation).** For $p=0$, as $a_N/a_D\to0$,
$$
\boxed{a\sim\sqrt{a_0a_N}=\frac{\sqrt{GMa_0}}r.}\tag{G1.17}
$$
Under Premise S7,
$$
\boxed{\frac{v^4}{GMa_0}\longrightarrow1,}\tag{G1.18}
$$
for example as $r\to\infty$ with $GM$ and $a_D$ fixed. If, instead of the full thermal response, one separately postulates the idealized exact deep law $f(a)=a/a_0$, then
$$
a^2=a_0a_N,\qquad v^4=GMa_0
$$
hold exactly. These exact equalities do not hold for the full thermal response away from the limit.

*Proof.* For $p=0$, $K_0=\pi^2/6$ and $a_D/K_0=a_0$, so (G1.14) gives (G1.17). Since $v^4=(ar)^2$,
$$
v^4\sim a_0a_Nr^2=GMa_0.
$$
Under the idealized law, (G1.1) reads $a^2/a_0=a_N$, and multiplication by $r^2$ gives the exact orbit identity. $\square$

**Proposition G1.10 (linear density does not give flat speeds).** For $p=1$,
$$
K_1=2\Gamma(3)\zeta(3)=4\zeta(3),\qquad f_1(t)\sim4\zeta(3)t^2.
$$
Consequently, as $r\to\infty$ with the other parameters fixed,
$$
a\sim\left(\frac{a_D^2GM}{4\zeta(3)}\right)^{1/3}r^{-2/3},
$$
and Premise S7 gives $v\propto r^{1/6}$. Thus a positive normalized thermal density with a finite cutoff need not produce asymptotically flat circular speeds.

*Proof.* Substitute $p=1$ into Theorems G1.5 and G1.8 and take the square root of $v^2=ar$. $\square$

## G1.7. Finite midpoint modes and the order of limits

**Theorem G1.11 (finite-spectrum caveat).** Let $f_m$ be as in Definition G1.3 and let $f_0$ be the flat continuum response. The following hold.

1. For every fixed $m$ and $0<t\leq1/(2m)$,
$$
0<f_m(t)\leq2e^{-1/(4mt)},
\qquad
\frac{f_m(t)}t\leq\frac2t e^{-1/(4mt)}.\tag{G1.19}
$$
2. More precisely, at fixed $m$,
$$
f_m(t)\sim\frac1{2m^2t}e^{-1/(2mt)}
\qquad(t\downarrow0).\tag{G1.20}
$$
3. For every fixed $t>0$,
$$
\lim_{m\to\infty}f_m(t)=f_0(t).\tag{G1.21}
$$
4. The two orders of limits differ:
$$
\boxed{
\lim_{m\to\infty}\lim_{t\downarrow0}\frac{f_m(t)}t=0,
\qquad
\lim_{t\downarrow0}\lim_{m\to\infty}\frac{f_m(t)}t
=\frac{\pi^2}{6}.}\tag{G1.22}
$$

*Proof.* The smallest dimensionless frequency is $u_1=1/(2mt)$. If $t\leq1/(2m)$, then $u_1\geq1$. Positivity and strict decrease of $h$, followed by (G1.4), give
$$
0<f_m(t)\leq h(u_1)\leq2e^{-u_1/2}=2e^{-1/(4mt)},
$$
which is (G1.19).

For the sharper asymptotic, first suppose $m=1$. Then the sum consists only of $h(u_1)$, and $h(u_1)\sim u_1e^{-u_1}$ immediately gives (G1.20). Now suppose $m\geq2$. We have $u_j\geq u_2=3u_1$ for $j\geq2$, and hence
$$
0\leq\sum_{j=2}^m h(u_j)\leq(m-1)h(u_2).
$$
Since $u_2-u_1=2u_1\to\infty$ and $h(u)\sim ue^{-u}$,
$$
\frac{h(u_2)}{h(u_1)}
\sim\frac{u_2}{u_1}e^{-(u_2-u_1)}
=3e^{-2u_1}\to0.
$$
Thus all terms after the first are $o(h(u_1))$. Using $h(u_1)\sim u_1e^{-u_1}$ proves
$$
f_m(t)\sim\frac1m u_1e^{-u_1}
=\frac1{2m^2t}e^{-1/(2mt)}.
$$

For fixed $t>0$, define $\varphi_t(x)=h(x/t)$ for $0\leq x\leq1$. It is continuous, including at $x=0$. Formula (G1.8) with $p=0$ says $f_0(t)=\int_0^1\varphi_t(x)\,dx$, while
$$
f_m(t)=\frac1m\sum_{j=1}^m
\varphi_t\!\left(\frac{j-\tfrac12}{m}\right)
$$
is its midpoint sum. To prove convergence without assuming a quadrature error formula, let $\varepsilon>0$. Uniform continuity supplies $\delta>0$ such that $|\varphi_t(x)-\varphi_t(y)|<\varepsilon$ whenever $|x-y|<\delta$. If $1/m<\delta$, each midpoint interval satisfies
$$
\left|\int_{(j-1)/m}^{j/m}\varphi_t(x)\,dx
-\frac1m\varphi_t\!\left(\frac{j-\tfrac12}{m}\right)\right|
<\frac{\varepsilon}{m}.
$$
Summing over $j$ gives $|f_0(t)-f_m(t)|<\varepsilon$, proving (G1.21).

For each fixed $m$, the inner limit in the first expression of (G1.22) is zero by (G1.19). For each fixed $t$, the inner limit in the second expression is $f_0(t)/t$ by (G1.21), and (G1.11) makes its outer limit $\pi^2/6$. $\square$

**Corollary G1.12 (the fixed finite-spectrum deep law is not square-root).** Fix $m$, and let $y=a/a_D$ and $x=a_N/a_D$. The positive solution of $yf_m(y)=x$ satisfies, as $x\downarrow0$,
$$
\boxed{y\sim\frac1{2mL}},
\qquad L:=\log\frac1{2m^2x}.\tag{G1.23}
$$
Thus $a$ is not asymptotic to a constant multiple of $\sqrt{a_N}$. If Premise S7 also holds and $r\to\infty$ with $GM$, $m$, and $a_D$ fixed, then
$$
v^4\sim\frac{GMa_D}{4m^2xL^2}\longrightarrow\infty.\tag{G1.24}
$$

*Proof.* The function $y\mapsto yf_m(y)$ is continuous and strictly increasing from $0$ to $\infty$, by the same argument as in Theorem G1.6, so the root is unique and $y\to0$ as $x\to0$. Multiplying (G1.20) by $y$ gives
$$
x\sim\frac1{2m^2}e^{-1/(2my)}.
$$
Taking logarithms yields
$$
\frac1{2my}=\log\frac1{2m^2x}+o(1)=L+o(1).
$$
Since $L\to\infty$, this proves (G1.23). For a circular orbit, $r^2=GM/a_N$ and $a=a_Dy$, hence
$$
v^4=a^2r^2=\frac{GMa_Dy^2}{x}
\sim\frac{GMa_D}{4m^2xL^2}.
$$
Here $x=GM/(a_Dr^2)$ and $L=2\log r+O(1)$, so $xL^2\to0$, proving (G1.24). $\square$

Consequently, the strict continuum deep coefficient requires taking $m\to\infty$ at fixed $t>0$ before $t\downarrow0$, or else supplying a separately controlled zero-gap, zero-mode, or joint limiting mechanism. No such mechanism follows from the screen algebra.

## G1.8. Premises list

| Ingredient | Status in this section | Where it enters |
|---|---|---|
| Spherical compact exterior, fixed enclosed $M$, inertial meaning of $a$, and absence of other accelerations | **ASSUMED — S1** | Interpretation of all acceleration and orbit statements |
| $N_A=4\pi r^2c^3/(G\hbar)$ | **ASSUMED — S2** | Theorem G1.1; inserts $G$ and area scaling |
| $Mc^2=\tfrac12N_Ak_BTf$ | **ASSUMED — S3** | Theorem G1.1 |
| $k_BT=\hbar a/(2\pi c)$ | **ASSUMED — S4** | Theorem G1.1 and $t=a/a_D$ |
| Specified normalized continuum density and half-weight thermal response energy | **ASSUMED — S5** | Theorems G1.5–G1.8 and their corollaries |
| Source- and radius-independent cutoff | **ASSUMED only for universality — S6** | Universality of $a_0$; not needed for a fixed-model asymptote |
| Nonrelativistic circular motion $v^2/r=a$ | **ASSUMED only for orbit statements — S7** | Equations (G1.16), (G1.18), Proposition G1.10, and Corollary G1.12 |
| Equal-weight finite midpoint spectrum | **ASSUMED as the separate comparison model in Definition G1.3** | Theorem G1.11 and Corollary G1.12 |
| Screen equation and exact $f=1$ specialization | **PROVED HERE — Theorem G1.1** | All screen roots |
| Thermal-factor estimates, $\zeta(2)=\pi^2/6$, thermal-integral evaluation, and tail estimate | **PROVED HERE — Lemmas G1.2–G1.4** | All response asymptotics |
| Exact response, strict monotonicity, both limits, and positive-root uniqueness | **PROVED HERE — Theorems G1.5–G1.6** | High and deep branches |
| $a_0=6a_D/\pi^2$, high-acceleration offset, general radial exponents, and asymptotic $v^4$ relation | **PROVED HERE from the stated premises — Definition G1.5, Theorems G1.7–G1.8, Corollary G1.9** | Flat-continuum conclusions |
| Failure for $p=1$, finite-mode asymptotics, noncommuting limits, and finite-root logarithmic law | **PROVED HERE — Proposition G1.10, Theorem G1.11, Corollary G1.12** | Counterexamples and scope restrictions |
| Differentiation, integration, Taylor expansion, and one-dimensional asymptotic inversion | **Elementary mathematical operations; every non-algebraic evaluation and limit interchange used above is displayed in the proofs** | Lemmas and asymptotic theorems |

## G1.9. What this section does not prove

1. It does not construct a microscopic operator, screen, entropy, or mode spectrum realizing Premises S1–S7 or Definition G1.3. In particular, it derives neither $G$ nor a numerical value of $a_0$ or $a_D$.
2. It does not derive a spacetime metric, gravitational field equation, covariant conservation law, tensor propagation law, light-deflection or lensing law, relativistic completion, or observational test.
3. It does not make the full flat-continuum response an exact interpolation between $a=a_N$ and $a^2=a_0a_N$. The first relation requires $f=1$; the second is asymptotic for the full response. At high acceleration the actual additive correction tends to $a_D/4$, not zero.
4. It does not show that $a_0$ is universal without Premise S6, that another density exponent gives flat circular speeds, or that a fixed finite set of positive midpoint frequencies retains the continuum low-temperature coefficient.
5. It does not derive a controlled continuum or zero-gap mechanism from finite operator theory, and it does not justify exchanging the finite-mode and low-temperature limits.

The proved conclusion is therefore conditional: the explicitly postulated screen and thermal laws have a unique positive acceleration root with the stated high- and low-acceleration asymptotics. Nothing stronger about gravitation follows from this section alone.
