import ScalarCollapse.DecayAux3

/-!
# Tools for `Decay.lean`, part 4: `∂_r α` on the centre and `∂_r β`

Exact integrating factors are used: `λ² ∂_r α` along the ingoing rays and `ν² ∂_r β` along the
cones have derivatives without a linear term.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DecayAux

variable {S : Sol} {p us B : ℝ} {L : ℝ → ℝ}

/-! ### Exact integrating factors -/

/-- `λ² ∂_r α` along an ingoing ray. -/
lemma lamsq_da_u (S : Sol) {u v : ℝ} (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.lam x v ^ 2 * S.da x v)
      (S.lam u v ^ 2 * (-S.nu u v) *
        (S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2))) u := by
  refine (((S.lam_u u v hu huv).pow 2).mul (S.da_u u v hu huv)).congr_deriv ?_
  unfold Sol.mu Sol.f
  simp only [Pi.pow_apply]
  push_cast
  ring

/-- `ν² ∂_r β` along a cone. -/
lemma nusq_db_v (S : Sol) {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    HasDerivAt (fun y => S.nu u y ^ 2 * S.db u y)
      (-(S.nu u v ^ 2 * S.lam u v *
        (S.ze u v * (S.ze u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)))) v := by
  refine (((S.nu_v u v hu huv).pow 2).mul (S.db_v u v hu huv)).congr_deriv ?_
  unfold Sol.mu Sol.f
  simp only [Pi.pow_apply]
  push_cast
  ring

namespace Setup

/-! ### The cubic source terms -/

lemma src_abs (H : Setup S p us B L) {u v X W : ℝ} (hu : us ≤ u) (huv : u < v) (hW : |X| ≤ W) :
    |X * (X ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      2 * (W * (W ^ 2 + 3 * S.mu u v)) / S.r u v ^ 2 := by
  have hu1 := H.one_le_u hu
  have hr := S.r_pos hu1 huv
  have hf := H.f_ge u v hu huv
  have hf0 : 0 < S.f u v := by linarith
  have hm := S.mu_nonneg hu1 huv.le
  have hW0 := (abs_nonneg X).trans hW
  have e1 : X ^ 2 ≤ W ^ 2 := by rw [← sq_abs]; exact pow_le_pow_left₀ (abs_nonneg _) hW 2
  have e2 : |X ^ 2 - 3 * S.mu u v| ≤ W ^ 2 + 3 * S.mu u v := by
    rw [abs_le]; constructor <;> nlinarith [sq_nonneg X, sq_nonneg W]
  have e3 : |X| * |X ^ 2 - 3 * S.mu u v| ≤ W * (W ^ 2 + 3 * S.mu u v) :=
    mul_le_mul hW e2 (abs_nonneg _) hW0
  have e4 : 0 ≤ W * (W ^ 2 + 3 * S.mu u v) := by positivity
  rw [abs_div, abs_mul, abs_of_pos (by positivity : 0 < S.f u v * S.r u v ^ 2)]
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have e5 : 0 < S.r u v ^ 2 := by positivity
  have e6 : W * (W ^ 2 + 3 * S.mu u v) ≤ 2 * (W * (W ^ 2 + 3 * S.mu u v)) * S.f u v := by
    nlinarith
  calc |X| * |X ^ 2 - 3 * S.mu u v| * S.r u v ^ 2
      ≤ (2 * (W * (W ^ 2 + 3 * S.mu u v)) * S.f u v) * S.r u v ^ 2 :=
        mul_le_mul_of_nonneg_right (e3.trans e6) e5.le
    _ = _ := by ring

/-- Region I (and everywhere). -/
lemma src_I (H : Setup S p us B L) {K : ℝ} (hK : 0 ≤ K) {u v X : ℝ} (hu : us ≤ u) (huv : u < v)
    (hX : |X| ≤ K * S.r u v ^ (3 / 4 : ℝ) * L u ^ (-(3 / 4 + p))) :
    |X * (X ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      2 * (K * (K ^ 2 + 6 * B ^ 2)) * S.r u v ^ (1 / 4 : ℝ) * L u ^ (-(9 / 4 + 3 * p)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  refine (H.src_abs hu huv hX).trans ?_
  have h1 := H.mu1 hu huv
  set R := S.r u v ^ (3 / 4 : ℝ) with hR
  set A := L u ^ (-(3 / 4 + p)) with hA
  have hR0 : 0 ≤ R := Real.rpow_nonneg hr.le _
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  have e1 : S.r u v ^ (3 / 2 : ℝ) = R ^ 2 := by rw [hR, rpow_sq hr.le]; norm_num
  have e2 : L u ^ (-(3 / 2 + 2 * p)) = A ^ 2 := by rw [hA, rpow_sq hL.le]; congr 1; ring
  rw [e1, e2] at h1
  have e3 : L u ^ (-(9 / 4 + 3 * p)) = A ^ 3 := by
    rw [hA, ← Real.rpow_natCast, ← Real.rpow_mul hL.le]; congr 1; push_cast; ring
  have e4 : R ^ 3 = S.r u v ^ (1 / 4 : ℝ) * S.r u v ^ 2 := by
    rw [hR, ← Real.rpow_natCast, ← Real.rpow_mul hr.le, ← Real.rpow_two]
    rw [rpow_mul_eq hr (c := 9 / 4) (by norm_num)]
    congr 1; norm_num
  rw [e3, div_le_iff₀ (by positivity)]
  have hW0 : 0 ≤ K * R * A := by positivity
  calc 2 * (K * R * A * ((K * R * A) ^ 2 + 3 * S.mu u v))
      ≤ 2 * (K * R * A * ((K * R * A) ^ 2 + 3 * (2 * B ^ 2 * R ^ 2 * A ^ 2))) := by
        have : (K * R * A) ^ 2 + 3 * S.mu u v ≤
          (K * R * A) ^ 2 + 3 * (2 * B ^ 2 * R ^ 2 * A ^ 2) := by linarith
        have := mul_le_mul_of_nonneg_left this hW0
        linarith
    _ = 2 * (K * (K ^ 2 + 6 * B ^ 2)) * R ^ 3 * A ^ 3 := by ring
    _ = _ := by rw [e4]; ring

/-- Region II. -/
lemma src_II (H : Setup S p us B L) {K M : ℝ} (hK : 0 ≤ K) (hM : 0 ≤ M)
    (hmu : ∀ u v, us ≤ u → u < v → S.mu u v ≤ M * S.r u v ^ (-(1 : ℝ)) * L u ^ (1 - 2 * p))
    {u v X : ℝ} (hu : us ≤ u) (huv : u < v) (hc : L u ≤ S.r u v)
    (hX : |X| ≤ K * L u ^ (-p)) :
    |X * (X ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2)| ≤
      2 * (K * (K ^ 2 + 3 * M)) * L u ^ (-(3 * p)) * S.r u v ^ (-(2 : ℝ)) := by
  have hr := S.r_pos (H.one_le_u hu) huv
  have hL := H.L_pos hu
  refine (H.src_abs hu huv hX).trans ?_
  set A := L u ^ (-p) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  have e2 : L u ^ (-(2 * p)) = A ^ 2 := by rw [hA, rpow_sq hL.le]; congr 1; ring
  have e3 : L u ^ (-(3 * p)) = A ^ 3 := by
    rw [hA, ← Real.rpow_natCast, ← Real.rpow_mul hL.le]; congr 1; push_cast; ring
  have h1 : S.mu u v ≤ M * A ^ 2 := by
    refine (hmu u v hu huv).trans ?_
    have : S.r u v ^ (-(1 : ℝ)) * L u ^ (1 - 2 * p) ≤ L u ^ (-(2 * p)) :=
      mul_rpow_le_II hL hc (by norm_num) (by ring)
    rw [← e2, mul_assoc]
    exact mul_le_mul_of_nonneg_left this hM
  have e4 : S.r u v ^ (-(2 : ℝ)) * S.r u v ^ 2 = 1 := by
    rw [← Real.rpow_two, rpow_mul_eq hr (c := 0) (by norm_num), Real.rpow_zero]
  rw [e3, div_le_iff₀ (by positivity)]
  have hW0 : 0 ≤ K * A := by positivity
  calc 2 * (K * A * ((K * A) ^ 2 + 3 * S.mu u v))
      ≤ 2 * (K * A * ((K * A) ^ 2 + 3 * (M * A ^ 2))) := by
        have : (K * A) ^ 2 + 3 * S.mu u v ≤ (K * A) ^ 2 + 3 * (M * A ^ 2) := by linarith
        have := mul_le_mul_of_nonneg_left this hW0
        linarith
    _ = 2 * (K * (K ^ 2 + 3 * M)) * A ^ 3 * (S.r u v ^ (-(2 : ℝ)) * S.r u v ^ 2) := by
        rw [e4]; ring
    _ = _ := by ring

/-! ### `∂_r α` on the centre -/

/-- `∂_r α` is bounded on the first cone for `r ≤ 1`. -/
lemma da_start (H : Setup S p us B L) : ∃ C, 0 ≤ C ∧ ∀ v, us ≤ v → S.r us v ≤ 1 →
    |S.da us v| ≤ C := by
  have hc : ContinuousOn (fun y => S.da us y) (Icc us (S.V us 1)) :=
    (contOn_v S.cont_da H.hus).mono (fun _ hy => hy.1)
  obtain ⟨C, hC⟩ := isCompact_Icc.exists_bound_of_continuousOn hc
  refine ⟨|C|, abs_nonneg _, fun v hv hr => ?_⟩
  have h1 : v ≤ S.V us 1 := (S.le_V_iff H.hR H.hus hv zero_le_one).2 hr
  exact ((Real.norm_eq_abs _).symm.le.trans (hC v ⟨hv, h1⟩)).trans (le_abs_self C)

/-- Transport of `λ² ∂_r α` along the ray `v = u` from a point with `r ≤ 1` to the centre. -/
lemma da_ray (H : Setup S p us B L) (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2)
    {y u : ℝ} (hy : us ≤ y) (hyu : y ≤ u) (hr1 : S.r y u ≤ 1) :
    S.lam u u ^ 2 * |S.da u u| ≤ |S.da y u| + 14 * B ^ 3 * L y ^ (-(3 / 4 + p)) := by
  have hB := H.hB
  have hp := H.hp
  have hy1 := H.one_le_u hy
  have hu1 := hy1.trans hyu
  set A := L y ^ (-(3 / 4 + p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg (H.L_pos hy).le _
  have hsub : ∀ x ∈ Icc y u, x ∈ Icc 1 u := fun x hx => ⟨hy1.trans hx.1, hx.2⟩
  have hrc : ContinuousOn (fun x => S.r x u) (Icc y u) := (contOn_u S.cont_r u).mono hsub
  have hlc : ContinuousOn (fun x => S.lam x u) (Icc y u) := (contOn_u S.cont_lam u).mono hsub
  have hdc : ContinuousOn (fun x => S.da x u) (Icc y u) := (contOn_u S.cont_da u).mono hsub
  have hGc : ContinuousOn (fun x => -(4 / 5 * (14 * B ^ 3 * A)) * S.r x u ^ (5 / 4 : ℝ))
      (Icc y u) := continuousOn_const.mul (hrc.rpow_const (fun x hx => Or.inr (by norm_num)))
  have hGd : ∀ x ∈ Ioo y u, HasDerivAt
      (fun x => -(4 / 5 * (14 * B ^ 3 * A)) * S.r x u ^ (5 / 4 : ℝ))
      (14 * B ^ 3 * A * (-S.nu x u) * S.r x u ^ (1 / 4 : ℝ)) x := by
    intro x hx
    refine (((S.r_u x u (hy1.trans_lt hx.1) hx.2).rpow_const
      (Or.inr (by norm_num))).const_mul _).congr_deriv ?_
    have : (5 / 4 : ℝ) - 1 = 1 / 4 := by norm_num
    rw [this]; ring
  have h1 := abs_sub_le_of_deriv_le (F := fun x => S.lam x u ^ 2 * S.da x u) hyu
    ((hlc.pow 2).mul hdc) hGc (fun x hx => lamsq_da_u S (hy1.trans_lt hx.1) hx.2) hGd
    (fun x hx => by
      have hxs := hy.trans hx.1.le
      have hx1 := H.one_le_u hxs
      have hrx := S.r_pos hx1 hx.2
      have hl := S.lam_pos x u hx1 hx.2.le
      have hl2 := hlam x u hx1 hx.2.le
      have hn := S.nu_neg x u hx1 hx.2.le
      have hL := H.L_pos hxs
      have e1 := H.src_I hB.le hxs hx.2 (H.th1 hxs hx.2)
      have e2 : L x ^ (-(9 / 4 + 3 * p)) ≤ A := by
        calc L x ^ (-(9 / 4 + 3 * p)) ≤ L x ^ (-(3 / 4 + p)) :=
              Real.rpow_le_rpow_of_exponent_le (H.L_ge hxs) (by linarith)
          _ ≤ A := Real.rpow_le_rpow_of_nonpos (H.L_pos hy) (H.L_mono hy hx.1.le) (by linarith)
      have hR0 : 0 ≤ S.r x u ^ (1 / 4 : ℝ) := Real.rpow_nonneg hrx.le _
      have e3 : S.lam x u ^ 2 ≤ 1 := by nlinarith
      have e4 : 0 < -S.nu x u := by linarith
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg _), abs_of_pos e4]
      have e5 := e1.trans (mul_le_mul_of_nonneg_left e2 (by positivity))
      calc _ ≤ 1 * (-S.nu x u) * (2 * (B * (B ^ 2 + 6 * B ^ 2)) * S.r x u ^ (1 / 4 : ℝ) * A) :=
            mul_le_mul (mul_le_mul_of_nonneg_right e3 e4.le) e5 (abs_nonneg _) (by positivity)
        _ = _ := by ring)
  have hry := S.r_nonneg hy1 hyu
  have h2 : S.r y u ^ (5 / 4 : ℝ) ≤ 1 := Real.rpow_le_one hry hr1 (by norm_num)
  have h3 : S.r u u ^ (5 / 4 : ℝ) = 0 := by
    rw [S.r_diag u hu1]; exact Real.zero_rpow (by norm_num)
  simp only [h3] at h1
  have h4 : 0 ≤ 14 * B ^ 3 * A := by positivity
  have h5 : S.lam y u ^ 2 ≤ 1 := by
    have := S.lam_pos y u hy1 hyu
    have := hlam y u hy1 hyu
    nlinarith
  have h6 : S.lam u u ^ 2 * |S.da u u| = |S.lam u u ^ 2 * S.da u u| := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg (S.lam u u))]
  have h7 : |S.lam y u ^ 2 * S.da y u| ≤ |S.da y u| := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg _)]
    exact mul_le_of_le_one_left (abs_nonneg _) h5
  rw [h6]
  have h8 : 4 / 5 * (14 * B ^ 3 * A) * S.r y u ^ (5 / 4 : ℝ) ≤ 14 * B ^ 3 * A := by
    have := mul_le_mul_of_nonneg_left h2 (by positivity : 0 ≤ 4 / 5 * (14 * B ^ 3 * A))
    linarith
  calc |S.lam u u ^ 2 * S.da u u|
      = |(S.lam u u ^ 2 * S.da u u - S.lam y u ^ 2 * S.da y u) + S.lam y u ^ 2 * S.da y u| := by
        ring_nf
    _ ≤ |S.lam u u ^ 2 * S.da u u - S.lam y u ^ 2 * S.da y u| + |S.lam y u ^ 2 * S.da y u| :=
        abs_add_le _ _
    _ ≤ _ := by linarith

lemma da_diag (H : Setup S p us B L) (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2)
    (hlam0 : ∃ c > 0, ∀ v, us ≤ v → c ≤ S.lam us v) :
    ∃ C, 0 ≤ C ∧ ∀ u, us ≤ u → |S.da u u| ≤ C * L u ^ (-(3 / 4 + p)) := by
  obtain ⟨C1, hC1, hstart⟩ := H.da_start
  obtain ⟨Λ, hΛ, hlg⟩ := H.lam_ge hlam0
  have hB := H.hB
  have hp := H.hp
  have hp1 := H.hp1
  refine ⟨Λ ^ 2 * (8 * (C1 + B + 14 * B ^ 3)), by positivity, fun u hu => ?_⟩
  have hu1 := H.one_le_u hu
  have hL := H.L_pos hu
  set A := L u ^ (-(3 / 4 + p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  -- a good starting point `y` on the ray
  have key : ∃ y, us ≤ y ∧ y ≤ u ∧ S.r y u ≤ 1 ∧ L u ≤ 2 * L y ∧
      |S.da y u| ≤ (C1 + B) * L y ^ (-(3 / 4 + p)) := by
    rcases le_total (S.r us u) 1 with hc | hc
    · refine ⟨us, le_rfl, hu, hc, ?_, ?_⟩
      · have := H.rL_anti le_rfl hu le_rfl
        rw [S.r_diag u hu1, H.L_us] at this
        rw [H.L_us]; linarith
      · rw [H.L_us, Real.one_rpow]
        have := hstart u hu hc
        linarith
    · have hrc : ContinuousOn (fun x => S.r x u) (Icc us u) := (contOn_u S.cont_r u).mono
        (fun x hx => ⟨H.one_le_u hx.1, hx.2⟩)
      have h1 := intermediate_value_Icc' hu hrc
      have h2 : (1 : ℝ) ∈ Icc (S.r u u) (S.r us u) := by
        rw [S.r_diag u hu1]; exact ⟨zero_le_one, hc⟩
      obtain ⟨y, hy, hy2⟩ := h1 h2
      have hy2' : S.r y u = 1 := hy2
      have hyu : y < u := S.lt_of_r_pos hy.2 (H.one_le_u hy.1) (by rw [hy2']; exact one_pos)
      refine ⟨y, hy.1, hy.2, hy2'.le, ?_, ?_⟩
      · have h3 := H.rL_anti hy.1 hy.2 le_rfl
        rw [S.r_diag u hu1, hy2'] at h3
        linarith [H.L_ge hy.1]
      · have h3 := H.da1 hy.1 hyu
        rw [hy2', Real.one_rpow] at h3
        have h4 : 0 ≤ L y ^ (-(3 / 4 + p)) := Real.rpow_nonneg (H.L_pos hy.1).le _
        nlinarith [mul_nonneg hC1 h4]
  obtain ⟨y, hy, hyu, hr1, hLy, hday⟩ := key
  have h1 := H.da_ray hlam hy hyu hr1
  have h2 : L y ^ (-(3 / 4 + p)) ≤ 8 * A := rpow_neg_half hL hLy (by linarith) (by linarith)
  have h3 : S.lam u u ^ 2 * |S.da u u| ≤ (C1 + B + 14 * B ^ 3) * (8 * A) := by
    calc _ ≤ (C1 + B) * L y ^ (-(3 / 4 + p)) + 14 * B ^ 3 * L y ^ (-(3 / 4 + p)) := by linarith
      _ = (C1 + B + 14 * B ^ 3) * L y ^ (-(3 / 4 + p)) := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_left h2 (by positivity)
  have h4 : 1 ≤ Λ ^ 2 * S.lam u u ^ 2 := by
    have := hlg u u hu le_rfl
    rw [← mul_pow]; exact one_le_pow₀ this
  calc |S.da u u| ≤ (Λ ^ 2 * S.lam u u ^ 2) * |S.da u u| :=
        le_mul_of_one_le_left (abs_nonneg _) h4
    _ = Λ ^ 2 * (S.lam u u ^ 2 * |S.da u u|) := by ring
    _ ≤ Λ ^ 2 * ((C1 + B + 14 * B ^ 3) * (8 * A)) :=
        mul_le_mul_of_nonneg_left h3 (by positivity)
    _ = _ := by ring

/-! ### `∂_r β` -/

lemma db_le (H : Setup S p us B L) (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2)
    (hlam0 : ∃ c > 0, ∀ v, us ≤ v → c ≤ S.lam us v) :
    ∃ C, 0 ≤ C ∧ ∀ u v, us ≤ u → u < v → |S.db u v| ≤ C * L u ^ (-(3 / 4 + p)) := by
  obtain ⟨D, hD, hda⟩ := H.da_diag hlam hlam0
  obtain ⟨N, hN, hnu⟩ := H.nu_le
  obtain ⟨K, hK, hz1, hz2⟩ := H.ze
  obtain ⟨M, hM, hmu⟩ := H.mu2
  have hB := H.hB
  have hp := H.hp
  have hN0 : 0 < N := by linarith
  set K1 := 2 * (K * (K ^ 2 + 6 * B ^ 2)) with hK1
  set K2 := 2 * (K * (K ^ 2 + 3 * M)) with hK2
  have hK10 : 0 ≤ K1 := by positivity
  have hK20 : 0 ≤ K2 := by positivity
  refine ⟨D + N ^ 2 * (K1 + K2), by positivity, fun u v hu huv => ?_⟩
  have hu1 := H.one_le_u hu
  have hL := H.L_pos hu
  have hL1 := H.L_ge hu
  set n := -S.nu u u with hn
  have hn0 : 0 < n := H.n_pos hu
  set A := L u ^ (-(3 / 4 + p)) with hA
  have hA0 : 0 ≤ A := Real.rpow_nonneg hL.le _
  set A1 := L u ^ (-(9 / 4 + 3 * p)) with hA1
  have hA10 : 0 ≤ A1 := Real.rpow_nonneg hL.le _
  set A2 := L u ^ (-(3 * p)) with hA2
  have hA20 : 0 ≤ A2 := Real.rpow_nonneg hL.le _
  -- the derivative of `ν² ∂_r β`
  have aux : ∀ y Y, u < y →
      |S.ze u y * (S.ze u y ^ 2 - 3 * S.mu u y) / (S.f u y * S.r u y ^ 2)| ≤ Y →
      |-(S.nu u y ^ 2 * S.lam u y *
        (S.ze u y * (S.ze u y ^ 2 - 3 * S.mu u y) / (S.f u y * S.r u y ^ 2)))| ≤
        S.lam u y * (N ^ 2 * n ^ 2 * Y) := by
    intro y Y hy hY
    have hl := S.lam_pos u y hu1 hy.le
    have h1 := hnu u y hu hy.le
    have h2 := S.nu_neg u y hu1 hy.le
    have h3 : S.nu u y ^ 2 ≤ N ^ 2 * n ^ 2 := by
      rw [← mul_pow, ← neg_sq (S.nu u y)]
      exact pow_le_pow_left₀ (by linarith) h1 2
    rw [abs_neg, abs_mul, abs_mul, abs_of_nonneg (sq_nonneg _), abs_of_pos hl]
    calc _ ≤ (N ^ 2 * n ^ 2 * S.lam u y) * Y :=
          mul_le_mul (mul_le_mul_of_nonneg_right h3 hl.le) hY (abs_nonneg _) (by positivity)
      _ = _ := by ring
  have h1 := cone_int (S := S) H.hR (F := fun y => S.nu u y ^ 2 * S.db u y)
    (F' := fun y => -(S.nu u y ^ 2 * S.lam u y *
        (S.ze u y * (S.ze u y ^ 2 - 3 * S.mu u y) / (S.f u y * S.r u y ^ 2)))) (ℓ := L u)
    (k1 := N ^ 2 * n ^ 2 * (K1 * A1)) (a1 := 5 / 4) (b1 := 1 / 4)
    (k2 := N ^ 2 * n ^ 2 * (K2 * A2)) (a2 := 1) (b2 := -(2 : ℝ))
    hu1 huv.le hL (by norm_num) (by norm_num) (by positivity) one_pos (by norm_num)
    (by positivity) (((contOn_v S.cont_nu hu1).pow 2).mul (contOn_v S.cont_db hu1))
    (fun y hy => nusq_db_v S hu1 hy)
    (fun y hy _ => (aux y _ hy (H.src_I hK hu hy (hz1 u y hu hy))).trans_eq (by ring))
    (fun y hy hc => (aux y _ hy (H.src_II hK hM hmu hu hy hc (hz2 u y hu hy))).trans_eq
      (by ring))
  have e1 : A1 * L u ^ (5 / 4 : ℝ) ≤ A := by
    rw [rpow_mul_eq hL (c := -(1 + 3 * p)) (by ring)]
    exact Real.rpow_le_rpow_of_exponent_le hL1 (by linarith)
  have e2 : A2 * L u ^ (-(1 : ℝ)) ≤ A := by
    rw [rpow_mul_eq hL (c := -(1 + 3 * p)) (by ring)]
    exact Real.rpow_le_rpow_of_exponent_le hL1 (by linarith)
  have e3 : |S.nu u v ^ 2 * S.db u v - S.nu u u ^ 2 * S.db u u| ≤
      n ^ 2 * (N ^ 2 * (K1 + K2) * A) := by
    refine h1.trans ?_
    have e4 : 0 ≤ N ^ 2 * n ^ 2 * K1 := by positivity
    have e5 : 0 ≤ N ^ 2 * n ^ 2 * K2 := by positivity
    have e6 := mul_le_mul_of_nonneg_left e1 e4
    have e7 := mul_le_mul_of_nonneg_left e2 e5
    have e8 : 0 ≤ N ^ 2 * n ^ 2 * K1 * (A1 * L u ^ (5 / 4 : ℝ)) :=
      mul_nonneg e4 (mul_nonneg hA10 (Real.rpow_nonneg hL.le _))
    calc N ^ 2 * n ^ 2 * (K1 * A1) / (5 / 4) * L u ^ (5 / 4 : ℝ) +
          N ^ 2 * n ^ 2 * (K2 * A2) / 1 * L u ^ (-(1 : ℝ))
        = 4 / 5 * (N ^ 2 * n ^ 2 * K1 * (A1 * L u ^ (5 / 4 : ℝ))) +
          N ^ 2 * n ^ 2 * K2 * (A2 * L u ^ (-(1 : ℝ))) := by ring
      _ ≤ N ^ 2 * n ^ 2 * K1 * A + N ^ 2 * n ^ 2 * K2 * A := by linarith
      _ = _ := by ring
  -- the value on the centre
  have e9 : |S.nu u u ^ 2 * S.db u u| ≤ n ^ 2 * (D * A) := by
    rw [S.db_diag u hu1, abs_mul, abs_neg, abs_of_nonneg (sq_nonneg _), ← neg_sq (S.nu u u)]
    exact mul_le_mul_of_nonneg_left (hda u hu) (by positivity)
  have e10 : n ^ 2 * |S.db u v| ≤ |S.nu u v ^ 2 * S.db u v| := by
    have h2 := S.nu_anti_v hu1 le_rfl huv.le
    have h3 : n ^ 2 ≤ S.nu u v ^ 2 := by
      rw [← neg_sq (S.nu u v)]
      exact pow_le_pow_left₀ hn0.le (by linarith) 2
    rw [abs_mul, abs_of_nonneg (sq_nonneg (S.nu u v))]
    exact mul_le_mul_of_nonneg_right h3 (abs_nonneg _)
  have e11 : |S.nu u v ^ 2 * S.db u v| ≤
      |S.nu u v ^ 2 * S.db u v - S.nu u u ^ 2 * S.db u u| + |S.nu u u ^ 2 * S.db u u| := by
    calc _ = |(S.nu u v ^ 2 * S.db u v - S.nu u u ^ 2 * S.db u u) + S.nu u u ^ 2 * S.db u u| := by
          ring_nf
      _ ≤ _ := abs_add_le _ _
  refine le_of_mul_le_mul_left ?_ (by positivity : 0 < n ^ 2)
  calc n ^ 2 * |S.db u v| ≤ n ^ 2 * (N ^ 2 * (K1 + K2) * A) + n ^ 2 * (D * A) := by linarith
    _ = _ := by ring

end Setup
end DecayAux
end ScalarCollapse
