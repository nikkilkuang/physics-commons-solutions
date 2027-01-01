import ScalarCollapse.Decay
import ScalarCollapse.Early
import ScalarCollapse.FinalAux
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

/-!
# Sections 6.2 and 6.3: scattering in BV, and no blow-up at infinity

All integrals are lower Lebesgue integrals of `ENNReal.ofReal |...|`, so upper bounds need no
measurability. On a cone `u ≥ us` every integrand is bounded by `K λ r^(-1/4) L^(-3/4-e)` for `r ≤ L`
and by `K λ r^(-1-p) L^(p-e)` for `L ≤ r`; `Final.lint_cone` (in `FinalAux.lean`) then bounds the
integral over the cone by `16 K L^(-e)`. Here `e = 7/4` for `I2` and `I3`, `e = 1` for `final_bv1`,
`e = p` for `final_bv2`. On a cone `u ≤ us` the bound is `K λ (1+r)^(-3/2)`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Sol

/-- `∂_v λ ∂_u φ - ∂_u λ ∂_v φ` in terms of the internal quantities. -/
def I2 (S : Sol) (u v : ℝ) : ℝ :=
  S.lam u v * S.dl u v * (S.nu u v * S.ze u v / S.r u v) -
    S.q u v * S.lam u v * S.nu u v * (S.lam u v * S.th u v / S.r u v)

/-- `∂_u φ ∂_v β - ∂_v φ ∂_u β` in terms of the internal quantities. -/
def I3 (S : Sol) (u v : ℝ) : ℝ :=
  S.nu u v * S.ze u v / S.r u v * (-(S.lam u v * S.q u v * S.ze u v)) -
    S.lam u v * S.th u v / S.r u v * (S.nu u v * S.db u v)

end Sol

namespace Final

/-! ### Pointwise bounds -/

lemma abs_I2_le (S : Sol) {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) (hl1 : S.lam u v ≤ 1 / 2) :
    |S.I2 u v| ≤ S.lam u v * (-S.nu u v) *
      (|S.dl u v| * |S.ze u v| / S.r u v + S.q u v * |S.th u v| / S.r u v) := by
  have hr := S.r_pos hu huv
  have hl := S.lam_pos u v hu huv.le
  have hn : 0 < -S.nu u v := by linarith [S.nu_neg u v hu huv.le]
  have hq := S.q_nonneg hu huv
  have e1 : S.I2 u v = S.lam u v * (-S.nu u v) *
      (-(S.dl u v * S.ze u v / S.r u v) + S.q u v * (S.lam u v * S.th u v) / S.r u v) := by
    unfold Sol.I2; ring
  rw [e1, abs_mul, abs_of_pos (mul_pos hl hn)]
  refine mul_le_mul_of_nonneg_left ?_ (mul_pos hl hn).le
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_neg, abs_div, abs_mul, abs_of_pos hr]
  · rw [abs_div, abs_mul, abs_of_nonneg hq, abs_mul, abs_of_pos hl, abs_of_pos hr]
    refine div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left ?_ hq) hr.le
    have := mul_le_mul_of_nonneg_right hl1 (abs_nonneg (S.th u v))
    linarith [abs_nonneg (S.th u v)]

lemma abs_I3_le (S : Sol) {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    |S.I3 u v| ≤ S.lam u v * (-S.nu u v) *
      (S.q u v * (|S.ze u v| * |S.ze u v|) / S.r u v +
        |S.th u v| * |S.db u v| / S.r u v) := by
  have hr := S.r_pos hu huv
  have hl := S.lam_pos u v hu huv.le
  have hn : 0 < -S.nu u v := by linarith [S.nu_neg u v hu huv.le]
  have hq := S.q_nonneg hu huv
  have e1 : S.I3 u v = S.lam u v * (-S.nu u v) *
      (S.q u v * (S.ze u v * S.ze u v) / S.r u v + S.th u v * S.db u v / S.r u v) := by
    unfold Sol.I3; ring
  rw [e1, abs_mul, abs_of_pos (mul_pos hl hn)]
  refine mul_le_mul_of_nonneg_left ?_ (mul_pos hl hn).le
  refine (abs_add_le _ _).trans (add_le_add ?_ ?_)
  · rw [abs_div, abs_mul, abs_of_nonneg hq, abs_mul, abs_of_pos hr]
  · rw [abs_div, abs_mul, abs_of_pos hr]

/-- The last step of all estimates: both terms are bounded by `D * M`, and `-ν ≤ C n`. -/
lemma combine {G lam nu n C X Y D M : ℝ} (hG : G ≤ lam * nu * (X + Y)) (hlam : 0 ≤ lam)
    (hnu0 : 0 ≤ nu) (hnu : nu ≤ C * n) (hX : X ≤ D * M) (hY : Y ≤ D * M) (hDM : 0 ≤ D * M) :
    G ≤ 2 * D * C * n * lam * M := by
  have h1 : lam * nu * (X + Y) ≤ lam * nu * (2 * (D * M)) :=
    mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hlam hnu0)
  have h2 : lam * nu ≤ lam * (C * n) := mul_le_mul_of_nonneg_left hnu hlam
  have h3 : lam * nu * (2 * (D * M)) ≤ lam * (C * n) * (2 * (D * M)) :=
    mul_le_mul_of_nonneg_right h2 (by linarith)
  calc G ≤ lam * (C * n) * (2 * (D * M)) := hG.trans (h1.trans h3)
    _ = 2 * D * C * n * lam * M := by ring

/-- Enlarge the constant and change the monomial. -/
lemma weaken {x C D m M : ℝ} (hx : x ≤ C * m) (hCD : C ≤ D) (hD : 0 ≤ D) (hm : 0 ≤ m)
    (hmM : m ≤ M) : x ≤ D * M :=
  hx.trans ((mul_le_mul_of_nonneg_right hCD hm).trans (mul_le_mul_of_nonneg_left hmM hD))

/-! ### The bounds of `Decay` as monomials `C r^a L^b` -/

section late

variable {S : Sol} {p us C u v : ℝ}

lemma rpow_add_le_L {r L s : ℝ} (hr : 0 ≤ r) (hL : 0 < L) (hs : 0 ≤ s) :
    (r + L) ^ (-s) ≤ L ^ (-s) :=
  Real.rpow_le_rpow_of_nonpos hL (by linarith) (by linarith)

lemma rpow_add_le_r {r L s : ℝ} (hr : 0 < r) (hL : 0 ≤ L) (hs : 0 ≤ s) :
    (r + L) ^ (-s) ≤ r ^ (-s) :=
  Real.rpow_le_rpow_of_nonpos hr (by linarith) (by linarith)

/-- `|dl|` in region I (true everywhere). -/
lemma dl_I (hD : S.Decay p us C) (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v) :
    |S.dl u v| ≤ C * (S.r u v ^ (0 : ℝ) * S.Lc us u ^ (-(2 : ℝ))) := by
  have hr := S.r_pos (hus.trans hu) huv
  have hL0 : 0 < S.Lc us u := by linarith [hD.L_ge u hu]
  have hC : 0 ≤ C := by linarith [hD.hC]
  refine (hD.dl_le u v hu huv).trans ?_
  have e1 : S.Lc us u ^ (-(2 : ℝ)) = S.Lc us u ^ (1 / 2 : ℝ) * S.Lc us u ^ (-(5 / 2 : ℝ)) := by
    rw [← Real.rpow_add hL0]; norm_num
  rw [Real.rpow_zero, one_mul, e1, mul_assoc]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (rpow_add_le_L hr.le hL0 (by norm_num)) (Real.rpow_pos_of_pos hL0 _).le) hC

/-- `|dl|` in region II (true everywhere). -/
lemma dl_II (hD : S.Decay p us C) (hus : 1 ≤ us) (hu : us ≤ u) (huv : u < v) :
    |S.dl u v| ≤ C * (S.r u v ^ (-(5 / 2 : ℝ)) * S.Lc us u ^ (1 / 2 : ℝ)) := by
  have hr := S.r_pos (hus.trans hu) huv
  have hL0 : 0 < S.Lc us u := by linarith [hD.L_ge u hu]
  have hC : 0 ≤ C := by linarith [hD.hC]
  refine (hD.dl_le u v hu huv).trans ?_
  rw [mul_assoc, mul_comm (S.r u v ^ (-(5 / 2 : ℝ)))]
  exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left
    (rpow_add_le_r hr hL0.le (by norm_num)) (Real.rpow_pos_of_pos hL0 _).le) hC

lemma db_mon (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) :
    |S.db u v| ≤ C * (S.r u v ^ (0 : ℝ) * S.Lc us u ^ (-(3 / 4 + p))) := by
  rw [Real.rpow_zero, one_mul]; exact hD.db_le u v hu huv

lemma th_I (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.r u v ≤ S.Lc us u) :
    |S.th u v| ≤ C * (S.r u v ^ (3 / 4 : ℝ) * S.Lc us u ^ (-(3 / 4 + p))) := by
  rw [← mul_assoc]; exact hD.th1 u v hu huv h

lemma th_II (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.Lc us u ≤ S.r u v) :
    |S.th u v| ≤ C * (S.r u v ^ (-p) * S.Lc us u ^ (0 : ℝ)) := by
  rw [Real.rpow_zero, mul_one]; exact hD.th2 u v hu huv h

lemma da_I (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.r u v ≤ S.Lc us u) :
    |S.da u v| ≤ C * (S.r u v ^ (-(1 / 4 : ℝ)) * S.Lc us u ^ (-(3 / 4 + p))) := by
  rw [← mul_assoc]; exact hD.da1 u v hu huv h

lemma da_II (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.Lc us u ≤ S.r u v) :
    |S.da u v| ≤ C * (S.r u v ^ (-(1 + p)) * S.Lc us u ^ (0 : ℝ)) := by
  rw [Real.rpow_zero, mul_one]; exact hD.da2 u v hu huv h

lemma q_I (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.r u v ≤ S.Lc us u) :
    S.q u v ≤ C * (S.r u v ^ (1 / 2 : ℝ) * S.Lc us u ^ (-(3 / 2 + 2 * p))) := by
  rw [← mul_assoc]; exact hD.q1 u v hu huv h

lemma q_II (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.Lc us u ≤ S.r u v) :
    S.q u v ≤ C * (S.r u v ^ (-(2 : ℝ)) * S.Lc us u ^ (1 - 2 * p)) := by
  rw [← mul_assoc]; exact hD.q2 u v hu huv h

lemma ze_I (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) (h : S.r u v ≤ S.Lc us u) :
    |S.ze u v| ≤ C * (S.r u v ^ (3 / 4 : ℝ) * S.Lc us u ^ (-(3 / 4 + p))) := by
  rw [← mul_assoc]; exact hD.ze1 u v hu huv h

lemma ze_II (hD : S.Decay p us C) (hu : us ≤ u) (huv : u < v) :
    |S.ze u v| ≤ C * (S.r u v ^ (0 : ℝ) * S.Lc us u ^ (-p)) := by
  rw [Real.rpow_zero, one_mul]; exact hD.ze2 u v hu huv

/-- Square of a monomial bound. -/
lemma mon_sq {r L x C a b : ℝ} (hr : 0 < r) (hL : 0 < L) (hx0 : 0 ≤ x)
    (hx : x ≤ C * (r ^ a * L ^ b)) : x * x ≤ C * C * (r ^ (a + a) * L ^ (b + b)) := by
  have h := mul_le_mul hx hx hx0 (hx0.trans hx)
  rw [Real.rpow_add hr, Real.rpow_add hL]
  calc x * x ≤ _ := h
    _ = _ := by ring

end late

/-! ### The cones `u ≥ us` -/

lemma late_I2 (S : Sol) {p us B C u : ℝ} (hS : S.Small p us B) (hD : S.Decay p us C)
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) (hu : us ≤ u) :
    ∫⁻ v in Ioi u, ENNReal.ofReal |S.I2 u v| ≤
      ENNReal.ofReal (16 * (2 * (C * C) * C * (-S.nu u u)) * S.Lc us u ^ (-(7 / 4 : ℝ))) := by
  have hus := hS.hus
  have hp := hS.hp
  have hp1 := hS.hp1
  have hu1 : 1 ≤ u := hus.trans hu
  have hL := hD.L_ge u hu
  have hL0 : 0 < S.Lc us u := by linarith
  have hC0 : 0 ≤ C := by linarith [hD.hC]
  have hCC : 0 ≤ C * C := mul_nonneg hC0 hC0
  have hn : 0 ≤ -S.nu u u := by linarith [S.nu_neg u u hu1 le_rfl]
  refine lint_cone S hu1 hL hp hp1 (by positivity) ?_ ?_
  · intro v hv hrL
    have hr := S.r_pos hu1 hv
    have hl := S.lam_pos u v hu1 hv.le
    have hnu : 0 ≤ -S.nu u v := by linarith [S.nu_neg u v hu1 hv.le]
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    refine combine (abs_I2_le S hu1 hv (hlam u v hu1 hv.le)) hl.le hnu (hD.nu_le u v hu hv.le)
      ?_ ?_ (mul_nonneg hCC (pr _ _))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (dl_I hD hus hu hv)
        (ze_I hD hu hv hrL)) le_rfl hCC (pr _ _)
        (mono_I hr hL hrL (by linarith) (by linarith))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (q_I hD hu hv hrL)
        (th_I hD hu hv hrL)) le_rfl hCC (pr _ _)
        (mono_I hr hL hrL (by linarith) (by linarith))
  · intro v hv hLr
    have hr := S.r_pos hu1 hv
    have hl := S.lam_pos u v hu1 hv.le
    have hnu : 0 ≤ -S.nu u v := by linarith [S.nu_neg u v hu1 hv.le]
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    refine combine (abs_I2_le S hu1 hv (hlam u v hu1 hv.le)) hl.le hnu (hD.nu_le u v hu hv.le)
      ?_ ?_ (mul_nonneg hCC (pr _ _))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (dl_II hD hus hu hv)
        (ze_II hD hu hv)) le_rfl hCC (pr _ _)
        (mono_II hL hLr (by linarith) (by linarith))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (q_II hD hu hv hLr)
        (th_II hD hu hv hLr)) le_rfl hCC (pr _ _)
        (mono_II hL hLr (by linarith) (by linarith))

lemma late_I3 (S : Sol) {p us B C u : ℝ} (hS : S.Small p us B) (hD : S.Decay p us C)
    (hu : us ≤ u) :
    ∫⁻ v in Ioi u, ENNReal.ofReal |S.I3 u v| ≤
      ENNReal.ofReal (16 * (2 * (C * (C * C)) * C * (-S.nu u u)) *
        S.Lc us u ^ (-(7 / 4 : ℝ))) := by
  have hus := hS.hus
  have hp := hS.hp
  have hp1 := hS.hp1
  have hu1 : 1 ≤ u := hus.trans hu
  have hL := hD.L_ge u hu
  have hL0 : 0 < S.Lc us u := by linarith
  have hC1 := hD.hC
  have hC0 : 0 ≤ C := by linarith
  have hCC : 0 ≤ C * C := mul_nonneg hC0 hC0
  have hCCC : 0 ≤ C * (C * C) := mul_nonneg hC0 hCC
  have hle : C * C ≤ C * (C * C) := le_mul_of_one_le_left hCC hC1
  have hn : 0 ≤ -S.nu u u := by linarith [S.nu_neg u u hu1 le_rfl]
  refine lint_cone S hu1 hL hp hp1 (by positivity) ?_ ?_
  · intro v hv hrL
    have hr := S.r_pos hu1 hv
    have hl := S.lam_pos u v hu1 hv.le
    have hnu : 0 ≤ -S.nu u v := by linarith [S.nu_neg u v hu1 hv.le]
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    refine combine (abs_I3_le S hu1 hv) hl.le hnu (hD.nu_le u v hu hv.le)
      ?_ ?_ (mul_nonneg hCCC (pr _ _))
    · exact weaken (mon_mul_div hr hL0 (mul_nonneg (abs_nonneg _) (abs_nonneg _)) hC0
        (q_I hD hu hv hrL) (mon_sq hr hL0 (abs_nonneg _) (ze_I hD hu hv hrL)))
        le_rfl hCCC (pr _ _) (mono_I hr hL hrL (by linarith) (by linarith))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (th_I hD hu hv hrL)
        (db_mon hD hu hv)) hle hCCC (pr _ _)
        (mono_I hr hL hrL (by linarith) (by linarith))
  · intro v hv hLr
    have hr := S.r_pos hu1 hv
    have hl := S.lam_pos u v hu1 hv.le
    have hnu : 0 ≤ -S.nu u v := by linarith [S.nu_neg u v hu1 hv.le]
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    refine combine (abs_I3_le S hu1 hv) hl.le hnu (hD.nu_le u v hu hv.le)
      ?_ ?_ (mul_nonneg hCCC (pr _ _))
    · exact weaken (mon_mul_div hr hL0 (mul_nonneg (abs_nonneg _) (abs_nonneg _)) hC0
        (q_II hD hu hv hLr) (mon_sq hr hL0 (abs_nonneg _) (ze_II hD hu hv)))
        le_rfl hCCC (pr _ _) (mono_II hL hLr (by linarith) (by linarith))
    · exact weaken (mon_mul_div hr hL0 (abs_nonneg _) hC0 (th_II hD hu hv hLr)
        (db_mon hD hu hv)) hle hCCC (pr _ _)
        (mono_II hL hLr (by linarith) (by linarith))

lemma late_dl (S : Sol) {p us B C u : ℝ} (hS : S.Small p us B) (hD : S.Decay p us C)
    (hu : us ≤ u) :
    ∫⁻ v in Ioi u, ENNReal.ofReal |S.dl u v| ≤
      ENNReal.ofReal (16 * (C * C) * S.Lc us u ^ (-(1 : ℝ))) := by
  have hus := hS.hus
  have hp := hS.hp
  have hp1 := hS.hp1
  have hu1 : 1 ≤ u := hus.trans hu
  have hL := hD.L_ge u hu
  have hL0 : 0 < S.Lc us u := by linarith
  have hC0 : 0 ≤ C := by linarith [hD.hC]
  have hCC : 0 ≤ C * C := mul_nonneg hC0 hC0
  -- `1 ≤ C λ`
  have key : ∀ v, u < v → ∀ M : ℝ, 0 ≤ M → |S.dl u v| ≤ C * M →
      |S.dl u v| ≤ C * C * S.lam u v * M := by
    intro v hv M hM h
    have h1 := hD.lam_ge u v hu hv.le
    have h2 : C * M * 1 ≤ C * M * (C * S.lam u v) :=
      mul_le_mul_of_nonneg_left h1 (mul_nonneg hC0 hM)
    calc |S.dl u v| ≤ C * M * (C * S.lam u v) := by linarith
      _ = C * C * S.lam u v * M := by ring
  refine lint_cone S hu1 hL hp hp1 hCC ?_ ?_
  · intro v hv hrL
    have hr := S.r_pos hu1 hv
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    exact key v hv _ (pr _ _) (weaken (dl_I hD hus hu hv) le_rfl hC0 (pr _ _)
      (mono_I hr hL hrL (by linarith) (by linarith)))
  · intro v hv hLr
    have hr := S.r_pos hu1 hv
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    exact key v hv _ (pr _ _) (weaken (dl_II hD hus hu hv) le_rfl hC0 (pr _ _)
      (mono_II hL hLr (by linarith) (by linarith)))

lemma late_bv2 (S : Sol) {p us B C u : ℝ} (hS : S.Small p us B) (hD : S.Decay p us C)
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) (hu : us ≤ u) :
    ∫⁻ v in Ioi u,
      ENNReal.ofReal |S.lam u v * S.dl u v * S.al u v + S.lam u v ^ 2 * S.da u v| ≤
      ENNReal.ofReal (16 * (C * C + C) * S.Lc us u ^ (-p)) := by
  have hus := hS.hus
  have hp := hS.hp
  have hp1 := hS.hp1
  have hu1 : 1 ≤ u := hus.trans hu
  have hL := hD.L_ge u hu
  have hL0 : 0 < S.Lc us u := by linarith
  have hC0 : 0 ≤ C := by linarith [hD.hC]
  have key : ∀ v, u < v → ∀ M : ℝ, 0 ≤ M → |S.dl u v| ≤ C * M → |S.da u v| ≤ C * M →
      |S.lam u v * S.dl u v * S.al u v + S.lam u v ^ 2 * S.da u v| ≤
        (C * C + C) * S.lam u v * M := by
    intro v hv M hM h1 h2
    have hl := S.lam_pos u v hu1 hv.le
    have hl1 : S.lam u v ≤ 1 := by linarith [hlam u v hu1 hv.le]
    have h3 := hD.al_le u v hu hv
    have hCM : 0 ≤ C * M := mul_nonneg hC0 hM
    have e1 : |S.lam u v * S.dl u v * S.al u v| ≤ S.lam u v * (C * M * C) := by
      rw [mul_assoc, abs_mul, abs_of_pos hl, abs_mul]
      exact mul_le_mul_of_nonneg_left (mul_le_mul h1 h3 (abs_nonneg _) hCM) hl.le
    have e2 : |S.lam u v ^ 2 * S.da u v| ≤ S.lam u v * (C * M) := by
      rw [pow_two, mul_assoc, abs_mul, abs_of_pos hl, abs_mul, abs_of_pos hl]
      refine mul_le_mul_of_nonneg_left ?_ hl.le
      calc S.lam u v * |S.da u v| ≤ 1 * |S.da u v| :=
            mul_le_mul_of_nonneg_right hl1 (abs_nonneg _)
        _ ≤ C * M := by linarith
    calc _ ≤ |S.lam u v * S.dl u v * S.al u v| + |S.lam u v ^ 2 * S.da u v| := abs_add_le _ _
      _ ≤ S.lam u v * (C * M * C) + S.lam u v * (C * M) := add_le_add e1 e2
      _ = (C * C + C) * S.lam u v * M := by ring
  refine lint_cone S hu1 hL hp hp1 (by positivity) ?_ ?_
  · intro v hv hrL
    have hr := S.r_pos hu1 hv
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    exact key v hv _ (pr _ _)
      (weaken (dl_I hD hus hu hv) le_rfl hC0 (pr _ _)
        (mono_I hr hL hrL (by linarith) (by linarith)))
      (weaken (da_I hD hu hv hrL) le_rfl hC0 (pr _ _)
        (mono_I hr hL hrL (by linarith) (by linarith)))
  · intro v hv hLr
    have hr := S.r_pos hu1 hv
    have pr : ∀ a b : ℝ, 0 ≤ S.r u v ^ a * S.Lc us u ^ b := fun a b =>
      mul_nonneg (Real.rpow_pos_of_pos hr _).le (Real.rpow_pos_of_pos hL0 _).le
    exact key v hv _ (pr _ _)
      (weaken (dl_II hD hus hu hv) le_rfl hC0 (pr _ _)
        (mono_II hL hLr (by linarith) (by linarith)))
      (weaken (da_II hD hu hv hLr) le_rfl hC0 (pr _ _)
        (mono_II hL hLr (by linarith) (by linarith)))

/-! ### The cones `u ≤ us` -/

/-- For `r ≥ 1/C` powers of `r` between `r^(-9/2)` and `r^(-3/2)` are bounded by `C³ r^(-3/2)`. -/
lemma mono_far {r C a : ℝ} (hr : 0 < r) (hC : 1 ≤ C) (h1 : 1 ≤ C * r) (h2 : a ≤ -(3 / 2))
    (h3 : -(9 / 2) ≤ a) : r ^ a ≤ C ^ 3 * r ^ (-(3 / 2 : ℝ)) := by
  have hC0 : 0 < C := by linarith
  have e1 : (C * r) ^ a ≤ (C * r) ^ (-(3 / 2 : ℝ)) := Real.rpow_le_rpow_of_exponent_le h1 h2
  rw [Real.mul_rpow hC0.le hr.le, Real.mul_rpow hC0.le hr.le] at e1
  have p1 : 0 < C ^ (-a) := Real.rpow_pos_of_pos hC0 _
  have p2 : 0 < r ^ (-(3 / 2 : ℝ)) := Real.rpow_pos_of_pos hr _
  have e2 : C ^ (-a) * C ^ a = 1 := by
    rw [← Real.rpow_add hC0, neg_add_cancel, Real.rpow_zero]
  have e3 : C ^ (-a) * C ^ (-(3 / 2 : ℝ)) ≤ C ^ 3 := by
    rw [← Real.rpow_add hC0, ← Real.rpow_natCast C 3]
    exact Real.rpow_le_rpow_of_exponent_le hC (by push_cast; linarith)
  calc r ^ a = C ^ (-a) * (C ^ a * r ^ a) := by rw [← mul_assoc, e2, one_mul]
    _ ≤ C ^ (-a) * (C ^ (-(3 / 2 : ℝ)) * r ^ (-(3 / 2 : ℝ))) :=
        mul_le_mul_of_nonneg_left e1 p1.le
    _ = C ^ (-a) * C ^ (-(3 / 2 : ℝ)) * r ^ (-(3 / 2 : ℝ)) := by ring
    _ ≤ C ^ 3 * r ^ (-(3 / 2 : ℝ)) := mul_le_mul_of_nonneg_right e3 p2.le

lemma early_bounds (S : Sol) {us C : ℝ} (hus : 1 ≤ us) (hE : S.Early us C)
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) :
    ∃ K, 0 ≤ K ∧ ∀ u v, 1 ≤ u → u ≤ us → u < v →
      |S.I2 u v| ≤ K * S.lam u v * (1 + S.r u v) ^ (-(3 / 2 : ℝ)) ∧
      |S.I3 u v| ≤ K * S.lam u v * (1 + S.r u v) ^ (-(3 / 2 : ℝ)) := by
  have hC1 := hE.hC
  have hC0 : 0 ≤ C := by linarith
  obtain ⟨R1, hR1⟩ : ∃ R1, R1 = S.r 1 (us + 1) := ⟨_, rfl⟩
  have hR10 : 0 ≤ R1 := by rw [hR1]; exact S.r_nonneg le_rfl (by linarith)
  obtain ⟨a1, ha1⟩ : ∃ a1, a1 = (1 + R1) ^ (3 / 2 : ℝ) := ⟨_, rfl⟩
  obtain ⟨a2, ha2⟩ : ∃ a2, a2 = (1 + C) ^ (3 / 2 : ℝ) := ⟨_, rfl⟩
  have ha10 : 0 < a1 := by rw [ha1]; exact Real.rpow_pos_of_pos (by linarith) _
  have ha20 : 0 < a2 := by rw [ha2]; exact Real.rpow_pos_of_pos (by linarith) _
  refine ⟨2 * (C ^ 6 * (a1 + a2)) * C * 1, by positivity, fun u v hu huus huv => ?_⟩
  have hr := S.r_pos hu huv
  have hl := S.lam_pos u v hu huv.le
  have hl1 := hlam u v hu huv.le
  have hnu0 : 0 ≤ -S.nu u v := by linarith [S.nu_neg u v hu huv.le]
  have hnu : -S.nu u v ≤ C * 1 := by rw [mul_one]; exact hE.nu_le u v hu huus huv.le
  have hze := hE.ze_le u v hu huus huv
  have hdb := hE.db_le u v hu huus huv
  have hdl := hE.dl_le u v hu huus huv
  obtain ⟨w, hw⟩ : ∃ w, w = (1 + S.r u v) ^ (-(3 / 2 : ℝ)) := ⟨_, rfl⟩
  have hw0 : 0 < w := by rw [hw]; exact Real.rpow_pos_of_pos (by linarith) _
  rw [← hw]
  have hD0 : 0 ≤ C ^ 6 * (a1 + a2) * w := by positivity
  suffices h : (|S.dl u v| * |S.ze u v| / S.r u v ≤ C ^ 6 * (a1 + a2) * w ∧
      S.q u v * |S.th u v| / S.r u v ≤ C ^ 6 * (a1 + a2) * w) ∧
      (S.q u v * (|S.ze u v| * |S.ze u v|) / S.r u v ≤ C ^ 6 * (a1 + a2) * w ∧
      |S.th u v| * |S.db u v| / S.r u v ≤ C ^ 6 * (a1 + a2) * w) from
    ⟨combine (abs_I2_le S hu huv hl1) hl.le hnu0 hnu h.1.1 h.1.2 hD0,
      combine (abs_I3_le S hu huv) hl.le hnu0 hnu h.2.1 h.2.2 hD0⟩
  rcases le_total v (us + 1) with hv | hv
  · -- near the centre: `r ≤ R1`, and all four terms are at most `C³`
    obtain ⟨n1, n2, n3⟩ := hE.near u v hu huus huv hv
    have hrR : S.r u v ≤ R1 := by
      rw [hR1]
      exact (S.r_le_u le_rfl hu huv.le).trans (S.r_le_v le_rfl (hu.trans huv.le) hv)
    have b1 : 1 ≤ a1 * w := by
      have h1 : (1 + R1) ^ (-(3 / 2 : ℝ)) ≤ w := by
        rw [hw]
        exact Real.rpow_le_rpow_of_nonpos (by linarith) (by linarith) (by norm_num)
      have h2 : a1 * (1 + R1) ^ (-(3 / 2 : ℝ)) = 1 := by
        rw [ha1, ← Real.rpow_add (by linarith)]; norm_num
      calc (1 : ℝ) = a1 * (1 + R1) ^ (-(3 / 2 : ℝ)) := h2.symm
        _ ≤ a1 * w := mul_le_mul_of_nonneg_left h1 ha10.le
    have b2 : C ^ 3 ≤ C ^ 6 * (a1 + a2) * w := by
      have i1 : C ^ 3 ≤ C ^ 6 := pow_le_pow_right₀ hC1 (by norm_num)
      have i2 : C ^ 6 * 1 ≤ C ^ 6 * (a1 * w) := mul_le_mul_of_nonneg_left b1 (by positivity)
      have i3 : 0 ≤ C ^ 6 * (a2 * w) := by positivity
      calc C ^ 3 ≤ C ^ 6 * (a1 * w) + C ^ 6 * (a2 * w) := by linarith
        _ = _ := by ring
    have b3 : C * C ≤ C ^ 6 * (a1 + a2) * w := by
      refine le_trans ?_ b2
      calc C * C = C ^ 2 := by ring
        _ ≤ C ^ 3 := pow_le_pow_right₀ hC1 (by norm_num)
    have zr : |S.ze u v| / S.r u v ≤ C := by rwa [div_le_iff₀ hr]
    have tr : |S.th u v| / S.r u v ≤ C := by rwa [div_le_iff₀ hr]
    have zr0 : 0 ≤ |S.ze u v| / S.r u v := div_nonneg (abs_nonneg _) hr.le
    have tr0 : 0 ≤ |S.th u v| / S.r u v := div_nonneg (abs_nonneg _) hr.le
    have dl1 : |S.dl u v| ≤ C := by
      have h1 : (1 + S.r u v) ^ (-(3 : ℝ)) ≤ 1 :=
        Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by norm_num)
      calc |S.dl u v| ≤ C * (1 + S.r u v) ^ (-(3 : ℝ)) := hdl
        _ ≤ C * 1 := mul_le_mul_of_nonneg_left h1 hC0
        _ = C := mul_one C
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
    · rw [mul_div_assoc]
      exact (mul_le_mul dl1 zr zr0 hC0).trans b3
    · rw [mul_div_assoc]
      exact (mul_le_mul n3 tr tr0 hC0).trans b3
    · rw [mul_div_assoc, mul_div_assoc]
      calc S.q u v * (|S.ze u v| * (|S.ze u v| / S.r u v)) ≤ C * (C * C) :=
            mul_le_mul n3 (mul_le_mul hze zr zr0 hC0) (mul_nonneg (abs_nonneg _) zr0) hC0
        _ = C ^ 3 := by ring
        _ ≤ _ := b2
    · rw [mul_div_right_comm]
      exact (mul_le_mul tr hdb (abs_nonneg _) hC0).trans b3
  · -- away from the centre: `r ≥ 1/C`, all four terms are at most `C³ r^a`, `-4 ≤ a ≤ -3/2`
    have hrC := hE.r_ge u v hu huus hv
    have b1 : S.r u v ^ (-(3 / 2 : ℝ)) ≤ a2 * w := by
      have h1 : 1 + S.r u v ≤ (1 + C) * S.r u v := by
        have : (1 + C) * S.r u v = S.r u v + C * S.r u v := by ring
        linarith
      have h2 : ((1 + C) * S.r u v) ^ (-(3 / 2 : ℝ)) ≤ w := by
        rw [hw]
        exact Real.rpow_le_rpow_of_nonpos (by linarith) h1 (by norm_num)
      rw [Real.mul_rpow (by linarith) hr.le] at h2
      have h3 : a2 * (1 + C) ^ (-(3 / 2 : ℝ)) = 1 := by
        rw [ha2, ← Real.rpow_add (by linarith)]; norm_num
      calc S.r u v ^ (-(3 / 2 : ℝ))
          = a2 * ((1 + C) ^ (-(3 / 2 : ℝ)) * S.r u v ^ (-(3 / 2 : ℝ))) := by
            rw [← mul_assoc, h3, one_mul]
        _ ≤ a2 * w := mul_le_mul_of_nonneg_left h2 ha20.le
    have fin : ∀ x D a b : ℝ, x ≤ D * (S.r u v ^ a * 1 ^ b) → D ≤ C ^ 3 → a ≤ -(3 / 2) →
        -(9 / 2) ≤ a → x ≤ C ^ 6 * (a1 + a2) * w := by
      intro x D a b h1 h2 h3 h4
      rw [Real.one_rpow, mul_one] at h1
      have p0 : 0 ≤ S.r u v ^ a := (Real.rpow_pos_of_pos hr _).le
      have p1 : 0 ≤ C ^ 3 := by positivity
      have i1 : S.r u v ^ a ≤ C ^ 3 * (a2 * w) :=
        (mono_far hr hC1 hrC h3 h4).trans (mul_le_mul_of_nonneg_left b1 p1)
      have i2 : x ≤ C ^ 3 * (C ^ 3 * (a2 * w)) :=
        h1.trans ((mul_le_mul_of_nonneg_right h2 p0).trans (mul_le_mul_of_nonneg_left i1 p1))
      have i3 : 0 ≤ C ^ 6 * (a1 * w) := by positivity
      calc x ≤ C ^ 3 * (C ^ 3 * (a2 * w)) + C ^ 6 * (a1 * w) := by linarith
        _ = _ := by ring
    have hCC : C * C ≤ C ^ 3 := by
      calc C * C = C ^ 2 := by ring
        _ ≤ C ^ 3 := pow_le_pow_right₀ hC1 (by norm_num)
    have mdl : |S.dl u v| ≤ C * (S.r u v ^ (-(3 : ℝ)) * 1 ^ (0 : ℝ)) := by
      rw [Real.one_rpow, mul_one]
      exact hdl.trans (mul_le_mul_of_nonneg_left
        (Real.rpow_le_rpow_of_nonpos hr (by linarith) (by norm_num)) hC0)
    have mze : |S.ze u v| ≤ C * (S.r u v ^ (0 : ℝ) * 1 ^ (0 : ℝ)) := by
      rw [Real.one_rpow, mul_one, Real.rpow_zero, mul_one]; exact hze
    have mdb : |S.db u v| ≤ C * (S.r u v ^ (0 : ℝ) * 1 ^ (0 : ℝ)) := by
      rw [Real.one_rpow, mul_one, Real.rpow_zero, mul_one]; exact hdb
    have mq : S.q u v ≤ C * (S.r u v ^ (-(2 : ℝ)) * 1 ^ (0 : ℝ)) := by
      rw [Real.one_rpow, mul_one]; exact hE.q_le u v hu huus hv
    have mth : |S.th u v| ≤ C * (S.r u v ^ (-(1 / 2 : ℝ)) * 1 ^ (0 : ℝ)) := by
      rw [Real.one_rpow, mul_one]; exact hE.th_le u v hu huus hv
    refine ⟨⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
    · exact fin _ _ _ _ (mon_mul_div hr one_pos (abs_nonneg _) hC0 mdl mze) hCC
        (by norm_num) (by norm_num)
    · exact fin _ _ _ _ (mon_mul_div hr one_pos (abs_nonneg _) hC0 mq mth) hCC
        (by norm_num) (by norm_num)
    · exact fin _ _ _ _ (mon_mul_div hr one_pos (mul_nonneg (abs_nonneg _) (abs_nonneg _)) hC0
        mq (mon_sq hr one_pos (abs_nonneg _) mze)) (le_of_eq (by ring))
        (by norm_num) (by norm_num)
    · exact fin _ _ _ _ (mon_mul_div hr one_pos (abs_nonneg _) hC0 mth mdb) hCC
        (by norm_num) (by norm_num)

/-! ### Limits -/

lemma tendsto_zero_of_le (S : Sol) {us e K : ℝ} {F : ℝ → ENNReal}
    (hL : Tendsto (S.Lc us) atTop atTop) (he : 0 < e)
    (h : ∀ u, us ≤ u → F u ≤ ENNReal.ofReal (K * S.Lc us u ^ (-e))) :
    Tendsto F atTop (𝓝 0) := by
  have h1 : Tendsto (fun u => K * S.Lc us u ^ (-e)) atTop (𝓝 (K * 0)) :=
    ((tendsto_rpow_neg_atTop he).comp hL).const_mul K
  have h2 : Tendsto (fun u => ENNReal.ofReal (K * S.Lc us u ^ (-e))) atTop (𝓝 0) := by
    have h3 := ENNReal.tendsto_ofReal h1
    rwa [mul_zero, ENNReal.ofReal_zero] at h3
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds h2
    (Eventually.of_forall (fun _ => bot_le)) ?_
  filter_upwards [eventually_ge_atTop us] with u hu using h u hu

end Final

/-- LO Def. 3.12 (1) fails. -/
theorem final1 (S : Sol) {p us C C' : ℝ} (hus : 1 ≤ us) (hD : S.Decay p us C)
    (hE : S.Early us C') : ∃ Λ, ∀ u, 1 ≤ u → 1 / S.lam u u ≤ Λ := by
  refine ⟨max C C', fun u hu => ?_⟩
  have hl := S.lam_pos u u hu le_rfl
  rw [div_le_iff₀ hl]
  rcases le_total us u with h | h
  · exact (hD.lam_ge u u h le_rfl).trans
      (mul_le_mul_of_nonneg_right (le_max_left _ _) hl.le)
  · exact (hE.lam_ge u u hu h le_rfl).trans
      (mul_le_mul_of_nonneg_right (le_max_right _ _) hl.le)

/-- LO Def. 3.12 (2) fails. -/
theorem final2 (S : Sol) {p us B C C' : ℝ} (hR : S.RInf) (hS : S.Small p us B)
    (hD : S.Decay p us C) (hE : S.Early us C')
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) :
    ∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |S.I2 u v| < ⊤ := by
  have hC0 : 0 ≤ C := by linarith [hD.hC]
  obtain ⟨K, hK, hb⟩ := Final.early_bounds S hS.hus hE hlam
  refine Final.outer_lt_top S hS.hus hD.L_ge (K1 := 2 * K) (K2 := 16 * (2 * (C * C) * C))
    (by positivity) ?_ ?_
  · intro u hu huus
    exact Final.lint_cone_early S hu hK (fun v hv => (hb u v hu huus hv).1)
  · intro u hu
    refine (Final.late_I2 S hS hD hlam hu.le).trans (le_of_eq ?_)
    congr 1; ring

/-- LO Def. 3.12 (3) fails. -/
theorem final3 (S : Sol) {p us B C C' : ℝ} (hR : S.RInf) (hS : S.Small p us B)
    (hD : S.Decay p us C) (hE : S.Early us C')
    (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) :
    ∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u, ENNReal.ofReal |S.I3 u v| < ⊤ := by
  have hC0 : 0 ≤ C := by linarith [hD.hC]
  obtain ⟨K, hK, hb⟩ := Final.early_bounds S hS.hus hE hlam
  refine Final.outer_lt_top S hS.hus hD.L_ge (K1 := 2 * K) (K2 := 16 * (2 * (C * (C * C)) * C))
    (by positivity) ?_ ?_
  · intro u hu huus
    exact Final.lint_cone_early S hu hK (fun v hv => (hb u v hu huus hv).2)
  · intro u hu
    refine (Final.late_I3 S hS hD hu.le).trans (le_of_eq ?_)
    congr 1; ring

/-- The final Bondi mass vanishes. -/
theorem final_mass (S : Sol) {p us B C : ℝ} (hS : S.Small p us B) (hD : S.Decay p us C) :
    ∀ ε > 0, ∃ U, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ S.m u v ≤ ε := by
  intro ε hε
  have h1 : Tendsto (fun u => C * S.Lc us u ^ (-(2 * p - 1))) atTop (𝓝 (C * 0)) :=
    ((tendsto_rpow_neg_atTop (by linarith [hS.hp])).comp hD.L_inf).const_mul C
  rw [mul_zero] at h1
  obtain ⟨U, hU⟩ := eventually_atTop.1
    ((h1.eventually (gt_mem_nhds hε)).and (eventually_ge_atTop us))
  refine ⟨U, fun u v hUu huv => ?_⟩
  obtain ⟨h2, h3⟩ := hU u hUu
  refine ⟨hS.hus.trans h3, (hD.m2 u v h3 huv).trans ?_⟩
  have e1 : (1 - 2 * p) = -(2 * p - 1) := by ring
  rw [e1]
  exact h2.le

/-- LO Def. 2.4 (3) with `R = ∞`, second integral. -/
theorem final_bv1 (S : Sol) {p us B C : ℝ} (hR : S.RInf) (hS : S.Small p us B)
    (hD : S.Decay p us C) :
    Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |S.dl u v|) atTop (𝓝 0) :=
  Final.tendsto_zero_of_le S hD.L_inf one_pos (fun _ hu => Final.late_dl S hS hD hu)

/-- LO Def. 2.4 (3) with `R = ∞`, first integral: `∂_v²(rφ) = λ dl α + λ² ∂_rα`. -/
theorem final_bv2 (S : Sol) {p us B C : ℝ} (hR : S.RInf) (hS : S.Small p us B)
    (hD : S.Decay p us C) (hlam : ∀ u v, 1 ≤ u → u ≤ v → S.lam u v ≤ 1 / 2) :
    Tendsto (fun u => ∫⁻ v in Ioi u,
      ENNReal.ofReal |S.lam u v * S.dl u v * S.al u v + S.lam u v ^ 2 * S.da u v|) atTop (𝓝 0) :=
  Final.tendsto_zero_of_le S hD.L_inf (by linarith [hS.hp])
    (fun _ hu => Final.late_bv2 S hS hD hlam hu)

end ScalarCollapse
