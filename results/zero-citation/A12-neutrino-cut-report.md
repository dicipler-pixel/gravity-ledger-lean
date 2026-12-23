.ultramath/smxx6xie6/m2/REPORT.md

# REPORT — A12, the neutrino cut

## Deliverable

* Proof fragment: `.ultramath/smxx6xie6/m2/proof.md`
* Direction: A12 / registered board direction `d3`
* Method: self-contained Hilbert-space calculations; no literature citations and no Lean file.

## Actually proved

1. **Proposition 34 in full.** For bounded self-adjoint $H$ and rank-one orthogonal $P=|u\rangle\langle u|$, with $Q=I-P$, $B=QHP$, and $q(X)=\tfrac12\operatorname{Re}\operatorname{Tr}(X^2)$, the fragment proves
   $$E_B=\|PHQ\|_F^2=\|QHu\|^2=\tfrac12\|[H,P]\|_F^2=\operatorname{Tr}(BB^\dagger)=-q([H,P])=q(-i[H,P])=\operatorname{Var}_u(H).$$
   The proof uses explicit rank-one operators and also proves the needed trace/adjoint identities.
2. **The chain value.** The fragment derives $c_0^2=1/3$ and $c_1^2=4/15$ by direct integration in $L^2([-1,1],dx/2)$, rather than invoking a quoted Legendre recurrence. It then proves $E_B=k^2/3=c_s^2k^2$ for $c_s=1/\sqrt3$.
3. **Proposition 35 in full.** It proves
   $$\tfrac18\|[L,L^\dagger]\|_F^2=\sum_\ell a_\ell^2(D_{\ell+1}-D_\ell)^2$$
   and evaluates the one-rate and two-rate chains as $\kappa^2k^2/3$ and $k^2\kappa_1^2/3+(4k^2/15)(\kappa_2-\kappa_1)^2$.
4. **Proposition 36 in full.** For the forward-time dynamics $\dot v=-(iH+\Gamma Q)v$, $\Gamma\ge0$, $\|v(0)\|=1$, it proves
   $$\dot A^2\le4E_BA(1-A).$$
   The derivation uses $\operatorname{Re}(-iz)=+\operatorname{Im}z$ and integrates $\dot N=-2\Gamma\|Qv\|^2$ to obtain $N(t)\le1$. It also gives the nondegenerate equality conditions and an exact two-dimensional trajectory saturating the bound at every time.

## Corrections and scope clarifications

* With $B=QHP$ lower-left, the commutator is $[H,P]=B-B^\dagger$, and $PHQ=B^\dagger$ is upper-right. The proof displays this orientation explicitly.
* For real $k$ without a positivity convention, $\sqrt{E_B}=|k|/\sqrt3$; the printed $k/\sqrt3$ uses the physical convention $k\ge0$.
* The general infinite-chain link identity is stated in $[0,+\infty]$. Both physical damping patterns leave only finitely many nonzero links, so their Frobenius norms are finite without an extra convergence assumption.
* The speed bound is proved for $t\ge0$ in the interval of existence; this is the direction in which the initial norm controls $N(t)$.
* No counterexample to Propositions 34–36 was found under their stated hypotheses, and no proof direction was abandoned.

## Independent checks run

A local SymPy/NumPy script checked the angular polynomial identities, 100 random complex $6\times6$ instances of every Proposition 34 identity, both link formulas, and sampled trajectories for 20 random damped complex generators. Results:

* maximum Proposition 34 discrepancy: $3.55\times10^{-15}$;
* one-rate direct/formula values: $0.8640333333333332$ / $0.8640333333333331$;
* two-rate direct/formula values: $2.824860000000001$ / $2.82486$;
* largest sampled speed-bound ratio: $0.9935177570013756\le1$; minimum raw margin: $0$;
* all checks passed.

These computations are checks, not substitutes for the written proofs. Lean was not used, so there is no Lean axiom report.

## Not proved

The fragment does not derive the physical neutrino collision equation from transport theory, establish experimental identifications, prove numerical simulation or collapse claims, or prove a continuum limit. It derives no gravitational field equation, gravitational coupling, $G$, $a_0$, $\Lambda$, horizon law, or metric wall.
