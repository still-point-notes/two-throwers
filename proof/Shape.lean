/- The shape of a question and its answer. CC0 1.0.
   0 is the start, Q the question, A the dart on the floor, D = Q + A the answer. -/
import Mathlib.Geometry.Euclidean.Angle.Unoriented.Basic
import Mathlib.LinearAlgebra.AffineSpace.Midpoint
import Mathlib.Tactic

open InnerProductGeometry RealInnerProductSpace
namespace Shape
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The fourth corner of the shape with sides 0 to Q and 0 to A. -/
def D (Q A : V) : V := Q + A

/-- The angle at the answer equals the angle at the start. -/
theorem angle_at_answer (Q A : V) : angle (Q - D Q A) (A - D Q A) = angle Q A := by
  have h1 : Q - D Q A = -A := by unfold D; abel
  have h2 : A - D Q A = -Q := by unfold D; abel
  rw [h1, h2, angle_neg_neg, angle_comm]

/-- The angle at the question is a straight angle less the angle at the start. -/
theorem angle_at_question (Q A : V) : angle (0 - Q) (D Q A - Q) = Real.pi - angle Q A := by
  rw [D, zero_sub, add_sub_cancel_left, angle_neg_left]

/-- The angle at the dart is the same as the angle at the question. -/
theorem angle_at_dart (Q A : V) : angle (0 - A) (D Q A - A) = Real.pi - angle Q A := by
  rw [D, zero_sub, add_sub_cancel_right, angle_neg_left, angle_comm]

/-- If the dart is on the floor, the answer is at the height of the question. -/
theorem same_height (z : V →ₗ[ℝ] ℝ) (Q A : V) (h : z A = 0) : z (D Q A) = z Q := by
  rw [D, map_add, h, add_zero]

/-- The shot halfway between question and dart, carried on as far again, lands on the answer. -/
theorem halfway (Q A : V) : (2 : ℝ) • midpoint ℝ Q A = D Q A := by
  rw [midpoint_eq_smul_add, smul_smul, mul_invOf_self, one_smul, D]

omit [InnerProductSpace ℝ V] in
/-- When the dart moves by s, the answer moves by exactly s. -/
theorem moves_together (Q A s : V) : D Q (A + s) = D Q A + s := (add_assoc Q A s).symm

private lemma norm_slide (A Q : V) (r : ℝ) :
    ‖Q + r • A‖ ^ 2 = ‖Q‖ ^ 2 + 2 * r * ⟪A, Q⟫ + r ^ 2 * ‖A‖ ^ 2 := by
  rw [norm_add_sq_real, real_inner_smul_right, real_inner_comm A Q, norm_smul, mul_pow,
    Real.norm_eq_abs, sq_abs]
  ring

private lemma slide {A Q : V} {s : ℝ} (hA : A ≠ 0) (hQ : ∀ r : ℝ, Q ≠ r • A)
    (h : angle A (Q + s • A) = angle A Q) : s = 0 := by
  have off (r : ℝ) : 0 < ‖Q + r • A‖ := norm_pos_iff.mpr fun e =>
    hQ (-r) (by rw [neg_smul]; exact eq_neg_of_add_eq_zero_left e)
  have hn : 0 < ‖A‖ := norm_pos_iff.mpr hA
  have hq : 0 < ‖Q‖ := by simpa using off 0
  have hw := off s
  have hw2 := norm_slide A Q s
  have hK : ⟪A, Q⟫ ^ 2 < ‖Q‖ ^ 2 * ‖A‖ ^ 2 := by
    have h1 := pow_pos (off (-(⟪A, Q⟫ / ‖A‖ ^ 2))) 2
    rw [norm_slide] at h1
    have h2 : ‖Q‖ ^ 2 + 2 * -(⟪A, Q⟫ / ‖A‖ ^ 2) * ⟪A, Q⟫ +
        (-(⟪A, Q⟫ / ‖A‖ ^ 2)) ^ 2 * ‖A‖ ^ 2 = ‖Q‖ ^ 2 - ⟪A, Q⟫ ^ 2 / ‖A‖ ^ 2 := by
      field_simp
      ring
    rw [h2, sub_pos, div_lt_iff₀ (pow_pos hn 2)] at h1
    exact h1
  have hc := congrArg Real.cos h
  rw [cos_angle, cos_angle, inner_add_right, real_inner_smul_right, real_inner_self_eq_norm_sq,
    div_eq_div_iff (mul_pos hn hw).ne' (mul_pos hn hq).ne'] at hc
  generalize ⟪A, Q⟫ = c at *
  generalize ‖A‖ = n at *
  generalize ‖Q‖ = q at *
  generalize ‖Q + s • A‖ = w at *
  have e : (c + s * n ^ 2) * q = c * w := mul_left_cancel₀ hn.ne' (by linarith)
  have p : s * (2 * c + s * n ^ 2) * (q ^ 2 * n ^ 2 - c ^ 2) = 0 := by
    linear_combination ((c + s * n ^ 2) * q + c * w) * e + c ^ 2 * hw2
  rcases mul_eq_zero.mp p with p | p
  · rcases mul_eq_zero.mp p with p | p
    · exact p
    · have h0 : c * (w + q) = 0 := by linear_combination q * p - e
      have hc0 : c = 0 := (mul_eq_zero.mp h0).resolve_right (by positivity)
      rw [hc0, mul_zero, zero_add] at p
      exact (mul_eq_zero.mp p).resolve_right (by positivity)
  · exact absurd p (sub_pos.mpr hK).ne'

/-- From the question, look along the direction of the dart. The only place ahead with the
    starting angle is the answer. (0, Q and A must not lie on one line.) -/
theorem only_answer {Q A : V} {t : ℝ} (hA : A ≠ 0) (hQ : ∀ r : ℝ, Q ≠ r • A) (ht : 0 < t)
    (h : angle (Q - (Q + t • A)) (A - (Q + t • A)) = angle Q A) : Q + t • A = D Q A := by
  have h1 : Q - (Q + t • A) = -(t • A) := by abel
  have h2 : A - (Q + t • A) = -(Q + (t - 1) • A) := by rw [sub_smul, one_smul]; abel
  rw [h1, h2, angle_neg_neg, angle_smul_left_of_pos _ _ ht, angle_comm Q A] at h
  have ht1 : t = 1 := sub_eq_zero.mp (slide hA hQ h)
  rw [ht1, one_smul, D]

#print axioms angle_at_answer
#print axioms angle_at_question
#print axioms angle_at_dart
#print axioms same_height
#print axioms halfway
#print axioms moves_together
#print axioms only_answer
end Shape
