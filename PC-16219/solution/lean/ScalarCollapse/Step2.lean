import ScalarCollapse.HalvingDefs

/-!
# Proposition 4, Step 2: the region `10^4 ≤ r ≤ R`
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-! ### Auxiliary lemmas, one for each field of `Sol.Step2`

`R` is the outer radius (`2 b^4` in the application), `η` the bound for `|α - c|` at `r = R`. -/

section Step2Aux

variable {S : Sol} {b c R η u u0 u1 v : ℝ}

/-- The mass is at most `4` on the part `r ≤ R` of a cone if it is at most `4` at `r = R`. -/
private lemma s2_m_le (hR : S.RInf) (hR0 : 0 ≤ R) (hu : 1 ≤ u) (huv : u < v)
    (hm : S.m u (S.V u R) ≤ 4) (hr : S.r u v ≤ R) : S.m u v ≤ 4 := by
  exact (S.m_mono_v hu huv.le ((S.le_V_iff hR hu huv.le hR0).2 hr)).trans hm

/-- Field `f_ge` (with the bound for `μ`). -/
private lemma s2_f_ge (hu : 1 ≤ u) (huv : u < v) (h4 : 10 ^ 4 ≤ S.r u v) (hm : S.m u v ≤ 4) :
    9992 / 10000 ≤ S.f u v ∧ S.q u v ≤ 81 / 10 / S.r u v ^ 2 ∧ S.mu u v ≤ 8 / S.r u v := by
  have hr := S.r_pos hu huv
  have hf := S.f_pos' hu huv
  have hmu : S.mu u v ≤ 8 / S.r u v := by
    unfold Sol.mu
    exact div_le_div_of_nonneg_right (by linarith) hr.le
  have hmu2 : S.mu u v ≤ 8 / 10 ^ 4 :=
    hmu.trans (div_le_div_of_nonneg_left (by norm_num) (by norm_num) h4)
  have hf2 : 9992 / 10000 ≤ S.f u v := by
    rw [Sol.f_eq]
    norm_num at hmu2 ⊢
    linarith
  refine ⟨hf2, ?_, hmu⟩
  have h1 : S.mu u v * S.r u v ≤ 8 := by rwa [le_div_iff₀ hr] at hmu
  rw [Sol.q_eq, div_le_div_iff₀ (by positivity) (by positivity)]
  have h2 : S.mu u v * S.r u v ^ 2 ≤ 8 * S.r u v := by
    calc S.mu u v * S.r u v ^ 2 = S.mu u v * S.r u v * S.r u v := by ring
      _ ≤ 8 * S.r u v := by gcongr
  have h3 : 9992 / 10000 * S.r u v ≤ S.f u v * S.r u v := by gcongr
  linarith

/-- Field `speed`. -/
private lemma s2_speed (hR : S.RInf) (hu : 1 ≤ u) (huv : u < v)
    (hm : S.m u (S.V u R) ≤ 4) (h4 : 10 ^ 4 ≤ S.r u v) (hr : S.r u v ≤ R) :
    998 / 1000 * S.ga u (S.V u R) ≤ -S.nu u v ∧ -S.nu u v ≤ S.ga u (S.V u R) := by
  have hr0 := S.r_pos hu huv
  have hRpos : 0 ≤ R := hr0.le.trans hr
  have hvV : v ≤ S.V u R := (S.le_V_iff hR hu huv.le hRpos).2 hr
  have huV : u < S.V u R := huv.trans_le hvV
  have hgV := S.ga_mono_v hu huv hvV
  refine ⟨?_, (S.neg_nu_le_ga hu huv).trans hgV⟩
  have hfv := (s2_f_ge hu huv h4 (s2_m_le hR hRpos hu huv hm hr)).1
  set κ : ℝ := 2 / (9992 / 10000 * S.r u v) with hκ
  have hκ0 : 0 ≤ κ := by positivity
  have hκ1 : κ * (1 / 2 * (9992 / 10000)) = (S.r u v)⁻¹ := by
    rw [hκ]; field_simp
  have hκ4 : κ * 4 ≤ 81 / 100000 := by
    have : κ ≤ 2 / (9992 / 10000 * 10 ^ 4) := by
      rw [hκ]
      exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
    norm_num at this
    linarith
  have hlog := le_of_deriv_nonpos (F := fun y => Real.log (S.ga u y) - κ * S.m u y)
      (F' := fun y => S.lam u y * S.th u y ^ 2 / S.r u y -
        κ * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2)) hvV
      (fun y hy => ((S.log_ga_v hu (huv.trans_le hy.1)).sub
        ((S.m_v u y hu (huv.trans_le hy.1)).const_mul κ)).continuousAt.continuousWithinAt)
      (fun y hy => (S.log_ga_v hu (huv.trans hy.1)).sub
        ((S.m_v u y hu (huv.trans hy.1)).const_mul κ))
      (fun y hy => by
        have huy := huv.trans hy.1
        have hry := S.r_pos hu huy
        have hle : S.r u v ≤ S.r u y := S.r_le_v hu huv.le hy.1.le
        have hyR : S.r u y ≤ R := (S.le_V_iff hR hu huy.le hRpos).1 hy.2.le
        have hfy := (s2_f_ge hu huy (h4.trans hle) (s2_m_le hR hRpos hu huy hm hyR)).1
        have hl := S.lam_pos u y hu huy.le
        have e1 : (S.r u y)⁻¹ ≤ κ * (1 / 2 * S.f u y) := by
          calc (S.r u y)⁻¹ ≤ (S.r u v)⁻¹ := by gcongr
            _ = κ * (1 / 2 * (9992 / 10000)) := hκ1.symm
            _ ≤ κ * (1 / 2 * S.f u y) := by gcongr
        have e2 : 0 ≤ S.lam u y * S.th u y ^ 2 := by positivity
        have e3 := mul_le_mul_of_nonneg_left e1 e2
        have e4 : S.lam u y * S.th u y ^ 2 / S.r u y =
          S.lam u y * S.th u y ^ 2 * (S.r u y)⁻¹ := by rw [div_eq_mul_inv]
        rw [e4]
        linarith)
  have hmv := S.m_nonneg hu huv.le
  have hg0 := S.ga_pos hu huv
  have hgR := S.ga_pos hu huV
  have h1 : Real.log (S.ga u (S.V u R)) - 81 / 100000 ≤ Real.log (S.ga u v) := by
    have e1 : 0 ≤ κ * S.m u v := by positivity
    have e2 : κ * S.m u (S.V u R) ≤ κ * 4 := by gcongr
    linarith
  have h2 : S.ga u (S.V u R) * Real.exp (-(81 / 100000)) ≤ S.ga u v := by
    have := Real.exp_le_exp.2 h1
    rwa [Real.exp_log hg0, sub_eq_add_neg, Real.exp_add, Real.exp_log hgR] at this
  have h3 : 1 - 81 / 100000 ≤ Real.exp (-(81 / 100000)) := by
    have := Real.add_one_le_exp (-(81 / 100000 : ℝ))
    linarith
  have h4' : S.ga u (S.V u R) * (1 - 81 / 100000) ≤ S.ga u v :=
    (mul_le_mul_of_nonneg_left h3 hgR.le).trans h2
  rw [S.neg_nu_eq hu huv]
  calc 998 / 1000 * S.ga u (S.V u R)
      ≤ 9992 / 10000 * (S.ga u (S.V u R) * (1 - 81 / 100000)) := by linarith
    _ ≤ 9992 / 10000 * S.ga u v := by gcongr
    _ ≤ S.f u v * S.ga u v := by gcongr

/-- `φ - c` at `r = R`, from the bound for the ledger. -/
private lemma s2_phi_R (hR : S.RInf) (hR4 : 10 ^ 4 ≤ R) (hu : 1 ≤ u) (hG : S.Gled R c u ≤ 4) :
    (S.phi u (S.V u R) - c) ^ 2 ≤ 9 / R := by
  have hR0 : 0 < R := by linarith
  have huV := S.lt_V hR hu hR0
  have hf1 := S.f_le_one hu huV
  unfold Sol.Gled at hG
  set x := (S.phi u (S.V u R) - c) ^ 2 with hx
  have hx0 : 0 ≤ x := sq_nonneg _
  have hepos := Real.exp_pos (-x)
  have he : Real.exp (-x) * (1 + x) ≤ 1 := by
    calc Real.exp (-x) * (1 + x) ≤ Real.exp (-x) * Real.exp x := by
          gcongr
          linarith [Real.add_one_le_exp x]
      _ = 1 := by rw [← Real.exp_add]; simp
  have h1 : R * (1 - Real.exp (-x)) ≤ 8 := by
    have e1 : S.f u (S.V u R) * Real.exp (-x) ≤ Real.exp (-x) :=
      mul_le_of_le_one_left hepos.le hf1
    have e2 : R / 2 * (1 - Real.exp (-x)) ≤
        R / 2 * (1 - S.f u (S.V u R) * Real.exp (-x)) := by
      gcongr
    linarith
  have h2 : R * x ≤ 8 * (1 + x) := by
    have e1 : x ≤ (1 - Real.exp (-x)) * (1 + x) := by linarith
    calc R * x ≤ R * ((1 - Real.exp (-x)) * (1 + x)) := by gcongr
      _ = R * (1 - Real.exp (-x)) * (1 + x) := by ring
      _ ≤ 8 * (1 + x) := by gcongr
  have h3 : 10 ^ 4 * x ≤ R * x := by gcongr
  rw [le_div_iff₀ hR0]
  linarith

/-- Field `phi_le`. -/
private lemma s2_phi_le (hR : S.RInf) (hu : 1 ≤ u) (huv : u < v)
    (hm : S.m u (S.V u R) ≤ 4) (hG : S.Gled R c u ≤ 4)
    (h4 : 10 ^ 4 ≤ S.r u v) (hr : S.r u v ≤ R) :
    |S.phi u v - c| ≤ 6 / √(S.r u v) := by
  have hr0 := S.r_pos hu huv
  have hR4 : 10 ^ 4 ≤ R := h4.trans hr
  have hRpos : 0 < R := hr0.trans_le hr
  have hvV : v ≤ S.V u R := (S.le_V_iff hR hu huv.le hRpos.le).2 hr
  have hrV : S.r u (S.V u R) = R := S.r_V hR hu hRpos.le
  set κ : ℝ := 2 / (9992 / 10000) with hκ
  have hcs := cs_deriv (I := fun y => S.phi u y) (J := fun y => κ * S.m u y)
    (K := fun y => -(S.r u y)⁻¹) (I' := fun y => S.lam u y * S.th u y / S.r u y)
    (J' := fun y => κ * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2))
    (K' := fun y => S.lam u y / S.r u y ^ 2) hvV
    (fun y hy => (S.phi_v u y hu (huv.trans_le hy.1)).continuousAt.continuousWithinAt)
    (fun y hy =>
      ((S.m_v u y hu (huv.trans_le hy.1)).const_mul κ).continuousAt.continuousWithinAt)
    (fun y hy => ((S.r_v u y hu (huv.trans_le hy.1)).inv
      (S.r_pos hu (huv.trans_le hy.1)).ne').neg.continuousAt.continuousWithinAt)
    (fun y hy => S.phi_v u y hu (huv.trans hy.1))
    (fun y hy => (S.m_v u y hu (huv.trans hy.1)).const_mul κ)
    (fun y hy => by
      refine ((S.r_v u y hu (huv.trans hy.1)).inv
        (S.r_pos hu (huv.trans hy.1)).ne').neg.congr_deriv ?_
      ring)
    (fun y hy => by
      have h1 := S.f_pos' hu (huv.trans hy.1)
      have h2 := S.lam_pos u y hu (huv.trans hy.1).le
      positivity)
    (fun y hy => by
      have h2 := S.lam_pos u y hu (huv.trans hy.1).le
      positivity)
    (fun y hy => by
      have huy := huv.trans hy.1
      have hry := S.r_pos hu huy
      have hle : S.r u v ≤ S.r u y := S.r_le_v hu huv.le hy.1.le
      have hyR : S.r u y ≤ R := (S.le_V_iff hR hu huy.le hRpos.le).1 hy.2.le
      have hfy := (s2_f_ge hu huy (h4.trans hle) (s2_m_le hR hRpos.le hu huy hm hyR)).1
      have hl := S.lam_pos u y hu huy.le
      have e1 : 1 ≤ κ * (1 / 2 * S.f u y) := by
        calc (1 : ℝ) = κ * (1 / 2 * (9992 / 10000)) := by rw [hκ]; norm_num
          _ ≤ κ * (1 / 2 * S.f u y) := by gcongr
      have e2 : 0 ≤ (S.lam u y * S.th u y / S.r u y) ^ 2 := sq_nonneg _
      calc (S.lam u y * S.th u y / S.r u y) ^ 2
          ≤ (S.lam u y * S.th u y / S.r u y) ^ 2 * (κ * (1 / 2 * S.f u y)) :=
            le_mul_of_one_le_right e2 e1
        _ = κ * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) *
            (S.lam u y / S.r u y ^ 2) := by ring)
  simp only [hrV] at hcs
  have hmv := S.m_nonneg hu huv.le
  set s := √(S.r u v) with hs
  have hs0 : 0 < s := Real.sqrt_pos.2 hr0
  have hss : s * s = S.r u v := Real.mul_self_sqrt hr0.le
  have h1 : (S.phi u (S.V u R) - S.phi u v) ^ 2 ≤ (29 / 10 / s) ^ 2 := by
    refine hcs.trans ?_
    have e1 : κ * S.m u (S.V u R) - κ * S.m u v ≤ 841 / 100 := by
      have : κ * S.m u (S.V u R) ≤ κ * 4 := by gcongr
      have h0 : 0 ≤ κ * S.m u v := by positivity
      have h5 : κ * 4 ≤ 841 / 100 := by rw [hκ]; norm_num
      linarith
    have e2 : -R⁻¹ - -(S.r u v)⁻¹ ≤ (S.r u v)⁻¹ := by
      have : 0 < R⁻¹ := by positivity
      linarith
    have e3 : 0 ≤ -R⁻¹ - -(S.r u v)⁻¹ := by
      have : R⁻¹ ≤ (S.r u v)⁻¹ := by gcongr
      linarith
    calc (κ * S.m u (S.V u R) - κ * S.m u v) * (-R⁻¹ - -(S.r u v)⁻¹)
        ≤ 841 / 100 * (S.r u v)⁻¹ := mul_le_mul e1 e2 e3 (by norm_num)
      _ = (29 / 10 / s) ^ 2 := by rw [← hss]; field_simp; norm_num
  have h2 : (S.phi u (S.V u R) - c) ^ 2 ≤ (3 / s) ^ 2 := by
    refine (s2_phi_R hR hR4 hu hG).trans ?_
    calc 9 / R ≤ 9 / S.r u v := by gcongr
      _ = (3 / s) ^ 2 := by rw [← hss]; field_simp; norm_num
  have h1' := abs_le_of_sq_le_sq h1 (by positivity)
  have h2' := abs_le_of_sq_le_sq h2 (by positivity)
  have e : S.phi u v - c =
      (S.phi u (S.V u R) - c) - (S.phi u (S.V u R) - S.phi u v) := by ring
  rw [e]
  refine (abs_sub _ _).trans ((add_le_add h2' h1').trans ?_)
  rw [← add_div]
  gcongr
  norm_num

/-- Field `cross`. -/
private lemma s2_cross (hR : S.RInf) (hR0 : 0 < R) (hu1 : 1 ≤ u1) (huu : u1 ≤ u) (huv : u < v)
    (h4 : 10 ^ 4 ≤ S.r u v)
    (hsp : ∀ x ∈ Icc u1 u, 10 ^ 4 ≤ S.r x v → S.r x v ≤ R →
      998 / 1000 * S.ga x (S.V x R) ≤ -S.nu x v)
    (ht : 5 / 2 * R ≤ S.tau R u - S.tau R u1) : R ≤ S.r u1 v := by
  by_contra hlt
  push Not at hlt
  have hx1 : ∀ x ∈ Icc u1 u, 1 ≤ x ∧ x < v := fun x hx => ⟨hu1.trans hx.1, hx.2.trans_lt huv⟩
  have h := le_of_deriv_nonpos (F := fun x => S.r x v + 998 / 1000 * S.tau R x)
    (F' := fun x => S.nu x v + 998 / 1000 * S.ga x (S.V x R)) huu
    (((contOn_u S.cont_r v).mono
        (fun x hx => ⟨(hx1 x hx).1, (hx1 x hx).2.le⟩)).add
      (((S.contOn_tau hR hR0).mono (fun x hx => (hx1 x hx).1)).const_mul (998 / 1000)))
    (fun x hx => (S.r_u x v (hu1.trans_lt hx.1) (hx.2.trans huv)).add
      ((S.tau_deriv hR hR0 (hu1.trans_lt hx.1)).const_mul _))
    (fun x hx => by
      have hxI : x ∈ Icc u1 u := ⟨hx.1.le, hx.2.le⟩
      have e1 : S.r u v ≤ S.r x v := S.r_le_u (hx1 x hxI).1 hx.2.le huv.le
      have e2 : S.r x v ≤ S.r u1 v := S.r_le_u hu1 hx.1.le (hx1 x hxI).2.le
      have := hsp x hxI (h4.trans e1) (e2.trans hlt.le)
      linarith)
  linarith

/-- A ray that was outside `{r < ρ}` at `u0` and is inside at `u` crosses `r = ρ`. -/
private lemma s2_crossing {ρ : ℝ} (hu0 : 1 ≤ u0) (huu : u0 ≤ u) (huv : u < v)
    (hr : S.r u v ≤ ρ) (hr0 : ρ ≤ S.r u0 v) : ∃ x ∈ Icc u0 u, S.r x v = ρ := by
  have hc : ContinuousOn (fun x => S.r x v) (Icc u0 u) :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨hu0.trans hx.1, hx.2.trans huv.le⟩)
  obtain ⟨x, hx, hxr⟩ := intermediate_value_Icc' huu hc ⟨hr, hr0⟩
  exact ⟨x, hx, hxr⟩

/-- Field `al_le`. -/
private lemma s2_al_le (hu0 : 1 ≤ u0) (huu : u0 ≤ u) (huv : u < v) (hη : 0 < η)
    (hηR : η * √R ≤ 1 / 1000) (h4 : 10 ^ 4 ≤ S.r u v) (hr : S.r u v ≤ R) (hr0 : R ≤ S.r u0 v)
    (hV : ∀ x ∈ Icc u0 u, S.r x v = R → |S.al x v - c| ≤ η)
    (hq : ∀ x ∈ Icc u0 u, 10 ^ 4 ≤ S.r x v → S.r x v ≤ R → S.q x v ≤ 81 / 10 / S.r x v ^ 2)
    (hphi : ∀ x ∈ Icc u0 u, 10 ^ 4 ≤ S.r x v → S.r x v ≤ R →
      |S.phi x v - c| ≤ 6 / √(S.r x v)) :
    |S.al u v - c| ≤ 2 * η + 33 / (S.r u v * √(S.r u v)) := by
  obtain ⟨uc, huc, hucr⟩ := s2_crossing hu0 huu huv hr hr0
  have huc1 : 1 ≤ uc := hu0.trans huc.1
  have hI : ∀ x ∈ Icc uc u, 1 ≤ x ∧ x < v ∧ x ∈ Icc u0 u ∧ 10 ^ 4 ≤ S.r x v ∧ S.r x v ≤ R := by
    intro x hx
    have hx1 : 1 ≤ x := huc1.trans hx.1
    have hxv : x < v := hx.2.trans_lt huv
    refine ⟨hx1, hxv, ⟨huc.1.trans hx.1, hx.2⟩, h4.trans (S.r_le_u hx1 hx.2 huv.le), ?_⟩
    rw [← hucr]
    exact S.r_le_u huc1 hx.1 hxv.le
  -- the derivative of the barrier
  have hGd : ∀ x ∈ Ioo uc u, HasDerivAt (fun x => 2 * η + 33 / (S.r x v * √(S.r x v)))
      (-S.nu x v * (99 / 2 / (S.r x v ^ 2 * √(S.r x v)))) x := by
    intro x hx
    obtain ⟨hx1, hxv, -, -, -⟩ := hI x ⟨hx.1.le, hx.2.le⟩
    have hx1' : 1 < x := huc1.trans_lt hx.1
    have hr0 := S.r_pos hx1 hxv
    have hs0 : 0 < √(S.r x v) := Real.sqrt_pos.2 hr0
    have hss : √(S.r x v) * √(S.r x v) = S.r x v := Real.mul_self_sqrt hr0.le
    have hd : HasDerivAt (fun x => S.r x v * √(S.r x v)) (3 / 2 * S.nu x v * √(S.r x v)) x := by
      refine ((S.r_u x v hx1' hxv).mul (S.sqrt_r_u hx1' hxv)).congr_deriv ?_
      generalize √(S.r x v) = s at hs0 hss
      rw [← hss]
      field_simp
      ring
    refine (((hasDerivAt_const x (33 : ℝ)).div hd (mul_pos hr0 hs0).ne').const_add
      (2 * η)).congr_deriv ?_
    generalize √(S.r x v) = s at hs0 hss
    rw [← hss]
    field_simp
    ring
  have hFc : ContinuousOn (fun x => S.al x v - c) (Icc uc u) := by
    have h1 : ContinuousOn (fun x => S.phi x v) (Icc uc u) :=
      (contOn_u' S.cont_phi v).mono (fun x hx => ⟨(hI x hx).1, (hI x hx).2.1⟩)
    have h2 : ContinuousOn (fun x => S.th x v) (Icc uc u) :=
      (contOn_u S.cont_th v).mono (fun x hx => ⟨(hI x hx).1, (hI x hx).2.1.le⟩)
    exact (h1.add h2).sub continuousOn_const
  have hrc : ContinuousOn (fun x => S.r x v) (Icc uc u) :=
    (contOn_u S.cont_r v).mono (fun x hx => ⟨(hI x hx).1, (hI x hx).2.1.le⟩)
  have hGc : ContinuousOn (fun x => 2 * η + 33 / (S.r x v * √(S.r x v))) (Icc uc u) := by
    refine continuousOn_const.add (continuousOn_const.div (hrc.mul hrc.sqrt) ?_)
    intro x hx
    have hr0 := S.r_pos (hI x hx).1 (hI x hx).2.1
    exact (mul_pos hr0 (Real.sqrt_pos.2 hr0)).ne'
  refine abs_barrier_strict (F := fun x => S.al x v - c)
    (G := fun x => 2 * η + 33 / (S.r x v * √(S.r x v)))
    (F' := fun x => -S.nu x v * S.q x v * S.th x v)
    (G' := fun x => -S.nu x v * (99 / 2 / (S.r x v ^ 2 * √(S.r x v))))
    hFc hGc (fun x hx => (S.al_u (huc1.trans_lt hx.1) (hx.2.trans huv)).sub_const c) hGd
    (fun x hx => ?_) ?_ (fun x hx he => ?_) u ⟨huc.2, le_rfl⟩
  · have hr0 := S.r_pos (hI x hx).1 (hI x hx).2.1
    positivity
  · have hr0 := S.r_pos huc1 (huc.2.trans_lt huv)
    have h1 := hV uc huc hucr
    have h2 : 0 < 33 / (S.r uc v * √(S.r uc v)) := by positivity
    linarith
  · obtain ⟨hx1, hxv, hxI, hx4, hxR⟩ := hI x ⟨hx.1.le, hx.2.le⟩
    have hr0 := S.r_pos hx1 hxv
    have hn : 0 < -S.nu x v := by linarith [S.nu_neg x v hx1 hxv.le]
    have hq0 := S.q_nonneg hx1 hxv
    have hq1 := hq x hxI hx4 hxR
    have hp1 := hphi x hxI hx4 hxR
    have hsR : √(S.r x v) ≤ √R := Real.sqrt_le_sqrt hxR
    have hs0 : 0 < √(S.r x v) := Real.sqrt_pos.2 hr0
    have hss : √(S.r x v) * √(S.r x v) = S.r x v := Real.mul_self_sqrt hr0.le
    have hηs : η * √(S.r x v) ≤ 1 / 1000 := (mul_le_mul_of_nonneg_left hsR hη.le).trans hηR
    have hth : |S.th x v| ≤ 2 * η + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v) := by
      have e : S.th x v = (S.al x v - c) - (S.phi x v - c) := by unfold Sol.al; ring
      rw [e]
      refine (abs_sub _ _).trans ?_
      rw [he]
      gcongr
    have hkey : 81 / 10 * (2 * η + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v)) <
        99 / 2 / √(S.r x v) := by
      rw [lt_div_iff₀ hs0]
      have e1 : (2 * η + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v)) * √(S.r x v) =
          2 * (η * √(S.r x v)) + 33 / S.r x v + 6 := by
        field_simp
      have e2 : 33 / S.r x v ≤ 33 / 10 ^ 4 :=
        div_le_div_of_nonneg_left (by norm_num) (by norm_num) hx4
      norm_num at e2
      rw [mul_assoc, e1]
      linarith
    rw [abs_mul, abs_mul, abs_of_pos hn, abs_of_nonneg hq0, mul_assoc]
    refine mul_lt_mul_of_pos_left ?_ hn
    calc S.q x v * |S.th x v|
        ≤ 81 / 10 / S.r x v ^ 2 *
          (2 * η + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v)) := by gcongr
      _ = (S.r x v ^ 2)⁻¹ *
          (81 / 10 * (2 * η + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v))) := by
          rw [div_eq_mul_inv]; ring
      _ < (S.r x v ^ 2)⁻¹ * (99 / 2 / √(S.r x v)) := by gcongr
      _ = 99 / 2 / (S.r x v ^ 2 * √(S.r x v)) := by field_simp

/-- Field `N_le`. -/
private lemma s2_N_le (hR : S.RInf) (hu : 1 ≤ u) (huv : u < v) (hη : 0 ≤ η)
    (hηR : η * R ≤ 1 / 10) (h4 : 10 ^ 4 ≤ S.r u v) (hr : S.r u v ≤ R)
    (hphi : ∀ y, u < y → 10 ^ 4 ≤ S.r u y → S.r u y ≤ R → |S.phi u y - c| ≤ 6 / √(S.r u y))
    (hal : ∀ y, u < y → 10 ^ 4 ≤ S.r u y → S.r u y ≤ R →
      |S.al u y - c| ≤ 2 * η + 33 / (S.r u y * √(S.r u y))) :
    |S.r u v * (S.phi u v - c)| ≤ 601 := by
  have h40 : (0 : ℝ) < 10 ^ 4 := by norm_num
  have hrw : S.r u (S.V u (10 ^ 4)) = 10 ^ 4 := S.r_V hR hu h40.le
  have huw : u < S.V u (10 ^ 4) := S.lt_V hR hu h40
  have hwv : S.V u (10 ^ 4) ≤ v := (S.V_le_iff hR hu huv.le h40.le).2 h4
  set w := S.V u (10 ^ 4) with hw
  have hI : ∀ y ∈ Icc w v, u < y ∧ 10 ^ 4 ≤ S.r u y ∧ S.r u y ≤ R := by
    intro y hy
    have huy : u < y := huw.trans_le hy.1
    refine ⟨huy, ?_, (S.r_le_v hu huy.le hy.2).trans hr⟩
    rw [← hrw]
    exact S.r_le_v hu huw.le hy.1
  have hGd : ∀ y ∈ Icc w v, HasDerivAt (fun y => 2 * η * S.r u y - 66 / √(S.r u y))
      (S.lam u y * (2 * η + 33 / (S.r u y * √(S.r u y)))) y := by
    intro y hy
    have huy := (hI y hy).1
    have hr0 := S.r_pos hu huy
    have hs0 : 0 < √(S.r u y) := Real.sqrt_pos.2 hr0
    have hss : √(S.r u y) * √(S.r u y) = S.r u y := Real.mul_self_sqrt hr0.le
    refine (((S.r_v u y hu huy).const_mul (2 * η)).sub ((hasDerivAt_const y (66 : ℝ)).div
      ((S.r_v u y hu huy).sqrt hr0.ne') hs0.ne')).congr_deriv ?_
    generalize √(S.r u y) = s at hs0 hss
    rw [← hss]
    field_simp
    ring
  have h := abs_sub_le_of_deriv_le (F := fun y => S.r u y * (S.phi u y - c))
    (F' := fun y => S.lam u y * (S.al u y - c))
    (G := fun y => 2 * η * S.r u y - 66 / √(S.r u y))
    (G' := fun y => S.lam u y * (2 * η + 33 / (S.r u y * √(S.r u y)))) hwv
    (fun y hy => (S.rphi_v c hu (hI y hy).1).continuousAt.continuousWithinAt)
    (fun y hy => (hGd y hy).continuousAt.continuousWithinAt)
    (fun y hy => S.rphi_v c hu (hI y ⟨hy.1.le, hy.2.le⟩).1)
    (fun y hy => hGd y ⟨hy.1.le, hy.2.le⟩)
    (fun y hy => by
      obtain ⟨h1, h2, h3⟩ := hI y ⟨hy.1.le, hy.2.le⟩
      have hl := S.lam_pos u y hu h1.le
      rw [abs_mul, abs_of_pos hl]
      exact mul_le_mul_of_nonneg_left (hal y h1 h2 h3) hl.le)
  have hs100 : √((10 : ℝ) ^ 4) = 100 := by
    rw [show (10 : ℝ) ^ 4 = 100 ^ 2 by norm_num]
    exact Real.sqrt_sq (by norm_num)
  have h0 := hphi w huw hrw.ge (by rw [hrw]; exact h4.trans hr)
  simp only [hrw, hs100] at h h0
  have h1 : |10 ^ 4 * (S.phi u w - c)| ≤ 600 := by
    rw [abs_mul, abs_of_pos h40]
    calc (10 : ℝ) ^ 4 * |S.phi u w - c| ≤ 10 ^ 4 * (6 / 100) := by gcongr
      _ = 600 := by norm_num
  have h2 : 2 * η * S.r u v ≤ 1 / 5 := by
    have : η * S.r u v ≤ η * R := by gcongr
    linarith
  have h3 : 0 ≤ 66 / √(S.r u v) := by positivity
  have h5 : 0 ≤ 2 * η * 10 ^ 4 := by positivity
  have e : S.r u v * (S.phi u v - c) =
      (S.r u v * (S.phi u v - c) - 10 ^ 4 * (S.phi u w - c)) + 10 ^ 4 * (S.phi u w - c) := by
    ring
  rw [e]
  refine (abs_add_le _ _).trans ((add_le_add h h1).trans ?_)
  linarith

/-- Field `Z_half`, for `b^4/2 ≤ r ≤ b^4`. -/
private lemma s2_Z_half (hb : 10 ≤ b) (hu0 : 1 ≤ u0) (huu : u0 ≤ u) (huv : u < v)
    (hr1 : b ^ 4 / 2 ≤ S.r u v) (hr2 : S.r u v ≤ b ^ 4) (hr0 : b ^ 4 ≤ S.r u0 v)
    (hZ : ∀ x ∈ Icc u0 u, S.r x v = b ^ 4 → S.Z x v ≤ 10 ^ 4 / b ^ 6)
    (hf : ∀ x ∈ Icc u0 u, b ^ 4 / 2 ≤ S.r x v → S.r x v ≤ b ^ 4 → 999 / 1000 ≤ S.f x v)
    (hmu : ∀ x ∈ Icc u0 u, b ^ 4 / 2 ≤ S.r x v → S.r x v ≤ b ^ 4 → S.mu x v ≤ 8 / S.r x v)
    (hth : ∀ x ∈ Icc u0 u, b ^ 4 / 2 ≤ S.r x v → S.r x v ≤ b ^ 4 →
      |S.th x v| ≤ 13 / 2 / √(S.r x v)) :
    S.Z u v ≤ 10 ^ 4 / b ^ 6 := by
  have hb0 : 0 < b := by linarith
  have hb4 : (10 : ℝ) ^ 4 ≤ b ^ 4 := by gcongr
  obtain ⟨ua, hua, huar⟩ := s2_crossing hu0 huu huv hr2 hr0
  have hua1 : 1 ≤ ua := hu0.trans hua.1
  have hI : ∀ x ∈ Icc ua u, 1 ≤ x ∧ x < v ∧ x ∈ Icc u0 u ∧ b ^ 4 / 2 ≤ S.r x v ∧
      S.r x v ≤ b ^ 4 := by
    intro x hx
    have hx1 : 1 ≤ x := hua1.trans hx.1
    have hxv : x < v := hx.2.trans_lt huv
    refine ⟨hx1, hxv, ⟨hua.1.trans hx.1, hx.2⟩, hr1.trans (S.r_le_u hx1 hx.2 huv.le), ?_⟩
    rw [← huar]
    exact S.r_le_u hua1 hx.1 hxv.le
  -- the source and the damping
  have hSrc : ∀ x ∈ Icc ua u, |S.Src x v| ≤ 800 / b ^ 6 := by
    intro x hx
    obtain ⟨hx1, hxv, hxI, hxr1, hxr2⟩ := hI x hx
    have hr0 := S.r_pos hx1 hxv
    have hs0 : 0 < √(S.r x v) := Real.sqrt_pos.2 hr0
    have hf1 := hf x hxI hxr1 hxr2
    have hf0 := S.f_pos' hx1 hxv
    have hmu0 := S.mu_nonneg hx1 hxv.le
    have hmu1 : S.mu x v ≤ 16 / b ^ 4 := by
      refine (hmu x hxI hxr1 hxr2).trans ?_
      calc 8 / S.r x v ≤ 8 / (b ^ 4 / 2) := by gcongr
        _ = 16 / b ^ 4 := by field_simp; norm_num
    have hsb : 70 / 99 * b ^ 2 ≤ √(S.r x v) := by
      refine Real.le_sqrt_of_sq_le ?_
      have : 0 ≤ b ^ 4 := by positivity
      calc (70 / 99 * b ^ 2) ^ 2 = 4900 / 9801 * b ^ 4 := by ring
        _ ≤ b ^ 4 / 2 := by linarith
        _ ≤ S.r x v := hxr1
    have hth1 : |S.th x v| ≤ 92 / 10 / b ^ 2 := by
      refine (hth x hxI hxr1 hxr2).trans ?_
      calc 13 / 2 / √(S.r x v) ≤ 13 / 2 / (70 / 99 * b ^ 2) := by gcongr
        _ = 1287 / 140 / b ^ 2 := by field_simp; norm_num
        _ ≤ 92 / 10 / b ^ 2 := div_le_div_of_nonneg_right (by norm_num) (by positivity)
    have hth2 : S.th x v ^ 2 ≤ 85 / b ^ 4 := by
      calc S.th x v ^ 2 = |S.th x v| ^ 2 := (sq_abs _).symm
        _ ≤ (92 / 10 / b ^ 2) ^ 2 := by gcongr
        _ = 2116 / 25 / b ^ 4 := by field_simp; norm_num
        _ ≤ 85 / b ^ 4 := by gcongr; norm_num
    have hd : |S.th x v ^ 2 - 3 * S.mu x v| ≤ 85 / b ^ 4 := by
      have e1 : 0 ≤ S.th x v ^ 2 := sq_nonneg _
      have e2 : 3 * S.mu x v ≤ 85 / b ^ 4 := by
        calc 3 * S.mu x v ≤ 3 * (16 / b ^ 4) := by gcongr
          _ = 48 / b ^ 4 := by ring
          _ ≤ 85 / b ^ 4 := by gcongr; norm_num
      rw [abs_le]
      constructor <;> linarith
    unfold Sol.Src
    rw [abs_div, abs_mul, abs_of_pos hf0, div_le_iff₀ hf0]
    calc |S.th x v| * |S.th x v ^ 2 - 3 * S.mu x v|
        ≤ 92 / 10 / b ^ 2 * (85 / b ^ 4) := by gcongr
      _ = 782 / b ^ 6 := by field_simp; norm_num
      _ ≤ 800 / b ^ 6 * (999 / 1000) := by
          rw [div_mul_eq_mul_div]
          gcongr
          norm_num
      _ ≤ 800 / b ^ 6 * S.f x v := by gcongr
  have hdamp : ∀ x ∈ Icc ua u, 9 / 10 ≤ 1 - 2 * S.mu x v / S.f x v := by
    intro x hx
    obtain ⟨hx1, hxv, hxI, hxr1, hxr2⟩ := hI x hx
    have hf1 := hf x hxI hxr1 hxr2
    have hf0 := S.f_pos' hx1 hxv
    have hmu1 : S.mu x v ≤ 16 / 10 ^ 4 := by
      refine (hmu x hxI hxr1 hxr2).trans ?_
      calc 8 / S.r x v ≤ 8 / (10 ^ 4 / 2) := by
            apply div_le_div_of_nonneg_left (by norm_num) (by norm_num)
            linarith
        _ = 16 / 10 ^ 4 := by norm_num
    have : 2 * S.mu x v / S.f x v ≤ 1 / 10 := by
      rw [div_le_iff₀ hf0]
      norm_num at hmu1
      linarith
    linarith
  have hδ : 0 ≤ 10 ^ 4 / b ^ 6 := by positivity
  have hsmall : -(9 / 10) * (10 ^ 4 / b ^ 6) + 800 / b ^ 6 ≤ 0 := by
    have : -(9 / 10) * (10 ^ 4 / b ^ 6) + 800 / b ^ 6 = -(8200 / b ^ 6) := by ring
    rw [this]
    have : 0 ≤ 8200 / b ^ 6 := by positivity
    linarith
  -- the sign of the derivative where `|r α'| > δ`
  have hsign : ∀ x ∈ Ioo ua u, ∀ w σ : ℝ, 10 ^ 4 / b ^ 6 < w → |σ| ≤ 800 / b ^ 6 →
      (-S.nu x v / S.r x v) * (-(1 - 2 * S.mu x v / S.f x v) * w + σ) ≤ 0 := by
    intro x hx w σ hw hσ
    have hxc : x ∈ Icc ua u := ⟨hx.1.le, hx.2.le⟩
    obtain ⟨hx1, hxv, -, -, -⟩ := hI x hxc
    have hn : 0 < -S.nu x v := by linarith [S.nu_neg x v hx1 hxv.le]
    have hr0 := S.r_pos hx1 hxv
    have hd := hdamp x hxc
    refine mul_nonpos_of_nonneg_of_nonpos (by positivity) ?_
    have e1 : 9 / 10 * (10 ^ 4 / b ^ 6) ≤ (1 - 2 * S.mu x v / S.f x v) * w :=
      mul_le_mul hd hw.le hδ (by linarith)
    have e2 := (abs_le.1 hσ).2
    linarith
  have hmain := abs_barrier (F := fun x => S.r x v * S.da x v) (G := fun _ => 10 ^ 4 / b ^ 6)
    (F' := fun x => (-S.nu x v / S.r x v) *
        (-(1 - 2 * S.mu x v / S.f x v) * (S.r x v * S.da x v) + S.Src x v))
    (G' := fun _ => 0) (a := ua) (b := u)
    (((contOn_u S.cont_r v).mul (contOn_u S.cont_da v)).mono
      (fun x hx => ⟨(hI x hx).1, (hI x hx).2.1.le⟩))
    continuousOn_const
    (fun x hx => S.rda_u (hua1.trans_lt hx.1) (hx.2.trans huv))
    (fun x _ => hasDerivAt_const x _)
    (by
      have h1 := hZ ua hua huar
      unfold Sol.Z at h1
      rwa [abs_mul, abs_of_nonneg (S.r_nonneg hua1 (hua.2.trans huv.le))])
    (fun x hx hlt => hsign x hx _ _ hlt (hSrc x ⟨hx.1.le, hx.2.le⟩))
    (fun x hx hlt => by
      have h1 := hsign x hx (-(S.r x v * S.da x v)) (-S.Src x v) hlt
        (by rw [abs_neg]; exact hSrc x ⟨hx.1.le, hx.2.le⟩)
      calc _ = (-S.nu x v / S.r x v) * (-(1 - 2 * S.mu x v / S.f x v) *
            (-(S.r x v * S.da x v)) + -S.Src x v) := by ring
        _ ≤ 0 := h1)
    u ⟨hua.2, le_rfl⟩
  unfold Sol.Z
  have hu1 : 1 ≤ u := hu0.trans huu
  rwa [abs_mul, abs_of_nonneg (S.r_nonneg hu1 huv.le)] at hmain

end Step2Aux

theorem step2 : ∃ b2 : ℝ, 10 ≤ b2 ∧ ∀ b, b2 ≤ b → ∀ S : Sol, S.RInf → ∀ c u0 um : ℝ, 1 ≤ u0 →
    u0 ≤ um → S.Step1 b c u0 um → S.Step2 b c u0 um := by
  refine ⟨10 ^ 7, by norm_num, ?_⟩
  intro b hb S hR c u0 um hu0 _ h1
  have hb10 : (10 : ℝ) ≤ b := le_trans (by norm_num) hb
  have hb0 : 0 < b := by linarith
  have hb4 : (10 : ℝ) ^ 28 ≤ b ^ 4 := by
    calc (10 : ℝ) ^ 28 = (10 ^ 7) ^ 4 := by norm_num
      _ ≤ b ^ 4 := by gcongr
  have hR4 : (10 : ℝ) ^ 4 ≤ 2 * b ^ 4 := by
    have : (10 : ℝ) ^ 4 ≤ 10 ^ 28 := by norm_num
    linarith
  have hR0 : (0 : ℝ) < 2 * b ^ 4 := by positivity
  have hη : (0 : ℝ) < 2 * 10 ^ 5 / b ^ 5 := by positivity
  have hηR : 2 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) ≤ 1 / 10 := by
    have e : 2 * 10 ^ 5 / b ^ 5 * (2 * b ^ 4) = 4 * 10 ^ 5 / b := by field_simp; norm_num
    rw [e, div_le_iff₀ hb0]
    linarith
  have hηR' : 2 * 10 ^ 5 / b ^ 5 * √(2 * b ^ 4) ≤ 1 / 1000 := by
    have e1 : √(2 * b ^ 4) ≤ 2 * b ^ 2 := by
      refine Real.sqrt_le_iff.2 ⟨by positivity, ?_⟩
      have : 0 ≤ b ^ 4 := by positivity
      calc 2 * b ^ 4 ≤ 4 * b ^ 4 := by linarith
        _ = (2 * b ^ 2) ^ 2 := by ring
    have e2 : (10 : ℝ) ^ 21 ≤ b ^ 3 := by
      calc (10 : ℝ) ^ 21 = (10 ^ 7) ^ 3 := by norm_num
        _ ≤ b ^ 3 := by gcongr
    calc 2 * 10 ^ 5 / b ^ 5 * √(2 * b ^ 4) ≤ 2 * 10 ^ 5 / b ^ 5 * (2 * b ^ 2) := by gcongr
      _ = 4 * 10 ^ 5 / b ^ 3 := by field_simp; norm_num
      _ ≤ 1 / 1000 := by
          rw [div_le_iff₀ (by positivity)]
          norm_num at e2
          linarith
  have hm : ∀ u ∈ Icc u0 um, ∀ v, u < v → S.r u v ≤ 2 * b ^ 4 → S.m u v ≤ 4 :=
    fun u hu v huv hr =>
      s2_m_le hR hR0.le (hu0.trans hu.1) huv (h1.m_le u hu) hr
  have hf : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      9992 / 10000 ≤ S.f u v ∧ S.q u v ≤ 81 / 10 / S.r u v ^ 2 ∧ S.mu u v ≤ 8 / S.r u v :=
    fun u hu v huv h4 hr => s2_f_ge (hu0.trans hu.1) huv h4 (hm u hu v huv hr)
  have hsp : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      998 / 1000 * S.ga u (S.V u (2 * b ^ 4)) ≤ -S.nu u v ∧
        -S.nu u v ≤ S.ga u (S.V u (2 * b ^ 4)) :=
    fun u hu v huv h4 hr => s2_speed hR (hu0.trans hu.1) huv (h1.m_le u hu) h4 hr
  have hphi : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.phi u v - c| ≤ 6 / √(S.r u v) :=
    fun u hu v huv h4 hr =>
      s2_phi_le hR (hu0.trans hu.1) huv (h1.m_le u hu) (h1.G_le u hu) h4 hr
  have hcross : ∀ u1 ∈ Icc u0 um, ∀ u ∈ Icc u1 um,
      5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1 →
      ∀ v, u < v → 10 ^ 4 ≤ S.r u v → 2 * b ^ 4 ≤ S.r u1 v := by
    intro u1 hu1 u hu ht v huv h4
    refine s2_cross hR hR0 (hu0.trans hu1.1) hu.1 huv h4 (fun x hx hx4 hxr => ?_) (by linarith)
    exact (hsp x ⟨hu1.1.trans hx.1, hx.2.trans hu.2⟩ v (hx.2.trans_lt huv) hx4 hxr).1
  have hal' : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      2 * b ^ 4 ≤ S.r u0 v →
      |S.al u v - c| ≤ 2 * (2 * 10 ^ 5 / b ^ 5) + 33 / (S.r u v * √(S.r u v)) := by
    intro u hu v huv h4 hr hr0
    refine s2_al_le hu0 hu.1 huv hη hηR' h4 hr hr0 (fun x hx hxr => ?_)
      (fun x hx hx4 hxr => (hf x ⟨hx.1, hx.2.trans hu.2⟩ v (hx.2.trans_lt huv) hx4 hxr).2.1)
      (fun x hx hx4 hxr => hphi x ⟨hx.1, hx.2.trans hu.2⟩ v (hx.2.trans_lt huv) hx4 hxr)
    have hV : S.V x (2 * b ^ 4) = v := S.V_eq hR (hu0.trans hx.1) (hx.2.trans huv.le) hxr
    have := h1.al_le x ⟨hx.1, hx.2.trans hu.2⟩
    rwa [hV] at this
  have hN : ∀ u ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 →
      ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
      |S.r u v * (S.phi u v - c)| ≤ 601 := by
    intro u hu ht v huv h4 hr
    refine s2_N_le hR (hu0.trans hu.1) huv hη.le hηR h4 hr
      (fun y huy hy4 hyr => hphi u hu y huy hy4 hyr)
      (fun y huy hy4 hyr => hal' u hu y huy hy4 hyr ?_)
    exact hcross u0 ⟨le_rfl, hu.1.trans hu.2⟩ u hu ht y huy hy4
  refine ⟨?_, hsp, hphi, hcross, ?_, hN, ?_⟩
  · intro u hu v huv h4 hr
    obtain ⟨h2, h3, _⟩ := hf u hu v huv h4 hr
    exact ⟨by linarith, h3⟩
  · intro u hu v huv h4 hr hr0
    have := hal' u hu v huv h4 hr hr0
    have e : 2 * (2 * 10 ^ 5 / b ^ 5) = 4 * 10 ^ 5 / b ^ 5 := by ring
    rwa [e] at this
  · intro u hu ht v huv hr
    rcases le_total (b ^ 4) (S.r u v) with hA | hA
    · exact h1.Z_le u hu v huv hA
    have h28 : (10 : ℝ) ^ 4 ≤ b ^ 4 / 2 := by
      norm_num at hb4
      linarith
    have hr0 : 2 * b ^ 4 ≤ S.r u0 v :=
      hcross u0 ⟨le_rfl, hu.1.trans hu.2⟩ u hu ht v huv (h28.trans hr)
    have hI : ∀ x ∈ Icc u0 u, b ^ 4 / 2 ≤ S.r x v → S.r x v ≤ b ^ 4 →
        x ∈ Icc u0 um ∧ x < v ∧ 10 ^ 4 ≤ S.r x v ∧ S.r x v ≤ 2 * b ^ 4 :=
      fun x hx hx1 hx2 =>
        ⟨⟨hx.1, hx.2.trans hu.2⟩, hx.2.trans_lt huv, h28.trans hx1, by linarith⟩
    refine s2_Z_half hb10 hu0 hu.1 huv hr hA (by linarith) (fun x hx hxr => ?_)
      (fun x hx hx1 hx2 => ?_) (fun x hx hx1 hx2 => ?_) (fun x hx hx1 hx2 => ?_)
    · exact h1.Z_le x ⟨hx.1, hx.2.trans hu.2⟩ v (hx.2.trans_lt huv) hxr.ge
    · obtain ⟨hxI, hxv, hx4, hxR⟩ := hI x hx hx1 hx2
      linarith [(hf x hxI v hxv hx4 hxR).1]
    · obtain ⟨hxI, hxv, hx4, hxR⟩ := hI x hx hx1 hx2
      exact (hf x hxI v hxv hx4 hxR).2.2
    · obtain ⟨hxI, hxv, hx4, hxR⟩ := hI x hx hx1 hx2
      have ha := hal' x hxI v hxv hx4 hxR hr0
      have hp := hphi x hxI v hxv hx4 hxR
      have hrx : 0 < S.r x v := S.r_pos (hu0.trans hx.1) hxv
      have hs0 : 0 < √(S.r x v) := Real.sqrt_pos.2 hrx
      have hηs : 2 * 10 ^ 5 / b ^ 5 * √(S.r x v) ≤ 1 / 1000 :=
        (mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hxR) hη.le).trans hηR'
      have e : S.th x v = (S.al x v - c) - (S.phi x v - c) := by unfold Sol.al; ring
      rw [e]
      refine (abs_sub _ _).trans ((add_le_add ha hp).trans ?_)
      rw [le_div_iff₀ hs0]
      have e1 : (2 * (2 * 10 ^ 5 / b ^ 5) + 33 / (S.r x v * √(S.r x v)) + 6 / √(S.r x v)) *
          √(S.r x v) = 2 * (2 * 10 ^ 5 / b ^ 5 * √(S.r x v)) + 33 / S.r x v + 6 := by
        field_simp
      have e2 : 33 / S.r x v ≤ 33 / 10 ^ 4 :=
        div_le_div_of_nonneg_left (by norm_num) (by norm_num) hx4
      norm_num at e2
      rw [e1]
      linarith

end ScalarCollapse
