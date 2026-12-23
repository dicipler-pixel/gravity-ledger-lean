.ultramath/smxx9fwyz/m5/REPORT.md

# REPORT — S4 notation unification

Deliverable: `.ultramath/smxx9fwyz/m5/simplify.md`.

I audited the accepted A/B proof fragments and B12 forward from the global definitions and backward from the cut, source, offset, and speed-limit identities. The memo contains:

* a drop-in global notation preamble and a single table covering $q,g,g_{ij},E_B,Z_C,\tau,S,P_C,K,D_i,B,\Gamma,A,N,\lambda,\beta$;
* a file/line edit ledger for every located clash, including contour count versus state norm/screen count, covariance versus contour, action/entropy versus inverse-covariance $S$, source directions versus cut $B$, and scalar/operator/function $\Gamma$ clashes;
* the required global convention $B=QHP$, with $[H,P]=\begin{pmatrix}0&-B^\dagger\\B&0\end{pmatrix}$ and square $\operatorname{diag}(-B^\dagger B,-BB^\dagger)$;
* a simultaneous, orientation-safe rewrite of A7's opposite convention, including $\mathcal K(s)=B^\dagger e^{-isH_{QQ}}B$ and $\operatorname{Tr}\mathcal K(0)=E_B$;
* a compressed replacement proof for the duplicated commutator/sign and memory-weight arguments;
* exact deletions of residual Edition-8 and old proposition/theorem references, plus eleven explicit rigour warnings where a naive rename or compression would fail.

Verification: an independent NumPy check with a rectangular $3\times2$ block $B$ passed the commutator, square, $E_B=-q([H,P])=q(-i[H,P])=\|[H,P]\|_F^2/2$, trace, and scalar memory-conversion checks (zero block errors). Lean was not needed because the submitted additions are notation changes and direct finite-matrix algebra.

No manuscript, result, Lean, or sibling-member file was modified. At the last audit, all eight ASSEMBLY member directories were empty, so the memo applies to the accepted fragments and B12 skeleton; no later assembly prose was available to inspect.
