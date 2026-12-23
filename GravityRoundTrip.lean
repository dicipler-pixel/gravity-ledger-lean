import Mathlib

/-!
# Proposition 4: Hermitian round trip

Finite-dimensional, statement-level formalization of the repaired Proposition 4
in *The Ledger Outlives the Metric*, Research Edition 8.  The kets are the
orthonormal eigenbasis supplied by the spectral theorem for a Hermitian matrix.
The generator's eigenvalues are globally distinct and the two indices are
explicitly distinct.  No infinite-dimensional claim is made.
-/

set_option autoImplicit false
noncomputable section

open scoped ComplexConjugate

namespace Gravity

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- The Dirac transition amplitude `⟪u|V|v⟫`, with the complex inner product
conjugate-linear in its first argument and linear in its second. -/
def transitionAmplitude (V : Matrix ι ι ℂ)
    (u v : EuclideanSpace ℂ ι) : ℂ :=
  inner ℂ u (V.toEuclideanLin v)

/-- Self-adjointness makes the reversed transition amplitude the conjugate. -/
theorem transitionAmplitude_reverse (V : Matrix ι ι ℂ) (hV : V.IsHermitian)
    (u v : EuclideanSpace ℂ ι) :
    transitionAmplitude V v u = conj (transitionAmplitude V u v) := by
  have hS : V.toEuclideanLin.IsSymmetric :=
    Matrix.isSymmetric_toEuclideanLin_iff.mpr hV
  unfold transitionAmplitude
  calc
    inner ℂ v (V.toEuclideanLin u) = conj (inner ℂ (V.toEuclideanLin u) v) :=
      (inner_conj_symm v (V.toEuclideanLin u)).symm
    _ = conj (inner ℂ u (V.toEuclideanLin v)) := congrArg conj (hS u v)

/-- The unnormalized Hermitian round trip is an absolute square. -/
theorem hermitian_round_trip_numerator (V : Matrix ι ι ℂ) (hV : V.IsHermitian)
    (u v : EuclideanSpace ℂ ι) :
    transitionAmplitude V u v * transitionAmplitude V v u =
      (‖transitionAmplitude V u v‖ ^ 2 : ℝ) := by
  calc
    transitionAmplitude V u v * transitionAmplitude V v u =
        transitionAmplitude V u v * conj (transitionAmplitude V u v) :=
      congrArg (transitionAmplitude V u v * ·) (transitionAmplitude_reverse V hV u v)
    _ = (‖transitionAmplitude V u v‖ ^ 2 : ℝ) := by
      simpa using RCLike.mul_conj (K := ℂ) (transitionAmplitude V u v)

/-- **Proposition 4 (Hermitian round trip), with the M1 repair.**
For a Hermitian generator with distinct real eigenvalues, a self-adjoint probe,
and distinct eigenbasis indices, the normalized round trip is the normalized
squared modulus and is nonnegative.  The first conjunct records that the real
denominator is strictly positive, rather than relying on division-by-zero
conventions in the proof assistant. -/
theorem hermitian_round_trip (H V : Matrix ι ι ℂ)
    (hH : H.IsHermitian) (hV : V.IsHermitian)
    (hdistinct : Function.Injective hH.eigenvalues)
    (m n : ι) (hmn : m ≠ n) :
    0 < (hH.eigenvalues m - hH.eigenvalues n) ^ 2 ∧
      (transitionAmplitude V (hH.eigenvectorBasis m) (hH.eigenvectorBasis n) *
        transitionAmplitude V (hH.eigenvectorBasis n) (hH.eigenvectorBasis m)) /
          ((hH.eigenvalues m : ℂ) - (hH.eigenvalues n : ℂ)) ^ 2 =
        (‖transitionAmplitude V (hH.eigenvectorBasis m) (hH.eigenvectorBasis n)‖ ^ 2 /
          (hH.eigenvalues m - hH.eigenvalues n) ^ 2 : ℝ) ∧
      0 ≤ ‖transitionAmplitude V (hH.eigenvectorBasis m) (hH.eigenvectorBasis n)‖ ^ 2 /
        (hH.eigenvalues m - hH.eigenvalues n) ^ 2 := by
  have hgap : hH.eigenvalues m - hH.eigenvalues n ≠ 0 :=
    sub_ne_zero.mpr (hdistinct.ne hmn)
  have hgap_pos : 0 < (hH.eigenvalues m - hH.eigenvalues n) ^ 2 :=
    sq_pos_of_ne_zero hgap
  refine ⟨hgap_pos, ?_, div_nonneg (sq_nonneg _) hgap_pos.le⟩
  rw [hermitian_round_trip_numerator V hV]
  push_cast
  rfl

end Gravity
