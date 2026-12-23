.ultramath/smxx6xie6/m11/REPORT.md

# A11 report

Complete proof fragment: `.ultramath/smxx6xie6/m11/proof.md`.

Proved from seven explicitly stated physical premises P1–P7:

- The screen algebra $a f(a/a_D)=GM/r^2$, its exact $f=1$ Newtonian specialization, and the actual flat-spectrum high-acceleration limit $a/a_N\to1$ with $a-a_N\to a_D/4=\pi^2a_0/24$.
- The exact thermal response for every real $p\ge0$, its high-$t$ expansion, its low-$t$ Bose–zeta asymptotic with an exponentially small error bound, and existence/uniqueness of the positive acceleration root.
- The general deep radial exponent and, for $p=0$, $a_0=6a_D/\pi^2$, $a\sim\sqrt{a_0a_N}$, and $v^4\sim GMa_0$. Exact $v^4=GMa_0$ is explicitly restricted to the idealized exact deep law.
- The finite-midpoint-mode bounds and the noncommuting order of limits: fixed finite $m$ gives $f_m(t)/t\to0$ exponentially, whereas $m\to\infty$ at fixed $t>0$, followed by $t\to0$, gives $\pi^2/6$.
- The $p=1$ counterexample $a\propto r^{-2/3}$, $v\propto r^{1/6}$, and the need for a universal cutoff to obtain universal $a_0$.

The fragment proves the Bose–zeta integral and includes an explicit double-integral proof of $\zeta(2)=\pi^2/6$; no literature citation or unproved named special identity is used. Its PREMISES LIST separates assumed physics from proved mathematics.

Independent `mpmath` checks confirmed the deep-root asymptotics for $p=0,1$, the high-root offsets approaching $0.25$, the finite-mode bounds, and the printed finite-mode ratios. No Lean formalization was attempted. No microscopic operator, value of $G$ or $a_0$, gravitational field equation, relativistic completion, or observational test is claimed.
