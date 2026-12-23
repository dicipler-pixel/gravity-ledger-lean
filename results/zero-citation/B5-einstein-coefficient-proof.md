.ultramath/smxx6ypwi/m3/proof.md

# Independent reconstruction of the form-space Einstein coefficient

## 1. Definitions that must be made explicit

Work on a four-dimensional pseudo-Riemannian manifold $(M,h)$.  Use the curvature sign convention
$$R_{\nu\sigma}=R^\mu{}_{\nu\mu\sigma},\qquad R=h^{\nu\sigma}R_{\nu\sigma}.$$
On $\mathcal V=\Lambda^0T^*M\oplus\Lambda^1T^*M\oplus\Lambda^2T^*M$, define the curvature endomorphism as the direct sum of
$$\mathcal R_0=R,$$
$$(\mathcal R_1v)_\mu=R_\mu{}^\nu v_\nu,$$
and, for an antisymmetric covariant tensor $\omega_{\rho\sigma}$,
$$(\mathcal R_2\omega)_{\mu\nu}=R_{\mu\nu}{}^{\rho\sigma}\omega_{\rho\sigma}.\tag{F}$$
The last equation has **no factor $1/2$**.  It is part of the statement, not an external normalization that can be left implicit.  Write $\mathbb R=\mathcal R_0\oplus\mathcal R_1\oplus\mathcal R_2$.

The posited action, which is an additional physical input rather than a consequence of projector geometry, is
$$S[h]=-\ell_P^{-4}\int_M d^4x\,\sqrt{-h}\,\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h]).\tag{A}$$

## 2. Sector traces, proved by contraction

For $\Lambda^0$ and $\Lambda^1$, direct contraction gives
$$\operatorname{Tr}_0\mathcal R_0=R,\qquad
\operatorname{Tr}_1\mathcal R_1=R,$$
$$\operatorname{Tr}_0\mathcal R_0^2=R^2,\qquad
\operatorname{Tr}_1\mathcal R_1^2=R_{\mu\nu}R^{\mu\nu}.$$

For $\Lambda^2$, choose a local frame and the component basis $F^{ab}$, $a<b$, where
$$(F^{ab})_{cd}=\delta^a_c\delta^b_d-\delta^a_d\delta^b_c.$$
Equation (F), including both antisymmetric component contributions, gives
$$(\mathcal R_2F^{cd})_{ab}=2R_{ab}{}^{cd}\qquad(a<b,\ c<d).$$
Consequently
$$\operatorname{Tr}_2\mathcal R_2=2\sum_{a<b}R_{ab}{}^{ab}=R,$$
and
$$\begin{aligned}
\operatorname{Tr}_2\mathcal R_2^2
&=4\sum_{a<b,\,c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}\\
&=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}.
\end{aligned}$$
The last equality is just the expansion of the full contraction into its ordered index pairs; the four sign changes cancel in each squared term.  Metric signs are included in the paired raised and lowered indices, so the same trace argument applies in the Lorentzian case.

Thus, with
$$Q=R^2+R_{\mu\nu}R^{\mu\nu}+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma},$$
we have proved
$$\boxed{\operatorname{Tr}_{11}\mathbb R=3R,\qquad \operatorname{Tr}_{11}\mathbb R^2=Q.}\tag{T}$$

### Independent exact-family check

Take an orthonormal-frame algebraic curvature tensor whose only independent sectional entries are $K_{ab}=R_{ab}{}^{ab}$.  Bianchi symmetry is automatic because no nonzero term has three distinct indices outside its defining pair.  Its Ricci eigenvalues and scalar curvature are
$$r_a=\sum_{b\ne a}K_{ab},\qquad R=2\sum_{a<b}K_{ab},$$
and its full $11\times11$ curvature matrix is
$$D=\operatorname{diag}\left(R,r_1,r_2,r_3,r_4,2K_{12},2K_{13},2K_{14},2K_{23},2K_{24},2K_{34}\right).$$
Fresh symbolic computation with six arbitrary rational variables confirmed (T), including
$$\operatorname{Tr}D^2=R^2+\sum_ar_a^2+4\sum_{a<b}K_{ab}^2.$$
For example, $(K_{12},K_{13},K_{14},K_{23},K_{24},K_{34})=(1,2,3,4,5,6)$ gives the exact matrix
$$D_0=\operatorname{diag}(42,6,10,12,14,2,4,6,8,10,12),$$
for which $R=42$, $\operatorname{Tr}D_0=126$, $\operatorname{Tr}D_0^2=2604$, $\operatorname{Ric}^2=476$, $\operatorname{Riem}^2=364$, and $R^2+476+364=2604$.

## 3. Logarithm and Gauss–Bonnet bookkeeping

For fixed smooth curvature and sufficiently small $|\beta|$, all eigenvalues of $\beta\mathbb R$ lie in the disk for the chosen branch of $\log(1-z)$.  The finite-dimensional Taylor series and linearity of trace give
$$-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)
=\beta\operatorname{Tr}_{11}\mathbb R+rac{\beta^2}{2}\operatorname{Tr}_{11}\mathbb R^2+O(\beta^3).$$
Substitution of (T) yields
$$\boxed{-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)
=3\beta R+\frac{\beta^2}{2}Q+O(\beta^3).}\tag{L}$$

Define the four-dimensional Gauss–Bonnet density by
$$\mathcal G=R^2-4R_{\mu\nu}R^{\mu\nu}+R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}.$$
No topological theorem is needed for the algebraic identity
$$\boxed{Q=\mathcal G+5R_{\mu\nu}R^{\mu\nu}.}\tag{GB}$$
Hence the second-order part can be written, without discarding anything, as
$$3\beta R+\frac{\beta^2}{2}\mathcal G+rac{5\beta^2}{2}R_{\mu\nu}R^{\mu\nu}+O(\beta^3).$$
Deleting $\int\sqrt{-h}\,\mathcal G$ from a variational problem is a separate step requiring suitable topology, domain, and boundary conditions.  It is not licensed by (GB) alone.

## 4. The $1/(16\pi G)$ normalization

Expanding (A) and using (L) gives the linear action
$$S_{(1)}=\frac{3\beta}{\ell_P^4}\int_Md^4x\,\sqrt{-h}\,R.$$
Therefore the general coefficient-matching equation is
$$\frac{3\beta}{\ell_P^4}=\frac1{16\pi G},
\qquad\Longleftrightarrow\qquad
\beta=\frac{\ell_P^4}{48\pi G}.$$
If one additionally stipulates $c=\hbar=1$ and $\ell_P^2=G$, this becomes
$$\boxed{\beta=\frac{\ell_P^2}{48\pi}=\frac{G}{48\pi}},$$
and indeed
$$\ell_P^{-4}(3\beta R)=\frac{R}{16\pi G}.$$
This is exact arithmetic after $G$ has been inserted through $\ell_P$; it does not derive $G$.

## 5. Constant-sectional-curvature check

Assume constant **sectional** curvature $K$:
$$R_{\mu\nu\rho\sigma}=K(h_{\mu\rho}h_{\nu\sigma}-h_{\mu\sigma}h_{\nu\rho}).$$
Then $R_{\mu\nu}=3Kh_{\mu\nu}$ and $R=12K$.  Definition (F) gives $\mathcal R_2=2K\,I_6$, so the three sector spectra are
$$\Lambda^0:\{12K\},\qquad \Lambda^1:\{3K,3K,3K,3K\},\qquad
\Lambda^2:\{2K,2K,2K,2K,2K,2K\}.$$
Equivalently, the exact curvature matrix is
$$C(R)=\operatorname{diag}\left(R,\underbrace{\frac R4,\ldots,\frac R4}_{4},
\underbrace{\frac R6,\ldots,\frac R6}_{6}\right).$$
Its trace-log is exactly
$$-\log(1-\beta R)-4\log\left(1-\frac{\beta R}{4}\right)-6\log\left(1-\frac{\beta R}{6}\right).$$
Using $-\log(1-z)=z+z^2/2+z^3/3+O(z^4)$, the coefficients are
$$1+4\cdot\frac14+6\cdot\frac16=3,$$
$$\frac12\left(1+4\cdot\frac1{16}+6\cdot\frac1{36}\right)=\frac{17}{24},$$
and, as an additional check,
$$\frac13\left(1+4\cdot\frac1{64}+6\cdot\frac1{216}\right)=\frac{157}{432}.$$
Thus
$$\boxed{3\beta R+\frac{17}{24}\beta^2R^2+\frac{157}{432}\beta^3R^3+O(\beta^4R^4).}$$
The quadratic coefficient also agrees with (T), since on this background
$$R_{\mu\nu}R^{\mu\nu}=\frac{R^2}{4},\qquad
R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}=\frac{R^2}{6},
\qquad \frac12Q=\frac{17}{24}R^2.$$

## 6. Counterexamples and scope controls

### 6.1 A half-factor on $\Lambda^2$ is incompatible with the printed coefficients

At $K=1$, the convention used above gives
$$C=\operatorname{diag}(12,3,3,3,3,2,2,2,2,2,2),$$
and
$$-\operatorname{Tr}\log(I-\beta C)=36\beta+102\beta^2+O(\beta^3).$$
If (F) is replaced by $(\mathcal R_2\omega)_{\mu\nu}=\tfrac12R_{\mu\nu}{}^{\rho\sigma}\omega_{\rho\sigma}$ while the other sectors are unchanged, the exact matrix becomes
$$C_{1/2}=\operatorname{diag}(12,3,3,3,3,1,1,1,1,1,1),$$
and direct expansion gives
$$-\operatorname{Tr}\log(I-\beta C_{1/2})=30\beta+93\beta^2+O(\beta^3).$$
Since $R=12$, the linear term is $(5/2)\beta R$, not $3\beta R$.  This is not a counterexample to the intended full-contraction statement; it is a counterexample to leaving its normalization ambiguous.

### 6.2 Constant scalar curvature alone is insufficient

On the product of a two-dimensional constant-Gaussian-curvature surface with $K=1$ and another with $K=2$, the four-dimensional scalar curvature is the constant $R=2(1)+2(2)=6$, but the sectional curvature is not constant.  The only nonzero $K_{ab}$ are $K_{12}=1$ and $K_{34}=2$.  The exact form-space matrix is
$$P=\operatorname{diag}(6,1,1,2,2,2,0,0,0,0,4).$$
Here $\operatorname{Tr}P=18=3R$ and $\operatorname{Tr}P^2=66$, so
$$-\operatorname{Tr}\log(I-\beta P)=18\beta+33\beta^2+O(\beta^3).$$
The constant-sectional formula would instead predict
$$18\beta+\frac{51}{2}\beta^2+O(\beta^3).$$
Therefore “constant curvature” in the spectral check must be read as “constant sectional curvature,” not merely “constant scalar curvature.”

This same matrix shows why the restricted check cannot determine the general quadratic tensor dependence.  The alternative quadratic expression $(17/12)R^2$ agrees with $Q$ on every constant-sectional-curvature background, but on $P$ it equals $51$, whereas $Q=66$.

## 7. Corrected zero-citation statement

A self-contained statement should say:

> On a four-dimensional Lorentzian manifold, define $\mathbb R$ by $\mathcal R_0=R$, $\mathcal R_1=R_\mu{}^\nu$, and the full two-form contraction $(\mathcal R_2\omega)_{\mu\nu}=R_{\mu\nu}{}^{\rho\sigma}\omega_{\rho\sigma}$.  For the full eleven-dimensional trace and a fixed smooth metric, sufficiently small $\beta$ gives
> $$-\operatorname{Tr}_{11}\log(I-\beta\mathbb R)=3\beta R+\frac{\beta^2}{2}(\mathcal G+5R_{\mu\nu}R^{\mu\nu})+O(\beta^3).$$
> On a constant-sectional-curvature background, the sector eigenvalues are $R$ once, $R/4$ four times, and $R/6$ six times, yielding $3\beta R+17\beta^2R^2/24+O(\beta^3R^3)$.  For action (A), $\beta=\ell_P^4/(48\pi G)$ matches the linear coefficient to $1/(16\pi G)$; if $\ell_P^2=G$, this is $\beta=\ell_P^2/(48\pi)$.  Any removal of the integrated $\mathcal G$ term requires separate variational and boundary hypotheses.

No numerical falsehood was found in the intended target formula.  The corrections needed for a zero-citation presentation are the explicit two-form definition, the words “constant sectional,” and retention of the Gauss–Bonnet caveat.

## 8. Premise ledger

**PROVED HERE, from the stated definitions**

- Dimensions $1+4+6=11$ and all first and second sector traces in (T).
- The logarithmic expansion (L), conditional only on the stated small-$\beta$ analytic-branch hypothesis.
- The algebraic Gauss–Bonnet regrouping (GB).
- The normalization $\beta=\ell_P^4/(48\pi G)$ and its specialization at $\ell_P^2=G$.
- The constant-sectional spectrum and the coefficients $3$, $17/24$, and $157/432$.
- Both counterexample calculations above, by exact rational arithmetic.

**ASSUMED / ADDITIONAL INPUT**

- **Geometric setting:** a four-dimensional Lorentzian manifold, its volume form, and the curvature sign convention above.
- **Structural definition:** precisely the full contraction (F) on $\Lambda^2$ and the direct-sum operator $\mathbb R$.  Changing it changes the answer.
- **Physical action:** formula (A), including the full eleven-dimensional trace, the prefactor $\ell_P^{-4}$, and the absence of a contour-selected subtrace.
- **Analyticity:** a fixed logarithm branch and sufficiently small $\beta$; uniform remainder bounds are additionally needed if one differentiates the expansion or varies the metric.
- **Scale identification:** $c=\hbar=1$ and $\ell_P^2=G$.  The numerical value of $G$ remains an input.
- **Gauss–Bonnet variation, only if the term is dropped:** the integrated variation of $\mathcal G$ must vanish or be a fixed boundary contribution on the allowed domain and variation class.
- **For actual Einstein dynamics, not for the coefficient:** a metric variation of the complete action, a matter action and source calibration, control of higher-curvature terms, and separate consistency and propagation checks.  Neither (L) nor the constant-sectional check supplies these.

My argument differs from the source presentation by deriving the two-form factors from an explicit component basis, checking them on a six-variable exact family, retaining $\mathcal G$ pointwise, and distinguishing constant sectional from constant scalar curvature.  No field equation is inferred from a trace-log.
