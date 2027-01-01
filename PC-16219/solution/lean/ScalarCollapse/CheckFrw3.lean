import ScalarCollapse.Complete
import ScalarCollapse.CheckFrw2

/-! Written in review 46 (`reviews/review46_lean_statement.md`). , part 3: normalisation `v = 2r+1` on the initial cone `x = 2`, asymptotic flatness of
order 2, and the conclusion of the theorem for this solution. -/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check.FRW
open ScalarCollapse

lemma two1 : (1:ℝ) < 2 := by norm_num

lemma r0_two : r0 2 2 = 0 := by simp [r0]

lemma r0_mono {a b : ℝ} (ha : 2 ≤ a) (hab : a < b) : r0 2 a < r0 2 b := by
  have h : StrictMonoOn (fun y => r0 2 y) (Ici 2) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 2) (fun y hy => ?_) (fun y hy => ?_)
    · exact (r0_dy two1 (two1.trans_le hy)).continuousAt.continuousWithinAt
    · rw [interior_Ici] at hy
      have hy1 : 1 < y := two1.trans hy
      rw [(r0_dy two1 hy1).deriv]; exact la_pos two1 hy1
  exact h ha (ha.trans hab.le) hab

/-- `v = 1 + 2 r(1,v)` as a function of `y`, extended to `y < 2` by a linear function -/
def Ht (y : ℝ) : ℝ := 1 + 2 * r0 2 (max y 2) + (min y 2 - 2)

lemma Ht_eq {y : ℝ} (hy : 2 ≤ y) : Ht y = 1 + 2 * r0 2 y := by
  unfold Ht; rw [max_eq_left hy, min_eq_right hy]; ring

lemma Ht_two : Ht 2 = 1 := by rw [Ht_eq le_rfl, r0_two]; ring

lemma Ht_cont : Continuous Ht := by
  have h1 : Continuous (fun y : ℝ => r0 2 (max y 2)) :=
    r0_cont.comp_continuous (f := fun y : ℝ => ((2 : ℝ), max y 2)) (by fun_prop)
      (fun y => ⟨two1, two1.trans_le (le_max_right _ _)⟩)
  unfold Ht; fun_prop

lemma Ht_strictMono : StrictMono Ht := by
  intro a b hab
  have h2 : min a 2 ≤ min b 2 := min_le_min hab.le le_rfl
  rcases le_or_gt b 2 with hb | hb
  · unfold Ht
    rw [max_eq_right hb, max_eq_right (hab.le.trans hb), min_eq_left hb, min_eq_left (hab.le.trans hb)]
    linarith
  · have h1 : r0 2 (max a 2) < r0 2 (max b 2) := r0_mono (le_max_right _ _) (by
      rw [max_eq_left hb.le]; exact max_lt hab hb)
    unfold Ht; linarith

/-! bounds for `x = 2`, `y ≥ 2` -/
section
variable {y : ℝ} (hy : 2 ≤ y)
include hy
lemma s_low : y ≤ S 2 y := by
  have h1 : (1:ℝ) < y := two1.trans_le hy
  have h2 := S_sq two1 h1; have h3 := S_pos two1 h1
  nlinarith
lemma s_up : S 2 y ≤ 2 * y := by
  have h1 : (1:ℝ) < y := two1.trans_le hy
  have h2 := S_sq two1 h1; have h3 := S_pos two1 h1
  nlinarith
lemma r_nonneg : 0 ≤ r0 2 y := by
  have := (S_pos two1 (two1.trans_le hy)).le
  unfold r0
  exact div_nonneg (mul_nonneg (by linarith) this) (by linarith)
lemma r_low : y - 2 ≤ 2 * r0 2 y := by
  have h := s_low hy
  unfold r0
  rw [mul_div_assoc', le_div_iff₀ (by linarith)]
  nlinarith
lemma r_up : r0 2 y ≤ y - 2 := by
  have h := s_up hy
  unfold r0
  rw [div_le_iff₀ (by linarith)]
  nlinarith
lemma la_low : 1 / 2 ≤ la 2 y := by
  have h := s_up hy; have h1 := S_pos two1 (two1.trans_le hy)
  unfold la
  rw [div_le_div_iff₀ two_pos (by positivity)]
  have h2 : y ^ 2 * S 2 y ≤ y ^ 2 * (2 * y) := mul_le_mul_of_nonneg_left h (by positivity)
  have h3 : 1 ≤ y ^ 3 := one_le_pow₀ (by linarith)
  nlinarith
/-- `|log((2y-1)/(2y+1)) + 1/y| ≤ 1/y²` -/
lemma ell_bd : |ell 2 y + 1 / y| ≤ 1 / y ^ 2 ∧ |ell 2 y| ≤ 2 / y := by
  have hy0 : 0 < y := by linarith
  have a1 : 0 < 2 * y - 1 := by linarith
  have a2 : 0 < 2 * y + 1 := by linarith
  have e : ell 2 y = Real.log ((2 * y - 1) / (2 * y + 1)) := by
    unfold ell; rw [Real.log_div a1.ne' a2.ne']
  have up := Real.log_le_sub_one_of_pos (div_pos a1 a2)
  have lo := Real.one_sub_inv_le_log_of_pos (div_pos a1 a2)
  rw [← e] at up lo
  have up' : (2 * y - 1) / (2 * y + 1) - 1 = -2 / (2 * y + 1) := by field_simp; ring
  have lo' : 1 - ((2 * y - 1) / (2 * y + 1))⁻¹ = -2 / (2 * y - 1) := by rw [inv_div]; field_simp; ring
  rw [up'] at up; rw [lo'] at lo
  have b1 : -(1 / y) - 1 / y ^ 2 ≤ -2 / (2 * y - 1) := by
    rw [neg_div, neg_sub_left, neg_le_neg_iff, div_add_div _ _ (by positivity) (by positivity),
      div_le_div_iff₀ a1 (by positivity)]
    nlinarith [mul_pos hy0 hy0, mul_pos (mul_pos hy0 hy0) hy0]
  have b2 : -2 / (2 * y + 1) ≤ -(1 / y) + 1 / y ^ 2 := by
    have : 1 / y - 1 / y ^ 2 ≤ 2 / (2 * y + 1) := by
      rw [div_sub_div _ _ (by positivity) (by positivity), div_le_div_iff₀ (by positivity) a2]
      nlinarith [mul_pos hy0 hy0, mul_pos (mul_pos hy0 hy0) hy0]
    have h3 : -2 / (2 * y + 1) = -(2 / (2 * y + 1)) := by ring
    linarith
  have b3 : 1 / y ^ 2 ≤ 1 / y := by
    apply one_div_le_one_div_of_le hy0; nlinarith
  have b4 : 2 / y = 1 / y + 1 / y := by ring
  have b5 : 0 < 1 / y := by positivity
  have b6 : -2 / (2 * y + 1) ≤ 0 := div_nonpos_of_nonpos_of_nonneg (by norm_num) a2.le
  constructor
  · rw [abs_le]; constructor <;> linarith
  · rw [abs_le]; constructor <;> linarith

lemma P0_bd : |P0 2 y| ≤ 7 * c / y ^ 2 := by
  have hy0 : 0 < y := by linarith
  have h1 := S_pos two1 (two1.trans_le hy); have h2 := s_low hy
  have hc := c_pos
  have e : P0 2 y = c / (y ^ 2 * S 2 y) * ((2 * y ^ 3 - 1) * (ell 2 y + 1 / y) + 1 / y - 4 * y) := by
    unfold P0 la ph; field_simp; ring
  have h3 : |(2 * y ^ 3 - 1) * (ell 2 y + 1 / y) + 1 / y - 4 * y| ≤ 7 * y := by
    have k1 : 0 ≤ 2 * y ^ 3 - 1 := by nlinarith [one_le_pow₀ (n := 3) (by linarith : (1:ℝ) ≤ y)]
    have k2 : |(2 * y ^ 3 - 1) * (ell 2 y + 1 / y)| ≤ 2 * y := by
      rw [abs_mul, abs_of_nonneg k1]
      calc (2 * y ^ 3 - 1) * |ell 2 y + 1 / y| ≤ (2 * y ^ 3) * (1 / y ^ 2) :=
            mul_le_mul (by linarith) (ell_bd hy).1 (abs_nonneg _) (by positivity)
        _ = 2 * y := by field_simp
    have k3 : 1 / y ≤ y := by rw [div_le_iff₀ hy0]; nlinarith
    have k4 : 0 < 1 / y := by positivity
    rw [abs_le] at k2 ⊢
    constructor <;> linarith [k2.1, k2.2]
  rw [e, abs_mul, abs_of_pos (by positivity)]
  calc c / (y ^ 2 * S 2 y) * |(2 * y ^ 3 - 1) * (ell 2 y + 1 / y) + 1 / y - 4 * y| ≤ c / (y ^ 2 * y) * (7 * y) := by
        gcongr
    _ = 7 * c / y ^ 2 := by field_simp
lemma la_y_bd : |la_y 2 y| ≤ 9 / y ^ 3 := by
  have hy0 : 0 < y := by linarith
  have h1 := S_pos two1 (two1.trans_le hy); have h2 := s_low hy
  unfold la_y
  rw [abs_div, abs_of_pos (show 0 < y ^ 3 * S 2 y ^ 3 by positivity)]
  have h3 : |3 * (2:ℝ) ^ 2 * y ^ 2 - 2 * y ^ 3 - 2| ≤ 9 * y ^ 3 := by
    have k1 : 8 ≤ y ^ 3 := by have := pow_le_pow_left₀ (by norm_num) hy 3; norm_num at this; exact this
    have k2 : 2 * y ^ 2 ≤ y ^ 3 := by nlinarith [mul_pos hy0 hy0]
    have k3 : 0 < y ^ 2 := by positivity
    rw [abs_le]; constructor <;> nlinarith
  calc |3 * (2:ℝ) ^ 2 * y ^ 2 - 2 * y ^ 3 - 2| / (y ^ 3 * S 2 y ^ 3) ≤ 9 * y ^ 3 / (y ^ 3 * y ^ 3) := by gcongr
    _ = 9 / y ^ 3 := by field_simp
lemma P0_y_bd : |P0_y 2 y| ≤ 17 * c / y ^ 3 := by
  have hy0 : 0 < y := by linarith
  have h1 := S_pos two1 (two1.trans_le hy); have h2 := s_low hy
  have hc := c_pos
  have k1 : |la_y 2 y * ph 2 y| ≤ 9 * c / y ^ 3 := by
    unfold ph
    rw [abs_mul, abs_mul, abs_of_pos hc]
    have k2 : |ell 2 y| ≤ 1 := (ell_bd hy).2.trans (by rw [div_le_one hy0]; exact hy)
    calc |la_y 2 y| * (c * |ell 2 y|) ≤ 9 / y ^ 3 * (c * 1) := by
          gcongr
          exact la_y_bd hy
      _ = 9 * c / y ^ 3 := by ring
  have k3 : |c * (4 * 2 / (y ^ 2 * S 2 y))| ≤ 8 * c / y ^ 3 := by
    rw [abs_of_pos (by positivity)]
    calc c * (4 * 2 / (y ^ 2 * S 2 y)) ≤ c * (4 * 2 / (y ^ 2 * y)) := by gcongr
      _ = 8 * c / y ^ 3 := by field_simp; ring
  unfold P0_y
  refine (abs_add_le _ _).trans ((add_le_add k1 k3).trans (le_of_eq ?_))
  ring
end

lemma Ht_surj : Function.Surjective Ht := by
  refine Ht_cont.surjective ?_ ?_
  · refine tendsto_atTop_mono' atTop (f₁ := fun y => y - 1) ?_ (tendsto_atTop_add_const_right atTop (-1:ℝ) tendsto_id)
    filter_upwards [eventually_ge_atTop (2:ℝ)] with y hy
    rw [Ht_eq hy]; linarith [r_low hy]
  · refine (tendsto_atBot_add_const_right atBot (-1:ℝ) tendsto_id).congr' ?_
    filter_upwards [eventually_le_atBot (2:ℝ)] with y hy
    unfold Ht; rw [max_eq_right hy, min_eq_left hy, r0_two]; simp only [id]; ring

/-- the coordinate change: `x = g(u)`, `y = g(v)` -/
def e : ℝ ≃o ℝ := Ht_strictMono.orderIsoOfSurjective Ht Ht_surj
def g (t : ℝ) : ℝ := e.symm t
def g1 (t : ℝ) : ℝ := (2 * la 2 (g t))⁻¹
def g2 (t : ℝ) : ℝ := -(2 * (la_y 2 (g t) * g1 t)) / (2 * la 2 (g t)) ^ 2

lemma Ht_g (t : ℝ) : Ht (g t) = t := e.apply_symm_apply t
lemma g_cont : Continuous g := e.symm.continuous
lemma g_one : g 1 = 2 := Ht_strictMono.injective (by rw [Ht_g, Ht_two])
lemma g_mono {s t : ℝ} (h : s < t) : g s < g t := e.symm.strictMono h
lemma g_ge {t : ℝ} (ht : 1 ≤ t) : 2 ≤ g t := by
  rcases ht.eq_or_lt with h | h
  · rw [← h, g_one]
  · rw [← g_one]; exact (g_mono h).le
/-- `v = 2r + 1` on the initial cone -/
lemma r_init {t : ℝ} (ht : 1 ≤ t) : t = 2 * r0 2 (g t) + 1 := by
  have := Ht_g t; rw [Ht_eq (g_ge ht)] at this; linarith

lemma par : Par g g1 g2 := by
  have hla : ContinuousOn (fun t => 2 * la 2 (g t)) (Ici 1) :=
    continuousOn_const.mul (la_cont.comp (f := fun t : ℝ => ((2:ℝ), g t)) (continuous_const.prodMk g_cont).continuousOn
      (fun t ht => ⟨two1, two1.trans_le (g_ge ht)⟩))
  have hlay : ContinuousOn (fun t => la_y 2 (g t)) (Ici 1) :=
    la_y_cont.comp (f := fun t : ℝ => ((2:ℝ), g t)) (continuous_const.prodMk g_cont).continuousOn
      (fun t ht => ⟨two1, two1.trans_le (g_ge ht)⟩)
  have hpos : ∀ t, 1 ≤ t → 0 < 2 * la 2 (g t) := fun t ht => by linarith [la_low (g_ge ht)]
  have hc1 : ContinuousOn g1 (Ici 1) := hla.inv₀ (fun t ht => (hpos t ht).ne')
  have hd0 : ∀ t, 1 < t → HasDerivAt g (g1 t) t := by
    intro t ht
    have h2 : 2 < g t := by rw [← g_one]; exact g_mono ht
    have h3 : HasDerivAt Ht (2 * la 2 (g t)) (g t) := by
      have a1 := ((r0_dy two1 (two1.trans h2)).const_mul 2).const_add 1
      refine a1.congr_of_eventuallyEq ?_
      filter_upwards [lt_mem_nhds h2] with y hy using Ht_eq (le_of_lt hy)
    exact HasDerivAt.of_local_left_inverse g_cont.continuousAt h3 (hpos t ht.le).ne' (Eventually.of_forall Ht_g)
  refine ⟨g_cont.continuousOn, hc1, ?_, hd0, ?_, fun t ht => two1.trans_le (g_ge ht), fun t ht => inv_pos.2 (hpos t ht),
    fun _ _ _ h => g_mono h⟩
  · exact ((continuousOn_const.mul (hlay.mul hc1)).neg).div (hla.pow 2) (fun t ht => pow_ne_zero 2 (hpos t ht).ne')
  · intro t ht
    have h2 : 1 < g t := two1.trans_le (g_ge ht.le)
    have h3 := (((la_dy two1 h2).comp t (hd0 t ht)).const_mul 2).inv (hpos t ht.le).ne'
    exact h3

/-- the open FRW universe with a massless scalar field, normalised -/
def openFRW : C1Solution := frw par

theorem openFRW_normalised : openFRW.Normalised := by
  intro v hv
  change la (g 1) (g v) * (2 * la 2 (g v))⁻¹ = 1 / 2
  have : la 2 (g v) ≠ 0 := (la_pos two1 (two1.trans_le (g_ge hv))).ne'
  rw [g_one]; field_simp

theorem openFRW_asympFlat : openFRW.AsympFlat 2 := by
  refine ⟨49 * c, fun v hv => ?_⟩
  have hc := c_pos
  change (1 + r0 (g 1) (g v)) ^ (2:ℝ) * |P0 (g 1) (g v) * g1 v| ≤ 49 * c ∧
    (1 + r0 (g 1) (g v)) ^ ((2:ℝ) + 1) * |P0_y (g 1) (g v) * g1 v * g1 v + P0 (g 1) (g v) * g2 v| ≤ 49 * c
  rw [g_one, show (2:ℝ) + 1 = ((3:ℕ) : ℝ) by norm_num, show (2:ℝ) = ((2:ℕ) : ℝ) by norm_num, Real.rpow_natCast,
    Real.rpow_natCast]
  push_cast
  have hy := g_ge hv
  have hla := la_low hy
  have g1p : 0 < g1 v := par.pos v hv
  have g1l : g1 v ≤ 1 := by
    unfold g1; exact inv_le_one_of_one_le₀ (by linarith)
  have hg2 : |g2 v| ≤ 18 / g v ^ 3 := by
    unfold g2
    rw [abs_div, abs_neg, abs_mul, abs_mul, abs_of_pos g1p, abs_of_pos (two_pos), abs_of_pos (show 0 < (2 * la 2 (g v)) ^ 2 by
      have : 0 < la 2 (g v) := by linarith
      positivity)]
    have h1 : 1 ≤ (2 * la 2 (g v)) ^ 2 := one_le_pow₀ (by linarith)
    have hl := la_y_bd hy
    have hyp : 0 < g v := by linarith
    calc 2 * (|la_y 2 (g v)| * g1 v) / (2 * la 2 (g v)) ^ 2 ≤ 2 * (9 / g v ^ 3 * 1) / 1 := by gcongr
      _ = 18 / g v ^ 3 := by ring
  generalize g v = y at hy hg2 ⊢
  have hy0 : 0 < y := by linarith
  have hr0 := r_nonneg hy
  have hr1 : 1 + r0 2 y ≤ y := by linarith [r_up hy]
  constructor
  · rw [abs_mul, abs_of_pos g1p]
    calc (1 + r0 2 y) ^ 2 * (|P0 2 y| * g1 v) ≤ y ^ 2 * (7 * c / y ^ 2 * 1) := by
          gcongr
          exact P0_bd hy
      _ = 7 * c := by field_simp
      _ ≤ 49 * c := by linarith
  · have h1 : |P0_y 2 y * g1 v * g1 v + P0 2 y * g2 v| ≤ 49 * c / y ^ 3 := by
      have k1 : |P0_y 2 y * g1 v * g1 v| ≤ 17 * c / y ^ 3 := by
        rw [abs_mul, abs_mul, abs_of_pos g1p]
        calc |P0_y 2 y| * g1 v * g1 v ≤ 17 * c / y ^ 3 * 1 * 1 := by
              gcongr
              exact P0_y_bd hy
          _ = 17 * c / y ^ 3 := by ring
      have k2 : |P0 2 y * g2 v| ≤ 32 * c / y ^ 3 := by
        rw [abs_mul]
        have k3 : 4 ≤ y ^ 2 := by nlinarith
        calc |P0 2 y| * |g2 v| ≤ 7 * c / y ^ 2 * (18 / y ^ 3) := by
              gcongr
              exact P0_bd hy
          _ ≤ 7 * c / 4 * (18 / y ^ 3) := by gcongr
          _ ≤ 32 * c / y ^ 3 := by
              rw [show 7 * c / 4 * (18 / y ^ 3) = (63 / 2 * c) / y ^ 3 by ring]
              gcongr; norm_num
      refine (abs_add_le _ _).trans ((add_le_add k1 k2).trans (le_of_eq ?_)); ring
    calc (1 + r0 2 y) ^ 3 * |P0_y 2 y * g1 v * g1 v + P0 2 y * g2 v| ≤ y ^ 3 * (49 * c / y ^ 3) := by gcongr
      _ = 49 * c := by field_simp

/-- the scalar field is strictly increasing along every outgoing cone and the mass is positive off the centre -/
theorem openFRW_nontrivial (u v : ℝ) (hu : 1 ≤ u) (huv : u < v) : 0 < openFRW.φ_v u v ∧ 0 < openFRW.m u v := by
  have hx := par.one_lt u hu; have hy := par.one_lt v (hu.trans huv.le)
  have h1 := S_pos hx hy; have h2 := par.pos v (hu.trans huv.le); have h3 := par.mono u v hu huv
  have hc := c_pos
  constructor
  · change 0 < c * (2 * g u / S (g u) (g v) ^ 2) * g1 v
    positivity
  · change 0 < (g v - g u) ^ 3 / (2 * S (g u) (g v) ^ 3)
    have : 0 < g v - g u := by linarith
    positivity

/-- All hypotheses of the theorem hold for a nontrivial solution (with `ω = 2 > 1`, inside Luk-Oh's own class). -/
theorem hypotheses_nontrivial : ∃ S : C1Solution, S.Normalised ∧ S.AsympFlat 2 ∧
    (∀ u v, 1 ≤ u → u < v → 0 < S.φ_v u v ∧ 0 < S.m u v) ∧ ¬ S.BlowsUpAtInfinity ∧ S.GloballyBVScattering :=
  ⟨openFRW, openFRW_normalised, openFRW_asympFlat, openFRW_nontrivial,
    (no_blow_up_at_infinity openFRW openFRW_normalised (by norm_num) openFRW_asympFlat).1,
    (no_blow_up_at_infinity openFRW openFRW_normalised (by norm_num) openFRW_asympFlat).2.1⟩

end ScalarCollapse.Check.FRW
