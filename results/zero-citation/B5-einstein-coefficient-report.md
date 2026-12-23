.ultramath/smxx6ypwi/m3/REPORT.md

# B5 independent reconstruction report

## Outcome

I independently reconstructed the eleven-component form-space expansion and its Einstein–Hilbert normalization.  With the required full contraction on two forms, I proved
$$\operatorname{Tr}_{11}\mathbb R=3R,\qquad
\operatorname{Tr}_{11}\mathbb R^2=R^2+R_{\mu\nu}R^{\mu\nu}+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma},$$
hence
$$-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)=3\beta R+\frac{\beta^2}{2}(\mathcal G+5R_{\mu\nu}R^{\mu\nu})+O(\beta^3).$$
For action $-\ell_P^{-4}\int\sqrt{-h}\,\operatorname{Tr}\log(I-\beta\mathbb R)$, the exact matching condition is $\beta=\ell_P^4/(48\pi G)$.  The additional identification $\ell_P^2=G$ gives $\beta=\ell_P^2/(48\pi)$ and linear coefficient $1/(16\pi G)$.

On constant-sectional-curvature backgrounds I derived the sector spectra $R$ once, $R/4$ four times, $R/6$ six times and verified the expansion through third order:
$$3\beta R+\frac{17}{24}\beta^2R^2+\frac{157}{432}\beta^3R^3+O(\beta^4R^4).$$
The requested first two coefficients reproduce exactly.

## How this was established

The full argument is in `proof.md`.  It defines $(\mathcal R_2\omega)_{\mu\nu}=R_{\mu\nu}{}^{\rho\sigma}\omega_{\rho\sigma}$ explicitly and derives its trace factors from an antisymmetric component basis.  It does not import a normalization or a field equation.  A fresh SymPy script checks the identities on a general six-variable diagonal algebraic curvature family and performs all rational series checks.

Reproduction command and result:
```text
python3 verify_b5.py > verify_b5.out
exit status 0
ALL EXACT ASSERTIONS PASSED
ALL ADDITIONAL EXACT ASSERTIONS PASSED
```
The run also checked the exact matrix $D_0=\operatorname{diag}(42,6,10,12,14,2,4,6,8,10,12)$, for which $\operatorname{Tr}D_0=126=3R$, $\operatorname{Tr}D_0^2=2604$, $\operatorname{Ric}^2=476$, $\operatorname{Riem}^2=364$, and $Q-\mathcal G-5\operatorname{Ric}^2=0$.

## Counterexamples found

1. **Half-factor normalization control.** At unit sectional curvature the correct matrix is
   $$C=\operatorname{diag}(12,3,3,3,3,2,2,2,2,2,2),$$
   with expansion $36\beta+102\beta^2+O(\beta^3)$.  Inserting $1/2$ in the two-form contraction gives the exact matrix
   $$C_{1/2}=\operatorname{diag}(12,3,3,3,3,1,1,1,1,1,1),$$
   with expansion $30\beta+93\beta^2+O(\beta^3)$.  Thus the coefficients fail if the normalization is left ambiguous.

2. **Constant scalar curvature is not enough.** The product of constant-Gaussian-curvature surfaces with $K=1$ and $K=2$ has constant $R=6$ but nonconstant sectional curvature.  Its exact form-space matrix is
   $$P=\operatorname{diag}(6,1,1,2,2,2,0,0,0,0,4).$$
   Its expansion is $18\beta+33\beta^2+O(\beta^3)$, whereas the constant-sectional formula gives $18\beta+(51/2)\beta^2+O(\beta^3)$.  Also $(17/12)R^2=51$ but the true general quadratic trace is $Q=66$, showing that the restricted background cannot determine the full quadratic tensor dependence.

These delimit the hypotheses; they are not counterexamples to the intended full-contraction, constant-sectional statement.

## Premise list

**Proved here:** sector traces; logarithmic Taylor coefficients under the small-$\beta$ branch hypothesis; $Q=\mathcal G+5\operatorname{Ric}^2$; coefficient matching; constant-sectional spectrum and coefficients; all displayed counterexample arithmetic.

**Assumed or extra:** four-dimensional Lorentzian geometry and curvature conventions; the explicit direct-sum curvature operator, especially full rather than half contraction on $\Lambda^2$; the posited full-trace action and prefactor; an analytic logarithm branch and sufficiently small $\beta$; $\ell_P^2=G$ in units $c=\hbar=1$; suitable variational/boundary hypotheses if the integrated Gauss–Bonnet term is omitted.  Uniform remainder bounds are extra if the expansion is varied.  Actual Einstein dynamics additionally require the full metric variation, matter/source action, higher-order control, and propagation checks.  None of those is claimed here.

## Edition 8 status and corrected wording

I found **no numerical falsehood in the intended B5 formula**.  For a zero-citation paper, the statement is under-specified unless it includes the exact two-form contraction.  Its “constant-curvature check” should say **constant-sectional-curvature check**.  The Gauss–Bonnet identity is proved pointwise here, but deleting its integral requires separate hypotheses.  A corrected self-contained statement appears in section 7 of `proof.md`.

No gravitational field equation is inferred from a trace-log.

## Files

- `proof.md`: complete independent derivation, exact counterexamples, corrected statement, and detailed premise ledger.
- `verify_b5.py`: fresh exact symbolic checks.
- `verify_b5.out`: exit-0 output.
- `e8_b5_hits.txt`: statement-location notes used to identify the target, not a proof source.
