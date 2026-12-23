.ultramath/smxx9eo4p/m4/REPORT.md

# D4 assembly report

Finished manuscript section: `.ultramath/smxx9eo4p/m4/paper_part.md`.

## Included and proved internally

- Exact scalar-shift invariance of $[K,K^\dagger]$ and of every commutator-only functional, with explicit direct-dependence and non-scalar-insertion counterexamples.
- Conjugated spectral-gradient Gram positivity, the real-kernel formula, and $\operatorname{rank}\Sigma\leq\min(p,2m)$; paired-spectrum and unconjugated-form counterexamples are placed after the theorem.
- Two-sided finite-order parity, the square-root and integrated-length asymptotics, and the qualified lapse obstruction, including higher-order, flat, and one-sided counterexamples.
- Raw count/trace-log identities and the conditional raw volume asymptote, kept distinct from regional projector entropy.
- The exact identities $C_A-C_A^2=B_AB_A^\dagger$, $N_A=\sum_{x\in A}\Pi_{xx}$, and $F_A=\|B_A\|_F^2$.
- A fully derived scalar entropy estimate leading to $S_A\leq\sqrt2\|B_A\|_1$, the fluctuation and row bounds, finite-rank bounds, exact count volume under constant diagonal density, area upper bounds under exponential locality or finite range, and the conditional eigenvalue-count criterion for logarithmic corrections.

Section 4.8 separates conclusions proved in the section from application premises. Section 4.9 states plainly what is not proved: no broad cosmological-constant exclusion, physical lapse or horizon identification, universal raw trace-log area law, gap-to-locality theorem, nonzero area asymptotic, model-specific gapless logarithmic law, numerical slope, or gravitational dynamics.

## Verification

- Checked 492 lines and 24,731 bytes; display-math delimiters are balanced, and numeric bracket citations, bibliography markers, and placeholders are absent.
- Exact symbolic controls passed for the non-scalar commutator and norm, paired conjugated and unconjugated gradient forms, and the entrywise Gram example.
- Fresh random orthogonal-projector controls passed. Maximum compression residual was $1.80\times10^{-15}$; maximum upward residual in the entropy/fluctuation trace-norm inequalities was $3.96\times10^{-15}$; the row-bound residual was $5.55\times10^{-17}$.
- No Lean development was used. The proofs are analytical and displayed in the manuscript section.
