# G0. Einstein leading term of the trace-log action

This section treats a conditional covariant model. The form-space operator and the spacetime functional are stated explicitly as inputs. Once they are stated, all trace factors, expansion coefficients, normalization identities, and counterexamples below are proved internally. The full eleven-dimensional trace and a contour-selected trace are different functionals and are not interchanged.

## G0.1. Geometric and analytic inputs

**Definition G0.1 (curvature conventions).** Let $(M,h)$ be a smooth four-dimensional Lorentzian manifold, with Levi-Civita connection $\nabla$. Curvature is defined by

$$
[\nabla_\mu,\nabla_\nu]V^\rho
=R^\rho{}_{\sigma\mu\nu}V^\sigma,
\qquad
R_{\sigma\nu}:=R^\mu{}_{\sigma\mu\nu},
\qquad
R:=h^{\mu\nu}R_{\mu\nu}.
$$

Write

$$
\operatorname{Ric}^2:=R_{\mu\nu}R^{\mu\nu},
\qquad
\operatorname{Riem}^2:=R_{\mu\nu\rho\sigma}R^{\mu\nu\rho\sigma}.
$$

These are algebraic quadratic scalars; in Lorentzian signature their names do not imply positivity.

**Definition G0.2 (the eleven-dimensional curvature endomorphism).** At $x\in M$, set

$$
\mathcal V_x=\Lambda^0T_x^*M\oplus\Lambda^1T_x^*M
\oplus\Lambda^2T_x^*M,
\qquad \dim\mathcal V_x=1+4+6=11.
$$

Define $\mathbb R=A_0\oplus A_1\oplus A_2$ on $\mathcal V_x$ by

$$
A_0=R,
\qquad
(A_1\omega)_\mu=R_\mu{}^\nu\omega_\nu,
$$

and, on a two-form $\omega$,

$$
(A_2\omega)_{ab}=R_{ab}{}^{cd}\omega_{cd}. \tag{G0.1}
$$

The sum in (G0.1) is over all $c,d$, with no factor $1/2$. This equation is part of the definition of the model.

**Definition G0.3 (full trace-log density and action).** For a parameter $\beta$, define

$$
\mathsf K=I-\beta\mathbb R,
\qquad
\mathcal L_\beta=-\operatorname{Tr}_{11}\log\mathsf K.
$$

Where a global operator logarithm is not prescribed, $\log(I-X)$ means its power series on the domain $\|X\|<1$. For an integration domain $\mathcal D\subseteq M$, the stipulated full-trace action is

$$
S[h]=-\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\operatorname{Tr}_{11}\log(I-\beta\mathbb R[h])
=\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\mathcal L_\beta.
\tag{G0.2}
$$

For the pointwise expansion, assume $\rho(x):=\|\beta\mathbb R(x)\|<1$ in a fixed submultiplicative operator norm. For the integrated expansion, assume moreover that $\mathcal D$ has finite volume and that there are constants $B<\infty$ and $\rho_*<1$ such that $\|\mathbb R(x)\|\leq B$ and $|\beta|B\leq\rho_*$ throughout $\mathcal D$.

**Definition G0.4 (quadratic curvature densities).** Define

$$
Q:=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2,
\qquad
\mathrm{GB}:=R^2-4\operatorname{Ric}^2+\operatorname{Riem}^2.
\tag{G0.3}
$$

The second symbol is only the name of this explicitly defined pointwise polynomial. No topological assertion is built into the definition.

**Definition G0.5 (selected trace-log).** For a finite-dimensional operator $\mathsf K$ and a positively oriented admissible contour $C$, define

$$
Z_C(\mathsf K)=\frac1{2\pi i}\oint_C\log z\,
\operatorname{Tr}(zI-\mathsf K)^{-1}\,dz.
\tag{G0.4}
$$

One analytic logarithm is fixed on a neighborhood of $C$ and its interior. In Theorem G0.4, each fixed branch is analytic at $1$ and normalized by $\log 1=0$, and the full-contour comparison uses this same branch for $Z_{\mathrm{all}}$ and $\operatorname{Tr}\log\mathsf K$. Theorem G0.5 likewise uses the branch with $\log 1=0$. The contour must enclose the intended spectral cluster, no other spectrum, and no singularity of that logarithm.

## G0.2. Exact sector traces

**Lemma G0.1 (scalar and one-form sectors).**

$$
\operatorname{Tr}_0A_0=R,
\qquad \operatorname{Tr}_0A_0^2=R^2,
\qquad
\operatorname{Tr}_1A_1=R,
\qquad \operatorname{Tr}_1A_1^2=\operatorname{Ric}^2.
$$

*Proof.* The scalar identities are immediate. In the one-form sector,

$$
\operatorname{Tr}A_1=R_\mu{}^\mu=R,
\qquad
\operatorname{Tr}A_1^2=R_\mu{}^\nu R_\nu{}^\mu
=R_{\mu\nu}R^{\mu\nu},
$$

where the last step uses metric raising and symmetry of the Ricci tensor. $\square$

**Lemma G0.2 (two-form sector).**

$$
\operatorname{Tr}_2A_2=R,
\qquad
\operatorname{Tr}_2A_2^2=\operatorname{Riem}^2.
$$

*Proof.* Choose a cotangent basis $\theta^a$ and let

$$
E^{ab}=\theta^a\wedge\theta^b,
\qquad (E^{ab})_{ef}=\delta^a_e\delta^b_f-\delta^a_f\delta^b_e,
\qquad a<b.
$$

These six elements form a basis of $\Lambda^2T_x^*M$. For $c<d$, both antisymmetric component contributions in (G0.1) give

$$
(A_2E^{cd})_{ab}=2R_{ab}{}^{cd}.
$$

Thus, in the ordered-pair basis, the diagonal matrix entries needed for the trace are $2R_{ab}{}^{ab}$, and

$$
\operatorname{Tr}_2A_2
=2\sum_{a<b}R_{ab}{}^{ab}
=\sum_{a,b}R_{ab}{}^{ab}.
$$

The last equality follows from antisymmetry: reversing both pairs leaves the summand unchanged, while terms with $a=b$ vanish. Using the curvature symmetries and the Ricci convention gives

$$
\sum_{a,b}R_{ab}{}^{ab}
=h^{ac}h^{bd}R_{abcd}
=h^{ac}h^{bd}R_{cbad}
=h^{bd}R_{bd}=R.
$$

The matrix of $A_2$ in the same basis is $B_{(ab),(cd)}=2R_{ab}{}^{cd}$. Consequently,

$$
\operatorname{Tr}_2A_2^2
=4\sum_{a<b}\sum_{c<d}R_{ab}{}^{cd}R_{cd}{}^{ab}.
\tag{G0.5}
$$

Pair symmetry gives $R_{cd}{}^{ab}=R^{ab}{}_{cd}$, so the full-index contraction is

$$
\sum_{a,b,c,d}R_{ab}{}^{cd}R_{cd}{}^{ab}
=R_{abcd}R^{abcd}=\operatorname{Riem}^2.
$$

Antisymmetry in each index pair shows that this full sum is four times the ordered-pair sum. Substitution into (G0.5) proves the second identity. $\square$

**Remark G0.1 (the two-form factor is not optional).** If (G0.1) were replaced by

$$
(A_2^{1/2}\omega)_{ab}=\tfrac12R_{ab}{}^{cd}\omega_{cd},
$$

the same calculation would give

$$
\operatorname{Tr}_2A_2^{1/2}=\frac R2,
\qquad
\operatorname{Tr}_2(A_2^{1/2})^2=\frac14\operatorname{Riem}^2.
$$

The total linear trace would then be $R+R+R/2=5R/2$, not $3R$. The unhalved contraction is therefore essential to the result, not a proof convention that can be changed silently.

## G0.3. The local expansion and its normalization

**Theorem G0.1 (full-trace expansion with a controlled remainder).** If $\rho=\|\beta\mathbb R\|<1$, then

$$
\boxed{
\mathcal L_\beta=3\beta R+\frac{\beta^2}{2}Q+\mathscr R_3,
\qquad
|\mathscr R_3|\leq
\frac{11|\beta|^3\|\mathbb R\|^3}{1-\rho}.
}
\tag{G0.6}
$$

In particular,

$$
\mathcal L_\beta
=3\beta R+\frac{\beta^2}{2}
\left(R^2+\operatorname{Ric}^2+\operatorname{Riem}^2\right)
+O(|\beta|^3\|\mathbb R\|^3).
$$

*Proof.* The convergent power series gives

$$
-\log(I-\beta\mathbb R)
=\sum_{m=1}^{\infty}\frac{\beta^m}{m}\mathbb R^m.
$$

The space is finite-dimensional, so trace commutes with the convergent sum. Lemmas G0.1 and G0.2 yield

$$
\operatorname{Tr}_{11}\mathbb R=R+R+R=3R,
\qquad
\operatorname{Tr}_{11}\mathbb R^2
=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2=Q.
$$

For every $m\geq3$,

$$
\left|\operatorname{Tr}_{11}\frac{\beta^m\mathbb R^m}{m}\right|
\leq \frac{11}{m}|\beta|^m\|\mathbb R\|^m
\leq 11\rho^m.
$$

Summing from $m=3$ gives the stated bound $11\rho^3/(1-\rho)$, which is the displayed remainder estimate. $\square$

**Corollary G0.1 (Gauss–Bonnet plus five Ricci squares).**

$$
\boxed{Q=\mathrm{GB}+5\operatorname{Ric}^2}
$$

and hence

$$
\mathcal L_\beta
=3\beta R+\frac{\beta^2}{2}
\left(\mathrm{GB}+5\operatorname{Ric}^2\right)+\mathscr R_3.
$$

*Proof.* Definition G0.4 gives $\operatorname{Riem}^2=\mathrm{GB}-R^2+4\operatorname{Ric}^2$. Substitute this into $Q=R^2+\operatorname{Ric}^2+\operatorname{Riem}^2$. $\square$

This is only pointwise algebra. It does not assert that an integral of $\mathrm{GB}$ is constant, topological, or irrelevant under variations.

**Theorem G0.2 (Einstein–Hilbert normalization).** Under the uniform integration hypothesis of Definition G0.3, the linear coefficient in (G0.2) is $3\beta/\ell_{\mathrm P}^4$. It equals $1/(16\pi G)$ exactly when

$$
\boxed{\beta=\frac{\ell_{\mathrm P}^4}{48\pi G}.}
\tag{G0.7}
$$

If one additionally stipulates $c=\hbar=1$ and $\ell_{\mathrm P}^2=G$, this becomes

$$
\boxed{\beta=\frac{\ell_{\mathrm P}^2}{48\pi}},
\qquad
\frac{3\beta}{\ell_{\mathrm P}^4}=\frac1{16\pi G}.
\tag{G0.8}
$$

With this calibration,

$$
\begin{aligned}
S[h]={}&\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,R\\
&+\frac{\beta^2}{2\ell_{\mathrm P}^4}
\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\left(\mathrm{GB}+5\operatorname{Ric}^2\right)
+\ell_{\mathrm P}^{-4}\int_{\mathcal D}d^4x\,\sqrt{-h}\,\mathscr R_3 .
\end{aligned}
\tag{G0.9}
$$

The last integral is $O(|\beta|^3)$ under the stated uniform bound.

*Proof.* Multiply (G0.6) by $\ell_{\mathrm P}^{-4}\sqrt{-h}$ and integrate; the uniform remainder bound licenses termwise integration and preserves the order estimate. The linear term is $(3\beta/\ell_{\mathrm P}^4)\int\sqrt{-h}\,R$. Direct substitution proves both normalization formulas. $\square$

This is coefficient matching within an assumed action. It neither predicts $G$ nor derives $\ell_{\mathrm P}$.

## G0.4. Independent constant-sectional-curvature calculation

**Definition G0.6 (constant sectional curvature).** At a point, or on a constant-sectional-curvature background, suppose

$$
R_{abcd}=\kappa(h_{ac}h_{bd}-h_{ad}h_{bc}).
\tag{G0.10}
$$

Contraction gives $R_{bd}=3\kappa h_{bd}$ and $R=12\kappa$.

**Theorem G0.3 (sector spectrum and expansion through cubic order).** On constant sectional curvature,

$$
A_0=R,
\qquad A_1=\frac R4 I_4,
\qquad A_2=\frac R6 I_6.
\tag{G0.11}
$$

Thus the eigenvalues of $\mathbb R$ are $R$ once, $R/4$ four times, and $R/6$ six times. For $|\beta R|<1$,

$$
\mathcal L_{\beta,\mathrm{cc}}
=-\log(1-\beta R)-4\log(1-\beta R/4)-6\log(1-\beta R/6),
\tag{G0.12}
$$

and

$$
\boxed{
\mathcal L_{\beta,\mathrm{cc}}
=3\beta R+\frac{17}{24}\beta^2R^2
+\frac{157}{432}\beta^3R^3+O((\beta R)^4).
}
\tag{G0.13}
$$

*Proof.* Raising two indices in (G0.10) gives

$$
R_{ab}{}^{cd}=\kappa(\delta_a^c\delta_b^d-\delta_a^d\delta_b^c).
$$

The full contraction (G0.1) therefore yields $A_2\omega=2\kappa\omega=(R/6)\omega$. Also $A_1=(R/4)I_4$ and $A_0=R$. Taking traces of the three scalar logarithms proves (G0.12).

Using $-\log(1-z)=z+z^2/2+z^3/3+O(z^4)$, the three coefficients are

$$
1+4\frac14+6\frac16=3,
$$

$$
\frac12\left(1+4\frac1{16}+6\frac1{36}\right)
=\frac{17}{24},
$$

and

$$
\frac13\left(1+4\frac1{64}+6\frac1{216}\right)
=\frac{157}{432}.
$$

Independently, (G0.10) gives

$$
\operatorname{Ric}^2=36\kappa^2=\frac{R^2}{4},
\qquad
\operatorname{Riem}^2=24\kappa^2=\frac{R^2}{6},
$$

so $Q=(1+1/4+1/6)R^2=17R^2/12$. Hence the general quadratic term $\beta^2Q/2$ also equals $17\beta^2R^2/24$. $\square$

**Example G0.1 (constant scalar curvature is insufficient).** Take the product of a two-dimensional Lorentzian constant-curvature factor with parameter $1$ and a two-dimensional Riemannian constant-curvature factor with parameter $2$. The product has Lorentzian signature, constant scalar curvature $R=2(1)+2(2)=6$, but not constant sectional curvature. In an orthonormal product frame, direct contraction gives Ricci eigenvalues $(1,1,2,2)$ and two-form eigenvalues $(2,0,0,0,0,4)$: only the internal pairs of the two factors have nonzero sectional curvature. Including the scalar block, the eleven eigenvalues of $\mathbb R$ are

$$
(6,1,1,2,2,2,0,0,0,0,4).
$$

Therefore

$$
-\operatorname{Tr}\log(I-\beta\mathbb R)
=18\beta+33\beta^2+O(\beta^3),
$$

whereas (G0.13) with $R=6$ would give $18\beta+(51/2)\beta^2+O(\beta^3)$. Thus “constant curvature” in Theorem G0.3 cannot be weakened to “constant scalar curvature.”

## G0.5. What a proper sector contour retains

**Theorem G0.4 (proper-selection deficit).** On a constant-sectional-curvature background, suppose the three values

$$
\lambda_0=1-\beta R,
\qquad \lambda_1=1-\beta R/4,
\qquad \lambda_2=1-\beta R/6
$$

are distinct and nonzero. Their multiplicities in $\mathsf K$ are respectively $1,4,6$. Let $C$ select precisely the sector eigenvalues indexed by $S\subseteq\{0,1,2\}$. Then

$$
Z_C(\mathsf K)
=\mathbf 1_{0\in S}\log\lambda_0
+4\mathbf 1_{1\in S}\log\lambda_1
+6\mathbf 1_{2\in S}\log\lambda_2,
\tag{G0.14}
$$

and, as $\beta\to0$ with admissible selections and fixed logarithm branches,

$$
\boxed{-Z_C(\mathsf K)=|S|\beta R+O((\beta R)^2).}
\tag{G0.15}
$$

Here $|S|$ is the number of selected sectors, not the number of eigenvalues. The full contour has $|S|=3$. A proper sector selection has $|S|\leq2$ and retains only $|S|/3$ of the full linear Einstein term.

*Proof.* On the three sector blocks,

$$
\operatorname{Tr}(zI-\mathsf K)^{-1}
=\frac1{z-\lambda_0}+\frac4{z-\lambda_1}+\frac6{z-\lambda_2}.
$$

Substitute this into (G0.4). The contour hypotheses make the integral a sum of the residues at the enclosed poles, with value $\log\lambda_j$ at $\lambda_j$; this proves (G0.14). For each complete sector, the negative linear contribution is respectively $\beta R$, $4(\beta R/4)=\beta R$, and $6(\beta R/6)=\beta R$. Summing over $S$ gives (G0.15). $\square$

Consequently, the full-contour identity $Z_{\mathrm{all}}=\operatorname{Tr}\log\mathsf K$ must not be replaced by an arbitrary proper selection when deriving the coefficient $3\beta R$ or the normalization (G0.8).

## G0.6. Why the selected value alone supplies no field equation

**Theorem G0.5 (a background value does not determine a first variation).** Let $C$ be the positively oriented circle of radius $1/2$ about $1$, with the analytic logarithm on the surrounding right-half-plane disk. For any real $a$ and sufficiently small $t$, define

$$
\mathsf K_a(t)=(1-at)I_{11}.
$$

Every path has the same background operator and selected value,

$$
\mathsf K_a(0)=I_{11},
\qquad Z_C(\mathsf K_a(0))=0,
$$

but

$$
\left.\frac{d}{dt}Z_C(\mathsf K_a(t))\right|_{t=0}=-11a.
$$

*Proof.* For sufficiently small $t$, the only eigenvalue $1-at$ lies inside $C$, and no other spectrum exists. The resolvent has trace $11/(z-(1-at))$. The residue calculation gives $Z_C(\mathsf K_a(t))=11\log(1-at)$, whose derivative at zero is $-11a$. $\square$

Thus even the exact background value of $Z_C$ leaves its directional derivative arbitrary. A variational equation additionally requires the operator family $\mathsf K[h]$, its metric derivative, the integration measure, the action to be varied, and the behavior of the contour during variation. A sourced equation also requires a matter action and its metric variation.

For clarity, the following calculation varies only the explicitly truncated linear action. It is not presented as a variation of the full trace-log functional.

**Lemma G0.3 (measure and Ricci variations).** For a smooth variation of the inverse metric,

$$
\delta\sqrt{-h}=-\frac12\sqrt{-h}\,h_{\mu\nu}\delta h^{\mu\nu},
\tag{G0.16}
$$

and

$$
\delta R_{\mu\nu}
=\nabla_\rho\delta\Gamma^\rho{}_{\nu\mu}
-\nabla_\nu\delta\Gamma^\rho{}_{\rho\mu},
\qquad
h^{\mu\nu}\delta R_{\mu\nu}=\nabla_\rho V^\rho
\tag{G0.17}
$$

for the compactly supported vector field

$$
V^\rho=h^{\mu\nu}\delta\Gamma^\rho{}_{\nu\mu}
-h^{\mu\rho}\delta\Gamma^\sigma{}_{\sigma\mu}.
$$

*Proof.* For an invertible matrix $H$, the characteristic-polynomial expansion $\det(I+tX)=1+t\operatorname{Tr}X+O(t^2)$ gives

$$
\delta\det H=\det H\,\operatorname{Tr}(H^{-1}\delta H).
$$

Also $\delta h_{\mu\nu}=-h_{\mu\alpha}h_{\nu\beta}\delta h^{\alpha\beta}$. Applying these identities to $h=\det(h_{\mu\nu})$ proves (G0.16).

The difference $\delta\Gamma$ of two connections is a tensor. At a point, use coordinates in which the unvaried connection coefficients vanish. Direct differentiation of

$$
R_{\mu\nu}=\partial_\rho\Gamma^\rho{}_{\nu\mu}
-\partial_\nu\Gamma^\rho{}_{\rho\mu}
+\Gamma^\rho{}_{\rho\lambda}\Gamma^\lambda{}_{\nu\mu}
-\Gamma^\rho{}_{\nu\lambda}\Gamma^\lambda{}_{\rho\mu}
$$

gives the coordinate form of the first equation in (G0.17) at that point. Since both sides are tensors, it holds in every frame. Contracting with $h^{\mu\nu}$ and using metric compatibility gives the divergence in the second equation. $\square$

**Theorem G0.6 (conditional variation of the linear truncation).** For inverse-metric variations compactly supported in the interior of $\mathcal D$, the functional

$$
S_{(1)}[h]=\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,R
$$

obeys

$$
\boxed{
\delta S_{(1)}=\frac1{16\pi G}\int_{\mathcal D}d^4x\,\sqrt{-h}\,
\left(R_{\mu\nu}-\frac12Rh_{\mu\nu}\right)\delta h^{\mu\nu}.
}
\tag{G0.18}
$$

*Proof.* From $R=h^{\mu\nu}R_{\mu\nu}$,

$$
\delta R=R_{\mu\nu}\delta h^{\mu\nu}
+h^{\mu\nu}\delta R_{\mu\nu}.
$$

Combine this with (G0.16). The contracted Ricci variation is $\nabla_\rho V^\rho$ by (G0.17), and its integral against $\sqrt{-h}$ vanishes for compactly supported variations. The two remaining terms give (G0.18). $\square$

The quadratic and remainder terms in (G0.9) also have metric variations. Equation (G0.18) therefore does not prove that the full action (G0.2) implies an exact vacuum Einstein equation. Discarding a variation of the integrated $\mathrm{GB}$ term would require separate domain, topology, and boundary hypotheses and a separate proof. No matter equation follows without a matter functional.

## G0.7. Premises list

### Proved in this section

1. The dimensions $1+4+6=11$ and all first and second sector traces in Lemmas G0.1–G0.2.
2. The full-trace coefficients $\operatorname{Tr}_{11}\mathbb R=3R$ and $\operatorname{Tr}_{11}\mathbb R^2=Q$, including the norm-controlled remainder in Theorem G0.1.
3. The pointwise identity $Q=\mathrm{GB}+5\operatorname{Ric}^2$, without any topological theorem.
4. The general matching condition $\beta=\ell_{\mathrm P}^4/(48\pi G)$ and its specialization $\beta=\ell_{\mathrm P}^2/(48\pi)$ under $\ell_{\mathrm P}^2=G$.
5. The constant-sectional-curvature spectrum, the exact sector logarithm, and the coefficients $3$, $17/24$, and $157/432$.
6. The failure of the half-normalized two-form convention and the constant-scalar-curvature counterexample.
7. The selected-contour residue formula and the proper-selection ratio $|S|/3$.
8. The underdetermination counterexample for $Z_C$, the elementary variation identities, and the variation of the explicitly truncated linear action.

### Assumed inputs, not derived in this section

1. **Geometry:** a smooth four-dimensional Lorentzian manifold, its Levi-Civita connection, curvature, volume form, and integration domain.
2. **Covariant model:** precisely the operator $\mathbb R$ in Definition G0.2, including the full two-form contraction, and the functional (G0.2) with its full trace and prefactor. Their physical origin is not derived here.
3. **Analyticity:** the specified logarithm branches, $\|\beta\mathbb R\|<1$ for the local series, and the uniform integrability hypothesis for the integrated expansion. Admissible contours are assumed wherever $Z_C$ is used.
4. **Calibration:** the constants $G$ and $\ell_{\mathrm P}$ and, for (G0.8), the identifications $c=\hbar=1$ and $\ell_{\mathrm P}^2=G$.
5. **Variations:** compact support, or an equivalent explicitly justified boundary condition, for Theorem G0.6.

## G0.8. What this section does not prove

- It does not derive the form-space operator, its normalization, or the covariant action from the finite projector theory.
- It does not derive an exact Einstein equation, a matter-coupled field equation, conservation laws, or equations for the higher-curvature terms.
- It does not prove that the integrated $\mathrm{GB}$ term is topological or has zero variation; no such deletion is used above.
- It does not predict $G$, $\ell_{\mathrm P}$, or any other physical scale.
- It does not establish tensor propagation, constraint preservation, stability, lensing, dynamics, or agreement with observation.
- It does not justify replacing the full trace by a proper contour selection; Theorem G0.4 instead quantifies the resulting loss at linear order.
- It does not infer a general quadratic curvature law from constant-curvature examples; Example G0.1 shows why the sectional hypothesis matters.
