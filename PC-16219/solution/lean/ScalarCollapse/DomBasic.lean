import ScalarCollapse.Dom

/-!
# Solutions on a domain: compactness, and bounds of `θ` and `μ` by `Z` or by `∂_r α`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DSol

/-- The sets `{a ≤ u ≤ b, u ≤ v ≤ V}` are compact. -/
lemma isCompact_tri (a b V : ℝ) :
    IsCompact {q : ℝ × ℝ | a ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ V} := by
  have h1 : IsCompact ((Icc a b ×ˢ Icc a V) ∩ {q : ℝ × ℝ | q.1 ≤ q.2}) :=
    (isCompact_Icc.prod isCompact_Icc).inter_right (isClosed_le continuous_fst continuous_snd)
  convert h1 using 1
  ext q
  simp only [mem_ofPred_eq, mem_inter_iff, mem_prod, mem_Icc]
  constructor
  · rintro ⟨a1, a2, a3, a4⟩
    exact ⟨⟨⟨a1, a2⟩, ⟨a1.trans a3, a4⟩⟩, a3⟩
  · rintro ⟨⟨⟨a1, a2⟩, ⟨a3, a4⟩⟩, a5⟩
    exact ⟨a1, a2, a5, a4⟩

variable (S : DSol) {u v u0 v0 : ℝ}

/-- The past of a point of the domain. -/
lemma tri_sub (h : (u0, v0) ∈ S.D) :
    {q : ℝ × ℝ | 1 ≤ q.1 ∧ q.1 ≤ u0 ∧ q.1 ≤ q.2 ∧ q.2 ≤ v0} ⊆ S.D := fun q hq =>
  S.D_past u0 v0 q.1 q.2 h hq.1 hq.2.1 hq.2.2.1 hq.2.2.2

variable {S} in
/-- A continuous function is bounded on the past of a point of the domain. -/
lemma bdd_past {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (u0, v0) ∈ S.D) :
    ∃ C, 0 ≤ C ∧ ∀ u v, 1 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 → |F u v| ≤ C := by
  obtain ⟨C, hC⟩ := (isCompact_tri 1 u0 v0).exists_bound_of_continuousOn
    (f := fun q : ℝ × ℝ => F q.1 q.2) (hF.mono (S.tri_sub h))
  exact ⟨max C 0, le_max_right _ _, fun u v h1 h2 h3 h4 =>
    (hC (u, v) ⟨h1, h2, h3, h4⟩).trans (le_max_left _ _)⟩

lemma Z_eq (h : (u, v) ∈ S.D) : |S.r u v * S.da u v| = S.Z u v := by
  rw [abs_mul, abs_of_nonneg (S.r_nonneg h)]
  rfl

/-- If `Z ≤ δ` between the centre and `v`, then `|θ| ≤ δ` at `v`. -/
lemma th_le_of_Z {δ : ℝ} (h : (u, v) ∈ S.D) (huv : u < v)
    (hZ : ∀ y, u < y → y ≤ v → S.Z u y ≤ δ) : |S.th u v| ≤ δ := by
  have hr := S.r_pos h huv
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r u y * S.th u y)
    (F' := fun y => S.lam u y * (S.r u y * S.da u y))
    (G := fun y => δ * S.r u y) (G' := fun y => δ * S.lam u y) huv.le
    ((contOn_v S.cont_r h).mul (contOn_v S.cont_th h))
    (continuousOn_const.mul (contOn_v S.cont_r h))
    (fun y hy => S.rth_v (S.mem_v h hy.1.le hy.2.le) hy.1)
    (fun y hy => (S.r_v u y (S.mem_v h hy.1.le hy.2.le) hy.1).const_mul δ)
    (fun y hy => by
      have h0 := S.mem_v h hy.1.le hy.2.le
      have hlam := S.lam_pos u y h0
      rw [abs_mul, abs_of_pos hlam, S.Z_eq h0, mul_comm δ]
      exact mul_le_mul_of_nonneg_left (hZ y hy.1 hy.2.le) hlam.le)
  simp only [S.r_diag u (S.mem_diag h), zero_mul, mul_zero, sub_zero] at h1
  rw [abs_mul, abs_of_pos hr, mul_comm δ] at h1
  exact le_of_mul_le_mul_left h1 hr

/-- If `|∂_r α| ≤ X` between the centre and `v`, then `|θ| ≤ X r/2` at `v`. -/
lemma th_le_of_da {X : ℝ} (h : (u, v) ∈ S.D) (huv : u < v)
    (hX : ∀ y, u < y → y ≤ v → |S.da u y| ≤ X) : |S.th u v| ≤ X / 2 * S.r u v := by
  have hr := S.r_pos h huv
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r u y * S.th u y)
    (F' := fun y => S.lam u y * (S.r u y * S.da u y))
    (G := fun y => X / 2 * (S.r u y * S.r u y))
    (G' := fun y => X / 2 * (S.lam u y * S.r u y + S.r u y * S.lam u y)) huv.le
    ((contOn_v S.cont_r h).mul (contOn_v S.cont_th h))
    (continuousOn_const.mul ((contOn_v S.cont_r h).mul (contOn_v S.cont_r h)))
    (fun y hy => S.rth_v (S.mem_v h hy.1.le hy.2.le) hy.1)
    (fun y hy => ((S.r_v u y (S.mem_v h hy.1.le hy.2.le) hy.1).mul
      (S.r_v u y (S.mem_v h hy.1.le hy.2.le) hy.1)).const_mul _)
    (fun y hy => by
      have h0 := S.mem_v h hy.1.le hy.2.le
      have hlam := S.lam_pos u y h0
      have hry := S.r_nonneg h0
      rw [abs_mul, abs_of_pos hlam, abs_mul, abs_of_nonneg hry]
      have h2 : S.lam u y * (S.r u y * |S.da u y|) ≤ S.lam u y * (S.r u y * X) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left (hX y hy.1 hy.2.le) hry) hlam.le
      linarith)
  simp only [S.r_diag u (S.mem_diag h), zero_mul, mul_zero, sub_zero] at h1
  rw [abs_mul, abs_of_pos hr] at h1
  have h2 : S.r u v * |S.th u v| ≤ S.r u v * (X / 2 * S.r u v) := by linarith
  exact le_of_mul_le_mul_left h2 hr

/-- If `|θ| ≤ δ` between the centre and `v`, then `μ ≤ δ²` at `v`. -/
lemma mu_le_of_th {δ : ℝ} (h : (u, v) ∈ S.D) (huv : u < v)
    (hth : ∀ y, u < y → y ≤ v → |S.th u y| ≤ δ) : S.mu u v ≤ δ ^ 2 := by
  have hr := S.r_pos h huv
  have h1 := le_of_deriv_nonneg (F := fun y => δ ^ 2 * S.r u y - 2 * S.m u y)
    (F' := fun y => δ ^ 2 * S.lam u y -
      2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)) huv.le
    ((continuousOn_const.mul (contOn_v S.cont_r h)).sub
      (continuousOn_const.mul (contOn_v S.cont_m h)))
    (fun y hy => ((S.r_v u y (S.mem_v h hy.1.le hy.2.le) hy.1).const_mul _).sub
      ((S.m_v u y (S.mem_v h hy.1.le hy.2.le) hy.1).const_mul 2))
    (fun y hy => by
      have h0 := S.mem_v h hy.1.le hy.2.le
      have hlam := S.lam_pos u y h0
      have hf1 := S.f_le_one h0 hy.1
      have hf0 := S.f_pos' h0 hy.1
      have h2 : S.th u y ^ 2 ≤ δ ^ 2 := by
        have := pow_le_pow_left₀ (abs_nonneg _) (hth y hy.1 hy.2.le) 2
        rwa [sq_abs] at this
      have h3 : S.f u y * S.th u y ^ 2 ≤ δ ^ 2 := by
        calc S.f u y * S.th u y ^ 2 ≤ 1 * S.th u y ^ 2 :=
              mul_le_mul_of_nonneg_right hf1 (sq_nonneg _)
          _ ≤ δ ^ 2 := by rwa [one_mul]
      have h4 : δ ^ 2 * S.lam u y -
          2 * (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) =
          S.lam u y * (δ ^ 2 - S.f u y * S.th u y ^ 2) := by
        unfold f
        ring
      rw [h4]
      exact mul_nonneg hlam.le (by linarith))
  simp only [S.r_diag u (S.mem_diag h), S.m_diag u (S.mem_diag h), mul_zero, sub_zero] at h1
  unfold mu
  rw [div_le_iff₀ hr]
  linarith

/-- If `|∂_r α| ≤ X` between the centre and `v`, then `μ ≤ (X r/2)²` at `v`. -/
lemma mu_le_of_da {X : ℝ} (h : (u, v) ∈ S.D) (huv : u < v)
    (hX : ∀ y, u < y → y ≤ v → |S.da u y| ≤ X) : S.mu u v ≤ (X / 2 * S.r u v) ^ 2 := by
  have hX0 : 0 ≤ X := (abs_nonneg _).trans (hX v huv le_rfl)
  refine S.mu_le_of_th h huv (fun y hy1 hy2 => ?_)
  have h0 := S.mem_v h hy1.le hy2
  refine (S.th_le_of_da h0 hy1 (fun z hz1 hz2 => hX z hz1 (hz2.trans hy2))).trans ?_
  exact mul_le_mul_of_nonneg_left (S.r_le_v h hy1.le hy2) (by linarith)

end DSol
end ScalarCollapse
