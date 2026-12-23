.ultramath/smxx6xie6/m8/REPORT.md

# A8 report

The complete proof fragment is [proof.md](proof.md). It proves, from numbered finite-dimensional definitions and explicit smoothness/interior hypotheses:

1. The offset speed limit $\dot\tau^2\le4gS$, including the exact crossing-norm identity $\|T\|_F^2=2S$.
2. The full equality case $\dot P=\lambda T$ with real $\lambda$, and the Hermitian generator $H_\lambda=i\lambda[T,P]$ satisfying $-i[H_\lambda,P]=\lambda T$.
3. For unitary motion, $g=\|PHQ\|_F^2$, so $|\dot\tau|\le2\sqrt{\|PHQ\|_F^2S}$ and $PHQ=0$ freezes the offset.
4. An exact unitarily moving trajectory saturating the bound on every admissible interval.
5. The one-mode exact defect $4gS-\dot\tau^2=4(\operatorname{Im}(\bar b\dot b))^2/[c^2(1-c)^2]$ and its equality characterization.
6. Quantum relative-entropy nonnegativity from a proved scalar logarithm inequality, coincident-state stationarity, and the no-go $\log(1+y/20)\ne cD(\rho(y)\Vert\rho(0))$ for every real constant $c$ on a two-sided neighborhood.
7. The explicit diagonal-spectrum expansion $D=y^2/98000+O(y^3)$ and second derivative $1/49000$.

The trace-log derivative and Cauchy--Schwarz equality argument are proved internally. The PREMISES LIST in `proof.md` §9 separates hypotheses from proved lemmas. Section 10 states what is not proved: no gravitational field equation, entropy--area law, singular-covariance or infinite-dimensional extension, or obstruction for moving references and arbitrary alternative functionals.

[verification.txt](verification.txt) records successful independent checks: 211 conditioned random matrix instances for the speed/norm/equality identities (maximum random ratio $0.512073507552$; relative residuals $1.222\times10^{-14}$ and $9.473\times10^{-15}$), exact symbolic numerator and entropy-coefficient checks, 50 noncommuting relative-entropy sanity checks, and the saturating trajectory for $m=1,2,3$ and both signs. These checks supplement the written proofs. No Lean development was used.
