.ultramath/smxx9fwyz/m4/REPORT.md
# S7 premise-ledger compression — report

## Outcome

Produced `simplify.md`, a concrete edit memo that replaces the duplicated physical-premise lists by one named register, maps each assumption to its only legitimate uses, and classifies retained values as exact mathematics, stipulated input, or numerical corroboration. It includes ready-to-paste assumption text and exact replacements for the available ASSEMBLY m4/m7 premise sections.

## Principal findings

1. **B12 has a stale proof-status claim.** Its G2.1/§13 calls the offset bound incomplete, but A8/B8 give a complete statement and proof under a differentiable orthogonal-projector path, fixed isometry, strict $0<C<I$, and the displayed definitions. The memo supplies replacement text; it does not relabel an assumption as a theorem.
2. **CHAIN is over-assumed in B12/B11.** The values $c_0^2=1/3$ and $c_1^2=4/15$ are proved by the accepted angular-chain calculation. Only $a_\ell=kc_\ell$, the damping profiles, and the physical parameter dictionary remain model inputs.
3. **The actual global model list is small:** COV-ACTION (with calibration and optional GB-variation), SCREEN, THERMAL (with optional universality/orbit/midpoint clauses), FIELD-ENERGY (with optional kernel/Newton calibration), CHAIN-MODEL, GAUSSIAN-REGION, and OPERATIONAL-DRIVE if G2.2 survives. DATA is an editorial policy, not a physical axiom. Local analytic and algebraic hypotheses stay beside their theorems.
4. **Exact edits remove duplicate proof ingredients:** retain one direct $\zeta(2)$ proof, one angular calculation, one relative-entropy positivity proof, one quadratic elimination, one finite spectral-resolution proof, and one scalar-contour lemma. Independent counterexamples and finite/infinite-chain distinctions are preserved.
5. **Numerical status is separated.** The memo identifies exact rational/symbolic values, physical calibrations (including $G$, $\beta$, cutoff scales, and $a_0=1.2\times10^{-10}\,\mathrm{m\,s^{-2}}$), and floating-point corroboration. It also resolves the two exponent-percentage reports by requiring B10’s unrounded regenerated data or omission of the percentages.
6. **Hidden internal citations are flagged:** provenance paths, Edition 8 proposition/appendix references, and uses of named theorems in place of internal lemmas. The memo also fixes stale B12 references `F8.4`/`F9.2` and notes the damping-$\Gamma$ versus special-function-$\Gamma$ clash.

## Assembly coverage and verification

The accepted A/B premise ledgers and B12 were audited. At the final ASSEMBLY check, complete `paper_part.md` files were available for m4 and m7 and are addressed directly; m3 had only a report, so its edit is stated as an application constraint. No files outside `.ultramath/smxx9fwyz/m4/` were changed. This was a documentary mathematical audit: no Lean development was created, no Lean command was run, and no numerical reproduction script was rerun.