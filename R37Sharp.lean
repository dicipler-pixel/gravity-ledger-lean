import R37

namespace GravityReview

noncomputable section

open ContinuousLinearMap

local notation "⟪" x ", " y "⟫" => inner ℂ x y

abbrev TwoLevel := EuclideanSpace ℂ (Fin 2)

def twoU : TwoLevel := EuclideanSpace.single 0 1
def twoW : TwoLevel := EuclideanSpace.single 1 1

/-- Real-off-diagonal two-level Hamiltonian. -/
def twoH (c : ℝ) : TwoLevel →L[ℂ] TwoLevel :=
  (c : ℂ) • (InnerProductSpace.rankOne ℂ twoU twoW +
    InnerProductSpace.rankOne ℂ twoW twoU)

/-- The resonant two-level trajectory. -/
def twoV (c : ℝ) (t : ℝ) : TwoLevel :=
  (Real.cos (c * t) : ℂ) • twoU + (-(Complex.I * (Real.sin (c * t) : ℂ))) • twoW

lemma twoU_norm : ‖twoU‖ = 1 :=
  EuclideanSpace.orthonormal_single.norm_eq_one 0

lemma twoW_norm : ‖twoW‖ = 1 :=
  EuclideanSpace.orthonormal_single.norm_eq_one 1

lemma inner_twoU_twoW : ⟪twoU, twoW⟫ = 0 := by
  have h := (orthonormal_iff_ite.mp
    (EuclideanSpace.orthonormal_single (𝕜 := ℂ) (ι := Fin 2))) 0 1
  norm_num at h
  exact h

lemma inner_twoW_twoU : ⟪twoW, twoU⟫ = 0 := by
  rw [← inner_conj_symm, inner_twoU_twoW, map_zero]

lemma selfAdjoint_twoH (c : ℝ) : IsSelfAdjoint (twoH c) := by
  have hsum : IsSelfAdjoint (InnerProductSpace.rankOne ℂ twoU twoW +
      InnerProductSpace.rankOne ℂ twoW twoU) := by
    change star (InnerProductSpace.rankOne ℂ twoU twoW +
      InnerProductSpace.rankOne ℂ twoW twoU) = _
    simp only [star_add, ContinuousLinearMap.star_eq_adjoint,
      InnerProductSpace.adjoint_rankOne]
    exact add_comm _ _
  apply IsSelfAdjoint.smul (show IsSelfAdjoint (c : ℂ) from Complex.conj_ofReal c) hsum

@[simp] lemma twoH_u (c : ℝ) : twoH c twoU = (c : ℂ) • twoW := by
  simp [twoH, twoU_norm, inner_twoW_twoU]

@[simp] lemma twoH_w (c : ℝ) : twoH c twoW = (c : ℂ) • twoU := by
  simp [twoH, twoW_norm, inner_twoU_twoW]

lemma inner_twoU_twoV (c t : ℝ) : ⟪twoU, twoV c t⟫ = (Real.cos (c * t) : ℂ) := by
  simp [twoV, inner_smul_right, twoU_norm, inner_twoU_twoW]

lemma twoV_zero (c : ℝ) : twoV c 0 = twoU := by
  simp [twoV]

lemma norm_twoV_zero (c : ℝ) : ‖twoV c 0‖ = 1 := by
  rw [twoV_zero, twoU_norm]

lemma norm_inner_twoU_twoV_sq (c t : ℝ) :
    ‖⟪twoU, twoV c t⟫‖ ^ 2 = Real.cos (c * t) ^ 2 := by
  rw [inner_twoU_twoV, Complex.norm_real, Real.norm_eq_abs, sq_abs]

lemma lostProj_twoW : lostProj twoU twoW = twoW := by
  simp [lostProj_apply, inner_twoU_twoW]

lemma lostProj_twoV (c t : ℝ) :
    lostProj twoU (twoV c t) = (-(Complex.I * (Real.sin (c * t) : ℂ))) • twoW := by
  rw [lostProj_apply, inner_twoU_twoV]
  simp only [twoV]
  module

lemma lostProj_twoH_u (c : ℝ) :
    lostProj twoU (twoH c twoU) = (c : ℂ) • twoW := by
  rw [twoH_u, map_smul, lostProj_twoW]

def twoVp (c : ℝ) (t : ℝ) : TwoLevel :=
  (-(c * Real.sin (c * t) : ℝ) : ℂ) • twoU +
    (-(Complex.I * (c * Real.cos (c * t) : ℝ) : ℂ)) • twoW

lemma hasDerivAt_twoV (c t : ℝ) : HasDerivAt (twoV c) (twoVp c t) t := by
  have harg : HasDerivAt (fun x : ℝ => c * x) c t := hasDerivAt_const_mul c
  have hc := harg.cos.ofReal_comp.smul_const twoU
  have hs := (harg.sin.ofReal_comp.const_mul (-Complex.I)).smul_const twoW
  convert hc.add hs using 1
  all_goals first | rfl | (unfold twoV; funext y; simp only [Pi.add_apply]; module) | (simp only [twoVp, Complex.ofReal_neg, Complex.ofReal_mul]; module)

lemma twoH_twoV (c t : ℝ) : twoH c (twoV c t) =
    (c * Real.cos (c * t) : ℂ) • twoW +
      (-(Complex.I * (c * Real.sin (c * t) : ℝ) : ℂ)) • twoU := by
  simp only [twoV, map_add, map_smul, twoH_u, twoH_w]
  module

lemma twoVp_eq_ode (c t : ℝ) : twoVp c t =
    -(Complex.I • twoH c (twoV c t) + ((0 : ℝ) : ℂ) • lostProj twoU (twoV c t)) := by
  rw [twoH_twoV]
  simp only [Complex.ofReal_zero, zero_smul, add_zero]
  rw [← neg_smul]
  simp only [twoVp, smul_add, smul_smul]
  have hI (z : ℂ) : (-Complex.I) * (-(Complex.I * z)) = -z := by
    calc
      (-Complex.I) * (-(Complex.I * z)) = Complex.I * Complex.I * z := by ring
      _ = -z := by rw [Complex.I_mul_I]; ring
  rw [hI]
  module

lemma hasDerivAt_twoV_ode (c t : ℝ) : HasDerivAt (twoV c)
    (-(Complex.I • twoH c (twoV c t) + ((0 : ℝ) : ℂ) • lostProj twoU (twoV c t))) t := by
  rw [← twoVp_eq_ode]
  exact hasDerivAt_twoV c t

lemma hasDerivAt_twoLevel_population (c t : ℝ) :
    HasDerivAt (fun s => ‖⟪twoU, twoV c s⟫‖ ^ 2)
      (-2 * c * Real.sin (c * t) * Real.cos (c * t)) t := by
  have harg : HasDerivAt (fun x : ℝ => c * x) c t := hasDerivAt_const_mul c
  have hc := harg.cos.mul harg.cos
  convert hc using 1
  all_goals first | rfl | (funext s; rw [norm_inner_twoU_twoV_sq]; simp only [Pi.mul_apply, pow_two]) | ring

lemma frobeniusSq_twoH_energy (c : ℝ) :
    frobeniusSq (keptProj twoU ∘L (twoH c ∘L lostProj twoU)) = c ^ 2 := by
  rw [frobeniusSq_kept_energy (twoH c) (selfAdjoint_twoH c) twoU_norm,
    lostProj_twoH_u, norm_smul, twoW_norm, Complex.norm_real, Real.norm_eq_abs]
  norm_num [sq_abs]

/-- The undamped resonant two-level trajectory saturates R37 at every time. -/
theorem twoLevel_speed_limit_saturated (c t : ℝ) :
    (deriv (fun s => ‖⟪twoU, twoV c s⟫‖ ^ 2) t) ^ 2 =
      4 * frobeniusSq (keptProj twoU ∘L (twoH c ∘L lostProj twoU)) *
        ‖⟪twoU, twoV c t⟫‖ ^ 2 * (1 - ‖⟪twoU, twoV c t⟫‖ ^ 2) := by
  have hp := hasDerivAt_twoLevel_population c t
  rw [hp.deriv, frobeniusSq_twoH_energy, norm_inner_twoU_twoV_sq]
  have hs : Real.sin (c * t) ^ 2 = 1 - Real.cos (c * t) ^ 2 := by
    linarith [Real.sin_sq_add_cos_sq (c * t)]
  calc
    (-2 * c * Real.sin (c * t) * Real.cos (c * t)) ^ 2 =
        4 * c ^ 2 * Real.cos (c * t) ^ 2 * Real.sin (c * t) ^ 2 := by ring
    _ = 4 * c ^ 2 * Real.cos (c * t) ^ 2 * (1 - Real.cos (c * t) ^ 2) := by rw [hs]

/-- The saturation example satisfies the forward ODE premise with `Γ = 0`. -/
lemma twoLevel_forward_ode (c : ℝ) : ∀ s, 0 ≤ s → HasDerivWithinAt (twoV c)
    (-(Complex.I • twoH c (twoV c s) + ((0 : ℝ) : ℂ) • lostProj twoU (twoV c s)))
    (Set.Ici 0) s := by
  intro s hs
  exact (hasDerivAt_twoV_ode c s).hasDerivWithinAt

end

end GravityReview
