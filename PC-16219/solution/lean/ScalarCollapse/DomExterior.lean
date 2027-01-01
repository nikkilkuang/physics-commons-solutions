import ScalarCollapse.DomBasic
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv

/-!
# Lemma 6 on a domain: decay in the exterior, with constants that do not depend on the solution

This is the argument of `Exterior.lean` for `DSol`. The radius is chosen before the solution, and
the points of a cone with `r = ρ` and `r = 2ρ` come from the intermediate value theorem.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DomExterior

variable (S : DSol)

/-- The sets `{1 ≤ u ≤ b, u ≤ v ≤ Vs, r ≥ ρ}` are compact if `(b, Vs)` is in the domain. -/
lemma isCompact_K {b Vs : ℝ} (h : (b, Vs) ∈ S.D) (ρ : ℝ) :
    IsCompact {q : ℝ × ℝ | 1 ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs ∧ ρ ≤ S.r q.1 q.2} := by
  have h1 := DSol.isCompact_tri 1 b Vs
  have h2 : ContinuousOn (fun q : ℝ × ℝ => S.r q.1 q.2)
      {q : ℝ × ℝ | 1 ≤ q.1 ∧ q.1 ≤ b ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs} := S.cont_r.mono (S.tri_sub h)
  have h3 := h2.preimage_isClosed_of_isClosed h1.isClosed (isClosed_Ici (a := ρ))
  have h4 := h1.of_isClosed_subset h3 inter_subset_left
  convert h4 using 1
  ext q
  simp only [mem_ofPred_eq, mem_inter_iff, mem_preimage, mem_Ici, and_assoc]

/-- Intermediate value theorem on the cone `C_u`: `r` takes every value in `[0, r(u,V)]`. -/
lemma exists_r_eq {u V s : ℝ} (h : (u, V) ∈ S.D) (hs0 : 0 ≤ s) (hs : s ≤ S.r u V) :
    ∃ y, u ≤ y ∧ y ≤ V ∧ S.r u y = s := by
  have h1 : Icc (S.r u u) (S.r u V) ⊆ (fun y => S.r u y) '' Icc u V :=
    intermediate_value_Icc (S.le_of_mem h) (DSol.contOn_v S.cont_r h)
  rw [S.r_diag u (S.mem_diag h)] at h1
  obtain ⟨y, hy, hys⟩ := h1 ⟨hs0, hs⟩
  exact ⟨y, hy.1, hy.2, hys⟩

/-- Along a cone, `r θ` changes at most like `4 √r` in the region `r ≥ ρ ≥ 1` if `Z ≤ 2 r^{-p}`
there. -/
lemma rth_diff {p ρ Vs u a y : ℝ} (hp : 1 / 2 < p) (hρ : 1 ≤ ρ) (h : (u, y) ∈ S.D) (hua : u < a)
    (hay : a ≤ y) (hyV : y ≤ Vs) (hra : ρ ≤ S.r u a)
    (hZ : ∀ v, u < v → v ≤ Vs → ρ ≤ S.r u v → S.Z u v ≤ 2 * S.r u v ^ (-p)) :
    |S.r u y * S.th u y - S.r u a * S.th u a| ≤ 4 * √(S.r u y) - 4 * √(S.r u a) := by
  have hsub : Icc a y ⊆ Icc u y := Icc_subset_Icc_left hua.le
  have hD : ∀ z ∈ Ioo a y, (u, z) ∈ S.D := fun z hz => S.mem_v h (hua.trans hz.1).le hz.2.le
  refine abs_sub_le_of_deriv_le (F := fun z => S.r u z * S.th u z)
    (F' := fun z => S.lam u z * (S.r u z * S.da u z))
    (G := fun z => 4 * √(S.r u z)) (G' := fun z => 4 * (S.lam u z / (2 * √(S.r u z))))
    hay ?_ ?_ ?_ ?_ ?_
  · exact ((DSol.contOn_v S.cont_r h).mul (DSol.contOn_v S.cont_th h)).mono hsub
  · exact (continuousOn_const.mul (DSol.contOn_v S.cont_r h).sqrt).mono hsub
  · intro z hz
    exact S.rth_v (hD z hz) (hua.trans hz.1)
  · intro z hz
    exact ((S.r_v u z (hD z hz) (hua.trans hz.1)).sqrt
      (S.r_pos (hD z hz) (hua.trans hz.1)).ne').const_mul 4
  · intro z hz
    have huz : u < z := hua.trans hz.1
    have h0 := hD z hz
    have h1 : ρ ≤ S.r u z := hra.trans (S.r_le_v h0 hua.le hz.1.le)
    have h2 := hZ z huz (hz.2.le.trans hyV) h1
    have hlam := S.lam_pos u z h0
    have hrp : 0 < S.r u z := S.r_pos h0 huz
    have hs : 0 < √(S.r u z) := Real.sqrt_pos.2 hrp
    have h3 : S.r u z ^ (-p) ≤ 1 / √(S.r u z) := by
      rw [Real.sqrt_eq_rpow, one_div, ← Real.rpow_neg hrp.le]
      exact Real.rpow_le_rpow_of_exponent_le (hρ.trans h1) (by linarith)
    rw [abs_mul, abs_of_pos hlam, S.Z_eq h0]
    calc S.lam u z * S.Z u z ≤ S.lam u z * (2 * (1 / √(S.r u z))) := by
          apply mul_le_mul_of_nonneg_left _ hlam.le
          linarith
      _ = 4 * (S.lam u z / (2 * √(S.r u z))) := by
          field_simp
          ring

/-- `f ≥ 3/4` for `r ≥ 8M`. -/
lemma f_ge {M ρ u v : ℝ} (hM : S.MassBdd M) (hρM : 8 * M ≤ ρ) (h : (u, v) ∈ S.D) (huv : u < v)
    (hr : ρ ≤ S.r u v) : 3 / 4 ≤ S.f u v := by
  have h1 := hM u v h
  have h2 := S.r_pos h huv
  have h3 : S.mu u v ≤ 1 / 4 := by
    unfold DSol.mu
    rw [div_le_iff₀ h2]
    linarith
  rw [S.f_eq]
  linarith

/-- The value of `r θ` at `r = ρ` is controlled by the mass between `ρ` and `2ρ`. -/
lemma rth_start {M p ρ Vs u b c : ℝ} (hM0 : 0 ≤ M) (hM : S.MassBdd M) (hp : 1 / 2 < p)
    (hρ : 1 ≤ ρ) (hρM : 8 * M ≤ ρ) (h : (u, c) ∈ S.D) (hub : u < b) (hbc : b ≤ c) (hcV : c ≤ Vs)
    (hbr : S.r u b = ρ) (hcr : S.r u c = 2 * ρ)
    (hZ : ∀ v, u < v → v ≤ Vs → ρ ≤ S.r u v → S.Z u v ≤ 2 * S.r u v ^ (-p)) :
    |S.r u b * S.th u b| ≤ √(32 / 3 * M + 8) * √ρ := by
  have hρ0 : 0 < ρ := by linarith
  have hD : ∀ y, b ≤ y → y ≤ c → (u, y) ∈ S.D := fun y hy hyc => S.mem_v h (hub.le.trans hy) hyc
  have hsub : Icc b c ⊆ Icc u c := Icc_subset_Icc_left hub.le
  generalize hX : S.r u b * S.th u b = X
  have hr1 : ∀ y, b ≤ y → y ≤ c → ρ ≤ S.r u y := fun y hy hyc =>
    hbr.ge.trans (S.r_le_v (hD y hy hyc) hub.le hy)
  have hr2 : ∀ y, b ≤ y → y ≤ c → S.r u y ≤ 2 * ρ := fun y hy hyc =>
    (S.r_le_v h (hub.le.trans hy) hyc).trans hcr.le
  have hsq : ∀ y, b ≤ y → y ≤ c → X ^ 2 / 2 - 4 * ρ ≤ (S.r u y * S.th u y) ^ 2 := by
    intro y hy hyc
    have h1 := rth_diff S hp hρ (hD y hy hyc) hub hy (hyc.trans hcV) hbr.ge hZ
    rw [hX, hbr] at h1
    have h2 : √(S.r u y) ≤ 3 / 2 * √ρ := by
      rw [Real.sqrt_le_left (by positivity), mul_pow, Real.sq_sqrt hρ0.le]
      have := hr2 y hy hyc
      linarith
    have h3 : |S.r u y * S.th u y - X| ≤ 2 * √ρ := by linarith
    have h4 : (S.r u y * S.th u y - X) ^ 2 ≤ 4 * ρ := by
      have h5 := pow_le_pow_left₀ (abs_nonneg _) h3 2
      rw [sq_abs, mul_pow, Real.sq_sqrt hρ0.le] at h5
      linarith
    nlinarith [sq_nonneg (2 * (S.r u y * S.th u y) - X)]
  have hmass := le_of_deriv_nonneg
    (F := fun y => S.m u y + 3 / 8 * (X ^ 2 / 2 - 4 * ρ) * (S.r u y)⁻¹)
    (F' := fun y => 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2 +
      3 / 8 * (X ^ 2 / 2 - 4 * ρ) * (-S.lam u y / S.r u y ^ 2)) hbc
    (by
      have h1 : ContinuousOn (fun y => S.r u y) (Icc b c) :=
        (DSol.contOn_v S.cont_r h).mono hsub
      have h2 : ContinuousOn (fun y => S.m u y) (Icc b c) :=
        (DSol.contOn_v S.cont_m h).mono hsub
      exact h2.add (continuousOn_const.mul
        (h1.inv₀ (fun z hz => (S.r_pos (hD z hz.1 hz.2) (hub.trans_le hz.1)).ne'))))
    (fun y hy => (S.m_v u y (hD y hy.1.le hy.2.le) (hub.trans hy.1)).add
      (((S.r_v u y (hD y hy.1.le hy.2.le) (hub.trans hy.1)).inv
        (S.r_pos (hD y hy.1.le hy.2.le) (hub.trans hy.1)).ne').const_mul _))
    (by
      intro y hy
      have huy : u < y := hub.trans hy.1
      have h0 := hD y hy.1.le hy.2.le
      have h1 := hsq y hy.1.le hy.2.le
      have h2 := f_ge S hM hρM h0 huy (hr1 y hy.1.le hy.2.le)
      have h3 := S.r_pos h0 huy
      have h4 := S.lam_pos u y h0
      have h5 : 1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2 +
          3 / 8 * (X ^ 2 / 2 - 4 * ρ) * (-S.lam u y / S.r u y ^ 2) =
          S.lam u y / S.r u y ^ 2 * (1 / 2 * S.f u y * (S.r u y * S.th u y) ^ 2 -
            3 / 8 * (X ^ 2 / 2 - 4 * ρ)) := by
        change 1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2 + _ = _
        field_simp
        ring
      rw [h5]
      apply mul_nonneg (by positivity)
      nlinarith [sq_nonneg (S.r u y * S.th u y),
        mul_nonneg (sub_nonneg.2 h2) (sq_nonneg (S.r u y * S.th u y))])
  have h1 : S.m u c ≤ M := hM u c h
  have h2 : 0 ≤ S.m u b := S.m_nonneg (hD b le_rfl hbc)
  have h3 : X ^ 2 ≤ (32 / 3 * M + 8) * ρ := by
    have h4 : S.m u b + 3 / 8 * (X ^ 2 / 2 - 4 * ρ) * ρ⁻¹ ≤
        S.m u c + 3 / 8 * (X ^ 2 / 2 - 4 * ρ) * (2 * ρ)⁻¹ := by
      have := hmass
      simp only [hbr, hcr] at this
      exact this
    have h5 : 3 / 8 * (X ^ 2 / 2 - 4 * ρ) * ρ⁻¹ - 3 / 8 * (X ^ 2 / 2 - 4 * ρ) * (2 * ρ)⁻¹ =
        3 / 16 * (X ^ 2 / 2 - 4 * ρ) / ρ := by
      field_simp
      ring
    have h6 : 3 / 16 * (X ^ 2 / 2 - 4 * ρ) / ρ ≤ M := by linarith
    rw [div_le_iff₀ hρ0] at h6
    linarith
  rw [← Real.sqrt_mul (by positivity)]
  exact Real.abs_le_sqrt h3

/-- `|r θ| ≤ C √r` for `r ≥ ρ`, if the cone up to `Vs` reaches the radius `2ρ`. -/
lemma rth_le {M p ρ Vs u v : ℝ} (hM0 : 0 ≤ M) (hM : S.MassBdd M) (hp : 1 / 2 < p) (hρ : 1 ≤ ρ)
    (hρM : 8 * M ≤ ρ) (h : (u, Vs) ∈ S.D) (hV : 2 * ρ ≤ S.r u Vs)
    (hZ : ∀ v, u < v → v ≤ Vs → ρ ≤ S.r u v → S.Z u v ≤ 2 * S.r u v ^ (-p))
    (huv : u < v) (hvV : v ≤ Vs) (hrv : ρ ≤ S.r u v) :
    |S.r u v * S.th u v| ≤ (√(32 / 3 * M + 8) + 4) * √(S.r u v) := by
  have hρ0 : 0 < ρ := by linarith
  obtain ⟨b, hb1, hb2, hbr⟩ := exists_r_eq S h hρ0.le (by linarith : ρ ≤ S.r u Vs)
  obtain ⟨c, hc1, hc2, hcr⟩ := exists_r_eq S h (by linarith : (0 : ℝ) ≤ 2 * ρ) hV
  have hbD : (u, b) ∈ S.D := S.mem_v h hb1 hb2
  have hub : u < b := S.lt_of_r_pos hbD (by rw [hbr]; exact hρ0)
  have hbc : b ≤ c := by
    by_contra hlt
    push Not at hlt
    have := S.r_le_v hbD hc1 hlt.le
    linarith
  have hbv : b ≤ v := by
    by_contra hlt
    push Not at hlt
    have := S.r_lt_v hbD huv.le hlt
    linarith
  have h1 := rth_start S hM0 hM hp hρ hρM (S.mem_v h hc1 hc2) hub hbc hc2 hbr hcr hZ
  have h2 := rth_diff S hp hρ (S.mem_v h huv.le hvV) hub hbv hvV hbr.ge hZ
  have h3 : √ρ ≤ √(S.r u v) := Real.sqrt_le_sqrt hrv
  have h4 := abs_sub_abs_le_abs_sub (S.r u v * S.th u v) (S.r u b * S.th u b)
  have h5 : 0 ≤ √(S.r u b) := Real.sqrt_nonneg _
  have h6 : √(32 / 3 * M + 8) * √ρ ≤ √(32 / 3 * M + 8) * √(S.r u v) :=
    mul_le_mul_of_nonneg_left h3 (Real.sqrt_nonneg _)
  linarith

/-- The source `f⁻¹ θ (θ² - 3μ)` is small compared with `r^{-p}` for large `r`. -/
lemma src_le {M p ρ C u v : ℝ} (hM0 : 0 ≤ M) (hM : S.MassBdd M) (hp1 : p ≤ 1) (hρ : 1 ≤ ρ)
    (hρM : 8 * M ≤ ρ) (hC : 0 ≤ C) (hρC : (3 * (4 / 3 * C * (C ^ 2 + 6 * M))) ^ 2 ≤ ρ)
    (h : (u, v) ∈ S.D) (huv : u < v) (hr : ρ ≤ S.r u v)
    (hth : |S.r u v * S.th u v| ≤ C * √(S.r u v)) :
    |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / S.f u v| ≤ 1 / 3 * S.r u v ^ (-p) := by
  have hf := f_ge S hM hρM h huv hr
  have hrp : 0 < S.r u v := S.r_pos h huv
  have hm := hM u v h
  have hm0 := S.m_nonneg h
  have hr1 : 1 ≤ S.r u v := hρ.trans hr
  obtain ⟨x, hx, hxr⟩ : ∃ x : ℝ, 0 < x ∧ S.r u v = x ^ 2 :=
    ⟨√(S.r u v), Real.sqrt_pos.2 hrp, (Real.sq_sqrt hrp.le).symm⟩
  have hsx : √(S.r u v) = x := by rw [hxr]; exact Real.sqrt_sq hx.le
  have hC3 : 0 ≤ 4 / 3 * C * (C ^ 2 + 6 * M) := by positivity
  -- `3 C₃ ≤ √r`
  have h1 : 3 * (4 / 3 * C * (C ^ 2 + 6 * M)) ≤ x := by
    have : (3 * (4 / 3 * C * (C ^ 2 + 6 * M))) ^ 2 ≤ x ^ 2 := by rw [← hxr]; exact hρC.trans hr
    exact le_of_sq_le_sq this hx.le
  -- the bound of `θ`
  have h2 : |S.th u v| ≤ C / x := by
    rw [abs_mul, abs_of_pos hrp, hsx, hxr] at hth
    rw [le_div_iff₀ hx]
    have : x * (|S.th u v| * x) ≤ x * C := by nlinarith
    exact le_of_mul_le_mul_left this hx
  have h3 : |S.th u v ^ 2 - 3 * S.mu u v| ≤ (C ^ 2 + 6 * M) / x ^ 2 := by
    have h4 : S.th u v ^ 2 ≤ C ^ 2 / x ^ 2 := by
      have := pow_le_pow_left₀ (abs_nonneg _) h2 2
      rwa [sq_abs, div_pow] at this
    have h5 : S.mu u v ≤ 2 * M / x ^ 2 := by
      unfold DSol.mu
      rw [hxr]
      exact div_le_div_of_nonneg_right (by linarith) (by positivity)
    have h6 := S.mu_nonneg h
    have h7 : (C ^ 2 + 6 * M) / x ^ 2 = C ^ 2 / x ^ 2 + 3 * (2 * M / x ^ 2) := by ring
    have h8 : 0 ≤ C ^ 2 / x ^ 2 := by positivity
    rw [h7, abs_le]
    constructor
    · nlinarith [sq_nonneg (S.th u v)]
    · linarith
  have h4 : |S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / S.f u v| ≤
      C / x * ((C ^ 2 + 6 * M) / x ^ 2) / (3 / 4) := by
    rw [abs_div, abs_mul, abs_of_pos (S.f_pos' h huv)]
    have h5 : |S.th u v| * |S.th u v ^ 2 - 3 * S.mu u v| ≤ C / x * ((C ^ 2 + 6 * M) / x ^ 2) :=
      mul_le_mul h2 h3 (abs_nonneg _) (by positivity)
    exact div_le_div₀ (by positivity) h5 (by norm_num) hf
  have h5 : C / x * ((C ^ 2 + 6 * M) / x ^ 2) / (3 / 4) ≤ 1 / 3 * (x ^ 2)⁻¹ := by
    have h6 : C / x * ((C ^ 2 + 6 * M) / x ^ 2) / (3 / 4) =
        (4 / 3 * C * (C ^ 2 + 6 * M)) / x * (x ^ 2)⁻¹ := by
      field_simp
    rw [h6]
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    rw [div_le_iff₀ hx]
    linarith
  have h6 : (x ^ 2)⁻¹ ≤ S.r u v ^ (-p) := by
    rw [← hxr, ← Real.rpow_neg_one]
    exact Real.rpow_le_rpow_of_exponent_le hr1 (by linarith)
  linarith

/-- `1 - 2μ/f ≥ 1/3` if `f ≥ 3/4`. -/
lemma coef_ge {u v : ℝ} (hf : 3 / 4 ≤ S.f u v) : 1 / 3 ≤ 1 - 2 * S.mu u v / S.f u v := by
  have h1 : 0 < S.f u v := by linarith
  have h2 : 2 * S.mu u v / S.f u v ≤ 2 / 3 := by
    rw [div_le_iff₀ h1]
    have := S.f_eq u v
    linarith
  linarith

/-- Transport of `Z ≤ r^{-p}` along one ingoing ray. -/
lemma ray {p ρ u v : ℝ} (hp : 0 < p) (hρ : 1 ≤ ρ) (hu : 1 < u) (h : (u, v) ∈ S.D)
    (hr : ρ ≤ S.r u v) (hf : ∀ x, 1 ≤ x → x ≤ u → 3 / 4 ≤ S.f x v)
    (hs : ∀ x, 1 ≤ x → x ≤ u →
      |S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / S.f x v| ≤ 1 / 3 * S.r x v ^ (-p))
    (h0 : S.Z 1 v ≤ S.r 1 v ^ (-p)) : S.Z u v ≤ S.r u v ^ (-p) := by
  have huv : u < v := S.lt_of_r_pos h (by linarith)
  have hD : ∀ x, 1 ≤ x → x ≤ u → (x, v) ∈ S.D := fun x hx hxu => S.mem_u h hx hxu
  have hrc : ContinuousOn (fun x => S.r x v) (Icc 1 u) := DSol.contOn_u S.cont_r h
  have hac : ContinuousOn (fun x => S.da x v) (Icc 1 u) := DSol.contOn_u S.cont_da h
  have hrp : ∀ x, 1 ≤ x → x ≤ u → 0 < S.r x v := fun x hx hxu =>
    S.r_pos (hD x hx hxu) (hxu.trans_lt huv)
  have key := abs_barrier (F := fun x => S.r x v * S.da x v) (G := fun x => S.r x v ^ (-p))
    (F' := fun x => (-S.nu x v / S.r x v) *
        (-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) +
          S.th x v * (S.th x v ^ 2 - 3 * S.mu x v) / S.f x v))
    (G' := fun x => S.nu x v * (-p) * S.r x v ^ (-p - 1)) (a := 1) (b := u)
    (hrc.mul hac)
    (hrc.rpow_const (fun x hx => Or.inl (hrp x hx.1 hx.2).ne'))
    (fun x hx => S.rda_u (hD x hx.1.le hx.2.le) hx.1 (hx.2.trans huv))
    (fun x hx => (S.r_u x v (hD x hx.1.le hx.2.le) hx.1 (hx.2.trans huv)).rpow_const
      (Or.inl (hrp x hx.1.le hx.2.le).ne'))
    (by
      rw [S.Z_eq (hD 1 le_rfl hu.le)]
      exact h0)
    (by
      intro x hx hlt
      have h1 := hrp x hx.1.le hx.2.le
      have h2 := S.nu_neg x v (hD x hx.1.le hx.2.le)
      have h3 := coef_ge S (hf x hx.1.le hx.2.le)
      have h4 := (abs_le.1 (hs x hx.1.le hx.2.le)).2
      have h5 : 0 < S.r x v ^ (-p) := Real.rpow_pos_of_pos h1 _
      have h6 : 0 < S.r x v ^ (-p - 1) := Real.rpow_pos_of_pos h1 _
      have h7 : 0 ≤ S.nu x v * (-p) * S.r x v ^ (-p - 1) := by
        have : 0 < (-S.nu x v) * p * S.r x v ^ (-p - 1) := by
          have : 0 < -S.nu x v := by linarith
          positivity
        linarith
      refine le_trans ?_ h7
      apply mul_nonpos_of_nonneg_of_nonpos (div_nonneg (by linarith) h1.le)
      nlinarith)
    (by
      intro x hx hlt
      have h1 := hrp x hx.1.le hx.2.le
      have h2 := S.nu_neg x v (hD x hx.1.le hx.2.le)
      have h3 := coef_ge S (hf x hx.1.le hx.2.le)
      have h4 := (abs_le.1 (hs x hx.1.le hx.2.le)).1
      have h5 : 0 < S.r x v ^ (-p) := Real.rpow_pos_of_pos h1 _
      have h6 : 0 < S.r x v ^ (-p - 1) := Real.rpow_pos_of_pos h1 _
      have h7 : 0 ≤ S.nu x v * (-p) * S.r x v ^ (-p - 1) := by
        have : 0 < (-S.nu x v) * p * S.r x v ^ (-p - 1) := by
          have : 0 < -S.nu x v := by linarith
          positivity
        linarith
      refine le_trans ?_ h7
      rw [neg_nonpos]
      apply mul_nonneg (div_nonneg (by linarith) h1.le)
      nlinarith)
    u ⟨hu.le, le_rfl⟩
  rw [← S.Z_eq h]
  exact key

/-- The bootstrap: `Z ≤ r^{-p}` for `r ≥ ρ`, on the cones `C_u` with `u ≤ U`, if these are in the
domain and the last one reaches the radius `2ρ`. -/
lemma Z_le {M p ρ C U V : ℝ} (hM0 : 0 ≤ M) (hM : S.MassBdd M) (hU : S.ConesTo U) (hU1 : 1 ≤ U)
    (hUV : U ≤ V) (hrV : 2 * ρ ≤ S.r U V) (hp : 1 / 2 < p) (hp1 : p ≤ 1)
    (hρ : 1 ≤ ρ) (hρM : 8 * M ≤ ρ) (hC : C = √(32 / 3 * M + 8) + 4)
    (hρC : (3 * (4 / 3 * C * (C ^ 2 + 6 * M))) ^ 2 ≤ ρ)
    (hdata : ∀ v, 1 ≤ v → ρ ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p)) {u0 v0 : ℝ}
    (hu0 : 1 ≤ u0) (huU : u0 ≤ U) (huv0 : u0 < v0) (hr0 : ρ ≤ S.r u0 v0) :
    S.Z u0 v0 ≤ S.r u0 v0 ^ (-p) := by
  have hρ0 : 0 < ρ := by linarith
  have hC0 : 0 ≤ C := by rw [hC]; positivity
  set Vs := max v0 V with hVs
  have hv0s : v0 ≤ Vs := le_max_left _ _
  have hVVs : V ≤ Vs := le_max_right _ _
  have hUD : (U, Vs) ∈ S.D := hU U Vs hU1 le_rfl (hUV.trans hVVs)
  have hD0 : (u0, Vs) ∈ S.D := hU u0 Vs hu0 huU (huv0.le.trans hv0s)
  -- every cone up to `Vs` reaches the radius `2ρ`
  have hVx : ∀ x, 1 ≤ x → x ≤ u0 → 2 * ρ ≤ S.r x Vs := fun x hx hxu =>
    (hrV.trans (S.r_le_v hUD hUV hVVs)).trans (S.r_le_u hUD hx (hxu.trans huU))
  set K : Set (ℝ × ℝ) :=
    {q | 1 ≤ q.1 ∧ q.1 ≤ u0 ∧ q.1 ≤ q.2 ∧ q.2 ≤ Vs ∧ ρ ≤ S.r q.1 q.2} with hK
  have hKD : K ⊆ S.D := fun q hq =>
    S.tri_sub hD0 ⟨hq.1, hq.2.1, hq.2.2.1, hq.2.2.2.1⟩
  -- `Z r^p ≤ c` and `Z ≤ c r^{-p}` are equivalent
  have hequiv : ∀ u v c, 0 < S.r u v →
      (S.Z u v * S.r u v ^ p ≤ c ↔ S.Z u v ≤ c * S.r u v ^ (-p)) := by
    intro u v c hr
    rw [Real.rpow_neg hr.le, ← div_eq_mul_inv, le_div_iff₀ (Real.rpow_pos_of_pos hr p)]
  have key := bootstrap_compact (K := K) (isCompact_K S hD0 ρ) (a := 1) (b := u0)
    (fun u v h => ⟨h.1, h.2.1⟩)
    (fun u v h x hx hxu => ⟨hx, hxu.trans h.2.1, hxu.trans h.2.2.1, h.2.2.2.1,
      h.2.2.2.2.trans (S.r_le_u (hKD h) hx hxu)⟩)
    (F := fun u v => S.Z u v * S.r u v ^ p)
    ((S.cont_Z.mono hKD).mul ((S.cont_r.mono hKD).rpow_const (fun q hq => Or.inl
      (hρ0.trans_le hq.2.2.2.2).ne')))
    (by
      intro v hv
      have h1 : 0 < S.r 1 v := hρ0.trans_le hv.2.2.2.2
      rw [hequiv 1 v 1 h1, one_mul]
      exact hdata v hv.2.2.1 hv.2.2.2.2)
    (by
      intro u hu huu hyp v hv
      have hvD : (u, v) ∈ S.D := hKD hv
      have hvV : v ≤ Vs := hv.2.2.2.1
      have hr : ρ ≤ S.r u v := hv.2.2.2.2
      have huv : u < v := S.lt_of_r_pos hvD (by linarith)
      have hr' : ∀ x, 1 ≤ x → x ≤ u → ρ ≤ S.r x v := fun x hx hxu =>
        hr.trans (S.r_le_u hvD hx hxu)
      have hZ2 : ∀ x, 1 ≤ x → x ≤ u → ∀ y, x < y → y ≤ Vs → ρ ≤ S.r x y →
          S.Z x y ≤ 2 * S.r x y ^ (-p) := by
        intro x hx hxu y hxy hyV hrxy
        rw [← hequiv x y 2 (hρ0.trans_le hrxy)]
        exact hyp x y hxu ⟨hx, hxu.trans huu, hxy.le, hyV, hrxy⟩
      rw [hequiv u v 1 (hρ0.trans_le hr), one_mul]
      refine ray S (by linarith) hρ hu hvD hr
        (fun x hx hxu => f_ge S hM hρM (S.mem_u hvD hx hxu) (hxu.trans_lt huv) (hr' x hx hxu))
        (fun x hx hxu => ?_) (hdata v (hu.le.trans huv.le) (hr' 1 le_rfl hu.le))
      refine src_le S hM0 hM hp1 hρ hρM hC0 hρC (S.mem_u hvD hx hxu) (hxu.trans_lt huv)
        (hr' x hx hxu) ?_
      rw [hC]
      exact rth_le S hM0 hM hp hρ hρM (S.mem_u hD0 hx (hxu.trans huu)) (hVx x hx (hxu.trans huu))
        (hZ2 x hx hxu) (hxu.trans_lt huv) hvV (hr' x hx hxu))
    u0 v0 ⟨hu0, le_rfl, huv0.le, hv0s, hr0⟩
  rw [hequiv u0 v0 1 (hρ0.trans_le hr0), one_mul] at key
  exact key

end DomExterior

/-- Lemma 6. The radius `Rb` depends only on `M`, `p` and `R1`. -/
theorem DSol.exterior_uniform {M p R1 : ℝ} (hM0 : 0 ≤ M) (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8) :
    ∃ Rb : ℝ, 1 ≤ Rb ∧ 8 * M ≤ Rb ∧ ∀ (S : DSol) (U V : ℝ), S.MassBdd M → S.ConesTo U →
      1 ≤ U → U ≤ V → 2 * Rb ≤ S.r U V →
      (∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.Z 1 v ≤ S.r 1 v ^ (-p)) →
      ∀ u v, 1 ≤ u → u ≤ U → u < v → Rb ≤ S.r u v → S.Z u v ≤ S.r u v ^ (-p) := by
  set C := √(32 / 3 * M + 8) + 4 with hC
  set ρ := max (max 1 (8 * M)) (max R1 ((3 * (4 / 3 * C * (C ^ 2 + 6 * M))) ^ 2)) with hρdef
  have hρ : 1 ≤ ρ := (le_max_left _ _).trans (le_max_left _ _)
  have hρM : 8 * M ≤ ρ := (le_max_right _ _).trans (le_max_left _ _)
  have hρR : R1 ≤ ρ := (le_max_left _ _).trans (le_max_right _ _)
  have hρC : (3 * (4 / 3 * C * (C ^ 2 + 6 * M))) ^ 2 ≤ ρ :=
    (le_max_right _ _).trans (le_max_right _ _)
  exact ⟨ρ, hρ, hρM, fun S U V hM hU hU1 hUV hrV hdata u v hu huU huv hr =>
    DomExterior.Z_le S hM0 hM hU hU1 hUV hrV hp (by linarith) hρ hρM hC hρC
      (fun w hw hrw => hdata w hw (hρR.trans hrw)) hu huU huv hr⟩

end ScalarCollapse
