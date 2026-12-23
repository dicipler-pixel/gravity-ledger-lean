.ultramath/smxx9fwyz/m6/REPORT.md
# S5 dependency-order audit — report

## Deliverable

The concrete simplification memo is `.ultramath/smxx9fwyz/m6/simplify.md`. It gives 18 section-specific edits, compressed replacement proof text, a revised dependency order, a backward dependency table, and an explicit list of deletions that would break rigour.

## Principal findings

1. B12 F1.2 proves only that tangents have off-diagonal form. The memo supplies the missing exponential-curve converse before the dimension and neutral-signature count.
2. Hermitian spectral resolution is used by entropy, positive source response, positive-matrix logarithms, and assembly m4 but never proved in the outline. A single global F0.0 discharges all these uses.
3. F4.6 uses source-response scaling before F5.1 proves the response. The sentence is moved to a scale corollary after F5.1.
4. Reciprocity needs explicit non-isotropy and exact two-state/one-partner scope; diagonal probe mixing needs a selected/unselected gap. The anti-Hermitian Gram coefficient is proved positive using `iC`, not by applying the Hermitian lemma directly to `C`.
5. The Schur calculation yields `tau_A=tau_B+log(s_0/s_1)` generally. The shorter displayed formula requires the explicit balance `det C_B=det(I-C_B)`.
6. Accepted A8 completely proves `taudot^2<=4gS` under `0<C<I`. B12’s “ASSUMED / INCOMPLETE” label is obsolete; the theorem is inserted as an independent proved module, not derived from Schur log-odds.
7. Population damping must be a nonnegative scalar (or satisfy the stated block-operator alternative). B7’s positive-operator counterexample is retained.
8. The angular coefficients are proved in A12/B7, so CHAIN is reduced to its actual physical/model inputs. Conversely, the selected-Hessian projector term, `K=K^*>0`, strict covariance interiority, and contour/log hypotheses cannot be shortened away.

Unused implicit-function/codimension theory, the principal-angle remark, and the unused main-text round-trip sketch are marked for removal or appendix placement. The proposed Parseval dependency is replaced by the accepted direct double-integral evaluation.

## Assembly check

I read all then-available assembly text in `smxx9eo4p/m2/paper_part.md`, `m3/paper_part.md`, `m4/paper_part.md`, `m5/paper_part.md`, and `m7/paper_part.md`. The memo identifies the edits already implemented there: m2 supplies the covariant contractions/remainder/normalization; m3 supplies reciprocity scope, source hypotheses, spectral resolution, and selected Hessian; m4 supplies finite-order asymptotics; m5 supplies the offset and entropy proofs; m7 supplies Basel/tail/root asymptotics. These passages should be reused and cross-referenced, not duplicated. Remaining items are explicitly labelled global merge checks for material not present in those parts.

No manuscript, accepted fragment, Lean source, or sibling member file was modified. No Lean formalization or numerical proof claim was made. The work is a textual mathematical dependency audit; compressed algebra was checked against the cited accepted proofs and assembly passages.
