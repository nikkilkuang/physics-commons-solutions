import ScalarCollapse.Halving
import ScalarCollapse.Bounds

/-!
# Lemma 5: a cone on which `Z` is small for all `r`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace Iterate

lemma fOf_scale {ℓ : ℝ} (hℓ : 0 < ℓ) (r m : ℝ) : fOf (r / ℓ) (m / ℓ) = fOf r m := by
  unfold fOf
  rw [← mul_div_assoc, div_div_div_cancel_right₀ hℓ.ne']

lemma mu_scale {ℓ : ℝ} (hℓ : 0 < ℓ) (r m : ℝ) : 2 * (m / ℓ) / (r / ℓ) = 2 * m / r := by
  rw [← mul_div_assoc, div_div_div_cancel_right₀ hℓ.ne']

lemma qOf_scale {ℓ : ℝ} (hℓ : 0 < ℓ) (r m : ℝ) : qOf (r / ℓ) (m / ℓ) = ℓ * qOf r m := by
  unfold qOf
  rw [fOf_scale hℓ, mu_scale hℓ, ← mul_div_assoc, div_div_eq_mul_div, mul_comm, mul_div_assoc]

lemma div_scale {ℓ : ℝ} (_hℓ : 0 < ℓ) (x r : ℝ) : x / (r / ℓ) = ℓ * (x / r) := by
  rw [div_div_eq_mul_div, mul_comm, mul_div_assoc]

lemma cube_scale {ℓ : ℝ} (_hℓ : 0 < ℓ) (x F r : ℝ) :
    x / (F * (r / ℓ) ^ 2) = ℓ ^ 2 * (x / (F * r ^ 2)) := by
  rw [div_pow, ← mul_div_assoc, div_div_eq_mul_div, mul_comm, mul_div_assoc]

end Iterate

open Iterate

/-- Scaling `(r,m) ↦ (r/ℓ, m/ℓ)` with `φ` and the labels `u, v` fixed. -/
def Sol.scale (S : Sol) (ℓ : ℝ) (hℓ : 0 < ℓ) : Sol where
  r := fun u v => S.r u v / ℓ
  lam := fun u v => S.lam u v / ℓ
  nu := fun u v => S.nu u v / ℓ
  m := fun u v => S.m u v / ℓ
  phi := S.phi
  th := S.th
  ze := S.ze
  da := fun u v => S.da u v * ℓ
  db := fun u v => S.db u v * ℓ
  dl := S.dl
  cont_r := S.cont_r.div_const ℓ
  cont_lam := S.cont_lam.div_const ℓ
  cont_nu := S.cont_nu.div_const ℓ
  cont_m := S.cont_m.div_const ℓ
  cont_phi := S.cont_phi
  cont_th := S.cont_th
  cont_ze := S.cont_ze
  cont_da := S.cont_da.mul continuousOn_const
  cont_db := S.cont_db.mul continuousOn_const
  cont_dl := S.cont_dl
  r_diag := fun u hu => by rw [S.r_diag u hu, zero_div]
  m_diag := fun u hu => by rw [S.m_diag u hu, zero_div]
  th_diag := S.th_diag
  ze_diag := S.ze_diag
  lam_diag := fun u hu => by rw [S.lam_diag u hu, neg_div]
  db_diag := fun u hu => by rw [S.db_diag u hu, neg_mul]
  lam_pos := fun u v hu huv => div_pos (S.lam_pos u v hu huv) hℓ
  nu_neg := fun u v hu huv => div_neg_of_neg_of_pos (S.nu_neg u v hu huv) hℓ
  f_pos := fun u v hu huv => by rw [fOf_scale hℓ]; exact S.f_pos u v hu huv
  r_v := fun u v hu huv => (S.r_v u v hu huv).div_const ℓ
  lam_v := fun u v hu huv => ((S.lam_v u v hu huv).div_const ℓ).congr_deriv (by ring)
  nu_v := fun u v hu huv => ((S.nu_v u v hu huv).div_const ℓ).congr_deriv (by
    rw [qOf_scale hℓ]; field_simp)
  m_v := fun u v hu huv => ((S.m_v u v hu huv).div_const ℓ).congr_deriv (by
    rw [fOf_scale hℓ]; ring)
  phi_v := fun u v hu huv => (S.phi_v u v hu huv).congr_deriv (by
    rw [div_scale hℓ]; field_simp)
  th_v := fun u v hu huv => (S.th_v u v hu huv).congr_deriv (by
    rw [div_scale hℓ]; field_simp)
  ze_v := fun u v hu huv => (S.ze_v u v hu huv).congr_deriv (by
    rw [div_scale hℓ, qOf_scale hℓ]; field_simp)
  db_v := fun u v hu huv => ((S.db_v u v hu huv).mul_const ℓ).congr_deriv (by
    rw [cube_scale hℓ, qOf_scale hℓ, fOf_scale hℓ, mu_scale hℓ]
    generalize S.ze u v * (S.ze u v ^ 2 - 3 * (2 * S.m u v / S.r u v)) /
      (fOf (S.r u v) (S.m u v) * S.r u v ^ 2) = X
    field_simp)
  r_u := fun u v hu huv => (S.r_u u v hu huv).div_const ℓ
  lam_u := fun u v hu huv => ((S.lam_u u v hu huv).div_const ℓ).congr_deriv (by
    rw [qOf_scale hℓ]; field_simp)
  m_u := fun u v hu huv => ((S.m_u u v hu huv).div_const ℓ).congr_deriv (by
    rw [fOf_scale hℓ]; ring)
  phi_u := fun u v hu huv => (S.phi_u u v hu huv).congr_deriv (by
    rw [div_scale hℓ]; field_simp)
  th_u := fun u v hu huv => (S.th_u u v hu huv).congr_deriv (by
    rw [div_scale hℓ, qOf_scale hℓ]; field_simp)
  ze_u := fun u v hu huv => (S.ze_u u v hu huv).congr_deriv (by
    rw [div_scale hℓ]; field_simp)
  da_u := fun u v hu huv => ((S.da_u u v hu huv).mul_const ℓ).congr_deriv (by
    rw [cube_scale hℓ, qOf_scale hℓ, fOf_scale hℓ, mu_scale hℓ]
    generalize S.th u v * (S.th u v ^ 2 - 3 * (2 * S.m u v / S.r u v)) /
      (fOf (S.r u v) (S.m u v) * S.r u v ^ 2) = X
    field_simp)
  dl_u := fun u v hu huv => (S.dl_u u v hu huv).congr_deriv (by
    rw [fOf_scale hℓ, mu_scale hℓ, mul_comm ((S.r u v / ℓ) ^ 2), cube_scale hℓ,
      mul_comm (fOf (S.r u v) (S.m u v))]
    have h : ℓ ≠ 0 := hℓ.ne'
    generalize S.r u v ^ 2 * fOf (S.r u v) (S.m u v) = Y
    field_simp)

namespace Iterate

variable (S : Sol) {ℓ : ℝ} (hℓ : 0 < ℓ)

lemma scale_f (u v : ℝ) : (S.scale ℓ hℓ).f u v = S.f u v := fOf_scale hℓ _ _

lemma scale_Z (u v : ℝ) : (S.scale ℓ hℓ).Z u v = S.Z u v := by
  change S.r u v / ℓ * |S.da u v * ℓ| = S.r u v * |S.da u v|
  rw [abs_mul, abs_of_pos hℓ]
  field_simp

lemma scale_gap {g : ℝ} (hG : S.Gap g) : (S.scale ℓ hℓ).Gap g := fun u v hu huv => by
  rw [scale_f]; exact hG u v hu huv

lemma scale_mass {M : ℝ} (hM : S.MassBdd M) : (S.scale ℓ hℓ).MassBdd (M / ℓ) :=
  fun u v hu huv => div_le_div_of_nonneg_right (hM u v hu huv) hℓ.le

lemma scale_rInf (hR : S.RInf) : (S.scale ℓ hℓ).RInf :=
  fun u hu => (hR u hu).atTop_div_const hℓ

lemma scale_hyp (b c u : ℝ) : (S.scale ℓ hℓ).Hyp b c u ↔ S.Hyp b (c * ℓ) u := by
  unfold Sol.Hyp
  refine and_congr (forall_congr' fun v => forall_congr' fun _ => ?_)
    (forall_congr' fun v => forall_congr' fun _ => ?_)
  · change S.r u v / ℓ ≤ 2 * b ^ 4 * c → S.m u v / ℓ ≤ c ↔ _
    rw [div_le_iff₀ hℓ, div_le_iff₀ hℓ, mul_assoc (2 * b ^ 4) c ℓ]
  · rw [scale_Z]
    change b ^ 4 * c ≤ S.r u v / ℓ → _ ↔ _
    rw [le_div_iff₀ hℓ, mul_assoc (b ^ 4) c ℓ]

include hℓ in
/-- One halving step at the scale `ℓ`. -/
lemma step {g M b : ℝ} (hg0 : 0 < g) (hb : 10 ≤ b) (hG : S.Gap g) (hM : S.MassBdd M) (hR : S.RInf)
    (H : ∀ S : Sol, S.Gap g → S.RInf → ∀ u0 : ℝ, 1 ≤ u0 →
      S.Hyp b 1 u0 → (∀ T, ∃ u > u0, T < S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0) →
      ∃ u1 > u0, S.Hyp b (1 / 2) u1 ∧
        ∀ v, u0 ≤ v → √(2 * b ^ 4) + b ^ 7 ≤ √(S.r u0 v) →
          u1 < v ∧ √(S.r u0 v) - b ^ 7 ≤ √(S.r u1 v))
    {u0 : ℝ} (hu0 : 1 ≤ u0) (hH : S.Hyp b ℓ u0) :
    ∃ u1 > u0, S.Hyp b (ℓ / 2) u1 ∧
      ∀ v, u0 ≤ v → (√(2 * b ^ 4) + b ^ 7) * √ℓ ≤ √(S.r u0 v) →
        u1 < v ∧ √(S.r u0 v) - b ^ 7 * √ℓ ≤ √(S.r u1 v) := by
  have hb0 : 0 < b := by linarith
  have hG' := scale_gap S hℓ hG
  have hM' := scale_mass S hℓ hM
  have hR' := scale_rInf S hℓ hR
  obtain ⟨u1, hu1, h1, h2⟩ := H (S.scale ℓ hℓ) hG' hR' u0 hu0
    ((scale_hyp S hℓ b 1 u0).2 (by rwa [one_mul]))
    (fun T => (S.scale ℓ hℓ).tau_unbounded hg0 hG' hM' hR' (by positivity) hu0 T)
  have hsl : 0 < √ℓ := Real.sqrt_pos.2 hℓ
  refine ⟨u1, hu1, ?_, fun v hv hvr => ?_⟩
  · have := (scale_hyp S hℓ b (1 / 2) u1).1 h1
    rwa [one_div, inv_mul_eq_div] at this
  · have h3 : √((S.scale ℓ hℓ).r u0 v) = √(S.r u0 v) / √ℓ :=
      Real.sqrt_div (S.r_nonneg hu0 hv) ℓ
    obtain ⟨h4, h5⟩ := h2 v hv (by rw [h3, le_div_iff₀ hsl]; exact hvr)
    have h6 : √((S.scale ℓ hℓ).r u1 v) = √(S.r u1 v) / √ℓ :=
      Real.sqrt_div (S.r_nonneg (hu0.trans (le_of_lt hu1)) h4.le) ℓ
    refine ⟨h4, ?_⟩
    rw [h3, h6, le_div_iff₀ hsl, sub_mul, div_mul_cancel₀ _ hsl.ne'] at h5
    exact h5

lemma cont_Z : ContinuousOn (fun p : ℝ × ℝ => S.Z p.1 p.2) Q := S.cont_r.mul S.cont_da.abs

end Iterate

/-- Lemma 5. -/
theorem good_cone {g M : ℝ} (hg0 : 0 < g) (hg1 : g < 1) (S : Sol) (hG : S.Gap g)
    (hM : S.MassBdd M) (hR : S.RInf)
    (hdata : ∀ ε > 0, ∃ R0, ∀ v, 1 ≤ v → R0 ≤ S.r 1 v → S.Z 1 v ≤ ε) :
    ∃ us, 1 ≤ us ∧ ∀ v, us < v → S.Z us v ≤ 1 / 50 := by
  obtain ⟨b, hb, hbs, H⟩ := halving g hg0 hg1
  have hb0 : 0 < b := by linarith
  obtain ⟨R0, hR0⟩ := hdata (10 ^ 4 / b ^ 6) (by positivity)
  -- the first scale
  set ℓ0 : ℝ := max M (max 1 (R0 / b ^ 4)) with hℓ0
  have h1ℓ : 1 ≤ ℓ0 := (le_max_left _ _).trans (le_max_right _ _)
  have hℓpos : 0 < ℓ0 := by linarith
  have hMℓ : M ≤ ℓ0 := le_max_left _ _
  have hRℓ : R0 ≤ b ^ 4 * ℓ0 := by
    have : R0 / b ^ 4 ≤ ℓ0 := (le_max_right _ _).trans (le_max_right _ _)
    rwa [div_le_iff₀' (by positivity)] at this
  have hstart : S.Hyp b ℓ0 1 :=
    ⟨fun v hv _ => (hM 1 v le_rfl hv).trans hMℓ, fun v hv hrv => hR0 v hv.le (hRℓ.trans hrv)⟩
  -- a ray that is never reached
  set X : ℝ := √(2 * b ^ 4) + b ^ 7 with hX
  have hb7 : 0 < b ^ 7 := by positivity
  have hX7 : b ^ 7 ≤ X := by
    have := Real.sqrt_nonneg (2 * b ^ 4)
    linarith
  have hXpos : 0 < X := by linarith
  obtain ⟨v, hv1, hvr⟩ : ∃ v, 1 < v ∧ 4 * X * √ℓ0 ≤ √(S.r 1 v) := by
    have h1 := (hR 1 le_rfl).eventually (eventually_ge_atTop ((4 * X * √ℓ0) ^ 2))
    obtain ⟨v, hv, hv'⟩ := (h1.and (eventually_gt_atTop (1 : ℝ))).exists
    exact ⟨v, hv', Real.le_sqrt_of_sq_le hv⟩
  -- the sequence of times
  let P : ℕ → ℝ → Prop := fun k u =>
    1 ≤ u ∧ u < v ∧ S.Hyp b (ℓ0 / 2 ^ k) u ∧ 4 * X * √(ℓ0 / 2 ^ k) ≤ √(S.r u v)
  have hstep : ∀ k u, P k u → ∃ u', u < u' ∧ P (k + 1) u' := by
    rintro k u ⟨h1, h2, h3, h4⟩
    have hℓk : 0 < ℓ0 / 2 ^ k := by positivity
    have hs : 0 < √(ℓ0 / 2 ^ k) := Real.sqrt_pos.2 hℓk
    obtain ⟨u', hu', h5, h6⟩ := Iterate.step S hℓk hg0 hb hG hM hR H h1 h3
    obtain ⟨h7, h8⟩ := h6 v h2.le (by nlinarith)
    have h9 : ℓ0 / 2 ^ k / 2 = ℓ0 / 2 ^ (k + 1) := by rw [pow_succ, div_div]
    refine ⟨u', hu', h1.trans (le_of_lt hu'), h7, h9 ▸ h5, ?_⟩
    -- `4 X √(ℓ/2) ≤ 3 X √ℓ`
    have h10 : √(ℓ0 / 2 ^ (k + 1)) ≤ 3 / 4 * √(ℓ0 / 2 ^ k) := by
      rw [← h9]
      apply Real.sqrt_le_iff.2
      refine ⟨by positivity, ?_⟩
      rw [mul_pow, Real.sq_sqrt hℓk.le]
      nlinarith
    have h11 : 4 * X * √(ℓ0 / 2 ^ (k + 1)) ≤ 3 * X * √(ℓ0 / 2 ^ k) := by
      have := mul_le_mul_of_nonneg_left h10 (by positivity : 0 ≤ 4 * X)
      linarith
    have h12 : b ^ 7 * √(ℓ0 / 2 ^ k) ≤ X * √(ℓ0 / 2 ^ k) :=
      mul_le_mul_of_nonneg_right hX7 hs.le
    linarith
  choose! F hF using hstep
  let U : ℕ → ℝ := fun k => Nat.rec 1 (fun k u => F k u) k
  have hU0 : U 0 = 1 := rfl
  have hUs : ∀ k, U (k + 1) = F k (U k) := fun k => rfl
  have hP : ∀ k, P k (U k) := by
    intro k
    induction k with
    | zero =>
      refine ⟨le_rfl, hv1, ?_, ?_⟩
      · rw [pow_zero, div_one]; exact hstart
      · rw [pow_zero, div_one]; exact hvr
    | succ k ih => rw [hUs]; exact (hF k (U k) ih).2
  have hmono : Monotone U := monotone_nat_of_le_succ fun k => by
    rw [hUs]; exact (hF k (U k) (hP k)).1.le
  have hbdd : BddAbove (range U) := ⟨v, by rintro _ ⟨k, rfl⟩; exact (hP k).2.1.le⟩
  have hlim : Tendsto U atTop (𝓝 (⨆ k, U k)) := tendsto_atTop_ciSup hmono hbdd
  set us : ℝ := ⨆ k, U k with hus
  have hUle : ∀ k, U k ≤ us := fun k => le_ciSup hbdd k
  have h1us : 1 ≤ us := by have := hUle 0; rwa [hU0] at this
  refine ⟨us, h1us, fun v' hv' => ?_⟩
  have hrpos := S.r_pos h1us hv'
  have hzero : Tendsto (fun k : ℕ => b ^ 4 * (ℓ0 / 2 ^ k)) atTop (𝓝 0) := by
    have h1 : Tendsto (fun k : ℕ => (1 / 2 : ℝ) ^ k) atTop (𝓝 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
    have h2 := h1.const_mul (b ^ 4 * ℓ0)
    rw [mul_zero] at h2
    refine h2.congr fun k => ?_
    rw [one_div, inv_pow]
    ring
  have hev : ∀ᶠ k in atTop, S.Z (U k) v' ≤ 1 / 50 := by
    filter_upwards [hzero.eventually (gt_mem_nhds hrpos)] with k hk
    have h1 : S.r us v' ≤ S.r (U k) v' := S.r_le_u (hP k).1 (hUle k) hv'.le
    exact ((hP k).2.2.1.2 v' ((hUle k).trans_lt hv') (hk.le.trans h1)).trans hbs
  have hcont : Tendsto (fun k => S.Z (U k) v') atTop (𝓝 (S.Z us v')) := by
    have h1 : ContinuousWithinAt (fun x => S.Z x v') (Icc 1 v') us :=
      (contOn_u (Iterate.cont_Z S) v') us ⟨h1us, hv'.le⟩
    have h2 : Tendsto U atTop (𝓝[Icc 1 v'] us) :=
      tendsto_nhdsWithin_iff.2 ⟨hlim, Eventually.of_forall fun k =>
        ⟨(hP k).1, (hUle k).trans hv'.le⟩⟩
    exact h1.tendsto.comp h2
  exact le_of_tendsto hcont hev

end ScalarCollapse
