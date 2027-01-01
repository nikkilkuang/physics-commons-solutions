import ScalarCollapse.LocPar

/-!
# Continuity and bounds of the functionals

For continuous `l > 0` and `a` on `QQ U V` (structure `Adm`): `r`, `θ`, `g`, `h`, `ḡ`, `m` and the
right sides `Fl`, `Fa` of the equations are continuous on `QQ U V`, also on the centre, and
`r`, `θ`, `h` are `O(v-u)`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

variable {l a : ℝ → ℝ → ℝ} {F : ℝ → ℝ → ℝ} {U V u v : ℝ} {k : ℕ}

/-! ### Values on the centre -/

@[simp] lemma rr_diag (l : ℝ → ℝ → ℝ) (u : ℝ) : rr l u u = 0 := by
  simp [rr, sR]
@[simp] lemma tt_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : tt l a u u = 0 := by
  simp [tt, sT]
@[simp] lemma gg_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : gg l a u u = 1 := by
  simp [gg, sG]
@[simp] lemma hh_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : hh l a u u = 0 := by
  simp [hh, sH]
@[simp] lemma bb_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : bb l a u u = 1 := by
  simp [bb, sB]
@[simp] lemma mm_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : mm l a u u = 0 := by
  simp [mm, sM, sR]
@[simp] lemma lu_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : lu l a u u = 0 := by
  simp [lu]
@[simp] lemma nn_diag (l a : ℝ → ℝ → ℝ) (u : ℝ) : nn l a u u = -l u u := by
  simp [nn]

namespace Adm

variable (H : Adm U V l a)
include H

lemma mono {U' V' : ℝ} (h : (U', V') ∈ QQ U V) : Adm U' V' l a := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  have hsub : QQ U' V' ⊆ QQ U V := fun p hp =>
    ⟨hp.1, hp.2.1.trans h2, hp.2.2.1, hp.2.2.2.trans h4⟩
  exact ⟨h1, h3, ContinuousOn.mono H.cont_l hsub, ContinuousOn.mono H.cont_a hsub,
    fun u v huv => H.pos u v (hsub huv)⟩

lemma bounds : ∃ c C, 0 < c ∧ ∀ u v, (u, v) ∈ QQ U V → c ≤ l u v ∧ l u v ≤ C ∧ |a u v| ≤ C := by
  have hne : (QQ U V).Nonempty := ⟨(U, V), H.one_le, le_rfl, H.le, le_rfl⟩
  obtain ⟨p, hp, hpm⟩ := (isCompact_QQ U V).exists_isMinOn hne H.cont_l
  obtain ⟨C₁, hC₁⟩ := (isCompact_QQ U V).exists_bound_of_continuousOn H.cont_l
  obtain ⟨C₂, hC₂⟩ := (isCompact_QQ U V).exists_bound_of_continuousOn H.cont_a
  refine ⟨l p.1 p.2, max C₁ C₂, H.pos p.1 p.2 hp, fun u v huv => ⟨?_, ?_, ?_⟩⟩
  · exact isMinOn_iff.1 hpm (u, v) huv
  · exact (le_abs_self _).trans ((hC₁ (u, v) huv).trans (le_max_left _ _))
  · exact (hC₂ (u, v) huv).trans (le_max_right _ _)

/-! ### `r` -/

lemma cont_rr : CQ (rr l) U V :=
  cont_int_v H.cont_l.co H.cont_l.oo

lemma rr_lower : ∃ c, 0 < c ∧
    ∀ u v, 1 ≤ u → u ≤ U → u < v → v ≤ V → c * (v - u) ≤ rr l u v := by
  obtain ⟨c, C, hc, hb⟩ := H.bounds
  refine ⟨c, hc, fun u v h1 h2 h3 h4 => ?_⟩
  have hi := intervalIntegrable_v H.cont_l.co H.cont_l.oo h1 h2 h3.le h4
  have h := intervalIntegral.integral_mono_on h3.le (intervalIntegrable_const (c := c)) hi
    (fun y hy => (hb u y ⟨h1, h2, hy.1, hy.2.trans h4⟩).1)
  rw [intervalIntegral.integral_const, smul_eq_mul, mul_comm] at h
  exact h

lemma rr_pos (h : (u, v) ∈ QQ U V) (huv : u < v) : 0 < rr l u v := by
  obtain ⟨c, hc, hb⟩ := H.rr_lower
  exact (mul_pos hc (sub_pos.2 huv)).trans_le (hb u v h.1 h.2.1 huv h.2.2.2)

lemma rr_nonneg (h : (u, v) ∈ QQ U V) : 0 ≤ rr l u v := by
  have huv : u ≤ v := h.2.2.1
  rcases huv.eq_or_lt with e | e
  · subst e
    exact (rr_diag l u).ge
  · exact (H.rr_pos h e).le

lemma oo_rr : OO 1 (rr l) U V :=
  H.cont_l.oo.int

lemma oo_div (h : OO (k + 1) F U V) : OO k (fun u v => F u v / rr l u v) U V := by
  obtain ⟨c, hc, hr⟩ := H.rr_lower
  obtain ⟨C, hC⟩ := h
  refine ⟨|C| / c, fun u v h1 h2 h3 h4 => ?_⟩
  have hw : 0 < v - u := sub_pos.2 h3
  have hr1 := hr u v h1 h2 h3 h4
  have hr0 : 0 < rr l u v := (mul_pos hc hw).trans_le hr1
  have hF := hC u v h1 h2 h3 h4
  have hk : 0 ≤ |C| / c * (v - u) ^ k := by positivity
  rw [abs_div, abs_of_pos hr0, div_le_iff₀ hr0]
  calc |F u v| ≤ C * (v - u) ^ (k + 1) := hF
    _ ≤ |C| * (v - u) ^ (k + 1) :=
        mul_le_mul_of_nonneg_right (le_abs_self C) (pow_nonneg hw.le _)
    _ = |C| / c * (v - u) ^ k * (c * (v - u)) := by
        field_simp
        ring
    _ ≤ |C| / c * (v - u) ^ k * rr l u v := mul_le_mul_of_nonneg_left hr1 hk

lemma oo_div2 (h : OO (k + 2) F U V) : OO k (fun u v => F u v / rr l u v ^ 2) U V := by
  have h1 : OO (k + 1) (fun u v => F u v / rr l u v) U V := H.oo_div (k := k + 1) h
  refine (H.oo_div h1).congr (fun u v _ _ _ _ => ?_)
  rw [div_div, sq]

lemma co_div (h : CO F U V) : CO (fun u v => F u v / rr l u v) U V := by
  refine ContinuousOn.div h H.cont_rr.co (fun p hp => ?_)
  exact (H.rr_pos hp.1 hp.2).ne'

lemma co_div2 (h : CO F U V) : CO (fun u v => F u v / rr l u v ^ 2) U V := by
  refine ContinuousOn.div h (ContinuousOn.pow H.cont_rr.co 2) (fun p hp => ?_)
  exact pow_ne_zero 2 (H.rr_pos hp.1 hp.2).ne'

/-! ### `θ`, `g`, `h`, `ḡ`, `m` -/

/-- The integrand of `r θ`. -/
private lemma cont_ral : CQ (fun u v => rr l u v * a u v * l u v) U V :=
  ContinuousOn.mul (ContinuousOn.mul H.cont_rr H.cont_a) H.cont_l

private lemma oo_ral : OO 1 (fun u v => rr l u v * a u v * l u v) U V :=
  (H.oo_rr.mul H.cont_a.oo).mul H.cont_l.oo

lemma oo_tt : OO 1 (tt l a) U V :=
  H.oo_div (k := 1) H.oo_ral.int

lemma cont_tt : CQ (tt l a) U V := by
  refine glue ?_ H.oo_tt (fun u _ _ => tt_diag l a u)
  exact H.co_div (cont_int_v H.cont_ral.co H.cont_ral.oo).co

/-- The integrand of `log g`. -/
private lemma co_ttl : CO (fun u v => tt l a u v ^ 2 * l u v / rr l u v) U V :=
  H.co_div (F := fun u v => tt l a u v ^ 2 * l u v)
    (ContinuousOn.mul (ContinuousOn.pow H.cont_tt.co 2) H.cont_l.co)

private lemma oo_ttl : OO 0 (fun u v => tt l a u v ^ 2 * l u v / rr l u v) U V := by
  have h : OO (1 * 2 + 0) (fun u v => tt l a u v ^ 2 * l u v) U V :=
    (H.oo_tt.pow 2).mul H.cont_l.oo
  exact (H.oo_div (k := 1) h).mono (Nat.zero_le 1)

lemma cont_gg : CQ (gg l a) U V := by
  have h : CQ (fun u v => ∫ y in u..v, tt l a u y ^ 2 * l u y / rr l u y) U V :=
    cont_int_v H.co_ttl H.oo_ttl
  exact Real.continuous_exp.comp_continuousOn h

lemma gg_ge_one (h : (u, v) ∈ QQ U V) : 1 ≤ gg l a u v := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  refine Real.one_le_exp (intervalIntegral.integral_nonneg h3 (fun y hy => ?_))
  have hy' : (u, y) ∈ QQ U V := ⟨h1, h2, hy.1, hy.2.trans h4⟩
  exact div_nonneg (mul_nonneg (sq_nonneg _) (H.pos u y hy').le) (H.rr_nonneg hy')

/-- The integrand of `r² h`. -/
private lemma cont_gtl : CQ (fun u v => gg l a u v * tt l a u v ^ 2 * l u v) U V :=
  ContinuousOn.mul (ContinuousOn.mul H.cont_gg (ContinuousOn.pow H.cont_tt 2)) H.cont_l

private lemma oo_gtl : OO 2 (fun u v => gg l a u v * tt l a u v ^ 2 * l u v) U V :=
  (H.cont_gg.oo.mul (H.oo_tt.pow 2)).mul H.cont_l.oo

lemma oo_hh : OO 1 (hh l a) U V :=
  H.oo_div2 (k := 1) H.oo_gtl.int

lemma cont_hh : CQ (hh l a) U V := by
  refine glue ?_ H.oo_hh (fun u _ _ => hh_diag l a u)
  exact H.co_div2 (cont_int_v H.cont_gtl.co H.cont_gtl.oo).co

lemma hh_nonneg (h : (u, v) ∈ QQ U V) : 0 ≤ hh l a u v := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  refine div_nonneg (intervalIntegral.integral_nonneg h3 (fun y hy => ?_)) (sq_nonneg _)
  have hy' : (u, y) ∈ QQ U V := ⟨h1, h2, hy.1, hy.2.trans h4⟩
  exact mul_nonneg (mul_nonneg (Real.exp_pos _).le (sq_nonneg _)) (H.pos u y hy').le

private lemma cont_hl : CQ (fun u v => hh l a u v * l u v) U V :=
  ContinuousOn.mul H.cont_hh H.cont_l

lemma cont_bb : CQ (bb l a) U V := by
  have h : CQ (fun u v => ∫ y in u..v, hh l a u y * l u y) U V :=
    cont_int_v H.cont_hl.co H.cont_hl.oo
  exact (continuous_const.add continuous_id).comp_continuousOn (g := fun x : ℝ => 1 + x) h

lemma bb_ge_one (h : (u, v) ∈ QQ U V) : 1 ≤ bb l a u v := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  refine le_add_of_nonneg_right (intervalIntegral.integral_nonneg h3 (fun y hy => ?_))
  have hy' : (u, y) ∈ QQ U V := ⟨h1, h2, hy.1, hy.2.trans h4⟩
  exact mul_nonneg (H.hh_nonneg hy') (H.pos u y hy').le

lemma cont_mm : CQ (mm l a) U V :=
  ContinuousOn.div_const (ContinuousOn.mul H.cont_rr (ContinuousOn.sub continuousOn_const
    (ContinuousOn.div H.cont_bb H.cont_gg (fun _ _ => (Real.exp_pos _).ne')))) 2

lemma cont_nn : CQ (nn l a) U V :=
  ContinuousOn.neg (ContinuousOn.mul (H.cont_l.diag H.le) H.cont_bb)

lemma cont_lu : CQ (lu l a) U V :=
  ContinuousOn.neg (ContinuousOn.mul (ContinuousOn.mul H.cont_l (H.cont_l.diag H.le)) H.cont_hh)

lemma oo_lu : OO 1 (lu l a) U V :=
  ((H.cont_l.oo.mul (H.cont_l.diag H.le).oo).mul H.oo_hh).neg

lemma nn_neg (h : (u, v) ∈ QQ U V) : nn l a u v < 0 := by
  have h1 : 0 < l u u := H.pos u u ⟨h.1, h.2.1, le_rfl, h.2.1.trans H.le⟩
  have h2 : 0 < bb l a u v := zero_lt_one.trans_le (H.bb_ge_one h)
  exact neg_neg_of_pos (mul_pos h1 h2)

/-! ### The right sides of the equations -/

lemma cont_Fl : CQ (fun u v => Fl (l u) (a u) u v) U V :=
  H.cont_lu

lemma cont_Fa : CQ (fun u v => Fa (l u) (a u) u v) U V := by
  -- the three terms in the bracket
  have c1 : CO (fun u v => 2 * hh l a u v * a u v) U V :=
    ContinuousOn.mul (ContinuousOn.mul continuousOn_const H.cont_hh.co) H.cont_a.co
  have o1 : OO 1 (fun u v => 2 * hh l a u v * a u v) U V :=
    (H.oo_hh.const_mul 2).mul H.cont_a.oo
  have c2 : CO (fun u v => gg l a u v * tt l a u v ^ 3 / rr l u v ^ 2) U V :=
    H.co_div2 (F := fun u v => gg l a u v * tt l a u v ^ 3)
      (ContinuousOn.mul H.cont_gg.co (ContinuousOn.pow H.cont_tt.co 3))
  have o2' : OO (0 + 1 * 3) (fun u v => gg l a u v * tt l a u v ^ 3) U V :=
    H.cont_gg.oo.mul (H.oo_tt.pow 3)
  have o2 : OO 1 (fun u v => gg l a u v * tt l a u v ^ 3 / rr l u v ^ 2) U V :=
    H.oo_div2 (k := 1) o2'
  have c3 : CO (fun u v => 3 * hh l a u v * tt l a u v / rr l u v) U V :=
    H.co_div (F := fun u v => 3 * hh l a u v * tt l a u v)
      (ContinuousOn.mul (ContinuousOn.mul continuousOn_const H.cont_hh.co) H.cont_tt.co)
  have o3' : OO (1 + 1) (fun u v => 3 * hh l a u v * tt l a u v) U V :=
    (H.oo_hh.const_mul 3).mul H.oo_tt
  have o3 : OO 1 (fun u v => 3 * hh l a u v * tt l a u v / rr l u v) U V :=
    H.oo_div (k := 1) o3'
  have hc : CQ (fun u v => 2 * hh l a u v * a u v + gg l a u v * tt l a u v ^ 3 / rr l u v ^ 2 -
      3 * hh l a u v * tt l a u v / rr l u v) U V :=
    glue (ContinuousOn.sub (ContinuousOn.add c1 c2) c3) ((o1.add o2).sub o3)
      (fun u _ _ => by simp)
  exact ContinuousOn.mul (H.cont_l.diag H.le) hc

/-- `r` is monotone along a cone. -/
private lemma rr_mono {y z : ℝ} (h : (u, z) ∈ QQ U V) (hy : u ≤ y) (hyz : y ≤ z) :
    rr l u y ≤ rr l u z := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  have iz := intervalIntegrable_v H.cont_l.co H.cont_l.oo h1 h2 h3 h4
  have iy := intervalIntegrable_v H.cont_l.co H.cont_l.oo h1 h2 hy (hyz.trans h4)
  have h5 := intervalIntegral.integral_interval_sub_left iz iy
  have h6 : 0 ≤ ∫ x in y..z, l u x := intervalIntegral.integral_nonneg hyz
    (fun x hx => (H.pos u x ⟨h1, h2, hy.trans hx.1, hx.2.trans h4⟩).le)
  rw [← h5] at h6
  exact sub_nonneg.1 h6

/-- `|θ| ≤ C r` if `|a| ≤ C`. -/
private lemma tt_le {C : ℝ} (h : (u, v) ∈ QQ U V) (ha : ∀ y ∈ Icc u v, |a u y| ≤ C) :
    |tt l a u v| ≤ C * rr l u v := by
  have h' := h
  obtain ⟨h1, h2, h3, h4⟩ := h'
  have h3' : u ≤ v := h3
  rcases h3'.eq_or_lt with e | e
  · subst e
    simp
  have hC : 0 ≤ C := (abs_nonneg _).trans (ha u ⟨le_rfl, h3⟩)
  have hr : 0 < rr l u v := H.rr_pos h e
  have il := intervalIntegrable_v H.cont_l.co H.cont_l.oo h1 h2 h3 h4
  have key : ‖∫ y in u..v, rr l u y * a u y * l u y‖ ≤ ∫ y in u..v, C * rr l u v * l u y := by
    refine intervalIntegral.norm_integral_le_of_norm_le h3
      (Filter.Eventually.of_forall (fun y hy => ?_)) (il.const_mul _)
    have hy' : (u, y) ∈ QQ U V := ⟨h1, h2, hy.1.le, hy.2.trans h4⟩
    have r0 := H.rr_nonneg hy'
    have r1 := H.rr_mono h hy.1.le hy.2
    have l0 := H.pos u y hy'
    rw [Real.norm_eq_abs, abs_mul, abs_mul, abs_of_nonneg r0, abs_of_pos l0]
    refine mul_le_mul_of_nonneg_right ?_ l0.le
    calc rr l u y * |a u y| ≤ rr l u v * C :=
          mul_le_mul r1 (ha y ⟨hy.1.le, hy.2⟩) (abs_nonneg _) hr.le
      _ = C * rr l u v := mul_comm _ _
  rw [intervalIntegral.integral_const_mul, Real.norm_eq_abs] at key
  have e1 : tt l a u v = (∫ y in u..v, rr l u y * a u y * l u y) / rr l u v := rfl
  rw [e1, abs_div, abs_of_pos hr, div_le_iff₀ hr]
  exact key

/-- A bound of `h` that does not use a lower bound of `l`. -/
lemma hh_le {C : ℝ} (h : (u, v) ∈ QQ U V) (hl : ∀ y ∈ Icc u v, l u y ≤ 1)
    (ha : ∀ y ∈ Icc u v, |a u y| ≤ C) :
    hh l a u v ≤ Real.exp (C ^ 2 * (v - u) ^ 2) * C ^ 2 * (v - u) := by
  have h' := h
  obtain ⟨h1, h2, h3, h4⟩ := h'
  have h3' : u ≤ v := h3
  rcases h3'.eq_or_lt with e | e
  · subst e
    simp
  have hC : 0 ≤ C := (abs_nonneg _).trans (ha u ⟨le_rfl, h3⟩)
  have hw : 0 < v - u := sub_pos.2 e
  have hr : 0 < rr l u v := H.rr_pos h e
  have il := intervalIntegrable_v H.cont_l.co H.cont_l.oo h1 h2 h3 h4
  have hQ : ∀ y ∈ Icc u v, (u, y) ∈ QQ U V := fun y hy => ⟨h1, h2, hy.1, hy.2.trans h4⟩
  -- `r ≤ v - u`
  have hrw : rr l u v ≤ v - u := by
    have h5 := intervalIntegral.integral_mono_on h3 il (intervalIntegrable_const (c := (1 : ℝ))) hl
    rw [intervalIntegral.integral_const, smul_eq_mul, mul_one] at h5
    exact h5
  -- `|θ| ≤ C r` on the cone
  have hth : ∀ y ∈ Icc u v, |tt l a u y| ≤ C * rr l u y := fun y hy =>
    H.tt_le (hQ y hy) (fun z hz => ha z ⟨hz.1, hz.2.trans hy.2⟩)
  have hth2 : ∀ y ∈ Icc u v, tt l a u y ^ 2 ≤ C ^ 2 * rr l u y ^ 2 := by
    intro y hy
    rw [← sq_abs, ← mul_pow]
    exact pow_le_pow_left₀ (abs_nonneg _) (hth y hy) 2
  -- the exponent
  have hex : ∀ y ∈ Icc u v, ∫ t in u..y, tt l a u t ^ 2 * l u t / rr l u t ≤
      C ^ 2 * (v - u) ^ 2 := by
    intro y hy
    have h5 : ∀ t ∈ Icc u y, tt l a u t ^ 2 * l u t / rr l u t ≤ C ^ 2 * (v - u) := by
      intro t ht
      have ht' : t ∈ Icc u v := ⟨ht.1, ht.2.trans hy.2⟩
      have r0 := H.rr_nonneg (hQ t ht')
      have r1 : rr l u t ≤ v - u := (H.rr_mono h ht'.1 ht'.2).trans hrw
      have l0 := (H.pos u t (hQ t ht')).le
      refine div_le_of_le_mul₀ r0 (mul_nonneg (sq_nonneg _) hw.le) ?_
      calc tt l a u t ^ 2 * l u t ≤ C ^ 2 * rr l u t ^ 2 * 1 :=
            mul_le_mul (hth2 t ht') (hl t ht') l0 (by positivity)
        _ = C ^ 2 * rr l u t * rr l u t := by ring
        _ ≤ C ^ 2 * (v - u) * rr l u t :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left r1 (sq_nonneg _)) r0
    have i5 := intervalIntegrable_v H.co_ttl H.oo_ttl h1 h2 hy.1 (hy.2.trans h4)
    have h6 := intervalIntegral.integral_mono_on hy.1 i5
      (intervalIntegrable_const (c := C ^ 2 * (v - u))) h5
    rw [intervalIntegral.integral_const, smul_eq_mul] at h6
    calc ∫ t in u..y, tt l a u t ^ 2 * l u t / rr l u t ≤ (y - u) * (C ^ 2 * (v - u)) := h6
      _ ≤ (v - u) * (C ^ 2 * (v - u)) :=
          mul_le_mul_of_nonneg_right (sub_le_sub_right hy.2 u) (mul_nonneg (sq_nonneg _) hw.le)
      _ = C ^ 2 * (v - u) ^ 2 := by ring
  have hgg : ∀ y ∈ Icc u v, gg l a u y ≤ Real.exp (C ^ 2 * (v - u) ^ 2) := fun y hy =>
    Real.exp_le_exp.2 (hex y hy)
  -- the integral in `h`
  set E := Real.exp (C ^ 2 * (v - u) ^ 2) with hE
  have hE0 : 0 < E := Real.exp_pos _
  have h7 : ∀ y ∈ Icc u v, gg l a u y * tt l a u y ^ 2 * l u y ≤
      E * (C ^ 2 * rr l u v ^ 2) * l u y := by
    intro y hy
    have r0 := H.rr_nonneg (hQ y hy)
    have r1 := H.rr_mono h hy.1 hy.2
    refine mul_le_mul_of_nonneg_right ?_ (H.pos u y (hQ y hy)).le
    refine mul_le_mul (hgg y hy) ((hth2 y hy).trans ?_) (sq_nonneg _) hE0.le
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ r0 r1 2) (sq_nonneg _)
  have i7 := intervalIntegrable_v H.cont_gtl.co H.cont_gtl.oo h1 h2 h3 h4
  have h8 := intervalIntegral.integral_mono_on h3 i7 (il.const_mul (E * (C ^ 2 * rr l u v ^ 2))) h7
  rw [intervalIntegral.integral_const_mul] at h8
  have e1 : hh l a u v = (∫ y in u..v, gg l a u y * tt l a u y ^ 2 * l u y) / rr l u v ^ 2 := rfl
  rw [e1, div_le_iff₀ (pow_pos hr 2)]
  calc ∫ y in u..v, gg l a u y * tt l a u y ^ 2 * l u y
      ≤ E * (C ^ 2 * rr l u v ^ 2) * rr l u v := h8
    _ ≤ E * (C ^ 2 * rr l u v ^ 2) * (v - u) := mul_le_mul_of_nonneg_left hrw (by positivity)
    _ = E * C ^ 2 * (v - u) * rr l u v ^ 2 := by ring

end Adm

/-! ### Truncation -/

lemma tl_pos {N : ℝ} (hN : 1 ≤ N) (x : ℝ) : 1 / N ≤ tl N x ∧ 0 < tl N x ∧ tl N x ≤ 1 := by
  have h0 : 0 < N := zero_lt_one.trans_le hN
  have h1 : 1 / N ≤ tl N x := le_max_left _ _
  exact ⟨h1, (one_div_pos.2 h0).trans_le h1,
    max_le ((div_le_one h0).2 hN) (min_le_right _ _)⟩

lemma ta_abs {N : ℝ} (hN : 1 ≤ N) (x : ℝ) : |ta N x| ≤ N :=
  abs_le.2 ⟨le_max_left _ _, max_le (by linarith) (min_le_right _ _)⟩

lemma tl_eq {N x : ℝ} (h1 : 1 / N ≤ x) (h2 : x ≤ 1) : tl N x = x := by
  rw [tl, min_eq_left h2, max_eq_right h1]

lemma ta_eq {N x : ℝ} (h : |x| ≤ N) : ta N x = x := by
  rw [ta, min_eq_left (abs_le.1 h).2, max_eq_right (abs_le.1 h).1]

/-- Cutting off is Lipschitz with constant `1`. -/
private lemma cut_lip (b c x y : ℝ) : |max b (min x c) - max b (min y c)| ≤ |x - y| :=
  calc |max b (min x c) - max b (min y c)| ≤ max |b - b| |min x c - min y c| :=
        abs_max_sub_max_le_max _ _ _ _
    _ = |min x c - min y c| := by rw [sub_self, abs_zero, max_eq_right (abs_nonneg _)]
    _ ≤ max |x - y| |c - c| := abs_min_sub_min_le_max _ _ _ _
    _ = |x - y| := by rw [sub_self, abs_zero, max_eq_left (abs_nonneg _)]

lemma tl_lip (N x y : ℝ) : |tl N x - tl N y| ≤ |x - y| :=
  cut_lip _ _ _ _

lemma ta_lip (N x y : ℝ) : |ta N x - ta N y| ≤ |x - y| :=
  cut_lip _ _ _ _

private lemma continuous_cut (b c : ℝ) : Continuous (fun x : ℝ => max b (min x c)) :=
  continuous_const.max (continuous_id.min continuous_const)

/-- The truncated functions are admissible. -/
lemma adm_trunc {N : ℝ} (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (hl : CQ l U V) (ha : CQ a U V) :
    Adm U V (fun u y => tl N (l u y)) (fun u y => ta N (a u y)) where
  one_le := h1
  le := h2
  cont_l := (continuous_cut (1 / N) 1).comp_continuousOn hl
  cont_a := (continuous_cut (-N) N).comp_continuousOn ha
  pos := fun u v _ => (tl_pos hN (l u v)).2.1

lemma cont_FlT {N : ℝ} (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (hl : CQ l U V) (ha : CQ a U V) :
    CQ (fun u v => FlT N (l u) (a u) u v) U V :=
  (adm_trunc hN h1 h2 hl ha).cont_Fl

lemma cont_FaT {N : ℝ} (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (hl : CQ l U V) (ha : CQ a U V) :
    CQ (fun u v => FaT N (l u) (a u) u v) U V :=
  (adm_trunc hN h1 h2 hl ha).cont_Fa

end Loc
end ScalarCollapse
