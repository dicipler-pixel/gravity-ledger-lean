import Mathlib

/-!
# Research Edition 8, Proposition 36 (stable result R37)

Forward-time speed limit for the population kept by a rank-one orthogonal
projection.  The damping coefficient is scalar and nonnegative.  No
infinite-dimensional claim is made: the energy bridge uses finite dimension.
-/

namespace GravityReview

noncomputable section

open ContinuousLinearMap
open scoped ComplexOrder

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

local notation "⟪" x ", " y "⟫" => inner ℂ x y

/-- The rank-one orthogonal projection `|u⟩⟨u|`. -/
def keptProj (u : E) : E →L[ℂ] E := InnerProductSpace.rankOne ℂ u u

/-- Its orthogonal complement `Q = I-P`. -/
def lostProj (u : E) : E →L[ℂ] E := 1 - keptProj u

@[simp] lemma keptProj_apply (u x : E) : keptProj u x = ⟪u, x⟫ • u := rfl

@[simp] lemma lostProj_apply (u x : E) : lostProj u x = x - ⟪u, x⟫ • u := by
  simp [lostProj]

lemma inner_self_of_norm_one {u : E} (hu : ‖u‖ = 1) : ⟪u, u⟫ = 1 := by
  rw [inner_self_eq_norm_sq_to_K, hu]
  norm_num

@[simp] lemma inner_u_lostProj {u : E} (hu : ‖u‖ = 1) (x : E) :
    ⟪u, lostProj u x⟫ = 0 := by
  rw [lostProj_apply, inner_sub_right, inner_smul_right, inner_self_of_norm_one hu]
  simp

lemma kept_lost_orthogonal {u : E} (hu : ‖u‖ = 1) (x : E) :
    ⟪keptProj u x, lostProj u x⟫ = 0 := by
  rw [keptProj_apply, inner_smul_left, inner_u_lostProj hu]
  simp

lemma kept_add_lost (u x : E) : keptProj u x + lostProj u x = x := by
  simp

@[simp] lemma norm_keptProj {u : E} (hu : ‖u‖ = 1) (x : E) :
    ‖keptProj u x‖ = ‖⟪u, x⟫‖ := by
  rw [keptProj_apply, norm_smul, hu, mul_one]

/-- The orthogonal norm budget `N = A + ‖Qv‖²`. -/
lemma norm_sq_eq_kept_sq_add_lost_sq {u : E} (hu : ‖u‖ = 1) (x : E) :
    ‖x‖ ^ 2 = ‖⟪u, x⟫‖ ^ 2 + ‖lostProj u x‖ ^ 2 := by
  have h := norm_add_sq_eq_norm_sq_add_norm_sq_of_inner_eq_zero
    (keptProj u x) (lostProj u x) (kept_lost_orthogonal hu x)
  rw [kept_add_lost] at h
  rw [← norm_keptProj hu x]
  nlinarith [h]

lemma inner_lostProj_self {u : E} (hu : ‖u‖ = 1) (x : E) :
    ⟪x, lostProj u x⟫ = (‖lostProj u x‖ : ℂ) ^ 2 := by
  calc
    ⟪x, lostProj u x⟫ = ⟪keptProj u x + lostProj u x, lostProj u x⟫ :=
      congrArg (fun y => ⟪y, lostProj u x⟫) (kept_add_lost u x).symm
    _ = (‖lostProj u x‖ : ℂ) ^ 2 := by
      rw [inner_add_left, kept_lost_orthogonal hu, zero_add, inner_self_eq_norm_sq_to_K]
      rfl

variable [CompleteSpace E]

lemma hamiltonian_real_inner (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) (x : E) :
    RCLike.re ⟪x, -(Complex.I • H x)⟫ = 0 := by
  have hz : ⟪x, H x⟫ = (starRingEnd ℂ) ⟪x, H x⟫ := by
    calc
      ⟪x, H x⟫ = (starRingEnd ℂ) ⟪H x, x⟫ := (inner_conj_symm _ _).symm
      _ = (starRingEnd ℂ) ⟪x, H x⟫ := congrArg (starRingEnd ℂ) (hH.isSymmetric x x)
  have hzim : (⟪x, H x⟫).im = 0 := Complex.conj_eq_iff_im.mp hz.symm
  simp [inner_neg_right, inner_smul_right, hzim]

omit [CompleteSpace E] in
lemma damping_real_inner {u : E} (hu : ‖u‖ = 1) (γ : ℝ) (x : E) :
    RCLike.re ⟪x, -((γ : ℂ) • lostProj u x)⟫ = -γ * ‖lostProj u x‖ ^ 2 := by
  rw [inner_neg_right, inner_smul_right, inner_lostProj_self hu]
  simp only [← Complex.ofReal_pow, RCLike.re_to_complex, Complex.neg_re,
    Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
  ring

lemma HasDerivAt.norm_sq_complex {f : ℝ → ℂ} {f' : ℂ} {t : ℝ}
    (hf : HasDerivAt f f' t) :
    HasDerivAt (fun s => ‖f s‖ ^ 2)
      (2 * RCLike.re (inner ℂ (f t) f')) t := by
  have hi := hf.inner ℂ hf
  have hr := (Complex.reCLM.hasFDerivAt).comp_hasDerivAt t hi
  have hr' : HasDerivAt (fun s => RCLike.re (inner ℂ (f s) (f s)))
      (RCLike.re (inner ℂ (f t) f' + inner ℂ f' (f t))) t := by
    simpa only [Function.comp_apply, Complex.reCLM_apply, RCLike.re_to_complex] using! hr
  rw [map_add, inner_re_symm f' (f t)] at hr'
  convert hr' using 1
  · funext s
    exact norm_sq_eq_re_inner (𝕜 := ℂ) (f s)
  · ring

omit [CompleteSpace E] in
lemma inner_lostProj_left {u : E} (hu : ‖u‖ = 1) (x y : E) :
    ⟪lostProj u x, lostProj u y⟫ = ⟪x, lostProj u y⟫ := by
  rw [lostProj_apply u x, inner_sub_left, inner_smul_left, inner_u_lostProj hu]
  simp
  rw [inner_sub_right, inner_smul_right]

lemma inner_hamiltonian_self_im (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) (x : E) :
    (⟪x, H x⟫).im = 0 := by
  have hz : ⟪x, H x⟫ = (starRingEnd ℂ) ⟪x, H x⟫ := by
    calc
      ⟪x, H x⟫ = (starRingEnd ℂ) ⟪H x, x⟫ := (inner_conj_symm _ _).symm
      _ = (starRingEnd ℂ) ⟪x, H x⟫ := congrArg (starRingEnd ℂ) (hH.isSymmetric x x)
  exact Complex.conj_eq_iff_im.mp hz.symm

lemma kept_phase_real_part_zero (a r : ℂ) (hr : r.im = 0) :
    RCLike.re (inner ℂ a (-(Complex.I * (a * r)))) = 0 := by
  simp [RCLike.inner_apply, RCLike.re_to_complex, Complex.mul_re, hr]
  ring

lemma hasDerivAt_norm_sq_of_ode
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (v : ℝ → E)
    (hv : ∀ s, HasDerivAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) s) (t : ℝ) :
    HasDerivAt (fun s => ‖v s‖ ^ 2) (-2 * Γ t * ‖lostProj u (v t)‖ ^ 2) t := by
  have hi := (hv t).inner ℂ (hv t)
  have hr := (Complex.reCLM.hasFDerivAt).comp_hasDerivAt t hi
  have hr' : HasDerivAt (fun s => RCLike.re ⟪v s, v s⟫)
      (RCLike.re (⟪v t, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ +
        ⟪-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t)), v t⟫)) t := by
    simpa only [Function.comp_apply, Complex.reCLM_apply, RCLike.re_to_complex] using! hr
  have heval : RCLike.re (⟪v t, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ +
        ⟪-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t)), v t⟫) =
      -2 * Γ t * ‖lostProj u (v t)‖ ^ 2 := by
    rw [map_add, inner_re_symm (-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))) (v t)]
    rw [neg_add, inner_add_right, map_add, hamiltonian_real_inner H hH,
      damping_real_inner hu]
    ring
  rw [heval] at hr'
  convert hr' using 1
  funext s
  exact norm_sq_eq_re_inner (𝕜 := ℂ) (v s)

/-- Forward-time norm loss; this is the quantifier repaired by M12-01. -/
lemma norm_sq_le_one_of_ode
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, HasDerivAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) : ‖v t‖ ^ 2 ≤ 1 := by
  have hd := hasDerivAt_norm_sq_of_ode H hH hu Γ v hv
  have hanti : AntitoneOn (fun s => ‖v s‖ ^ 2) (Set.Icc 0 t) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc 0 t)
    · intro s hs
      exact (hd s).continuousAt.continuousWithinAt
    · intro s hs
      exact (hd s).hasDerivWithinAt
    · intro s hs
      have hs0 : 0 ≤ s := (Set.mem_Icc.mp (interior_subset hs)).1
      have hg := hΓ s hs0
      have hq := sq_nonneg ‖lostProj u (v s)‖
      nlinarith
  have hle := hanti (Set.left_mem_Icc.mpr ht) (Set.right_mem_Icc.mpr ht) ht
  simpa [hv0] using hle

/-- Exact derivative of the kept population under the stated ODE. -/
lemma hasDerivAt_keptPopulation
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (v : ℝ → E)
    (hv : ∀ s, HasDerivAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) s) (t : ℝ) :
    HasDerivAt (fun s => ‖⟪u, v s⟫‖ ^ 2)
      (2 * RCLike.re (inner ℂ ⟪u, v t⟫
        (-(Complex.I * ⟪lostProj u (H u), lostProj u (v t)⟫)))) t := by
  have ha : HasDerivAt (fun s => ⟪u, v s⟫)
      ⟪u, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ t := by
    simpa only [inner_zero_left, add_zero] using
      (hasDerivAt_const t u).inner ℂ (hv t)
  have hspec : ⟪u, H (v t)⟫ =
      ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪lostProj u (H u), lostProj u (v t)⟫ := by
    calc
      ⟪u, H (v t)⟫ = ⟪H u, v t⟫ := (hH.isSymmetric u (v t)).symm
      _ = ⟪H u, keptProj u (v t) + lostProj u (v t)⟫ :=
        congrArg (fun y => ⟪H u, y⟫) (kept_add_lost u (v t)).symm
      _ = ⟪H u, keptProj u (v t)⟫ + ⟪H u, lostProj u (v t)⟫ := inner_add_right _ _ _
      _ = ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪H u, lostProj u (v t)⟫ := by
        rw [keptProj_apply, inner_smul_right]
      _ = ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪lostProj u (H u), lostProj u (v t)⟫ :=
        congrArg (fun z => ⟪u, v t⟫ * ⟪H u, u⟫ + z)
          (inner_lostProj_left hu (H u) (v t)).symm
  have hamp : ⟪u, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ =
      -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫ +
        ⟪lostProj u (H u), lostProj u (v t)⟫)) := by
    rw [neg_add, inner_add_right]
    simp only [inner_neg_right, inner_smul_right, inner_u_lostProj hu,
      mul_zero, neg_zero, add_zero]
    rw [hspec]
  convert HasDerivAt.norm_sq_complex ha using 1
  rw [hamp]
  have hr : (⟪H u, u⟫).im = 0 := by
    have hz : ⟪H u, u⟫ = (starRingEnd ℂ) ⟪H u, u⟫ := by
      calc
        ⟪H u, u⟫ = (starRingEnd ℂ) ⟪u, H u⟫ := (inner_conj_symm _ _).symm
        _ = (starRingEnd ℂ) ⟪H u, u⟫ := congrArg (starRingEnd ℂ) (hH.isSymmetric u u).symm
    exact Complex.conj_eq_iff_im.mp hz.symm
  have hk := kept_phase_real_part_zero ⟪u, v t⟫ ⟪H u, u⟫ hr
  have hsplit : -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫ +
        ⟪lostProj u (H u), lostProj u (v t)⟫)) =
      -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫)) +
        -(Complex.I * ⟪lostProj u (H u), lostProj u (v t)⟫) := by ring
  rw [hsplit, inner_add_right, map_add, hk, zero_add]

omit [CompleteSpace E] in
lemma kept_speed_sq_le_of_norm_le_one {u : E} (hu : ‖u‖ = 1)
    (w x : E) (hx : ‖x‖ ^ 2 ≤ 1) :
    (2 * RCLike.re (inner ℂ ⟪u, x⟫
      (-(Complex.I * ⟪w, lostProj u x⟫)))) ^ 2 ≤
      4 * ‖w‖ ^ 2 * ‖⟪u, x⟫‖ ^ 2 * (1 - ‖⟪u, x⟫‖ ^ 2) := by
  have hbound : |2 * RCLike.re (inner ℂ ⟪u, x⟫
      (-(Complex.I * ⟪w, lostProj u x⟫)))| ≤
      2 * ‖⟪u, x⟫‖ * ‖w‖ * ‖lostProj u x‖ := by
    calc
      |2 * RCLike.re (inner ℂ ⟪u, x⟫
          (-(Complex.I * ⟪w, lostProj u x⟫)))| =
          2 * |RCLike.re (inner ℂ ⟪u, x⟫
            (-(Complex.I * ⟪w, lostProj u x⟫)))| := by rw [abs_mul]; norm_num
      _ ≤ 2 * ‖inner ℂ ⟪u, x⟫ (-(Complex.I * ⟪w, lostProj u x⟫))‖ := by
        gcongr
        exact RCLike.abs_re_le_norm _
      _ ≤ 2 * (‖⟪u, x⟫‖ * ‖-(Complex.I * ⟪w, lostProj u x⟫)‖) := by
        gcongr
        exact norm_inner_le_norm _ _
      _ = 2 * ‖⟪u, x⟫‖ * ‖⟪w, lostProj u x⟫‖ := by
        simp
        ring
      _ ≤ 2 * ‖⟪u, x⟫‖ * (‖w‖ * ‖lostProj u x‖) := by
        gcongr
        exact norm_inner_le_norm _ _
      _ = 2 * ‖⟪u, x⟫‖ * ‖w‖ * ‖lostProj u x‖ := by ring
  have hsq : (2 * RCLike.re (inner ℂ ⟪u, x⟫
      (-(Complex.I * ⟪w, lostProj u x⟫)))) ^ 2 ≤
      (2 * ‖⟪u, x⟫‖ * ‖w‖ * ‖lostProj u x‖) ^ 2 := by
    have h := (sq_le_sq₀ (abs_nonneg _)
      (by positivity : 0 ≤ 2 * ‖⟪u, x⟫‖ * ‖w‖ * ‖lostProj u x‖)).2 hbound
    rwa [sq_abs] at h
  have hbudget := norm_sq_eq_kept_sq_add_lost_sq hu x
  have hq : ‖lostProj u x‖ ^ 2 ≤ 1 - ‖⟪u, x⟫‖ ^ 2 := by
    nlinarith
  have hmul := mul_le_mul_of_nonneg_left hq
    (by positivity : 0 ≤ 4 * ‖⟪u, x⟫‖ ^ 2 * ‖w‖ ^ 2)
  calc
    (2 * RCLike.re (inner ℂ ⟪u, x⟫
      (-(Complex.I * ⟪w, lostProj u x⟫)))) ^ 2 ≤
      (2 * ‖⟪u, x⟫‖ * ‖w‖ * ‖lostProj u x‖) ^ 2 := hsq
    _ = (4 * ‖⟪u, x⟫‖ ^ 2 * ‖w‖ ^ 2) * ‖lostProj u x‖ ^ 2 := by ring
    _ ≤ (4 * ‖⟪u, x⟫‖ ^ 2 * ‖w‖ ^ 2) * (1 - ‖⟪u, x⟫‖ ^ 2) := hmul
    _ = 4 * ‖w‖ ^ 2 * ‖⟪u, x⟫‖ ^ 2 * (1 - ‖⟪u, x⟫‖ ^ 2) := by ring

/-- **R37 / Proposition 36.**  For every forward time `t ≥ 0`, the kept
population obeys `A'(t)^2 ≤ 4 E_B A(t) (1-A(t))`, with
`E_B = ‖Q H u‖²` (proved equal to the printed Frobenius energy below). -/
theorem kept_population_speed_limit
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, HasDerivAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) :
    (deriv (fun s => ‖⟪u, v s⟫‖ ^ 2) t) ^ 2 ≤
      4 * ‖lostProj u (H u)‖ ^ 2 * ‖⟪u, v t⟫‖ ^ 2 *
        (1 - ‖⟪u, v t⟫‖ ^ 2) := by
  have hA := hasDerivAt_keptPopulation H hH hu Γ v hv t
  rw [hA.deriv]
  exact kept_speed_sq_le_of_norm_le_one hu (lostProj u (H u)) (v t)
    (norm_sq_le_one_of_ode H hH hu Γ hΓ v hv hv0 ht)

lemma selfAdjoint_keptProj (u : E) : IsSelfAdjoint (keptProj u) := by
  change star (keptProj u) = keptProj u
  rw [ContinuousLinearMap.star_eq_adjoint, keptProj,
    InnerProductSpace.adjoint_rankOne]

lemma selfAdjoint_lostProj (u : E) : IsSelfAdjoint (lostProj u) := by
  exact (IsSelfAdjoint.one _).sub (selfAdjoint_keptProj u)

section ForwardHalfLine

lemma HasDerivWithinAt.norm_sq_complex {S : Set ℝ} {f : ℝ → ℂ} {f' : ℂ} {t : ℝ}
    (hf : HasDerivWithinAt f f' S t) :
    HasDerivWithinAt (fun s => ‖f s‖ ^ 2)
      (2 * RCLike.re (inner ℂ (f t) f')) S t := by
  have hi := hf.inner ℂ hf
  have hr := (Complex.reCLM.hasFDerivAt).comp_hasDerivWithinAt t hi
  have hr' : HasDerivWithinAt (fun s => RCLike.re (inner ℂ (f s) (f s)))
      (RCLike.re (inner ℂ (f t) f' + inner ℂ f' (f t))) S t := by
    simpa only [Function.comp_apply, Complex.reCLM_apply, RCLike.re_to_complex] using! hr
  rw [map_add, inner_re_symm f' (f t)] at hr'
  convert hr' using 1
  · funext s
    exact norm_sq_eq_re_inner (𝕜 := ℂ) (f s)
  · ring

lemma hasDerivWithinAt_norm_sq_of_ode {S : Set ℝ}
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (v : ℝ → E)
    (hv : HasDerivWithinAt v
      (-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))) S t) :
    HasDerivWithinAt (fun s => ‖v s‖ ^ 2) (-2 * Γ t * ‖lostProj u (v t)‖ ^ 2) S t := by
  have hi := hv.inner ℂ hv
  have hr := (Complex.reCLM.hasFDerivAt).comp_hasDerivWithinAt t hi
  have hr' : HasDerivWithinAt (fun s => RCLike.re ⟪v s, v s⟫)
      (RCLike.re (⟪v t, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ +
        ⟪-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t)), v t⟫)) S t := by
    simpa only [Function.comp_apply, Complex.reCLM_apply, RCLike.re_to_complex] using! hr
  have heval : RCLike.re (⟪v t, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ +
        ⟪-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t)), v t⟫) =
      -2 * Γ t * ‖lostProj u (v t)‖ ^ 2 := by
    rw [map_add, inner_re_symm (-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))) (v t)]
    rw [neg_add, inner_add_right, map_add, hamiltonian_real_inner H hH,
      damping_real_inner hu]
    ring
  rw [heval] at hr'
  convert hr' using 1
  funext s
  exact norm_sq_eq_re_inner (𝕜 := ℂ) (v s)

/-- Half-line norm loss, with no premise about backward times. -/
lemma norm_sq_le_one_of_forward_ode
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, 0 ≤ s → HasDerivWithinAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) (Set.Ici 0) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) : ‖v t‖ ^ 2 ≤ 1 := by
  have hd : ∀ s, 0 ≤ s → HasDerivWithinAt (fun r => ‖v r‖ ^ 2)
      (-2 * Γ s * ‖lostProj u (v s)‖ ^ 2) (Set.Ici 0) s :=
    fun s hs => hasDerivWithinAt_norm_sq_of_ode H hH hu Γ v (hv s hs)
  have hanti : AntitoneOn (fun s => ‖v s‖ ^ 2) (Set.Icc 0 t) := by
    apply antitoneOn_of_hasDerivWithinAt_nonpos (convex_Icc 0 t)
    · intro s hs
      exact ((hd s hs.1).continuousWithinAt).mono Set.Icc_subset_Ici_self
    · intro s hs
      exact (hd s (Set.mem_Icc.mp (interior_subset hs)).1).mono
        (fun z hz => (Set.mem_Icc.mp (interior_subset hz)).1)
    · intro s hs
      have hs0 : 0 ≤ s := (Set.mem_Icc.mp (interior_subset hs)).1
      have hg := hΓ s hs0
      have hq := sq_nonneg ‖lostProj u (v s)‖
      nlinarith
  have hle := hanti (Set.left_mem_Icc.mpr ht) (Set.right_mem_Icc.mpr ht) ht
  simpa [hv0] using hle

/-- Exact half-line derivative of the kept population. -/
lemma hasDerivWithinAt_keptPopulation {S : Set ℝ}
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (v : ℝ → E)
    (hv : HasDerivWithinAt v
      (-(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))) S t) :
    HasDerivWithinAt (fun s => ‖⟪u, v s⟫‖ ^ 2)
      (2 * RCLike.re (inner ℂ ⟪u, v t⟫
        (-(Complex.I * ⟪lostProj u (H u), lostProj u (v t)⟫)))) S t := by
  have ha : HasDerivWithinAt (fun s => ⟪u, v s⟫)
      ⟪u, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ S t := by
    simpa only [inner_zero_left, add_zero] using
      ((hasDerivAt_const t u).hasDerivWithinAt).inner ℂ hv
  have hspec : ⟪u, H (v t)⟫ =
      ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪lostProj u (H u), lostProj u (v t)⟫ := by
    calc
      ⟪u, H (v t)⟫ = ⟪H u, v t⟫ := (hH.isSymmetric u (v t)).symm
      _ = ⟪H u, keptProj u (v t) + lostProj u (v t)⟫ :=
        congrArg (fun y => ⟪H u, y⟫) (kept_add_lost u (v t)).symm
      _ = ⟪H u, keptProj u (v t)⟫ + ⟪H u, lostProj u (v t)⟫ := inner_add_right _ _ _
      _ = ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪H u, lostProj u (v t)⟫ := by
        rw [keptProj_apply, inner_smul_right]
      _ = ⟪u, v t⟫ * ⟪H u, u⟫ + ⟪lostProj u (H u), lostProj u (v t)⟫ :=
        congrArg (fun z => ⟪u, v t⟫ * ⟪H u, u⟫ + z)
          (inner_lostProj_left hu (H u) (v t)).symm
  have hamp : ⟪u, -(Complex.I • H (v t) + (Γ t : ℂ) • lostProj u (v t))⟫ =
      -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫ +
        ⟪lostProj u (H u), lostProj u (v t)⟫)) := by
    rw [neg_add, inner_add_right]
    simp only [inner_neg_right, inner_smul_right, inner_u_lostProj hu,
      mul_zero, neg_zero, add_zero]
    rw [hspec]
  convert HasDerivWithinAt.norm_sq_complex ha using 1
  rw [hamp]
  have hr : (⟪H u, u⟫).im = 0 := by
    have hz : ⟪H u, u⟫ = (starRingEnd ℂ) ⟪H u, u⟫ := by
      calc
        ⟪H u, u⟫ = (starRingEnd ℂ) ⟪u, H u⟫ := (inner_conj_symm _ _).symm
        _ = (starRingEnd ℂ) ⟪H u, u⟫ := congrArg (starRingEnd ℂ) (hH.isSymmetric u u).symm
    exact Complex.conj_eq_iff_im.mp hz.symm
  have hk := kept_phase_real_part_zero ⟪u, v t⟫ ⟪H u, u⟫ hr
  have hsplit : -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫ +
        ⟪lostProj u (H u), lostProj u (v t)⟫)) =
      -(Complex.I * (⟪u, v t⟫ * ⟪H u, u⟫)) +
        -(Complex.I * ⟪lostProj u (H u), lostProj u (v t)⟫) := by ring
  rw [hsplit, inner_add_right, map_add, hk, zero_add]

/-- **R37, forward half-line form.**  No backward-time differentiability or
existence is assumed, and the one-sided derivative at `t = 0` is included. -/
theorem kept_population_speed_limit_forward
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, 0 ≤ s → HasDerivWithinAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) (Set.Ici 0) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) :
    (derivWithin (fun s => ‖⟪u, v s⟫‖ ^ 2) (Set.Ici 0) t) ^ 2 ≤
      4 * ‖lostProj u (H u)‖ ^ 2 * ‖⟪u, v t⟫‖ ^ 2 *
        (1 - ‖⟪u, v t⟫‖ ^ 2) := by
  have hA := hasDerivWithinAt_keptPopulation H hH hu Γ v (hv t ht)
  rw [hA.derivWithin (uniqueDiffOn_Ici 0 t ht)]
  exact kept_speed_sq_le_of_norm_le_one hu (lostProj u (H u)) (v t)
    (norm_sq_le_one_of_forward_ode H hH hu Γ hΓ v hv hv0 ht)

end ForwardHalfLine

section FiniteDimensional

variable [FiniteDimensional ℂ E]

/-- Coordinate-free squared Frobenius norm in finite dimension. -/
def frobeniusSq (T : E →L[ℂ] E) : ℝ :=
  RCLike.re (LinearMap.trace ℂ E ((ContinuousLinearMap.adjoint T).comp T).toLinearMap)

lemma frobeniusSq_rankOne_right {u : E} (hu : ‖u‖ = 1) (w : E) :
    frobeniusSq (InnerProductSpace.rankOne ℂ u w) = ‖w‖ ^ 2 := by
  unfold frobeniusSq
  rw [InnerProductSpace.adjoint_rankOne, InnerProductSpace.rankOne_comp_rankOne,
    inner_self_of_norm_one hu, one_smul, InnerProductSpace.trace_rankOne]
  exact inner_self_eq_norm_sq w

/-- The rank-one identification of the printed energy `‖P H Q‖_F²`. -/
lemma frobeniusSq_kept_energy (H : E →L[ℂ] E) (hH : IsSelfAdjoint H)
    {u : E} (hu : ‖u‖ = 1) :
    frobeniusSq (keptProj u ∘L (H ∘L lostProj u)) = ‖lostProj u (H u)‖ ^ 2 := by
  have hT : keptProj u ∘L (H ∘L lostProj u) =
      InnerProductSpace.rankOne ℂ u (lostProj u (H u)) := by
    change InnerProductSpace.rankOne ℂ u u ∘L (H ∘L lostProj u) = _
    rw [InnerProductSpace.rankOne_comp, ContinuousLinearMap.adjoint_comp,
      hH.adjoint_eq, (selfAdjoint_lostProj u).adjoint_eq]
    rfl
  rw [hT, frobeniusSq_rankOne_right hu]

/-- R37 with the paper's literal `E_B = ‖P H Q‖_F²`. -/
theorem kept_population_speed_limit_frobenius
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, HasDerivAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) :
    (deriv (fun s => ‖⟪u, v s⟫‖ ^ 2) t) ^ 2 ≤
      4 * frobeniusSq (keptProj u ∘L (H ∘L lostProj u)) * ‖⟪u, v t⟫‖ ^ 2 *
        (1 - ‖⟪u, v t⟫‖ ^ 2) := by
  rw [frobeniusSq_kept_energy H hH hu]
  exact kept_population_speed_limit H hH hu Γ hΓ v hv hv0 ht

/-- R37 in half-line form with the literal printed Frobenius energy. -/
theorem kept_population_speed_limit_forward_frobenius
    (H : E →L[ℂ] E) (hH : IsSelfAdjoint H) {u : E} (hu : ‖u‖ = 1)
    (Γ : ℝ → ℝ) (hΓ : ∀ s, 0 ≤ s → 0 ≤ Γ s) (v : ℝ → E)
    (hv : ∀ s, 0 ≤ s → HasDerivWithinAt v
      (-(Complex.I • H (v s) + (Γ s : ℂ) • lostProj u (v s))) (Set.Ici 0) s)
    (hv0 : ‖v 0‖ = 1) {t : ℝ} (ht : 0 ≤ t) :
    (derivWithin (fun s => ‖⟪u, v s⟫‖ ^ 2) (Set.Ici 0) t) ^ 2 ≤
      4 * frobeniusSq (keptProj u ∘L (H ∘L lostProj u)) * ‖⟪u, v t⟫‖ ^ 2 *
        (1 - ‖⟪u, v t⟫‖ ^ 2) := by
  rw [frobeniusSq_kept_energy H hH hu]
  exact kept_population_speed_limit_forward H hH hu Γ hΓ v hv hv0 ht

end FiniteDimensional

end

end GravityReview
