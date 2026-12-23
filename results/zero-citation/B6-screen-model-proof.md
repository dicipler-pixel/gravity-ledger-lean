# Independent B6 reconstruction: conditional spectral-screen limits

## Scope and independence

This fragment starts from the screen postulates and the definitions of the thermal response, not from any finite-projector theorem. All algebra, asymptotics, root existence, and counterexamples below are derived here. Compared with the short argument in the statement source, this reconstruction additionally proves strict root uniqueness, gives one more high-temperature term, derives the orbit exponent for general $p$, and computes the fixed-finite-$m$ deep asymptotic explicitly. No gravitational field equation is inferred.

## 1. Screen algebra and the Newtonian branch

Assume a spherical exterior screen at areal radius $r$, with
$$
N_A=\frac{4\pi r^2c^3}{G\hbar},\qquad
Mc^2=\frac12N_Ak_BTf(T),\qquad
k_BT=\frac{\hbar a}{2\pi c}.
$$
Direct substitution gives
$$
Mc^2=\frac12\frac{4\pi r^2c^3}{G\hbar}
       \frac{\hbar a}{2\pi c}f
     =\frac{r^2c^2}{G}af,
$$
and hence the exact scalar screen equation
$$
a f=a_N,\qquad a_N:=\frac{GM}{r^2}. \tag{S}
$$
The constants $c$ and $\hbar$ cancel; $G$ was already inserted in the areal slot count.

If $f=1$, then $a=GM/r^2$ exactly. Identifying this $a$ with the acceleration of a freely moving test body is an additional inertial-response postulate. Equation (S) alone supplies no spacetime metric, light-deflection law, or value of $G$.

## 2. Thermal response from its definition

For $p\ge0$, postulate
$$
\rho_p(\omega)=\frac{(p+1)N_A\omega^p}{\omega_D^{p+1}},
\quad 0\le\omega\le\omega_D,
$$
and define
$$
U=\frac12\int_0^{\omega_D}\rho_p(\omega)
 \frac{\hbar\omega}{e^{\hbar\omega/(k_BT)}-1}\,d\omega,
\qquad f_p=\frac{2U}{N_Ak_BT}.
$$
Put
$$
t=\frac{T}{T_D}=\frac{a}{a_D},\qquad
T_D=\frac{\hbar\omega_D}{k_B},\qquad
a_D=\frac{2\pi ck_BT_D}{\hbar}.
$$
With $u=\hbar\omega/(k_BT)$, so that the upper endpoint is $1/t$, one obtains
$$
f_p(t)=(p+1)t^{p+1}\int_0^{1/t}\frac{u^{p+1}}{e^u-1}\,du. \tag{F}
$$
The integral is proper after assigning the limiting value $p$ at $u=0$ when $p>0$, and value $1$ to $u/(e^u-1)$ when $p=0$.

### 2.1 High-temperature expansion

Set $h(u)=u/(e^u-1)$ and $h(0)=1$. Since $h(u)+u/2$ is even, its Taylor expansion is
$$
h(u)=1-\frac u2+\frac{u^2}{12}+O(u^4).
$$
For $p=0$, integrating term by term in (F) yields
$$
f_0(t)=1-\frac1{4t}+\frac1{36t^2}+O(t^{-4}). \tag{H}
$$
In particular $f_p(t)\to1$ as $t\to\infty$ for every $p\ge0$; the general first correction is $-(p+1)/(2(p+2)t)$.

### 2.2 Low-temperature asymptotic, with the normalization proved

Define
$$
\Gamma(s)=\int_0^\infty u^{s-1}e^{-u}\,du,
\qquad \zeta(s)=\sum_{n=1}^\infty n^{-s}.
$$
For $u>0$, $(e^u-1)^{-1}=\sum_{n\ge1}e^{-nu}$. All terms are positive, so termwise integration gives
$$
\int_0^\infty\frac{u^{p+1}}{e^u-1}\,du
 =\Gamma(p+2)\zeta(p+2).
$$
The removed tail beginning at $1/t$ is exponentially small relative to any fixed power of $t$. Therefore
$$
f_p(t)\sim (p+1)\Gamma(p+2)\zeta(p+2)t^{p+1}
\qquad(t\downarrow0). \tag{L}
$$

For completeness, the needed evaluation $\Gamma(2)\zeta(2)=\pi^2/6$ can be proved internally as follows. Integration by parts gives $\Gamma(2)=1$. To evaluate $\zeta(2)$, let $n=2m+1$ be odd. The imaginary part of $(\cos\theta+i\sin\theta)^n$ shows that the numbers $\cot^2(k\pi/n)$, $1\le k\le m$, are the roots of a degree-$m$ polynomial whose first two terms are
$$
n z^m-\binom n3z^{m-1}+\cdots.
$$
Thus
$$
\sum_{k=1}^m\cot^2\frac{k\pi}{n}
=\frac1n\binom n3=\frac{(n-1)(n-2)}6.
$$
For $0<x<\pi/2$, $\cot^2x<x^{-2}<1+\cot^2x$. Applying this at $x=k\pi/n$ and summing gives
$$
\frac{\pi^2}{n^2}\frac{(n-1)(n-2)}6
<\sum_{k=1}^m\frac1{k^2}
<\frac{\pi^2}{n^2}\left(m+\frac{(n-1)(n-2)}6\right).
$$
Both sides tend to $\pi^2/6$, proving $\zeta(2)=\pi^2/6$. No external evaluation is needed.

Consequently,
$$
f_0(t)\sim\frac{\pi^2}{6}t,
\qquad f_1(t)\sim4\zeta(3)t^2. \tag{L01}
$$

### 2.3 Positive-root existence and uniqueness

Equation (F) expresses $f_p(1/s)$, with $s=1/t$, as the weighted average of the strictly decreasing function $h$ over $0<u<s$, using weight $u^p$. Enlarging $s$ strictly lowers that average; equivalently $f_p(t)$ is strictly increasing in $t$. A direct differentiation gives the same conclusion:
$$
\frac{d}{ds}\left(s^{-(p+1)}\int_0^s u^ph(u)\,du\right)
=s^{-(p+2)}\left[s^{p+1}h(s)-(p+1)\int_0^s u^ph(u)\,du\right]<0.
$$
Also $f_p(t)\to0$ as $t\downarrow0$ and $f_p(t)\to1$ as $t\to\infty$. Hence $t f_p(t)$ increases strictly from $0$ to $\infty$. With $a=a_Dt$, equation (S) therefore has exactly one positive solution for every $a_N>0$.

## 3. Deep branch, $a_0$, and circular speeds

Write $C_p=(p+1)\Gamma(p+2)\zeta(p+2)$. Equations (S) and (L) give
$$
a^{p+2}\sim\frac{a_Na_D^{p+1}}{C_p},
\qquad
a\propto r^{-2/(p+2)}. \tag{D}
$$
For a nonrelativistic circular orbit, additionally assume $a=v^2/r$. Then
$$
v^2=ar\propto r^{p/(p+2)},
\qquad v\propto r^{p/(2(p+2))}. \tag{V}
$$
Thus a flat asymptotic speed within this family requires $p=0$.

For $p=0$, define
$$
a_0:=\frac{a_D}{C_0}=\frac{6a_D}{\pi^2}.
$$
The full thermal screen equation then has the exact asymptote
$$
a\sim\sqrt{a_0a_N}=\frac{\sqrt{GMa_0}}r,
\qquad \frac{v^4}{GMa_0}\longrightarrow1,
$$
where the limit can be realized by $r\to\infty$ with $GM$ and $a_D$ fixed. If one instead postulates the ideal deep law $f=a/a_0$ exactly, then $a^2=a_0a_N$ and $v^4=GMa_0$ are exact. These exact equalities must not be transferred to the full thermal response away from the limit.

A universal $a_0$ across sources requires both a universal $a_D$ and the same $p=0$ low-frequency response across sources. Neither follows from the algebra.

## 4. High-acceleration offset

Let $y=a/a_D$ and $x=a_N/a_D$, so $yf_0(y)=x$. Since $f_0\le1$, $y\ge x$, and $x\to\infty$ implies $y\to\infty$. Equation (H) gives
$$
yf_0(y)=y-\frac14+\frac1{36y}+O(y^{-3}),
$$
and therefore
$$
y-x\longrightarrow\frac14,
\qquad a-a_N\longrightarrow\frac{a_D}{4}
=\frac{\pi^2a_0}{24}.
$$
Thus relative Newtonian recovery holds, but the additive correction tends to a nonzero constant. At the stipulated value $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$, the independent script gives
$$
a_D=1.97392088022\times10^{-10}\,\mathrm{m\,s^{-2}},\quad
\frac{a_D}{4}=4.93480220054\times10^{-11}\,\mathrm{m\,s^{-2}},\quad
T_D=8.00427586211\times10^{-31}\,\mathrm K.
$$

## 5. Explicit counterexamples to stronger flat-speed claims

These are spectral counterexamples; no matrix counterexample is involved in this direction.

### 5.1 Continuous quadratic density

Take exactly $\rho_1(\omega)=2N_A\omega/\omega_D^2$. By (D) and (V),
$$
a\propto r^{-2/3},\qquad v\propto r^{1/6}.
$$
Hence a positive, normalized thermal mode density with a universal finite cutoff need not produce asymptotically flat circular speeds.

### 5.2 Every fixed finite midpoint spectrum

For $m\ge1$, take $\omega_j=(j-\tfrac12)\omega_D/m$ and define
$$
f_m(t)=\frac1m\sum_{j=1}^m h(u_j),
\qquad u_j=\frac{j-\tfrac12}{mt}.
$$
At fixed $t>0$, this is a midpoint Riemann sum and $f_m(t)\to f_0(t)$ as $m\to\infty$. At fixed $m$, however, the first term dominates as $t\downarrow0$:
$$
f_m(t)\sim\frac1m u_1e^{-u_1}
=\frac1{2m^2t}e^{-1/(2mt)},
\qquad \frac{f_m(t)}t\to0.
$$
In contrast $f_0(t)/t\to\pi^2/6$. The two limits do not commute.

This also determines the finite-spectrum deep law. Put $y=a/a_D$ and $x=a_N/a_D$. Then $yf_m(y)=x$ yields
$$
\frac1{2m^2}e^{-1/(2my)}\sim x,
\qquad
y\sim\frac1{2mL},\qquad L:=\log\frac1{2m^2x}.
$$
So $a\sim a_D/(2mL)$, not a constant multiple of $\sqrt{a_N}$. If circular motion and $r\to\infty$ are also imposed, then
$$
v^4\sim\frac{GMa_D}{4m^2xL^2}\longrightarrow\infty,
$$
which is an explicit failure of a finite flat-speed asymptote. The simplest exact instance is $m=1$, with the single mode $\omega_1=\omega_D/2$.

A strict deep-MOND branch therefore needs an additional continuum, zero-gap, zero-mode, or other controlled limiting mechanism. A finite isolated chart does not supply it.

## 6. Independent numerical check

The fresh script `screen_check.py` uses only the defining integral, quadrature, and bracketed root finding. In units $A=a/a_0$ and $X=a_N/a_0$, it solves $Af_0(6A/\pi^2)=X$. It reproduces all six printed table rows. The largest absolute residual on the specified 801-point geometric grid is
$$
-0.07953860422\ \mathrm{dex}\quad\text{at}\quad X=0.3715352291,
$$
with acceleration ratio $0.832647909$. It also obtains
$$
\frac{f_{10}(0.01)}{f_0(0.01)}=0.2062262804,\quad
\frac{f_{100}(0.01)}{f_0(0.01)}=0.9873348520,\quad
\frac{f_{100}(0.001)}{f_0(0.001)}=0.2062262804.
$$
The comparison curve used for the residual is only the separately stipulated function $X/(1-e^{-\sqrt X})$; it is not derived here. The run exited zero. Full output is in `screen_check.out`; the script and output SHA-256 hashes are respectively `83fbec7c557521550c4d759b89b2947a28f891d624e529c050db33ef303afe0d` and `223746af7f3e55aa99118ef99fe268815493902f7c8306cf49fc6721e66cc122`.

## 7. Premise ledger

### Proved here from the displayed definitions

1. The reduction to $af=a_N$ and the exact $f=1$ Newtonian inverse-square branch.
2. The response formula (F), positivity, strict root existence and uniqueness.
3. The high-temperature expansion, including $f_0=1-1/(4t)+1/(36t^2)+O(t^{-4})$.
4. The low-temperature coefficient for general $p$, including an internal proof of $\zeta(2)=\pi^2/6$.
5. The general radial and circular-speed exponents, the $p=0$ definition $a_0=6a_D/\pi^2$, and the asymptotic $v^4/(GMa_0)\to1$.
6. The high-acceleration additive offset $a_D/4$.
7. Both explicit counterexamples and the finite-mode order-of-limits obstruction.
8. The numerical values listed above, conditional on floating-point quadrature and root solving.

### Additional physical or modelling assumptions, not proved here

1. Spherical areal screens and the slot density $N_A=4\pi r^2c^3/(G\hbar)$; this postulate inserts $G$.
2. The response-energy relation $Mc^2=\tfrac12N_Ak_BTf$ and the acceleration-temperature relation.
3. Identification of $a$ with inertial test-body acceleration; for orbit statements, nonrelativistic circular motion $a=v^2/r$, a compact exterior source with fixed enclosed $M$, and neglect of other accelerations.
4. A positive Bose response with the specified density, normalized to the same $N_A$ used in the energy relation.
5. For the flat branch specifically, $p=0$, a universal source-independent cutoff $a_D$, and a controlled continuum or zero-gap mechanism. Finite positive-frequency modes alone are insufficient.
6. For cross-source flatness, universality of the low-frequency law and cutoff. Neither $a_0$ nor its numerical value is derived.
7. For any relativistic or observational completion, a separate spacetime dynamics, conservation law, lensing calculation, and propagation analysis. None follows from (S).

## 8. Audit verdict on Edition 8 in this scope

No equation or tested numerical claim in the B6 scope is false as printed. The numerical table, grid extremum, finite-mode ratios, and scale conversions reproduce. The only necessary wording discipline is that $v^4=GMa_0$ is exact under the ideal deep law but is an asymptotic statement for the full thermal $p=0$ response. The source already states the deep asymptote elsewhere, so this is a scope clarification, not a correction. No gravitational field equation is claimed.
