import ScalarCollapse.Barrier

/-!
# Tools for `Decay.lean`, part 1

Real powers, the set-up in terms of an abstract function `L` (`L(us) = 1`, `L'(u) = -ν(u,u)`),
and integration along cones and along ingoing rays.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace DecayAux

/-! ### Real powers -/

lemma rpow_sq {x : ℝ} (hx : 0 ≤ x) (a : ℝ) : (x ^ a) ^ 2 = x ^ (2 * a) := by
  rw [mul_comm, Real.rpow_mul hx, Real.rpow_two]

/-- Region I: `r ≤ L`, nonnegative power of `r`. -/
lemma mul_rpow_le_I {r L a b c : ℝ} (hr : 0 ≤ r) (hL : 0 < L) (h : r ≤ L) (ha : 0 ≤ a)
    (hc : c = a + b) : r ^ a * L ^ b ≤ L ^ c := by
  rw [hc, Real.rpow_add hL]
  exact mul_le_mul_of_nonneg_right (Real.rpow_le_rpow hr h ha) (Real.rpow_nonneg hL.le _)

/-- Region II: `L ≤ r`, nonpositive power of `r`. -/
lemma mul_rpow_le_II {r L a b c : ℝ} (hL : 0 < L) (h : L ≤ r) (ha : a ≤ 0)
    (hc : c = a + b) : r ^ a * L ^ b ≤ L ^ c := by
  rw [hc, Real.rpow_add hL]
  exact mul_le_mul_of_nonneg_right (Real.rpow_le_rpow_of_nonpos hL h ha) (Real.rpow_nonneg hL.le _)

lemma rpow_mul_eq {x a b c : ℝ} (hx : 0 < x) (hc : c = a + b) : x ^ a * x ^ b = x ^ c := by
  rw [hc, Real.rpow_add hx]

/-! ### The set-up -/

/-- The conclusion of Lemma 7, in terms of an abstract function `L`. -/
structure Setup (S : Sol) (p us B : ℝ) (L : ℝ → ℝ) : Prop where
  hR : S.RInf
  hus : 1 ≤ us
  hp : 1 / 2 < p
  hp1 : p ≤ 7 / 8
  hB : 0 < B
  f_ge : ∀ u v, us ≤ u → u < v → 99 / 100 ≤ S.f u v
  Z_le : ∀ u v, us ≤ u → u < v →
    S.r u v * |S.da u v| ≤ B * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p)))
  th_le : ∀ u v, us ≤ u → u < v →
    |S.th u v| ≤ B * (S.r u v ^ (3 / 4 : ℝ) * (S.r u v + L u) ^ (-(3 / 4 + p)))
  L_us : L us = 1
  L_cont : ContinuousOn L (Ici us)
  L_deriv : ∀ u, us < u → HasDerivAt L (-S.nu u u) u

lemma cont_diag (S : Sol) : ContinuousOn (fun x => -S.nu x x) (Ici 1) := by
  have h : ContinuousOn (fun x : ℝ => S.nu x x) (Ici 1) :=
    ContinuousOn.comp (g := fun q : ℝ × ℝ => S.nu q.1 q.2) (f := fun x : ℝ => ((x, x) : ℝ × ℝ))
      S.cont_nu (continuous_id.prodMk continuous_id).continuousOn (fun x hx => ⟨hx, le_rfl⟩)
  exact h.neg

lemma Dc_deriv (S : Sol) {us u : ℝ} (hus : 1 ≤ us) (hu : us < u) :
    HasDerivAt (S.Dc us) (-S.nu u u) u := by
  have hc := cont_diag S
  have hint : IntervalIntegrable (fun x => -S.nu x x) volume us u := by
    apply ContinuousOn.intervalIntegrable
    rw [uIcc_of_le hu.le]
    exact hc.mono (fun x hx => hus.trans hx.1)
  have h1 : (1 : ℝ) < u := hus.trans_lt hu
  have hca : ContinuousAt (fun x => -S.nu x x) u := hc.continuousAt (Ici_mem_nhds h1)
  have hm : StronglyMeasurableAtFilter (fun x => -S.nu x x) (𝓝 u) volume :=
    ContinuousOn.stronglyMeasurableAtFilter (s := Ioi 1) isOpen_Ioi
      (hc.mono (fun x hx => le_of_lt hx)) u h1
  exact intervalIntegral.integral_hasDerivAt_right hint hm hca

lemma Dc_cont (S : Sol) {us : ℝ} (hus : 1 ≤ us) : ContinuousOn (S.Dc us) (Ici us) := by
  intro u hu
  have hu' : us ≤ u + 1 := by linarith [mem_Ici.1 hu]
  have hint : IntegrableOn (fun x => -S.nu x x) (uIcc us (u + 1)) volume := by
    rw [uIcc_of_le hu']
    have h0 : ContinuousOn (fun x => -S.nu x x) (Icc us (u + 1)) :=
      (cont_diag S).mono (fun x hx => hus.trans hx.1)
    exact h0.integrableOn_Icc
  have h1 := intervalIntegral.continuousOn_primitive_interval hint
  rw [uIcc_of_le hu'] at h1
  have h2 : ContinuousWithinAt (S.Dc us) (Icc us (u + 1)) u := h1 u ⟨hu, by linarith⟩
  refine h2.mono_of_mem_nhdsWithin ?_
  have h3 : Iio (u + 1) ∈ 𝓝 u := Iio_mem_nhds (by linarith)
  filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds h3] with x hx hx2
  exact ⟨hx, le_of_lt hx2⟩

lemma setup_of_small {S : Sol} {p us B : ℝ} (hR : S.RInf) (hS : S.Small p us B) :
    Setup S p us B (fun u => 1 + S.Dc us u) where
  hR := hR
  hus := hS.hus
  hp := hS.hp
  hp1 := hS.hp1
  hB := hS.hB
  f_ge := hS.f_ge
  Z_le := hS.Z_le
  th_le := hS.th_le
  L_us := by simp [Sol.Dc]
  L_cont := continuousOn_const.add (Dc_cont S hS.hus)
  L_deriv := fun u hu => (Dc_deriv S hS.hus hu).const_add 1

variable {S : Sol} {p us B : ℝ} {L : ℝ → ℝ}

namespace Setup

lemma one_le_u (H : Setup S p us B L) {u : ℝ} (hu : us ≤ u) : 1 ≤ u := H.hus.trans hu

lemma n_pos (H : Setup S p us B L) {u : ℝ} (hu : us ≤ u) : 0 < -S.nu u u := by
  linarith [S.nu_neg u u (H.one_le_u hu) le_rfl]

lemma L_mono (H : Setup S p us B L) {u u' : ℝ} (hu : us ≤ u) (h : u ≤ u') : L u ≤ L u' :=
  le_of_deriv_nonneg (F := L) (F' := fun x => -S.nu x x) h
    (H.L_cont.mono (fun _ hx => hu.trans hx.1))
    (fun x hx => H.L_deriv x (hu.trans_lt hx.1))
    (fun _ hx => (H.n_pos (hu.trans hx.1.le)).le)

lemma L_ge (H : Setup S p us B L) {u : ℝ} (hu : us ≤ u) : 1 ≤ L u := by
  have := H.L_mono le_rfl hu
  rwa [H.L_us] at this

lemma L_pos (H : Setup S p us B L) {u : ℝ} (hu : us ≤ u) : 0 < L u :=
  zero_lt_one.trans_le (H.L_ge hu)

/-- Along an ingoing ray `r + L` is nonincreasing. -/
lemma rL_anti (H : Setup S p us B L) {x u v : ℝ} (hx : us ≤ x) (hxu : x ≤ u) (huv : u ≤ v) :
    S.r u v + L u ≤ S.r x v + L x := by
  refine le_of_deriv_nonpos (F := fun x => S.r x v + L x) (F' := fun x => S.nu x v + -S.nu x x)
    hxu ?_ ?_ ?_
  · have h1 : ContinuousOn (fun x => S.r x v) (Icc x u) := (contOn_u S.cont_r v).mono
      (fun y hy => ⟨(H.one_le_u hx).trans hy.1, hy.2.trans huv⟩)
    have h2 : ContinuousOn L (Icc x u) := H.L_cont.mono (fun _ hy => hx.trans hy.1)
    exact h1.add h2
  · intro y hy
    exact (S.r_u y v (H.hus.trans_lt (hx.trans_lt hy.1)) (hy.2.trans_le huv)).add
      (H.L_deriv y (hx.trans_lt hy.1))
  · intro y hy
    have := S.nu_anti_v (H.one_le_u (hx.trans hy.1.le)) le_rfl (hy.2.le.trans huv)
    linarith

/-- Integration along an ingoing ray against `n L^{-(1+a)}`, where `n = L'`. -/
lemma ray_int (H : Setup S p us B L) {F F' : ℝ → ℝ} {u c a : ℝ} (hu : us ≤ u) (ha : 0 < a)
    (hc : 0 ≤ c) (hFc : ContinuousOn F (Icc us u)) (hFd : ∀ x ∈ Ioo us u, HasDerivAt F (F' x) x)
    (h : ∀ x ∈ Ioo us u, |F' x| ≤ c * L x ^ (-(1 + a)) * (-S.nu x x)) :
    |F u - F us| ≤ c / a := by
  have hLc : ContinuousOn L (Icc us u) := H.L_cont.mono (fun _ hx => hx.1)
  have hGc : ContinuousOn (fun x => -(c / a) * L x ^ (-a)) (Icc us u) :=
    continuousOn_const.mul (hLc.rpow_const (fun x hx => Or.inl (H.L_pos hx.1).ne'))
  have hGd : ∀ x ∈ Ioo us u, HasDerivAt (fun x => -(c / a) * L x ^ (-a))
      (c * L x ^ (-(1 + a)) * (-S.nu x x)) x := by
    intro x hx
    refine (((H.L_deriv x hx.1).rpow_const
      (Or.inl (H.L_pos hx.1.le).ne')).const_mul (-(c / a))).congr_deriv ?_
    have : -a - 1 = -(1 + a) := by ring
    rw [this]
    field_simp
  have h1 := abs_sub_le_of_deriv_le hu hFc hGc hFd hGd h
  have h2 : L us ^ (-a) = 1 := by rw [H.L_us]; exact Real.one_rpow _
  have h3 : 0 ≤ L u ^ (-a) := Real.rpow_nonneg (H.L_pos hu).le _
  have h4 : 0 ≤ c / a := div_nonneg hc ha.le
  simp only [h2] at h1
  nlinarith [mul_nonneg h4 h3]

end Setup

/-! ### Integration along a cone -/

/-- Region I: integrate `k r^b`, `b > -1`, from the centre. -/
lemma cone_I {F F' : ℝ → ℝ} {u v k a b : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) (ha : 0 < a)
    (hab : b = a - 1) (hFc : ContinuousOn F (Icc u v))
    (hFd : ∀ y ∈ Ioo u v, HasDerivAt F (F' y) y)
    (h : ∀ y ∈ Ioo u v, |F' y| ≤ S.lam u y * (k * S.r u y ^ b)) :
    |F v - F u| ≤ k / a * S.r u v ^ a := by
  have hrc : ContinuousOn (fun y => S.r u y) (Icc u v) :=
    (contOn_v S.cont_r hu).mono (fun _ hy => hy.1)
  have hGc : ContinuousOn (fun y => k / a * S.r u y ^ a) (Icc u v) :=
    continuousOn_const.mul (hrc.rpow_const (fun _ _ => Or.inr ha.le))
  have hGd : ∀ y ∈ Ioo u v, HasDerivAt (fun y => k / a * S.r u y ^ a)
      (S.lam u y * (k * S.r u y ^ b)) y := by
    intro y hy
    refine (((S.r_v u y hu hy.1).rpow_const
      (Or.inl (S.r_pos hu hy.1).ne')).const_mul (k / a)).congr_deriv ?_
    rw [hab]
    field_simp
  have h1 := abs_sub_le_of_deriv_le huv hFc hGc hFd hGd h
  simp only [S.r_diag u hu, Real.zero_rpow ha.ne', mul_zero, sub_zero] at h1
  exact h1

/-- Region II: integrate `k r^b`, `b < -1`, from `w` on. -/
lemma cone_II {F F' : ℝ → ℝ} {u w v k a b : ℝ} (hu : 1 ≤ u) (huw : u < w) (hwv : w ≤ v)
    (ha : 0 < a) (hab : b = -a - 1) (hk : 0 ≤ k) (hFc : ContinuousOn F (Icc w v))
    (hFd : ∀ y ∈ Ioo w v, HasDerivAt F (F' y) y)
    (h : ∀ y ∈ Ioo w v, |F' y| ≤ S.lam u y * (k * S.r u y ^ b)) :
    |F v - F w| ≤ k / a * S.r u w ^ (-a) := by
  have hrc : ContinuousOn (fun y => S.r u y) (Icc w v) :=
    (contOn_v S.cont_r hu).mono (fun _ hy => huw.le.trans hy.1)
  have hGc : ContinuousOn (fun y => -(k / a) * S.r u y ^ (-a)) (Icc w v) :=
    continuousOn_const.mul (hrc.rpow_const
      (fun y hy => Or.inl (S.r_pos hu (huw.trans_le hy.1)).ne'))
  have hGd : ∀ y ∈ Ioo w v, HasDerivAt (fun y => -(k / a) * S.r u y ^ (-a))
      (S.lam u y * (k * S.r u y ^ b)) y := by
    intro y hy
    refine (((S.r_v u y hu (huw.trans hy.1)).rpow_const
      (Or.inl (S.r_pos hu (huw.trans hy.1)).ne')).const_mul (-(k / a))).congr_deriv ?_
    rw [hab]
    field_simp
  have h1 := abs_sub_le_of_deriv_le hwv hFc hGc hFd hGd h
  have h3 : 0 ≤ S.r u v ^ (-a) := Real.rpow_nonneg (S.r_nonneg hu (huw.le.trans hwv)) _
  have h4 : 0 ≤ k / a := div_nonneg hk ha.le
  nlinarith [mul_nonneg h4 h3]

/-- Integration over a whole cone, split at `r = ℓ`. -/
lemma cone_int (hR : S.RInf) {F F' : ℝ → ℝ} {u v ℓ k1 a1 b1 k2 a2 b2 : ℝ} (hu : 1 ≤ u)
    (huv : u ≤ v) (hℓ : 0 < ℓ) (ha1 : 0 < a1) (hb1 : b1 = a1 - 1) (hk1 : 0 ≤ k1) (ha2 : 0 < a2)
    (hb2 : b2 = -a2 - 1) (hk2 : 0 ≤ k2) (hFc : ContinuousOn F (Ici u))
    (hFd : ∀ y, u < y → HasDerivAt F (F' y) y)
    (h1 : ∀ y, u < y → S.r u y ≤ ℓ → |F' y| ≤ S.lam u y * (k1 * S.r u y ^ b1))
    (h2 : ∀ y, u < y → ℓ ≤ S.r u y → |F' y| ≤ S.lam u y * (k2 * S.r u y ^ b2)) :
    |F v - F u| ≤ k1 / a1 * ℓ ^ a1 + k2 / a2 * ℓ ^ (-a2) := by
  have hq1 : 0 ≤ k1 / a1 := div_nonneg hk1 ha1.le
  have hq2 : 0 ≤ k2 / a2 := div_nonneg hk2 ha2.le
  rcases le_total (S.r u v) ℓ with h | h
  · have e1 := cone_I (S := S) (F := F) (F' := F') (k := k1) hu huv ha1 hb1
      (hFc.mono (fun _ hy => hy.1)) (fun y hy => hFd y hy.1)
      (fun y hy => h1 y hy.1 ((S.r_le_v hu hy.1.le hy.2.le).trans h))
    have e2 : S.r u v ^ a1 ≤ ℓ ^ a1 := Real.rpow_le_rpow (S.r_nonneg hu huv) h ha1.le
    have e3 : 0 ≤ ℓ ^ (-a2) := Real.rpow_nonneg hℓ.le _
    have e4 := mul_le_mul_of_nonneg_left e2 hq1
    have e5 := mul_nonneg hq2 e3
    linarith
  · have hw := S.r_V hR hu hℓ.le
    have huw := S.lt_V hR hu hℓ
    have hwv : S.V u ℓ ≤ v := (S.V_le_iff hR hu huv hℓ.le).2 h
    set w := S.V u ℓ with hwdef
    have e1 := cone_I (S := S) (F := F) (F' := F') (k := k1) hu huw.le ha1 hb1
      (hFc.mono (fun _ hy => hy.1)) (fun y hy => hFd y hy.1)
      (fun y hy => h1 y hy.1 ((S.r_le_v hu hy.1.le hy.2.le).trans hw.le))
    have e2 := cone_II (S := S) (F := F) (F' := F') (k := k2) hu huw hwv ha2 hb2 hk2
      (hFc.mono (fun _ hy => huw.le.trans hy.1)) (fun y hy => hFd y (huw.trans hy.1))
      (fun y hy => h2 y (huw.trans hy.1) (hw.symm.le.trans (S.r_le_v hu huw.le hy.1.le)))
    rw [hw] at e1 e2
    calc |F v - F u| = |(F v - F w) + (F w - F u)| := by ring_nf
      _ ≤ |F v - F w| + |F w - F u| := abs_add_le _ _
      _ ≤ _ := by linarith

end DecayAux
end ScalarCollapse
