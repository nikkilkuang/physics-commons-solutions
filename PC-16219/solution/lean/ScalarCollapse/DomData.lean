import ScalarCollapse.DomBasic
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

/-!
# Bounds of the data that depend only on the order `ω` and the constant `I`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace DomData

variable (S : DSol)

/-- `r = (v-1)/2` on the initial cone. -/
lemma r_one (h : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {v : ℝ} (hv : 1 ≤ v) :
    S.r 1 v = (v - 1) / 2 := by
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r 1 y - (y - 1) / 2)
    (F' := fun y => S.lam 1 y - 1 / 2) (G := fun _ => 0) (G' := fun _ => 0) hv
    ((DSol.contOn_v S.cont_r (S.D_init v hv)).sub (by fun_prop)) continuousOn_const
    (fun y hy => (S.r_v 1 y (S.D_init y hy.1.le) hy.1).sub
      (((hasDerivAt_id y).sub_const 1).div_const 2))
    (fun y _ => hasDerivAt_const y 0) (fun y hy => by rw [h y hy.1.le]; simp)
  simp only [S.r_diag 1 (S.D_init 1 le_rfl), sub_self, zero_div, sub_zero] at h1
  have h2 := abs_nonpos_iff.1 h1
  linarith

lemma one_add_r_pos {v : ℝ} (hv : 1 ≤ v) : 0 < 1 + S.r 1 v := by
  linarith [S.r_nonneg (S.D_init v hv)]

/-- The derivative of a power of `1 + r` along the initial cone. -/
lemma pow_v (c : ℝ) {v : ℝ} (hv : 1 < v) : HasDerivAt (fun y => (1 + S.r 1 y) ^ c)
    (S.lam 1 v * c * (1 + S.r 1 v) ^ (c - 1)) v :=
  ((S.r_v 1 v (S.D_init v hv.le) hv).const_add 1).rpow_const
    (Or.inl (one_add_r_pos S hv.le).ne')

lemma contOn_pow (c : ℝ) {v : ℝ} (hv : 1 ≤ v) :
    ContinuousOn (fun y => (1 + S.r 1 y) ^ c) (Icc 1 v) :=
  (continuousOn_const.add (DSol.contOn_v S.cont_r (S.D_init v hv))).rpow_const
    (fun _ hy => Or.inl (one_add_r_pos S hy.1).ne')

/-- `r |∂_r α| ≤ K (1+r)^(-w)` on the initial cone. -/
lemma rda_le {w K : ℝ} (h : ∀ v, 1 < v → |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(w + 1))) {v : ℝ}
    (hv : 1 < v) : |S.r 1 v * S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-w) := by
  have h0 := S.r_nonneg (S.D_init v hv.le)
  have hp := one_add_r_pos S hv.le
  have e : (1 + S.r 1 v) ^ (-w) = (1 + S.r 1 v) * (1 + S.r 1 v) ^ (-(w + 1)) := by
    have : -w = 1 + -(w + 1) := by ring
    rw [this, Real.rpow_add hp, Real.rpow_one]
  rw [abs_mul, abs_of_nonneg h0, e]
  calc S.r 1 v * |S.da 1 v| ≤ (1 + S.r 1 v) * (K * (1 + S.r 1 v) ^ (-(w + 1))) :=
        mul_le_mul (by linarith) (h v hv) (abs_nonneg _) hp.le
    _ = K * ((1 + S.r 1 v) * (1 + S.r 1 v) ^ (-(w + 1))) := by ring

/-- `|r θ| ≤ C1 (1+r)^(1-w)` on the initial cone, with `C1 = K/(1-w)`. -/
lemma rth_le {w K C1 : ℝ} (hC1K : C1 * (1 - w) = K)
    (h : ∀ v, 1 < v → |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(w + 1))) (hC1 : 0 ≤ C1) {v : ℝ}
    (hv : 1 ≤ v) : |S.r 1 v * S.th 1 v| ≤ C1 * (1 + S.r 1 v) ^ (1 - w) := by
  have h1 := abs_sub_le_of_deriv_le (F := fun y => S.r 1 y * S.th 1 y)
    (F' := fun y => S.lam 1 y * (S.r 1 y * S.da 1 y))
    (G := fun y => C1 * (1 + S.r 1 y) ^ (1 - w))
    (G' := fun y => C1 * (S.lam 1 y * (1 - w) * (1 + S.r 1 y) ^ (1 - w - 1))) hv
    ((DSol.contOn_v S.cont_r (S.D_init v hv)).mul (DSol.contOn_v S.cont_th (S.D_init v hv)))
    (continuousOn_const.mul (contOn_pow S _ hv))
    (fun y hy => S.rth_v (S.D_init y hy.1.le) hy.1)
    (fun y hy => (pow_v S _ hy.1).const_mul C1)
    (fun y hy => by
      have hl := S.lam_pos 1 y (S.D_init y hy.1.le)
      rw [abs_mul, abs_of_pos hl]
      calc S.lam 1 y * |S.r 1 y * S.da 1 y|
          ≤ S.lam 1 y * (K * (1 + S.r 1 y) ^ (-w)) :=
            mul_le_mul_of_nonneg_left (rda_le S h hy.1) hl.le
        _ = C1 * (S.lam 1 y * (1 - w) * (1 + S.r 1 y) ^ (1 - w - 1)) := by
            rw [show 1 - w - 1 = -w by ring, ← hC1K]; ring)
  simp only [S.r_diag 1 (S.D_init 1 le_rfl), zero_mul, sub_zero, add_zero, Real.one_rpow,
    mul_one] at h1
  linarith

/-- `θ² ≤ 4 C1² (1+r)^(-2w)` on the part `{r ≥ 1}` of the initial cone. -/
lemma th_sq_far {w K C1 : ℝ} (hC1K : C1 * (1 - w) = K)
    (h : ∀ v, 1 < v → |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(w + 1))) (hC1 : 0 ≤ C1) {v : ℝ}
    (hv : 1 < v) (hr1 : 1 ≤ S.r 1 v) :
    S.th 1 v ^ 2 ≤ 4 * C1 ^ 2 * (1 + S.r 1 v) ^ (-(2 * w)) := by
  have hp := one_add_r_pos S hv.le
  have hX := rth_le S hC1K h hC1 hv.le
  obtain ⟨R, hR⟩ : ∃ R, R = 1 + S.r 1 v := ⟨_, rfl⟩
  rw [← hR] at hp hX ⊢
  have e1 : (S.r 1 v * S.th 1 v) ^ 2 ≤ (C1 * R ^ (1 - w)) ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) hX 2
  have e2 : (C1 * R ^ (1 - w)) ^ 2 = C1 ^ 2 * R ^ 2 * R ^ (-(2 * w)) := by
    have : (R ^ (1 - w)) ^ 2 = R ^ 2 * R ^ (-(2 * w)) := by
      rw [← Real.rpow_natCast (R ^ (1 - w)) 2, ← Real.rpow_mul hp.le,
        ← Real.rpow_natCast R 2, ← Real.rpow_add hp]
      congr 1
      push_cast
      ring
    rw [mul_pow, this]
    ring
  have e3 : R ^ 2 ≤ 4 * S.r 1 v ^ 2 := by
    have : R ≤ 2 * S.r 1 v := by linarith
    calc R ^ 2 ≤ (2 * S.r 1 v) ^ 2 := pow_le_pow_left₀ hp.le this 2
      _ = 4 * S.r 1 v ^ 2 := by ring
  have hRw : 0 ≤ R ^ (-(2 * w)) := Real.rpow_nonneg hp.le _
  have e4 : S.r 1 v ^ 2 * S.th 1 v ^ 2 ≤ S.r 1 v ^ 2 * (4 * C1 ^ 2 * R ^ (-(2 * w))) := by
    calc S.r 1 v ^ 2 * S.th 1 v ^ 2 = (S.r 1 v * S.th 1 v) ^ 2 := by ring
      _ ≤ C1 ^ 2 * R ^ 2 * R ^ (-(2 * w)) := by rw [← e2]; exact e1
      _ ≤ C1 ^ 2 * (4 * S.r 1 v ^ 2) * R ^ (-(2 * w)) := by gcongr
      _ = S.r 1 v ^ 2 * (4 * C1 ^ 2 * R ^ (-(2 * w))) := by ring
  exact le_of_mul_le_mul_left e4 (by positivity)

/-- `θ² ≤ K² (1+r)^(-2w)` on the part `{r ≤ 1}` of the initial cone. -/
lemma th_sq_near {w K : ℝ} (hK : 0 ≤ K) (hw0 : 0 ≤ w) (hw1 : w ≤ 1)
    (h : ∀ v, 1 < v → |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(w + 1))) {v : ℝ}
    (hv : 1 < v) (hr1 : S.r 1 v ≤ 1) :
    S.th 1 v ^ 2 ≤ K ^ 2 * (1 + S.r 1 v) ^ (-(2 * w)) := by
  have h0 := S.D_init v hv.le
  have hp := one_add_r_pos S hv.le
  have h1 : |S.th 1 v| ≤ K / 2 * S.r 1 v := S.th_le_of_da h0 hv fun y hy1 _ => by
    have hy := S.r_nonneg (S.D_init y hy1.le)
    have h2 : (1 + S.r 1 y) ^ (-(w + 1)) ≤ 1 :=
      Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith)
    calc |S.da 1 y| ≤ K * (1 + S.r 1 y) ^ (-(w + 1)) := h y hy1
      _ ≤ K * 1 := mul_le_mul_of_nonneg_left h2 hK
      _ = K := mul_one K
  have h2 : |S.th 1 v| ≤ K / 2 :=
    h1.trans (mul_le_of_le_one_right (by linarith) hr1)
  have h3 : S.th 1 v ^ 2 ≤ (K / 2) ^ 2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg _) h2 2
  -- `(1+r)^(-2w) ≥ 2^(-2) = 1/4`
  have h4 : 1 / 4 ≤ (1 + S.r 1 v) ^ (-(2 * w)) := by
    have e1 : (2 : ℝ) ^ (-2 : ℝ) = 1 / 4 := by
      rw [Real.rpow_neg (by norm_num), Real.rpow_two]
      norm_num
    calc (1 : ℝ) / 4 = (2 : ℝ) ^ (-2 : ℝ) := e1.symm
      _ ≤ (2 : ℝ) ^ (-(2 * w)) :=
        Real.rpow_le_rpow_of_exponent_le (by norm_num) (by linarith)
      _ ≤ (1 + S.r 1 v) ^ (-(2 * w)) :=
        Real.rpow_le_rpow_of_nonpos hp (by linarith) (by linarith)
  calc S.th 1 v ^ 2 ≤ (K / 2) ^ 2 := h3
    _ = K ^ 2 * (1 / 4) := by ring
    _ ≤ K ^ 2 * (1 + S.r 1 v) ^ (-(2 * w)) := mul_le_mul_of_nonneg_left h4 (sq_nonneg _)

/-- If `θ² ≤ C (1+r)^(-2w)` on the initial cone, `w > 1/2`, then the mass on this cone is at most
`C2 = C/(2(2w-1))`. -/
lemma m_one_le {w C C2 : ℝ} (hC2 : 0 ≤ C2) (hC2K : C2 * (2 * w - 1) = C / 2)
    (h : ∀ v, 1 < v → S.th 1 v ^ 2 ≤ C * (1 + S.r 1 v) ^ (-(2 * w))) {v : ℝ} (hv : 1 ≤ v) :
    S.m 1 v ≤ C2 := by
  have h1 := le_of_deriv_nonpos (F := fun y => S.m 1 y + C2 * (1 + S.r 1 y) ^ (1 - 2 * w))
    (F' := fun y => 1 / 2 * fOf (S.r 1 y) (S.m 1 y) * S.lam 1 y * S.th 1 y ^ 2 +
      C2 * (S.lam 1 y * (1 - 2 * w) * (1 + S.r 1 y) ^ (1 - 2 * w - 1))) hv
    ((DSol.contOn_v S.cont_m (S.D_init v hv)).add (continuousOn_const.mul (contOn_pow S _ hv)))
    (fun y hy => (S.m_v 1 y (S.D_init y hy.1.le) hy.1).add ((pow_v S _ hy.1).const_mul C2))
    (fun y hy => by
      have h0 := S.D_init y hy.1.le
      have hl := S.lam_pos 1 y h0
      have hf0 : 0 < fOf (S.r 1 y) (S.m 1 y) := S.f_pos' h0 hy.1
      have hf1 : fOf (S.r 1 y) (S.m 1 y) ≤ 1 := S.f_le_one h0 hy.1
      have e1 : 1 / 2 * fOf (S.r 1 y) (S.m 1 y) * S.lam 1 y * S.th 1 y ^ 2 ≤
          1 / 2 * 1 * S.lam 1 y * (C * (1 + S.r 1 y) ^ (-(2 * w))) := by
        have := h y hy.1
        gcongr
      have e2 : C2 * (S.lam 1 y * (1 - 2 * w) * (1 + S.r 1 y) ^ (1 - 2 * w - 1)) =
          -(1 / 2 * 1 * S.lam 1 y * (C * (1 + S.r 1 y) ^ (-(2 * w)))) := by
        rw [show 1 - 2 * w - 1 = -(2 * w) by ring]
        linear_combination (-(S.lam 1 y * (1 + S.r 1 y) ^ (-(2 * w)))) * hC2K
      linarith)
  simp only [S.r_diag 1 (S.D_init 1 le_rfl), S.m_diag 1 (S.D_init 1 le_rfl), add_zero, zero_add,
    Real.one_rpow, mul_one] at h1
  have h2 : 0 ≤ C2 * (1 + S.r 1 v) ^ (1 - 2 * w) :=
    mul_nonneg hC2 (Real.rpow_nonneg (one_add_r_pos S hv).le _)
  linarith

end DomData

/-- If `∂_v r = 1/2` and `|∂_r α| ≤ K (1+r)^{-(ω+1)}` on the initial cone, `ω > 1/2`, then the mass
is bounded and `Z ≤ r^{-p}` for large `r` on this cone, with constants that depend only on `ω`
and `K`. -/
theorem DSol.data_uniform {ω K : ℝ} (hω : 1 / 2 < ω) : ∃ M p R1 : ℝ, 1 ≤ M ∧ 1 / 2 < p ∧
    p ≤ 7 / 8 ∧ ∀ S : DSol, (∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) →
      (∀ v, 1 < v → |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(ω + 1))) →
      S.MassBdd M ∧ (∀ v, 1 ≤ v → S.r 1 v = (v - 1) / 2) ∧
        ∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p) := by
  -- the constants, chosen before the solution
  obtain ⟨K', hK0, hKK⟩ : ∃ K', 0 ≤ K' ∧ K ≤ K' := ⟨max K 0, le_max_right _ _, le_max_left _ _⟩
  obtain ⟨w, hw0, hw1, hwω⟩ : ∃ w, 1 / 2 < w ∧ w ≤ 15 / 16 ∧ w ≤ ω :=
    ⟨min ω (15 / 16), lt_min hω (by norm_num), min_le_right _ _, min_le_left _ _⟩
  obtain ⟨p, hp1, hp2, hp3⟩ : ∃ p, 1 / 2 < p ∧ p < w ∧ p ≤ 7 / 8 :=
    ⟨(w + 1 / 2) / 2, by linarith, by linarith, by linarith⟩
  have hw2 : 0 < 1 - w := by linarith
  have hw3 : 0 < 2 * w - 1 := by linarith
  obtain ⟨C1, hC1, hC1K⟩ : ∃ C1, 0 ≤ C1 ∧ C1 * (1 - w) = K' :=
    ⟨K' / (1 - w), div_nonneg hK0 hw2.le, div_mul_cancel₀ K' hw2.ne'⟩
  obtain ⟨C2, hC2, hC2K⟩ : ∃ C2, 0 ≤ C2 ∧ C2 * (2 * w - 1) = (4 * C1 ^ 2 + K' ^ 2) / 2 :=
    ⟨(4 * C1 ^ 2 + K' ^ 2) / 2 / (2 * w - 1), div_nonneg (by positivity) hw3.le,
      div_mul_cancel₀ _ hw3.ne'⟩
  have ht : Tendsto (fun x : ℝ => K' * x ^ (-(w - p))) atTop (𝓝 (K' * 0)) :=
    (tendsto_rpow_neg_atTop (by linarith)).const_mul _
  rw [mul_zero] at ht
  obtain ⟨R1, hR1⟩ := eventually_atTop.1 (ht.eventually (gt_mem_nhds one_pos))
  refine ⟨max C2 1, p, max R1 1, le_max_right _ _, hp1, hp3, fun S hl hda => ?_⟩
  -- the decay with the exponent `w ≤ ω`
  have hda' : ∀ v, 1 < v → |S.da 1 v| ≤ K' * (1 + S.r 1 v) ^ (-(w + 1)) := fun v hv => by
    have hr := S.r_nonneg (S.D_init v hv.le)
    calc |S.da 1 v| ≤ K * (1 + S.r 1 v) ^ (-(ω + 1)) := hda v hv
      _ ≤ K' * (1 + S.r 1 v) ^ (-(ω + 1)) :=
        mul_le_mul_of_nonneg_right hKK (Real.rpow_nonneg (by linarith) _)
      _ ≤ K' * (1 + S.r 1 v) ^ (-(w + 1)) :=
        mul_le_mul_of_nonneg_left
          (Real.rpow_le_rpow_of_exponent_le (by linarith) (by linarith)) hK0
  have hth : ∀ v, 1 < v →
      S.th 1 v ^ 2 ≤ (4 * C1 ^ 2 + K' ^ 2) * (1 + S.r 1 v) ^ (-(2 * w)) := fun v hv => by
    have h0 : 0 ≤ (1 + S.r 1 v) ^ (-(2 * w)) :=
      Real.rpow_nonneg (DomData.one_add_r_pos S hv.le).le _
    have h1 : 0 ≤ 4 * C1 ^ 2 * (1 + S.r 1 v) ^ (-(2 * w)) := by positivity
    have h2 : 0 ≤ K' ^ 2 * (1 + S.r 1 v) ^ (-(2 * w)) := by positivity
    rw [add_mul]
    rcases le_total 1 (S.r 1 v) with hr | hr
    · linarith [DomData.th_sq_far S hC1K hda' hC1 hv hr]
    · linarith [DomData.th_sq_near S hK0 (by linarith) (by linarith) hda' hv hr]
  refine ⟨fun u v h => ?_, fun v hv => DomData.r_one S hl hv, fun v hv hR => ?_⟩
  · have hu := S.one_le h
    exact ((S.m_anti_u h le_rfl hu).trans
      (DomData.m_one_le S hC2 hC2K hth (hu.trans (S.le_of_mem h)))).trans (le_max_left _ _)
  · have hrR : R1 ≤ S.r 1 v := (le_max_left _ _).trans hR
    have hr1 : 0 < S.r 1 v := lt_of_lt_of_le one_pos ((le_max_right _ _).trans hR)
    have hv1 : 1 < v := S.lt_of_r_pos (S.D_init v hv) hr1
    rw [← S.Z_eq (S.D_init v hv)]
    calc |S.r 1 v * S.da 1 v| ≤ K' * (1 + S.r 1 v) ^ (-w) := DomData.rda_le S hda' hv1
      _ ≤ K' * S.r 1 v ^ (-w) :=
        mul_le_mul_of_nonneg_left
          (Real.rpow_le_rpow_of_nonpos hr1 (by linarith) (by linarith)) hK0
      _ = K' * S.r 1 v ^ (-(w - p)) * S.r 1 v ^ (-p) := by
          have : S.r 1 v ^ (-w) = S.r 1 v ^ (-(w - p)) * S.r 1 v ^ (-p) := by
            rw [← Real.rpow_add hr1]
            congr 1
            ring
          rw [this]
          ring
      _ ≤ 1 * S.r 1 v ^ (-p) :=
          mul_le_mul_of_nonneg_right (hR1 _ hrR).le (Real.rpow_nonneg hr1.le _)
      _ = S.r 1 v ^ (-p) := one_mul _

end ScalarCollapse
