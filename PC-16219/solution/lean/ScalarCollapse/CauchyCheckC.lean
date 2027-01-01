import ScalarCollapse.CauchyExamples

/-!
# Check: condition (C), literally

`AsympFlat w` is equivalent to condition (C) of `solution.md`, section 8, written literally and with a
genuine derivative along `Σ`; `α` and `β` are what they are called.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

/-- Condition (C) for one exponent `w`, written as in the text: `|X| ≤ K s^{-w}`; the derivative along
`Σ` is a genuine one (`HasDerivAt`), so there is no junk value of `deriv`. `α`, `β` written out. -/
def CondC (S : CauchyDev) (w : ℝ) : Prop := ∃ K s0 : ℝ, 0 < K ∧ 0 < s0 ∧ ∀ s, s0 ≤ s →
  S.lam (-s) s ∈ Icc (1 / K) K ∧ -S.nu (-s) s ∈ Icc (1 / K) K ∧
  |S.φ (-s) s| ≤ K * s ^ (-w) ∧
  |S.φ (-s) s + S.r (-s) s * S.φv (-s) s / S.lam (-s) s| ≤ K * s ^ (-w) ∧
  |S.φ (-s) s + S.r (-s) s * S.φu (-s) s / S.nu (-s) s| ≤ K * s ^ (-w) ∧
  ∃ a' : ℝ, HasDerivAt (fun t => S.φ (-t) t + S.r (-t) t * S.φv (-t) t / S.lam (-t) t) a' s ∧
    |a'| ≤ K * s ^ (-1 - w)

theorem asympFlat_iff_condC (S : CauchyDev) (w : ℝ) : S.AsympFlat w ↔ CondC S w := by
  have key : ∀ {s x K : ℝ}, 0 < s → ∀ w : ℝ, (s ^ w * x ≤ K ↔ x ≤ K * s ^ (-w)) := by
    intro s x K hs w
    rw [Real.rpow_neg hs.le, ← div_eq_mul_inv, le_div_iff₀ (Real.rpow_pos_of_pos hs w), mul_comm]
  -- the derivative exists wherever `λ ≠ 0`
  have hder : ∀ s, 0 < s → S.lam (-s) s ≠ 0 → DifferentiableAt ℝ (fun t => S.al (-t) t) s :=
    fun s hs hl => ((S.along S.φ_C1 hs).add (((S.along S.r_C1 hs).mul (S.along S.φv_C1 hs)).div
      (S.along S.lam_C1 hs) hl)).differentiableAt
  constructor
  · rintro ⟨K, s0, hK, hs0, h⟩
    refine ⟨K, s0, by linarith, by linarith, fun s hs => ?_⟩
    have hs1 : 0 < s := by linarith
    obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8⟩ := h s hs
    have hl : S.lam (-s) s ≠ 0 := by
      have h0 : 0 < 1 / K := by positivity
      exact (h0.trans_le h1).ne'
    refine ⟨⟨h1, h2⟩, ⟨h3, h4⟩, (key hs1 w).1 h5, (key hs1 w).1 h6, (key hs1 w).1 h7,
      deriv (fun t => S.al (-t) t) s, (hder s hs1 hl).hasDerivAt, ?_⟩
    have := (key hs1 (w + 1)).1 h8
    rwa [show -(w + 1) = -1 - w by ring] at this
  · rintro ⟨K, s0, hK, hs0, h⟩
    have hKm : K ≤ max K 1 := le_max_left _ _
    refine ⟨max K 1, max s0 1, le_max_right _ _, le_max_right _ _, fun s hs => ?_⟩
    have hs2 : s0 ≤ s := (le_max_left _ _).trans hs
    have hs1 : 0 < s := by linarith
    obtain ⟨h1, h2, h3, h4, h5, a', h6, h7⟩ := h s hs2
    have hinv : 1 / max K 1 ≤ 1 / K := one_div_le_one_div_of_le hK hKm
    refine ⟨hinv.trans h1.1, h1.2.trans hKm, hinv.trans h2.1, h2.2.trans hKm,
      ((key hs1 w).2 h3).trans hKm, ((key hs1 w).2 h4).trans hKm, ((key hs1 w).2 h5).trans hKm, ?_⟩
    have e : deriv (fun t => S.al (-t) t) s = a' := HasDerivAt.deriv h6
    rw [e]
    refine ((key hs1 (w + 1)).2 ?_).trans hKm
    rwa [show -(w + 1) = -1 - w by ring]

/-- `α` and `β` are what they are called, at every point of the open part of the domain:
`α = ∂_v(rφ)/∂_v r`, `β = ∂_u(rφ)/∂_u r`, with Mathlib's `deriv`. -/
theorem al_be_meaning (S : CauchyDev) {u v : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) :
    (S.lam u v ≠ 0 → S.al u v = deriv (fun y => S.r u y * S.φ u y) v / deriv (fun y => S.r u y) v) ∧
    (S.nu u v ≠ 0 → S.be u v = deriv (fun x => S.r x v * S.φ x v) u / deriv (fun x => S.r x v) u) := by
  have r1 := S.r_C1.deriv_v u v h h0 huv
  have r2 := S.r_C1.deriv_u u v h h0 huv
  have p1 := S.φ_C1.deriv_v u v h h0 huv
  have p2 := S.φ_C1.deriv_u u v h h0 huv
  constructor
  · intro hl
    have e : deriv (fun y => S.r u y * S.φ u y) v = S.lam u v * S.φ u v + S.r u v * S.φv u v :=
      (r1.mul p1).deriv
    rw [e, r1.deriv]; unfold CauchyDev.al; field_simp
  · intro hl
    have e : deriv (fun x => S.r x v * S.φ x v) u = S.nu u v * S.φ u v + S.r u v * S.φu u v :=
      (r2.mul p2).deriv
    rw [e, r2.deriv]; unfold CauchyDev.be; field_simp

end ScalarCollapse.CauchyCheck
