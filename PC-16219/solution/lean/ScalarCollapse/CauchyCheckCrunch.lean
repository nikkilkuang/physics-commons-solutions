import ScalarCollapse.CauchyMain

/-!
# Check: a collapsing universe is not complete

An incomplete development fails both completeness conditions.

The time reversed expanding universe (big crunch): `η = 1 - (u+v)/2`, `ρ = (v-u)/2`, `a² = η`,
`φ = (√3/2) log η`, on `u + v < 2`. The curvature singularity is at `u + v = 2`; the development is
inextendible and every geodesic ends there after a finite affine length.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

def Dc : Set (ℝ × ℝ) := {p | p ∈ E ∧ p.1 + p.2 < 2}

lemma et_pos {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ Dc) : 0 < 1 - (u + v) / 2 := by
  have : u + v < 2 := h.2
  linarith
lemma rt_pos' {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ Dc) : 0 < √(1 - (u + v) / 2) := Real.sqrt_pos.2 (et_pos h)
lemma et_eq {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ Dc) : 1 - (u + v) / 2 = √(1 - (u + v) / 2) ^ 2 :=
  (Real.sq_sqrt (et_pos h).le).symm

lemma wu (u v : ℝ) : HasDerivAt (fun x => (v - x) / 2) (-1 / 2) u := ((hasDerivAt_id u).const_sub v).div_const 2
lemma wv (u v : ℝ) : HasDerivAt (fun y => (y - u) / 2) (1 / 2) v := ((hasDerivAt_id v).sub_const u).div_const 2
lemma eu (u v : ℝ) : HasDerivAt (fun x => 1 - (x + v) / 2) (-(1 / 2)) u :=
  (((hasDerivAt_id u).add_const v).div_const 2).const_sub 1
lemma ev (u v : ℝ) : HasDerivAt (fun y => 1 - (u + y) / 2) (-(1 / 2)) v :=
  (((hasDerivAt_id v).const_add u).div_const 2).const_sub 1
lemma ru {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ Dc) :
    HasDerivAt (fun x => √(1 - (x + v) / 2)) (-(1 / (4 * √(1 - (u + v) / 2)))) u := by
  refine ((eu u v).sqrt (et_pos h).ne').congr_deriv ?_
  have := (rt_pos' h).ne'
  field_simp; norm_num
lemma rv {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ Dc) :
    HasDerivAt (fun y => √(1 - (u + y) / 2)) (-(1 / (4 * √(1 - (u + v) / 2)))) v := by
  refine ((ev u v).sqrt (et_pos h).ne').congr_deriv ?_
  have := (rt_pos' h).ne'
  field_simp; norm_num

lemma wc : ContinuousOn (fun p : ℝ × ℝ => (p.2 - p.1) / 2) Dc := by fun_prop
lemma ec : ContinuousOn (fun p : ℝ × ℝ => 1 - (p.1 + p.2) / 2) Dc := by fun_prop
lemma rc : ContinuousOn (fun p : ℝ × ℝ => √(1 - (p.1 + p.2) / 2)) Dc := ec.sqrt
lemma d1 {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F Dc) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => F p / (k * √(1 - (p.1 + p.2) / 2))) Dc :=
  hF.div (continuousOn_const.mul rc) (fun p hp => mul_ne_zero hk (rt_pos' (u := p.1) (v := p.2) hp).ne')
lemma d3 {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F Dc) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => F p / (k * ((1 - (p.1 + p.2) / 2) * √(1 - (p.1 + p.2) / 2)))) Dc :=
  hF.div (continuousOn_const.mul (ec.mul rc)) (fun p hp => mul_ne_zero hk
    (mul_ne_zero (et_pos (u := p.1) (v := p.2) hp).ne' (rt_pos' (u := p.1) (v := p.2) hp).ne'))
lemma dn (c : ℝ) {k : ℝ} (hk : k ≠ 0) (n : ℕ) :
    ContinuousOn (fun p : ℝ × ℝ => c / (k * (1 - (p.1 + p.2) / 2) ^ n)) Dc :=
  continuousOn_const.div (continuousOn_const.mul (ec.pow n))
    (fun p hp => mul_ne_zero hk (pow_ne_zero n (et_pos (u := p.1) (v := p.2) hp).ne'))

lemma d0 (c : ℝ) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => c / (k * (1 - (p.1 + p.2) / 2))) Dc :=
  continuousOn_const.div (continuousOn_const.mul ec)
    (fun p hp => mul_ne_zero hk (et_pos (u := p.1) (v := p.2) hp).ne')

/-- The big crunch as a term of `CauchyDev`. -/
def crunch : CauchyDev where
  D := Dc
  D_sub := fun _ h => h.1
  D_init := fun s hs => ⟨⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩, by show -s + s < 2; linarith⟩
  D_past := fun u v u' v' h h' h1 h2 => ⟨h', by have : u + v < 2 := h.2; show u' + v' < 2; linarith⟩
  D_open := fun p hp => by
    have h1 : IsOpen {q : ℝ × ℝ | q.1 + q.2 < 2} := isOpen_lt (continuous_fst.add continuous_snd) continuous_const
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (h1.mem_nhds hp.2)] with q h2 h3
    exact ⟨h2, h3⟩
  r := fun u v => (v - u) / 2 * √(1 - (u + v) / 2)
  φ := fun u v => √3 / 2 * Real.log (1 - (u + v) / 2)
  Om := fun u v => 1 - (u + v) / 2
  lam := fun u v => √(1 - (u + v) / 2) / 2 - (v - u) / 2 / (4 * √(1 - (u + v) / 2))
  nu := fun u v => -(√(1 - (u + v) / 2) / 2) - (v - u) / 2 / (4 * √(1 - (u + v) / 2))
  ruv := fun u v => -((v - u) / 2) / (16 * ((1 - (u + v) / 2) * √(1 - (u + v) / 2)))
  lamv := fun u v => -(1 / (4 * √(1 - (u + v) / 2))) -
    (v - u) / 2 / (16 * ((1 - (u + v) / 2) * √(1 - (u + v) / 2)))
  nuu := fun u v => 1 / (4 * √(1 - (u + v) / 2)) -
    (v - u) / 2 / (16 * ((1 - (u + v) / 2) * √(1 - (u + v) / 2)))
  φu := fun u v => -(√3 / (4 * (1 - (u + v) / 2)))
  φv := fun u v => -(√3 / (4 * (1 - (u + v) / 2)))
  φuu := fun u v => -(√3 / (8 * (1 - (u + v) / 2) ^ 2))
  φuv := fun u v => -(√3 / (8 * (1 - (u + v) / 2) ^ 2))
  φvv := fun u v => -(√3 / (8 * (1 - (u + v) / 2) ^ 2))
  Omu := fun _ _ => -(1 / 2)
  Omv := fun _ _ => -(1 / 2)
  r_C1 :=
    { cont := wc.mul rc
      cont_u := (rc.div_const 2).neg.sub (d1 wc four_ne_zero)
      cont_v := (rc.div_const 2).sub (d1 wc four_ne_zero)
      deriv_u := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine ((wu u v).mul (ru h)).congr_deriv ?_
        generalize √(1 - (u + v) / 2) = x at hx ⊢
        field_simp; ring
      deriv_v := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine ((wv u v).mul (rv h)).congr_deriv ?_
        generalize √(1 - (u + v) / 2) = x at hx ⊢
        field_simp; ring }
  lam_C1 :=
    { cont := (rc.div_const 2).sub (d1 wc four_ne_zero)
      cont_u := d3 wc.neg (OfNat.ofNat_ne_zero 16)
      cont_v := (d1 continuousOn_const four_ne_zero).neg.sub (d3 wc (OfNat.ofNat_ne_zero 16))
      deriv_u := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine (((ru h).div_const 2).sub ((wu u v).div ((ru h).const_mul 4) (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
        have e := et_eq h
        generalize √(1 - (u + v) / 2) = x at hx e ⊢
        rw [e]; field_simp; ring
      deriv_v := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine (((rv h).div_const 2).sub ((wv u v).div ((rv h).const_mul 4) (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
        have e := et_eq h
        generalize √(1 - (u + v) / 2) = x at hx e ⊢
        rw [e]; field_simp; ring }
  nu_C1 :=
    { cont := (rc.div_const 2).neg.sub (d1 wc four_ne_zero)
      cont_u := (d1 continuousOn_const four_ne_zero).sub (d3 wc (OfNat.ofNat_ne_zero 16))
      cont_v := d3 wc.neg (OfNat.ofNat_ne_zero 16)
      deriv_u := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine (((ru h).div_const 2).neg.sub ((wu u v).div ((ru h).const_mul 4) (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
        have e := et_eq h
        generalize √(1 - (u + v) / 2) = x at hx e ⊢
        rw [e]; field_simp; ring
      deriv_v := fun u v h _ _ => by
        have hx := (rt_pos' h).ne'
        refine (((rv h).div_const 2).neg.sub ((wv u v).div ((rv h).const_mul 4) (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
        have e := et_eq h
        generalize √(1 - (u + v) / 2) = x at hx e ⊢
        rw [e]; field_simp; ring }
  φ_C1 :=
    { cont := continuousOn_const.mul (ec.log (fun p hp => (et_pos (u := p.1) (v := p.2) hp).ne'))
      cont_u := (d0 _ four_ne_zero).neg
      cont_v := (d0 _ four_ne_zero).neg
      deriv_u := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine (((eu u v).log hx).const_mul (√3 / 2)).congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; norm_num
      deriv_v := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine (((ev u v).log hx).const_mul (√3 / 2)).congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; norm_num }
  φu_C1 :=
    { cont := (d0 _ four_ne_zero).neg
      cont_u := (dn _ (OfNat.ofNat_ne_zero 8) 2).neg
      cont_v := (dn _ (OfNat.ofNat_ne_zero 8) 2).neg
      deriv_u := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine ((hasDerivAt_const u (√3)).div ((eu u v).const_mul 4)
          (mul_ne_zero four_ne_zero hx)).neg.congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; ring
      deriv_v := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine ((hasDerivAt_const v (√3)).div ((ev u v).const_mul 4)
          (mul_ne_zero four_ne_zero hx)).neg.congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; ring }
  φv_C1 :=
    { cont := (d0 _ four_ne_zero).neg
      cont_u := (dn _ (OfNat.ofNat_ne_zero 8) 2).neg
      cont_v := (dn _ (OfNat.ofNat_ne_zero 8) 2).neg
      deriv_u := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine ((hasDerivAt_const u (√3)).div ((eu u v).const_mul 4)
          (mul_ne_zero four_ne_zero hx)).neg.congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; ring
      deriv_v := fun u v h _ _ => by
        have hx := (et_pos h).ne'
        refine ((hasDerivAt_const v (√3)).div ((ev u v).const_mul 4)
          (mul_ne_zero four_ne_zero hx)).neg.congr_deriv ?_
        generalize 1 - (u + v) / 2 = x at hx ⊢
        field_simp; ring }
  Om_C1 :=
    { cont := ec, cont_u := continuousOn_const, cont_v := continuousOn_const
      deriv_u := fun u v _ _ _ => eu u v
      deriv_v := fun u v _ _ _ => ev u v }
  Om_pos := fun _ _ h => et_pos h
  Om_init := fun s _ => by ring
  r_centre := fun u _ => by ring
  r_pos := fun u v h huv => mul_pos (by linarith) (rt_pos' h)
  eq_uv := fun u v h => by
    have hx := (rt_pos' h).ne'
    have e := et_eq h
    generalize √(1 - (u + v) / 2) = x at hx e ⊢
    rw [e]; generalize (v - u) / 2 = w; field_simp; ring
  eq_uu := fun u v h => by
    have hx := (rt_pos' h).ne'
    have e := et_eq h
    have h3 : (√3 : ℝ) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
    generalize √(1 - (u + v) / 2) = x at hx e ⊢
    rw [e]; generalize (v - u) / 2 = w
    rw [neg_sq, div_pow, h3]; field_simp; ring
  eq_vv := fun u v h => by
    have hx := (rt_pos' h).ne'
    have e := et_eq h
    have h3 : (√3 : ℝ) ^ 2 = 3 := Real.sq_sqrt (by norm_num)
    generalize √(1 - (u + v) / 2) = x at hx e ⊢
    rw [e]; generalize (v - u) / 2 = w
    rw [neg_sq, div_pow, h3]; field_simp; ring
  eq_φ := fun u v h => by
    have hx := (rt_pos' h).ne'
    have e := et_eq h
    generalize √(1 - (u + v) / 2) = x at hx e ⊢
    rw [e]; generalize (v - u) / 2 = w; field_simp; ring

lemma int_eta (c a b : ℝ) : ∫ y in a..b, (1 - (c + y) / 2) = (b - a) - (c * (b - a) + (b ^ 2 - a ^ 2) / 2) / 2 := by
  have h : ∀ y ∈ uIcc a b, HasDerivAt (fun y => y - (c * y + y ^ 2 / 2) / 2) (1 - (c + y) / 2) y := fun y _ => by
    refine ((hasDerivAt_id y).sub ((((hasDerivAt_id y).const_mul c).add (((hasDerivAt_id y).pow 2).div_const 2)).div_const 2)).congr_deriv ?_
    simp
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt h (Continuous.intervalIntegrable (by fun_prop) _ _)]
  ring

/-- The big crunch is incomplete in the sense of both definitions. -/
theorem crunch_incomplete : ¬ crunch.OutgoingComplete ∧ ¬ crunch.IngoingComplete := by
  constructor
  · intro h
    have h0 : ((0, 0) : ℝ × ℝ) ∈ crunch.D := by simpa using crunch.D_init 0 le_rfl
    obtain ⟨v, hv, hD, hC⟩ := h 0 0 h0 1
    have h2 : (0 : ℝ) + v < 2 := hD.2
    change 1 < ∫ y in (0 : ℝ)..v, (1 - (0 + y) / 2) at hC
    rw [int_eta] at hC
    nlinarith [sq_nonneg (v - 2)]
  · intro h
    have h0 : ((1, 1) : ℝ × ℝ) ∉ crunch.D := fun h => by
      have : (1 : ℝ) + 1 < 2 := h.2
      norm_num at this
    obtain ⟨u, hD, hC⟩ := h 1 zero_le_one h0 1
    have h2 : u + 1 < 2 := hD.2
    change 1 < ∫ x in (-1 : ℝ)..u, (1 - (x + 1) / 2) at hC
    have e : (fun x : ℝ => 1 - (x + 1) / 2) = fun x => 1 - (1 + x) / 2 := by funext x; ring
    rw [e, int_eta] at hC
    nlinarith [sq_nonneg (u - 1)]

end ScalarCollapse.CauchyCheck
