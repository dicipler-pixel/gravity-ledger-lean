.ultramath/smxx9eo4p/m7/REPORT.md
# D7 report: conditional spectral-screen model

The finished manuscript section is `.ultramath/smxx9eo4p/m7/paper_part.md`.

It assembles the A11 and B6 screen fragments into a dependency-ordered, self-contained section with five definitions, three analytic lemmas, six main theorems, two corollaries, one counterexample proposition, and twelve complete proof blocks. The section contains:

- the screen equation $af=a_N$ and the exact inverse-square specialization $f=1$;
- the exact continuum thermal response for real $p\geq0$, strict monotonicity, positive-root existence and uniqueness, and both temperature limits;
- internal proofs of the thermal-integral evaluation and $\zeta(2)=\pi^2/6$;
- the expansion $f_0(t)=1-1/(4t)+1/(36t^2)+O(t^{-4})$ and the high-acceleration offset $a_D/4=\pi^2a_0/24$;
- the general deep radial and orbit exponents, $a_0=6a_D/\pi^2$, and $v^4/(GMa_0)\to1$ for the full flat continuum;
- a separate statement that $v^4=GMa_0$ is exact only under the idealized exact deep law $f=a/a_0$;
- the $p=1$ non-flat-speed counterexample;
- finite-midpoint bounds and asymptotics, the noncommuting order of limits, and the fixed-finite-spectrum logarithmic deep law.

The final premises list explicitly marks every physical modelling input as ASSUMED and every mathematical result as PROVED HERE. The closing subsection states plainly that no microscopic realization, physical scale, metric, field equation, conservation law, lensing law, relativistic completion, continuum mechanism, or observational test is derived.

Verification performed: the structural scan passed with 12 proof starts and 12 proof completions, no numeric citation-shaped square brackets, no citation commands, URLs, placeholders, or unfinished-proof markers. The supplied independent `screen_check.py` was rerun from the member directory and exited zero; it reproduced its previous root table, grid extremum, finite-mode ratios, scale conversions, and high-temperature values. No Lean formalization was attempted, and no numerical evaluation is used as a proof.

Revision after review: Proposition G1.10 is now correctly titled “linear density does not give flat speeds,” matching $\rho_1(\omega)=2N_A\omega/\omega_D^2$. The proof of Theorem G1.11 now handles $m=1$ directly before treating the tail sum for $m\geq2$. No formula or asymptotic conclusion changed.
