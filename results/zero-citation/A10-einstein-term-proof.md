# Trace-log curvature expansion on the 11-dimensional form space

## 0. Scope

This fragment proves the local algebraic expansion of the stipulated form-space trace-log action, its quadratic rearrangement, its Einstein–Hilbert normalization, and its constant-curvature specialization. It also proves two limitations: a proper contour selection need not retain the full linear term, and a selected trace-log value does not determine a metric field equation. The physical operator and the action themselves are premises, not conclusions of this fragment.

No topological Gauss–Bonnet theorem is used below. “Gauss–Bonnet density” is only a name for an explicitly defined quadratic curvature polynomial.

## 1. Numbered definitions and premises

**Definition 1 (geometry and curvature signs).** Let $(M,h)$ be a smooth four-dimensional Lorentzian manifold, with Levi-Civita connection $\nabla$. Use

$$
[\nabla_\mu,\nabla_\nu]V^\rho=R^\rho{}_{\sigma\mu\nu}V^\sigma,
\qquad \operatorname{Ric}_{\sigma\nu}=R^\mu{}_{\sigma\mu\nu},
\qquad R=h^{\mu\nu}\operatorname{Ric}_{\mu\nu}.
$$

Write

$$
\operatorname{Ric}^2:=R_{\mu\nu}R^{\mu\nu},\qquad
\operatorname{Riem}^2:=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}.
$$

**Definition 2 (form space and its curvature endomorphism).** At $x\in M$, put

$$
\mathcal V_x=\Lambda^0T_x^*M\oplus\Lambda^1T_x^*M\oplus\Lambda^2T_x^*M,
\qquad \dim\mathcal V_x=1+4+6=11.
$$

Define $\mathbb R=A_0\oplus A_1\oplus A_2$ as follows.

* $A_0=R$, multiplication by the scalar curvature.
* On a covector $\omega$, $(A_1\omega)_\mu=R_\mu{}^\nu\omega_\nu$, where $R_{\mu\nu}=\operatorname{Ric}_{\mu\nu}$.
* On a two-form $\omega$, with a sum over **all** $c,d$,

$$
(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd}. \tag{1}
$$

There is deliberately no factor $1/2$ in (1). This is the two-form normalization for which the claimed coefficients hold.

**Definition 3 (operator, local density, and stipulated action).** For a real or complex parameter $\beta$, put $K=I-\beta\mathbb R$ and

$$
\mathcal L_\beta:=-\operatorname{Tr}_{11}\log K.
$$

Where a global logarithm is not available, $\log(1-X)$ is defined by its convergent power series. The stipulated action on an integration domain $\mathcal D\subseteq M$ is

$$
S[h]=-\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h])
=\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\mathcal L_\beta. \tag{2}
$$

**Definition 4 (quadratic density).** Define

$$
\mathrm{GB}:=R^2-4\operatorname{Ric}^2+\operatorname{Riem}^2,
\qquad Q:=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2. \tag{3}
$$

**Definition 5 (selected trace-log).** For a finite-dimensional operator $K$ and an admissible positively oriented contour $C$, define

$$
Z_C(K)=\frac1{2\pi i}\oint_C\log z\,\operatorname{Tr}(zI-K)^{-1}\,dz,
$$

with one analytic logarithm on the selected domain. The contour must enclose precisely the intended spectral cluster and no other spectrum.

**Premise P1 (geometric input).** The four-dimensional metric, its Levi-Civita connection, and the curvature tensors in Definition 1 are given. Their existence is assumed, not derived here.

**Premise P2 (physical completion).** The particular operator $K=I-\beta\mathbb R$, the two-form normalization (1), the measure and prefactor in (2), and the use of (2) as an action are stipulated. None is derived from projector geometry in this fragment.

**Premise P3 (logarithm and integration).** For the local expansion, $\|\beta\mathbb R\|<1$ in a fixed submultiplicative operator norm. For integration of the remainder, assume a uniform bound and a finite integration domain, or another hypothesis ensuring integrability.

**Premise P4 (calibration).** In units $c=\hbar=1$, the identifications $\ell_{\mathrm P}^2=G$ and $\beta=\ell_{\mathrm P}^2/(48\pi)$ are input conventions/choices. The coefficient matching using them is proved below; the value of $G$ is not predicted.

**Premise P5 (contours and variations).** Where $Z_C$ is used, its contour is admissible throughout the stated calculation. Where a variational identity is stated, metric variations are compactly supported, or boundary terms are otherwise discarded by an explicitly imposed boundary condition.

## 2. Sector traces

Choose any cotangent basis $\theta^a$ at $x$. Let $\mathcal P=\{(a,b):a<b\}$ and $E^{ab}=\theta^a\wedge\theta^b$; these six elements form a basis of $\Lambda^2T_x^*M$.

**Lemma 1 (scalar and one-form sectors).**

$$
\operatorname{Tr}_0A_0=R,\quad \operatorname{Tr}_0A_0^2=R^2,
\qquad
\operatorname{Tr}_1A_1=R,\quad \operatorname{Tr}_1A_1^2=\operatorname{Ric}^2.
$$

*Proof.* The scalar statements are immediate. For the one-form block, $\operatorname{Tr}A_1=R_\mu{}^\mu=R$, and

$$
\operatorname{Tr}A_1^2=R_\mu{}^\nu R_\nu{}^\mu
=R_{\mu\nu}R^{\mu\nu}.
$$

The last equality uses only metric raising and Ricci symmetry. $\square$

**Lemma 2 (linear two-form trace).** $\operatorname{Tr}_2A_2=R$.

*Proof.* From (1), the coefficient of $E^{ab}$ in $A_2E^{cd}$ is $2R_{ab}{}^{cd}$. Thus the matrix of $A_2$ in the $E^{ab}$ basis is

$$
B_{(ab),(cd)}=2R_{ab}{}^{cd},\qquad (a,b),(c,d)\in\mathcal P.
$$

Consequently

$$
\operatorname{Tr}_2A_2=2\sum_{a<b}R_{ab}{}^{ab}
=\sum_{a,b}R_{ab}{}^{ab}, \tag{4}
$$

because antisymmetry gives $R_{ba}{}^{ba}=R_{ab}{}^{ab}$ and diagonal pair terms vanish. Finally,

$$
\sum_{a,b}R_{ab}{}^{ab}
=h^{ac}h^{bd}R_{abcd}
=h^{ac}h^{bd}R_{cbad}
=h^{bd}\operatorname{Ric}_{bd}=R. \tag{5}
$$

The middle equality is just the dummy-index interchange $a\leftrightarrow c$, with symmetry of $h^{ac}$. $\square$

**Lemma 3 (quadratic two-form trace).** $\operatorname{Tr}_2A_2^2=\operatorname{Riem}^2$.

*Proof.* Using the matrix $B$ from Lemma 2,

$$
\operatorname{Tr}_2A_2^2
=4\sum_{a<b}\sum_{c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}. \tag{6}
$$

Pair symmetry of the curvature tensor gives $R_{cd}{}^{ab}=R^{ab}{}_{cd}$. Hence

$$
\sum_{a,b,c,d}R_{ab}{}^{cd}R_{cd}{}^{ab}
=R_{abcd}R^{abcd}=\operatorname{Riem}^2. \tag{7}
$$

Antisymmetry in $a,b$ and in $c,d$ shows that the all-indices sum is four times the sum over $a<b$ and $c<d$. Therefore the right side of (6) equals (7). $\square$

**Remark (normalization control).** If (1) were replaced by $(A_2\omega)_{ab}=\tfrac12R_{ab}{}^{cd}\omega_{cd}$, then Lemmas 2–3 would instead give $\operatorname{Tr}A_2=R/2$ and $\operatorname{Tr}A_2^2=\operatorname{Riem}^2/4$. The total linear trace would be $5R/2$, not $3R$. Thus the unhalved convention is essential, not a removable proof convention.

## 3. Local trace-log expansion

**Theorem 1 (first two orders and a controlled remainder).** Under P3,

$$
\boxed{
\mathcal L_\beta
=3\beta R+\frac{\beta^2}{2}
\left(R^2+\operatorname{Ric}^2+\operatorname{Riem}^2\right)
+O(\beta^3\mathbb R^3). } \tag{8}
$$

Here $O(\beta^3\mathbb R^3)$ means a term bounded by a constant times $|\beta|^3\|\mathbb R\|^3$ on any bounded set of $\mathbb R$, not a separately defined scalar “$\mathbb R^3$”. More explicitly, the absolute remainder is at most

$$
\frac{11|\beta|^3\|\mathbb R\|^3}{1-\|\beta\mathbb R\|}. \tag{9}
$$

*Proof.* Since $\|\beta\mathbb R\|<1$, the convergent series

$$
-\log(I-\beta\mathbb R)
=\sum_{m=1}^{\infty}\frac{\beta^m}{m}\mathbb R^m
$$

may be traced term by term. Block diagonality and Lemmas 1–3 give

$$
\operatorname{Tr}_{11}\mathbb R=R+R+R=3R
$$

and

$$
\operatorname{Tr}_{11}\mathbb R^2
=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2=Q.
$$

For $m\ge3$, $|\operatorname{Tr}(\beta^m\mathbb R^m)/m|\le11|\beta|^m\|\mathbb R\|^m$. Summing the geometric series proves (9), and hence (8). $\square$

**Corollary 1 (Gauss–Bonnet plus five Ricci squares).**

$$
Q=\mathrm{GB}+5\operatorname{Ric}^2,
$$

so

$$
\mathcal L_\beta=3\beta R+\frac{\beta^2}{2}
\left(\mathrm{GB}+5R_{\mu\nu}R^{\mu\nu}\right)
+O(\beta^3\mathbb R^3). \tag{10}
$$

*Proof.* Substitute $\operatorname{Riem}^2=\mathrm{GB}-R^2+4\operatorname{Ric}^2$ from Definition 4 into $Q=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2$. $\square$

This corollary is pure algebra. No assertion about the integral of $\mathrm{GB}$, Euler characteristic, or a boundary term is needed.

## 4. Einstein–Hilbert coefficient

**Theorem 2 (normalization).** The coefficient of $\int\sqrt{-h}\,R$ in the expansion of (2) is $\ell_{\mathrm P}^{-4}3\beta$. With $\ell_{\mathrm P}^2=G$ and $\beta=\ell_{\mathrm P}^2/(48\pi)$,

$$
\ell_{\mathrm P}^{-4}3\beta
=\frac{3}{48\pi}\ell_{\mathrm P}^{-2}
=\frac1{16\pi G}. \tag{11}
$$

Thus, under P2–P4,

$$
S[h]=\frac1{16\pi G}\int d^4x\,\sqrt{-h}\,R
+\frac{\beta^2}{2\ell_{\mathrm P}^4}
\int d^4x\,\sqrt{-h}\,(\mathrm{GB}+5\operatorname{Ric}^2)
+\int d^4x\,\sqrt{-h}\,O(\ell_{\mathrm P}^{-4}\beta^3\mathbb R^3). \tag{12}
$$

*Proof.* Theorem 1 and termwise integration under P3 give (12); (11) is direct substitution. $\square$

More generally, without assuming $\ell_{\mathrm P}^2=G$, the required choice is $\beta=\ell_{\mathrm P}^4/(48\pi G)$. This calculation normalizes an already chosen action; it does not derive $G$, $\ell_{\mathrm P}$, or the action.

## 5. Independent constant-curvature check

**Definition 6 (constant curvature).** At a point or on a constant-curvature background, suppose

$$
R_{abcd}=K(h_{ac}h_{bd}-h_{ad}h_{bc}). \tag{13}
$$

Then $\operatorname{Ric}_{bd}=3K h_{bd}$ and $R=12K$.

**Theorem 3 (spectrum and exact logarithm).** On constant curvature,

$$
A_0=R,\qquad A_1=\frac R4 I_4,\qquad A_2=\frac R6 I_6. \tag{14}
$$

Consequently, when $|\beta R|<1$,

$$
\mathcal L_{\beta,\mathrm{cc}}
=-\log(1-\beta R)-4\log(1-\beta R/4)-6\log(1-\beta R/6), \tag{15}
$$

and

$$
\boxed{
\mathcal L_{\beta,\mathrm{cc}}
=3\beta R+\frac{17}{24}\beta^2R^2+O((\beta R)^3). } \tag{16}
$$

*Proof.* Raising two indices in (13) gives

$$
R_{ab}{}^{cd}=K(\delta_a^c\delta_b^d-\delta_a^d\delta_b^c).
$$

For a two-form $\omega$, (1) therefore yields $A_2\omega=2K\omega=(R/6)\omega$. Also $A_1\omega=3K\omega=(R/4)\omega$, and $A_0=R=12K$. This proves (14). Taking the trace of the logarithm of the resulting three scalar blocks gives (15).

Expanding (15), the linear coefficient is

$$
\beta R\left(1+4\frac14+6\frac16\right)=3\beta R,
$$

and the quadratic coefficient is

$$
\frac{\beta^2R^2}{2}
\left(1+4\frac1{16}+6\frac1{36}\right)
=\frac{\beta^2R^2}{2}\left(1+\frac14+\frac16\right)
=\frac{17}{24}\beta^2R^2.
$$

For an additional arithmetic check, the cubic coefficient is $157\beta^3R^3/432$. Finally, direct substitution into the general quadratic invariant gives

$$
\operatorname{Ric}^2=36K^2=R^2/4,\qquad
\operatorname{Riem}^2=24K^2=R^2/6,
$$

so $Q=(1+1/4+1/6)R^2=17R^2/12$, agreeing with Theorem 1. $\square$

This is a check of the pointwise coefficients on a restricted class. It is not a variation of the action.

## 6. What a selected contour retains

**Theorem 4 (proper-selection deficit on constant curvature).** On a constant-curvature background with the three values $1-\beta R$, $1-\beta R/4$, and $1-\beta R/6$ distinct and nonzero, $K$ has multiplicities $1,4,6$ respectively. If $C$ selects a set $S\subseteq\{0,1,2\}$ of these three sector eigenvalues, then

$$
-Z_C(K)=|S|\beta R+O((\beta R)^2). \tag{17}
$$

The full contour has $|S|=3$; a proper sector selection has $|S|\le2$ and therefore retains only $|S|/3$ of the full linear term.

*Proof.* Since $K$ is diagonal on the three sector blocks,

$$
\operatorname{Tr}(zI-K)^{-1}
=\frac1{z-(1-\beta R)}
+\frac4{z-(1-\beta R/4)}
+\frac6{z-(1-\beta R/6)}.
$$

The contour integral in Definition 5 evaluates residues at the enclosed poles. Thus

$$
Z_C=\delta_{0\in S}\log(1-\beta R)
+4\delta_{1\in S}\log(1-\beta R/4)
+6\delta_{2\in S}\log(1-\beta R/6).
$$

Expanding the negative of this expression proves (17). $\square$

Hence the full-contour identity $Z_{\mathrm{all}}=\operatorname{Tr}\log K$ must not be replaced by an arbitrary selected $Z_C$ when deriving the coefficient $3\beta R$.

## 7. Why $Z_C$ alone gives no gravitational field equation

There are two distinct gaps: missing variational data and omitted terms in a truncated action.

**Theorem 5 (the value of $Z_C$ does not determine its derivative).** Fix a contour $C$ of radius $1/2$ about $1$. For any real $a$ and sufficiently small $t$, define the 11-dimensional operator path

$$
K_a(t)=(1-at)I_{11}.
$$

Then all paths have the same background operator and selected value,

$$
K_a(0)=I_{11},\qquad Z_C(K_a(0))=0,
$$

but

$$
\left.\frac{d}{dt}Z_C(K_a(t))\right|_{t=0}=-11a. \tag{18}
$$

*Proof.* For sufficiently small $t$, the sole eigenvalue $1-at$ lies inside $C$. Definition 5 gives $Z_C(K_a(t))=11\log(1-at)$, whose derivative at zero is $-11a$. $\square$

Therefore a background value $Z_C(K)$, or even the formula for $Z_C$ on isolated operators, cannot determine $\delta Z_C/\delta h$. One must specify the operator family $K[h]$, its metric derivative, the contour during the variation, an integration measure, and the action being varied. A source equation additionally requires a matter/source action and its metric variation.

**Lemma 4 (only the conditional leading variation).** For compactly supported variations of the inverse metric, the explicitly truncated functional

$$
S_{(1)}[h]=\frac1{16\pi G}\int d^4x\,\sqrt{-h}\,R
$$

obeys

$$
\delta S_{(1)}=\frac1{16\pi G}\int d^4x\,\sqrt{-h}\,
\left(R_{\mu\nu}-\frac12Rh_{\mu\nu}\right)\delta h^{\mu\nu}. \tag{19}
$$

*Proof.* For any invertible matrix $H$, the characteristic-polynomial expansion $\det(I+tX)=1+t\operatorname{Tr}X+O(t^2)$ applied to $\det(H+t\delta H)=\det H\,\det(I+tH^{-1}\delta H)$ proves Jacobi’s identity $d\det H[\delta H]=\det H\,\operatorname{Tr}(H^{-1}\delta H)$. For an inverse-metric variation this gives

$$
\delta\sqrt{-h}=-\frac12\sqrt{-h}\,h_{\mu\nu}\delta h^{\mu\nu}.
$$

Also $\delta R=R_{\mu\nu}\delta h^{\mu\nu}+h^{\mu\nu}\delta R_{\mu\nu}$. In normal coordinates at a point, direct differentiation of

$$
R_{\mu\nu}=\partial_\rho\Gamma^\rho{}_{\nu\mu}
-\partial_\nu\Gamma^\rho{}_{\rho\mu}
+\Gamma^\rho{}_{\rho\lambda}\Gamma^\lambda{}_{\nu\mu}
-\Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\rho\mu}
$$

gives the tensor identity

$$
\delta R_{\mu\nu}=\nabla_\rho\delta\Gamma^\rho{}_{\nu\mu}
-\nabla_\nu\delta\Gamma^\rho{}_{\rho\mu}.
$$

Its contraction with $h^{\mu\nu}$ is a covariant divergence. Compact support removes its integral. Combining the remaining two terms proves (19). $\square$

Equation (19) concerns only $S_{(1)}$. The quadratic and higher terms in (12) also have metric variations and cannot be silently omitted from an exact stationarity equation. Thus (19) does **not** prove that the full trace-log action implies the vacuum Einstein equation, and no matter equation follows without a matter action. Theorem 1 establishes a leading Lagrangian density, not a field equation of the completed theory.

## 8. Premises list and proof status

| Item | Status here |
|---|---|
| P1: four-dimensional Lorentzian geometry and curvature | Assumed input; all sector identities proved from it |
| Definition 2, including unhalved $A_2$ in (1) | Exact definition; the physical choice of this normalization is assumed, not derived |
| P2: $K=I-\beta\mathbb R$ and action (2) | Assumed physical/variational completion |
| P3: $\|\beta\mathbb R\|<1$ and integrable uniform remainder | Assumed for convergence/integration; series and bound (9) proved |
| P4: $\ell_{\mathrm P}^2=G$ and $\beta=\ell_{\mathrm P}^2/(48\pi)$ | Assumed calibration; normalization algebra proved |
| P5: admissible contours and boundary treatment | Assumed where used; residue and compact-variation calculations proved |
| Sector traces $R,R,R$ and $R^2,\operatorname{Ric}^2,\operatorname{Riem}^2$ | Proved in Lemmas 1–3 |
| $3\beta R+\tfrac12\beta^2Q+O(\beta^3)$ | Proved in Theorem 1 |
| $Q=\mathrm{GB}+5\operatorname{Ric}^2$ | Proved algebraically; no topological theorem assumed |
| $1/(16\pi G)$ leading normalization | Proved conditionally in Theorem 2 |
| Constant-curvature $17/24$ check | Proved independently in Theorem 3 |
| Selected-contour deficit | Proved in Theorem 4 |
| No field equation from $Z_C$ alone | Proved as underdetermination in Theorem 5; truncation caveat proved via Lemma 4 |

## 9. Not proved and failed directions

1. The form-space operator, its physical normalization, and the action are not derived from more primitive finite projector axioms here.
2. No exact Einstein or Einstein–matter field equation, no viable wave sector, and no stability result is claimed.
3. The numerical value of $G$ is not derived; it enters through the stipulated calibration.
4. No topological Gauss–Bonnet statement is needed or proved.
5. The half-normalized two-form operator is a failed normalization for the target statement: it gives total linear trace $5R/2$. This is recorded in the remark after Lemma 3.
6. Replacing the full trace by a proper selected $Z_C$ is a failed route to the full coefficient $3\beta R$, as quantified in Theorem 4.
7. The constant-curvature calculation checks coefficients only; it supplies neither a general metric variation nor the higher-curvature Euler–Lagrange terms.
