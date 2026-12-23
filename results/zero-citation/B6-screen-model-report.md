.ultramath/smxx6ypwi/m11/REPORT.md
# B6 independent reconstruction report

## Outcome

I independently reconstructed the conditional screen equation, both asymptotic branches, the normalization $a_0=6a_D/\pi^2$, the circular-orbit limit, the high-acceleration offset, and the finite-mode obstruction. Every Edition 8 equation and numerical claim tested in this scope reproduced. I found no false-as-printed B6 statement.

The complete self-contained argument is in `.ultramath/smxx6ypwi/m11/proof.md`; the fresh numerical script and its exit-zero output are `screen_check.py` and `screen_check.out` in the same directory.

## What was proved here

Starting only from the three screen postulates,
$$
N_A=\frac{4\pi r^2c^3}{G\hbar},\qquad Mc^2=\frac12N_Ak_BTf,\qquad k_BT=\frac{\hbar a}{2\pi c},
$$
I derived $af=a_N=GM/r^2$. Thus $f=1$ gives the inverse-square branch, conditional on identifying $a$ with inertial acceleration.

From the thermal integral I derived
$$
f_p(t)=(p+1)t^{p+1}\int_0^{1/t}\frac{u^{p+1}}{e^u-1}\,du,
$$
strict uniqueness of its positive screen root, and
$$
f_p(t)\sim(p+1)\Gamma(p+2)\zeta(p+2)t^{p+1}\quad(t\downarrow0).
$$
The needed evaluation $\zeta(2)=\pi^2/6$ is proved internally in `proof.md`, so the $p=0$ normalization is not an external premise. The general deep branch is
$$
a\propto r^{-2/(p+2)},\qquad v\propto r^{p/(2(p+2))}.
$$
For $p=0$, $a\sim\sqrt{a_0a_N}$ with $a_0=6a_D/\pi^2$ and $v^4/(GMa_0)\to1$. Under the ideal exact law $f=a/a_0$, the last relation is the exact equality $v^4=GMa_0$.

I also proved
$$
f_0(t)=1-\frac1{4t}+\frac1{36t^2}+O(t^{-4}),
\qquad a-a_N\longrightarrow\frac{a_D}{4}=\frac{\pi^2a_0}{24}.
$$
This is sharper than the printed high-temperature expansion and confirms its offset.

## Exact counterexamples found

1. The continuous positive density $\rho_1(\omega)=2N_A\omega/\omega_D^2$ on $0\le\omega\le\omega_D$ gives $f_1\sim4\zeta(3)t^2$, hence $a\propto r^{-2/3}$ and $v\propto r^{1/6}$. Positive normalized thermal spectra therefore do not universally imply flat speeds.
2. For every fixed finite $m$, the exact midpoint spectrum $\omega_j=(j-\tfrac12)\omega_D/m$ gives
   $$
   f_m(t)\sim\frac{e^{-1/(2mt)}}{2m^2t},\qquad
   a\sim\frac{a_D}{2mL},\quad L=\log\frac1{2m^2x},\quad x=\frac{a_N}{a_D}.
   $$
   This is not a square-root deep law. With circular exterior orbits, $v^4\sim GMa_D/(4m^2xL^2)\to\infty$. The simplest instance is the single mode $\omega_1=\omega_D/2$.

These are spectral counterexamples; no matrices enter B6.

## Numerical reproduction

The independent quadrature/root script reproduced all six table rows, the 801-point extremum
$$
X=0.3715352291,\qquad -0.07953860422\ \mathrm{dex},\qquad a/a_{\rm comparison}=0.832647909,
$$
and the finite-mode ratios $0.2062262804$, $0.9873348520$, and $0.2062262804$. For stipulated $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$, it found offset $4.93480220054\times10^{-11}\,\mathrm{m\,s^{-2}}$ and $T_D=8.00427586211\times10^{-31}\,\mathrm K$. No tested number failed to reproduce.

The run exited zero. SHA-256:
- `screen_check.py`: `83fbec7c557521550c4d759b89b2947a28f891d624e529c050db33ef303afe0d`
- `screen_check.out`: `223746af7f3e55aa99118ef99fe268815493902f7c8306cf49fc6721e66cc122`

## Premise list

**PROVED HERE:** screen algebra; thermal integral representation; root existence and uniqueness; high- and low-temperature asymptotics; the Basel normalization; all radial/orbit exponents; $a_0=6a_D/\pi^2$; the asymptotic $v^4$ relation; the high-acceleration offset; both counterexamples; finite-mode noncommutation.

**ASSUMED, not derived from finite operator theory:** spherical areal screens and their slot density (which inserts $G$); the response-energy and acceleration-temperature laws; inertial test-body response; compact-source exterior spherical $a_N$; nonrelativistic circular motion and absence of other accelerations; the positive normalized Bose density; for flat speeds, $p=0$ and a universal source-independent cutoff; a controlled continuum, zero-gap, zero-mode, or equivalent mechanism; and universality across sources. Relativistic dynamics, lensing, conservation, propagation, and numerical values of $G$ or $a_0$ remain entirely additional.

## Edition 8 correction/qualification

There is no false equation or tested number to correct in this direction. A scope qualification is essential: for the full thermal response, $v^4=GMa_0$ must be read only as the limiting relation $v^4/(GMa_0)\to1$; exact equality belongs to the separately idealized deep law. No gravitational field equation follows from the screen scalar equation or any trace-log.
