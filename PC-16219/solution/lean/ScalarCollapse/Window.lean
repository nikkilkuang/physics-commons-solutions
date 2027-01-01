import ScalarCollapse.Potential

/-!
# Lemma 3: no long window with mass but almost no flux

The proof is the short one of the text (identity (3.1) with the weight `r^k`).
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace Window

variable (S : Sol) {u v v' v1 g : ℝ}

/-- `r q = 1/f - 1` off the centre. -/
lemma rq_eq (hu : 1 ≤ u) (huv : u < v) : S.r u v * S.q u v = 1 / S.f u v - 1 := by
  have hr := (S.r_pos hu huv).ne'
  have hf := (S.f_pos' hu huv).ne'
  have hmu : S.mu u v = 1 - S.f u v := by rw [S.f_eq]; ring
  rw [S.q_eq, hmu]
  field_simp

/-- Under the gap `0 ≤ r q ≤ 1/g - 1`. -/
lemma rq_bd (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v) :
    0 ≤ S.r u v * S.q u v ∧ S.r u v * S.q u v ≤ 1 / g - 1 := by
  refine ⟨mul_nonneg (S.r_pos hu huv).le (S.q_nonneg hu huv), ?_⟩
  rw [rq_eq S hu huv]
  have := one_div_le_one_div_of_le hg (hG u v hu huv)
  linarith

/-- `log (-ν)` grows at most like `(1/g) log r` along a cone. -/
lemma nu_le (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v) (hvv : v ≤ v') :
    -S.nu u v' ≤ Real.exp (1 / g * (Real.log (S.r u v') - Real.log (S.r u v))) * (-S.nu u v) := by
  have hpos : ∀ y, u < y → 0 < -S.nu u y := fun y hy => by linarith [S.nu_neg u y hu hy.le]
  have hd : ∀ y, u < y → HasDerivAt
      (fun y => 1 / g * Real.log (S.r u y) - Real.log (-S.nu u y))
      (S.lam u y / S.r u y * (1 / g - S.r u y * S.q u y)) y := by
    intro y hy
    have h1 := (S.nu_neg u y hu hy.le).ne
    have h2 := (S.r_pos hu hy).ne'
    refine (((S.log_r_v hu hy).const_mul (1 / g)).sub
      ((S.nu_v u y hu hy).neg.log (hpos y hy).ne')).congr_deriv ?_
    change 1 / g * (S.lam u y / S.r u y) - -(S.q u y * S.lam u y * S.nu u y) / (-S.nu u y) = _
    field_simp
  have h := le_of_deriv_nonneg hvv
    (fun y hy => (hd y (huv.trans_le hy.1)).continuousAt.continuousWithinAt)
    (fun y hy => hd y (huv.trans hy.1))
    (fun y hy => by
      have h1 := S.lam_pos u y hu (huv.trans hy.1).le
      have h2 := S.r_pos hu (huv.trans hy.1)
      have h3 := (rq_bd S hg hG hu (huv.trans hy.1)).2
      have h4 : 0 ≤ 1 / g - S.r u y * S.q u y := by linarith
      positivity)
  have h1 := hpos v huv
  have h2 := hpos v' (huv.trans_le hvv)
  calc -S.nu u v' = Real.exp (Real.log (-S.nu u v')) := (Real.exp_log h2).symm
    _ ≤ Real.exp (1 / g * (Real.log (S.r u v') - Real.log (S.r u v)) + Real.log (-S.nu u v)) :=
        Real.exp_le_exp.2 (by linarith)
    _ = _ := by rw [Real.exp_add, Real.exp_log h1]

/-- The integrand of the bulk term in `En_V_deriv`. -/
def Hf (k : ℝ) (n : ℕ) (x y : ℝ) : ℝ := S.lam x y * S.nu x y * S.r x y ^ n *
  ((k - S.r x y * S.q x y) * (S.th x y ^ 2 + S.ze x y ^ 2) - 4 * S.th x y * S.ze x y)

/-- Its upper bound. -/
def Bf (n : ℕ) (x y : ℝ) : ℝ := 2 * (S.lam x y * S.nu x y * S.r x y ^ n * S.th x y ^ 2)

lemma cont_Bf (n : ℕ) : ContinuousOn (fun p : ℝ × ℝ => Bf S n p.1 p.2) Q :=
  continuousOn_const.mul
    (((S.cont_lam.mul S.cont_nu).mul (S.cont_r.pow n)).mul (S.cont_th.pow 2))

/-- Under the gap the bulk term is integrable up to the centre, because `r q` is bounded. -/
lemma Hf_int (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u ≤ v) (k : ℝ) (n : ℕ) :
    IntervalIntegrable (fun y => Hf S k n u y) volume u v := by
  have cl : ContinuousOn (fun y => S.lam u y) (Ici u) := contOn_v (F := S.lam) S.cont_lam hu
  have cn : ContinuousOn (fun y => S.nu u y) (Ici u) := contOn_v (F := S.nu) S.cont_nu hu
  have cr : ContinuousOn (fun y => S.r u y) (Ici u) := contOn_v (F := S.r) S.cont_r hu
  have ct : ContinuousOn (fun y => S.th u y) (Ici u) := contOn_v (F := S.th) S.cont_th hu
  have cz : ContinuousOn (fun y => S.ze u y) (Ici u) := contOn_v (F := S.ze) S.cont_ze hu
  have hs : uIcc u v ⊆ Ici u := by
    rw [uIcc_of_le huv]
    exact Icc_subset_Ici_self
  have cp : ContinuousOn (fun y => S.lam u y * S.nu u y * S.r u y ^ n) (Ici u) :=
    (cl.mul cn).mul (cr.pow n)
  have cs : ContinuousOn (fun y => S.th u y ^ 2 + S.ze u y ^ 2) (Ici u) := (ct.pow 2).add (cz.pow 2)
  have c1 : ContinuousOn (fun y => S.lam u y * S.nu u y * S.r u y ^ n *
      (k * (S.th u y ^ 2 + S.ze u y ^ 2) - 4 * S.th u y * S.ze u y)) (Ici u) :=
    cp.mul ((continuousOn_const.mul cs).sub ((continuousOn_const.mul ct).mul cz))
  have c2 : ContinuousOn (fun y => S.lam u y * S.nu u y * S.r u y ^ n *
      (S.th u y ^ 2 + S.ze u y ^ 2)) (Ici u) := cp.mul cs
  have i1 := (c1.mono hs).intervalIntegrable (μ := volume)
  have i2 := (c2.mono hs).intervalIntegrable (μ := volume)
  have i3 : IntervalIntegrable (fun y => (S.r u y * S.q u y) *
      (S.lam u y * S.nu u y * S.r u y ^ n * (S.th u y ^ 2 + S.ze u y ^ 2))) volume u v := by
    rw [intervalIntegrable_iff_integrableOn_Ioc_of_le huv] at i2 ⊢
    refine Integrable.bdd_mul (c := 1 / g) i2 ?_ ?_
    · have h1 : ContinuousOn (fun y => S.r u y * S.q u y) (Ioc u v) := by
        have h2 : ContinuousOn (fun y => 1 / S.f u y - 1) (Ioc u v) := fun y hy =>
          ((continuousAt_const.div (S.f_v hu hy.1).continuousAt (S.f_pos' hu hy.1).ne').sub
            continuousAt_const).continuousWithinAt
        exact h2.congr (fun y hy => rq_eq S hu hy.1)
      exact h1.aestronglyMeasurable measurableSet_Ioc
    · rw [ae_restrict_iff' measurableSet_Ioc]
      refine Eventually.of_forall (fun y hy => ?_)
      obtain ⟨h1, h2⟩ := rq_bd S hg hG hu hy.1
      rw [Real.norm_eq_abs, abs_of_nonneg h1]
      linarith
  have e : (fun y => Hf S k n u y) = fun y => S.lam u y * S.nu u y * S.r u y ^ n *
      (k * (S.th u y ^ 2 + S.ze u y ^ 2) - 4 * S.th u y * S.ze u y) - (S.r u y * S.q u y) *
      (S.lam u y * S.nu u y * S.r u y ^ n * (S.th u y ^ 2 + S.ze u y ^ 2)) := by
    funext y
    unfold Hf
    ring
  rw [e]
  exact i1.sub i3

/-- For `k ≥ 1/g + 4` the quadratic form in the bulk term is at least `2 θ²`. -/
lemma Hf_le (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v) {k : ℝ}
    (hk : 1 / g + 4 ≤ k) (n : ℕ) : Hf S k n u v ≤ Bf S n u v := by
  have h1 := S.lam_pos u v hu huv.le
  have h2 := S.nu_neg u v hu huv.le
  have h3 := S.r_pos hu huv
  have h4 := (rq_bd S hg hG hu huv).2
  have h5 : 0 ≤ S.lam u v * (-S.nu u v) * S.r u v ^ n :=
    mul_nonneg (mul_nonneg h1.le (by linarith)) (pow_nonneg h3.le n)
  have h6 : 5 * (S.th u v ^ 2 + S.ze u v ^ 2) ≤
      (k - S.r u v * S.q u v) * (S.th u v ^ 2 + S.ze u v ^ 2) :=
    mul_le_mul_of_nonneg_right (by linarith) (by positivity)
  have h7 : 0 ≤ (k - S.r u v * S.q u v) * (S.th u v ^ 2 + S.ze u v ^ 2) -
      4 * S.th u v * S.ze u v - 2 * S.th u v ^ 2 := by
    nlinarith [sq_nonneg (S.th u v - S.ze u v), sq_nonneg (S.th u v), sq_nonneg (S.ze u v)]
  have h8 := mul_nonneg h5 h7
  unfold Hf Bf
  linarith

/-- The bulk term gives decay: if `m(u,v) ≥ 1/8` and `r(u,v1) = 1/8`, then the integral over the
cone is at most `-(1/4) (1/8)^n (-ν(u,v1))`. -/
lemma int_le (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (h1 : u < v1) (h1v : v1 ≤ v)
    (hr1 : S.r u v1 = 1 / 8) (hm : 1 / 8 ≤ S.m u v) {k : ℝ} (hk : 1 / g + 4 ≤ k) (n : ℕ) :
    ∫ y in u..v, Hf S k n u y ≤ -(1 / 4 * (1 / 8) ^ n * (-S.nu u v1)) := by
  have huv : u < v := h1.trans_le h1v
  have hB := cont_Bf S n
  have cP : ContinuousOn (fun y => coneInt (Bf S n) u y) (Ici u) :=
    contOn_v (F := coneInt (Bf S n)) (coneInt_contOn hB) hu
  have cM : ContinuousOn (fun y => S.m u y) (Ici u) := contOn_v (F := S.m) S.cont_m hu
  have hBneg : ∀ y, u < y → Bf S n u y ≤ 0 := fun y hy => by
    have a1 := S.lam_pos u y hu hy.le
    have a2 := S.nu_neg u y hu hy.le
    have a3 := S.r_pos hu hy
    have a4 : 0 ≤ S.lam u y * (-S.nu u y) * S.r u y ^ n * S.th u y ^ 2 :=
      mul_nonneg (mul_nonneg (mul_nonneg a1.le (by linarith)) (pow_nonneg a3.le n)) (sq_nonneg _)
    unfold Bf
    linarith
  -- comparison of the integrands
  have s1 : ∫ y in u..v, Hf S k n u y ≤ coneInt (Bf S n) u v :=
    intervalIntegral.integral_mono_on_of_le_Ioo huv.le (Hf_int S hg hG hu huv.le k n)
      ((contOn_v (F := Bf S n) hB hu).mono (by
        rw [uIcc_of_le huv.le]
        exact Icc_subset_Ici_self)).intervalIntegrable
      (fun y hy => Hf_le S hg hG hu hy.1 hk n)
  -- the inner part is nonpositive
  have s2 : coneInt (Bf S n) u v1 ≤ 0 := by
    have := le_of_deriv_nonpos h1.le (cP.mono Icc_subset_Ici_self)
      (fun y hy => coneInt_v hB hu hy.1) (fun y hy => hBneg y hy.1)
    rwa [show coneInt (Bf S n) u u = 0 from intervalIntegral.integral_same] at this
  -- the outer part is controlled by the mass
  have hN : 0 < -S.nu u v1 := by linarith [S.nu_neg u v1 hu h1.le]
  have s3 := le_of_deriv_nonpos
    (F := fun y => coneInt (Bf S n) u y + 4 * (1 / 8) ^ n * (-S.nu u v1) * S.m u y)
    (F' := fun y => Bf S n u y + 4 * (1 / 8) ^ n * (-S.nu u v1) *
      (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2)) h1v
    ((cP.add (continuousOn_const.mul cM)).mono (fun _ hy => h1.le.trans hy.1))
    (fun y hy => (coneInt_v hB hu (h1.trans hy.1)).add ((S.m_v u y hu (h1.trans hy.1)).const_mul _))
    (fun y hy => by
      have huy := h1.trans hy.1
      have a1 := S.lam_pos u y hu huy.le
      have a2 : -S.nu u v1 ≤ -S.nu u y := neg_le_neg (S.nu_anti_v hu h1.le hy.1.le)
      have a3 : (1 / 8 : ℝ) ≤ S.r u y := hr1 ▸ S.r_le_v hu h1.le hy.1.le
      have a4 : (1 / 8 : ℝ) ^ n ≤ S.r u y ^ n := pow_le_pow_left₀ (by norm_num) a3 n
      have a5 : (1 / 8 : ℝ) ^ n * (-S.nu u v1) ≤ S.r u y ^ n * (-S.nu u y) :=
        mul_le_mul a4 a2 hN.le (pow_nonneg ((by norm_num : (0:ℝ) ≤ 1 / 8).trans a3) n)
      have a6 : S.f u y ≤ 1 := S.f_le_one hu huy
      have a7 : (0:ℝ) ≤ (1 / 8) ^ n * (-S.nu u v1) := by positivity
      have a8 : (1 / 8 : ℝ) ^ n * (-S.nu u v1) * S.f u y ≤ S.r u y ^ n * (-S.nu u y) :=
        (mul_le_of_le_one_right a7 a6).trans a5
      have a9 : 0 ≤ S.lam u y * S.th u y ^ 2 := by positivity
      have a10 := mul_le_mul_of_nonneg_left a8 a9
      change 2 * (S.lam u y * S.nu u y * S.r u y ^ n * S.th u y ^ 2) +
        4 * (1 / 8) ^ n * (-S.nu u v1) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) ≤ 0
      linarith)
  have s4 : S.m u v1 ≤ 1 / 16 := by
    have := S.two_m_lt_r hu h1
    rw [hr1] at this
    linarith
  have s5 : (0:ℝ) ≤ 4 * (1 / 8) ^ n * (-S.nu u v1) := by positivity
  have s6 := mul_le_mul_of_nonneg_left s4 s5
  have s7 := mul_le_mul_of_nonneg_left hm s5
  linarith

/-- `En ≤ r^(k+1)/g`. -/
lemma En_le (hg : 0 < g) (hG : S.Gap g) (hu : 1 ≤ u) (huv : u < v) (k : ℕ) :
    S.En k u v ≤ S.r u v ^ (k + 1) / g := by
  have hc : ContinuousOn
      (fun p : ℝ × ℝ => S.r p.1 p.2 ^ k * S.lam p.1 p.2 * S.th p.1 p.2 ^ 2) Q :=
    ((S.cont_r.pow k).mul S.cont_lam).mul (S.cont_th.pow 2)
  have hd : ∀ y, u < y → HasDerivAt (fun y => S.En k u y)
      (S.r u y ^ k * S.lam u y * S.th u y ^ 2) y := fun y hy =>
    coneInt_v (F := fun x y => S.r x y ^ k * S.lam x y * S.th x y ^ 2) hc hu hy
  have cE : ContinuousOn (fun y => S.En k u y) (Ici u) := contOn_v (F := S.En k) (S.cont_En k) hu
  have cM : ContinuousOn (fun y => S.m u y) (Ici u) := contOn_v (F := S.m) S.cont_m hu
  have h := le_of_deriv_nonneg
    (F := fun y => S.r u v ^ k * (2 / g) * S.m u y - S.En k u y)
    (F' := fun y => S.r u v ^ k * (2 / g) *
      (1 / 2 * fOf (S.r u y) (S.m u y) * S.lam u y * S.th u y ^ 2) -
      S.r u y ^ k * S.lam u y * S.th u y ^ 2) huv.le
    (((continuousOn_const.mul cM).sub cE).mono Icc_subset_Ici_self)
    (fun y hy => ((S.m_v u y hu hy.1).const_mul _).sub (hd y hy.1))
    (fun y hy => by
      have a1 := S.lam_pos u y hu hy.1.le
      have a2 : g ≤ S.f u y := hG u y hu hy.1
      have a3 : 1 ≤ S.f u y / g := by rwa [le_div_iff₀ hg, one_mul]
      have a4 : S.r u y ^ k ≤ S.r u v ^ k :=
        pow_le_pow_left₀ (S.r_nonneg hu hy.1.le) (S.r_le_v hu hy.1.le hy.2.le) k
      have a5 : 0 ≤ S.r u v ^ k := pow_nonneg (S.r_nonneg hu huv.le) k
      have a6 : S.r u y ^ k ≤ S.r u v ^ k * (S.f u y / g) :=
        a4.trans (le_mul_of_one_le_right a5 a3)
      have a7 : 0 ≤ S.lam u y * S.th u y ^ 2 := by positivity
      have a8 := mul_le_mul_of_nonneg_right a6 a7
      change 0 ≤ S.r u v ^ k * (2 / g) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) -
        S.r u y ^ k * S.lam u y * S.th u y ^ 2
      have a9 : S.r u v ^ k * (2 / g) * (1 / 2 * S.f u y * S.lam u y * S.th u y ^ 2) =
        S.r u v ^ k * (S.f u y / g) * (S.lam u y * S.th u y ^ 2) := by ring
      rw [a9]
      linarith)
  have h0 : S.En k u u = 0 := intervalIntegral.integral_same
  simp only [h0, S.m_diag u hu, mul_zero, sub_zero] at h
  have h1 := S.two_m_lt_r hu huv
  have h2 : S.r u v ^ k / g * (2 * S.m u v) ≤ S.r u v ^ k / g * S.r u v :=
    mul_le_mul_of_nonneg_left h1.le (div_nonneg (pow_nonneg (S.r_nonneg hu huv.le) k) hg.le)
  have h3 : S.r u v ^ k / g * (2 * S.m u v) = S.r u v ^ k * (2 / g) * S.m u v := by ring
  have h4 : S.r u v ^ k / g * S.r u v = S.r u v ^ (k + 1) / g := by ring
  linarith

lemma En_nonneg (hu : 1 ≤ u) (huv : u ≤ v) (k : ℕ) : 0 ≤ S.En k u v := by
  refine intervalIntegral.integral_nonneg huv (fun y hy => ?_)
  have h1 := S.lam_pos u y hu hy.1
  have h2 := S.r_nonneg hu hy.1
  positivity

/-- Derivative of a primitive of a function that is continuous on `[1,∞)`. -/
lemma prim_deriv {h : ℝ → ℝ} (hc : ContinuousOn h (Ici 1)) {a x : ℝ} (ha : 1 ≤ a) (hx : a < x) :
    HasDerivAt (fun x => ∫ t in a..x, h t) (h x) x := by
  have hs : uIcc a x ⊆ Ici 1 := by
    rw [uIcc_of_le hx.le]
    exact fun _ hy => ha.trans hy.1
  have h1 : IntervalIntegrable h volume a x := (hc.mono hs).intervalIntegrable
  have h2 : ContinuousOn h (Ioi 1) := hc.mono Ioi_subset_Ici_self
  exact intervalIntegral.integral_hasDerivAt_right h1
    (h2.stronglyMeasurableAtFilter isOpen_Ioi x (ha.trans_lt hx))
    (h2.continuousAt (Ioi_mem_nhds (ha.trans_lt hx)))

/-- Continuity of a primitive of a function that is continuous on `[1,∞)`. -/
lemma prim_cont {h : ℝ → ℝ} (hc : ContinuousOn h (Ici 1)) {a b : ℝ} (ha : 1 ≤ a) (hab : a ≤ b) :
    ContinuousOn (fun x => ∫ t in a..x, h t) (Icc a b) := by
  have hs : uIcc a b ⊆ Ici 1 := by
    rw [uIcc_of_le hab]
    exact fun _ hy => ha.trans hy.1
  have h1 := intervalIntegral.continuousOn_primitive_interval'
    ((hc.mono hs).intervalIntegrable (μ := volume)) left_mem_uIcc
  rwa [uIcc_of_le hab] at h1

/-- Along `{r = ρ}` the mass stays above `1/8` as long as the flux is at most `1/4`. -/
lemma mass_ge (hR : S.RInf) {ρ : ℝ} (hρ : 0 < ρ) {ua ub : ℝ} (hua : 1 ≤ ua)
    (hm : 1 / 4 ≤ S.m ua (S.V ua ρ))
    (hfl : (∫ x in ua..ub, -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) ≤ 1 / 4) :
    ∀ x ∈ Icc ua ub, 1 / 8 ≤ S.m x (S.V x ρ) := by
  intro x hx
  have hF : ContinuousOn (fun p : ℝ × ℝ => -S.nu p.1 p.2 *
      (S.th p.1 p.2 ^ 2 + S.ze p.1 p.2 ^ 2)) Qo :=
    (S.cont_nu.neg.mul ((S.cont_th.pow 2).add (S.cont_ze.pow 2))).mono Qo_subset_Q
  have hc : ContinuousOn (fun x => -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) (Ici 1) :=
    S.contOn_comp_V hR hρ (F := fun x y => -S.nu x y * (S.th x y ^ 2 + S.ze x y ^ 2)) hF
  have hcm : ContinuousOn (fun x => S.m x (S.V x ρ)) (Ici 1) :=
    S.contOn_comp_V hR hρ (F := S.m) (S.cont_m.mono Qo_subset_Q)
  have hnu : ∀ y, 1 ≤ y → 0 < -S.nu y (S.V y ρ) := fun y hy => by
    linarith [S.nu_neg y _ hy (S.lt_V hR hy hρ).le]
  -- the flux up to `x` is at most the total flux
  have h1 := le_of_deriv_nonneg hx.2
    ((prim_cont hc hua (hx.1.trans hx.2)).mono (Icc_subset_Icc_left hx.1))
    (fun y hy => prim_deriv hc hua (hx.1.trans_lt hy.1))
    (fun y hy => mul_nonneg (hnu y (hua.trans (hx.1.trans hy.1.le))).le (by positivity))
  -- the mass plus half of the flux is nondecreasing
  have hsub : Icc ua x ⊆ Ici 1 := fun _ hy => hua.trans hy.1
  have h2 := le_of_deriv_nonneg
    (F := fun x => S.m x (S.V x ρ) + 1 / 2 * ∫ t in ua..x, -S.nu t (S.V t ρ) *
      (S.th t (S.V t ρ) ^ 2 + S.ze t (S.V t ρ) ^ 2)) hx.1
    ((hcm.mono hsub).add (continuousOn_const.mul (prim_cont hc hua hx.1)))
    (fun y hy => (S.m_V_deriv hR hρ (hua.trans_lt hy.1)).add
      ((prim_deriv hc hua hy.1).const_mul (1 / 2)))
    (fun y hy => by
      have hy1 := hua.trans hy.1.le
      have a1 := hnu y hy1
      have a2 := S.f_pos' hy1 (S.lt_V hR hy1 hρ)
      have a3 := S.f_le_one hy1 (S.lt_V hR hy1 hρ)
      have a4 : 0 ≤ 1 / 2 * (-S.nu y (S.V y ρ)) * ((1 + S.f y (S.V y ρ)) * S.th y (S.V y ρ) ^ 2 +
          (1 - S.f y (S.V y ρ)) * S.ze y (S.V y ρ) ^ 2) :=
        mul_nonneg (by linarith) (add_nonneg (mul_nonneg (by linarith) (sq_nonneg _))
          (mul_nonneg (by linarith) (sq_nonneg _)))
      linarith)
  simp only [intervalIntegral.integral_same, mul_zero, add_zero] at h2
  linarith

/-- The main estimate, for a general radius `ρ > 1/8` and the weight `r^(n+1)`. -/
lemma main_le (hg : 0 < g) (hG : S.Gap g) (hR : S.RInf) {ρ : ℝ} (hρ : 1 / 8 < ρ) {n : ℕ}
    (hn : 1 / g + 3 ≤ n) {ua ub : ℝ} (hua : 1 ≤ ua) (hab : ua ≤ ub)
    (hm : 1 / 4 ≤ S.m ua (S.V ua ρ))
    (hfl : (∫ x in ua..ub, -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) ≤ 1 / 4) :
    1 / 4 * (1 / 8) ^ n * Real.exp (-(1 / g * (Real.log ρ - Real.log (1 / 8)))) *
      (∫ x in ua..ub, -S.nu x (S.V x ρ)) ≤ ρ ^ (n + 2) / g + ρ ^ (n + 1) / 4 := by
  have hρ0 : 0 < ρ := lt_trans (by norm_num) hρ
  have hn2 : 2 ≤ n := by
    have h1 : 0 < 1 / g := by positivity
    have h2 : (2:ℝ) ≤ n := by linarith
    exact_mod_cast h2
  have hF2 : ContinuousOn (fun p : ℝ × ℝ => -S.nu p.1 p.2 *
      (S.th p.1 p.2 ^ 2 + S.ze p.1 p.2 ^ 2)) Qo :=
    (S.cont_nu.neg.mul ((S.cont_th.pow 2).add (S.cont_ze.pow 2))).mono Qo_subset_Q
  have hc2 : ContinuousOn (fun x => -S.nu x (S.V x ρ) *
      (S.th x (S.V x ρ) ^ 2 + S.ze x (S.V x ρ) ^ 2)) (Ici 1) :=
    S.contOn_comp_V hR hρ0 (F := fun x y => -S.nu x y * (S.th x y ^ 2 + S.ze x y ^ 2)) hF2
  have hc1 : ContinuousOn (fun x => -S.nu x (S.V x ρ)) (Ici 1) :=
    S.contOn_comp_V hR hρ0 (F := fun x y => -S.nu x y) (S.cont_nu.neg.mono Qo_subset_Q)
  have hcE : ContinuousOn (fun x => S.En (n + 1) x (S.V x ρ)) (Ici 1) :=
    S.contOn_comp_V hR hρ0 (F := S.En (n + 1)) ((S.cont_En (n + 1)).mono Qo_subset_Q)
  have hmass := mass_ge S hR hρ0 hua hm hfl
  set c0 : ℝ := 1 / 4 * (1 / 8) ^ n * Real.exp (-(1 / g * (Real.log ρ - Real.log (1 / 8))))
    with hc0
  -- the bulk term along the curve
  have hbulk : ∀ x ∈ Ioo ua ub,
      ∫ y in x..(S.V x ρ), Hf S ((n + 1 : ℕ) : ℝ) n x y ≤ -(c0 * (-S.nu x (S.V x ρ))) := by
    intro x hx
    have hx1 : 1 ≤ x := hua.trans hx.1.le
    have b1 := S.lt_V hR hx1 (show (0:ℝ) < 1 / 8 by norm_num)
    have b2 := S.V_mono hR hx1 (show (0:ℝ) ≤ 1 / 8 by norm_num) hρ.le
    have b3 := S.r_V hR hx1 (show (0:ℝ) ≤ 1 / 8 by norm_num)
    have b4 := int_le S hg hG hx1 b1 b2 b3 (hmass x ⟨hx.1.le, hx.2.le⟩)
      (k := ((n + 1 : ℕ) : ℝ)) (by push_cast; linarith) n
    have b5 := nu_le S hg hG hx1 b1 b2
    rw [b3, S.r_V hR hx1 hρ0.le] at b5
    have b6 : Real.exp (-(1 / g * (Real.log ρ - Real.log (1 / 8)))) * (-S.nu x (S.V x ρ)) ≤
        -S.nu x (S.V x (1 / 8)) := by
      rw [Real.exp_neg, inv_mul_le_iff₀ (Real.exp_pos _)]
      exact b5
    have b7 : (0:ℝ) ≤ 1 / 4 * (1 / 8) ^ n := by positivity
    have b8 := mul_le_mul_of_nonneg_left b6 b7
    rw [hc0]
    linarith
  have key := le_of_deriv_nonneg hab
    (F := fun x => ρ ^ (n + 1) * (∫ t in ua..x, -S.nu t (S.V t ρ) *
      (S.th t (S.V t ρ) ^ 2 + S.ze t (S.V t ρ) ^ 2)) -
      c0 * (∫ t in ua..x, -S.nu t (S.V t ρ)) - S.En (n + 1) x (S.V x ρ))
    (((continuousOn_const.mul (prim_cont hc2 hua hab)).sub
      (continuousOn_const.mul (prim_cont hc1 hua hab))).sub
        (hcE.mono (fun y hy => hua.trans hy.1)))
    (fun x hx => (((prim_deriv hc2 hua hx.1).const_mul _).sub
      ((prim_deriv hc1 hua hx.1).const_mul _)).sub
        (S.En_V_deriv hR hρ0 (hua.trans_lt hx.1) (by omega)))
    (fun x hx => by
      have b1 := hbulk x hx
      unfold Hf at b1
      rw [Nat.add_sub_cancel]
      linarith)
  simp only [intervalIntegral.integral_same, mul_zero, sub_zero, zero_sub] at key
  have e1 := En_le S hg hG hua (S.lt_V hR hua hρ0) (n + 1)
  rw [S.r_V hR hua hρ0.le] at e1
  have hub : 1 ≤ ub := hua.trans hab
  have e2 := En_nonneg S hub (S.lt_V hR hub hρ0).le (n + 1)
  have e3 := mul_le_mul_of_nonneg_left hfl (pow_nonneg hρ0.le (n + 1))
  have e4 : ρ ^ (n + 1 + 1) = ρ ^ (n + 2) := rfl
  rw [e4] at e1
  linarith

end Window

/-- Lemma 3, for `ρ₀ = 10⁴` and `κ₁ = 1/4`: if at the start of a segment of `{r = ρ₀}` the mass is
at least `1/4`, and the flux through the segment is at most `1/4`, then its length is at most
`T1`, a constant that depends only on `g`. -/
theorem window (g : ℝ) (hg0 : 0 < g) (hg1 : g < 1) :
    ∃ T1 : ℝ, 0 < T1 ∧ ∀ S : Sol, S.Gap g → S.RInf → ∀ ua ub : ℝ, 1 ≤ ua → ua ≤ ub →
      1 / 4 ≤ S.m ua (S.V ua (10 ^ 4)) →
      (∫ x in ua..ub, -S.nu x (S.V x (10 ^ 4)) *
        (S.th x (S.V x (10 ^ 4)) ^ 2 + S.ze x (S.V x (10 ^ 4)) ^ 2)) ≤ 1 / 4 →
      (∫ x in ua..ub, -S.nu x (S.V x (10 ^ 4))) ≤ T1 := by
  obtain ⟨ρ, hρe⟩ : ∃ ρ : ℝ, ρ = 10 ^ 4 := ⟨_, rfl⟩
  have hρ : 1 / 8 < ρ := by rw [hρe]; norm_num
  have hρ0 : 0 < ρ := lt_trans (by norm_num) hρ
  rw [← hρe]
  set n : ℕ := ⌈1 / g⌉₊ + 3 with hn
  have hn1 : 1 / g + 3 ≤ n := by
    rw [hn]
    push_cast
    linarith [Nat.le_ceil (1 / g)]
  set c0 : ℝ := 1 / 4 * (1 / 8) ^ n * Real.exp (-(1 / g * (Real.log ρ - Real.log (1 / 8))))
    with hc0
  have hc0pos : 0 < c0 := by positivity
  refine ⟨(ρ ^ (n + 2) / g + ρ ^ (n + 1) / 4) / c0 + 1, by positivity, ?_⟩
  intro S hG hR ua ub hua hab hm hfl
  have h1 := Window.main_le S hg0 hG hR hρ hn1 hua hab hm hfl
  rw [← hc0] at h1
  have h2 : (∫ x in ua..ub, -S.nu x (S.V x ρ)) ≤ (ρ ^ (n + 2) / g + ρ ^ (n + 1) / 4) / c0 := by
    rw [le_div_iff₀ hc0pos, mul_comm]
    exact h1
  linarith

end ScalarCollapse
