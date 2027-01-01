import ScalarCollapse.CauchyGlue

/-!
# The energy of a causal geodesic (Lemma 8 of `solution.md`, with the bounds as hypotheses)

`E = λ v' - ν u'` satisfies `E' = r (∂_uφ)² u'² - r (∂_vφ)² v'²`, (6.2) of `solution.md`, also where
the geodesic runs through the centre. So `E` is bounded if `r (∂_uφ)²/(-ν)` is bounded by an
integrable function of `u`. If also `λ ≥ c > 0`, then `v` is bounded on a bounded parameter interval,
and the geodesic has an end point.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- The bounds that the energy estimate needs: on the strip `{u ≤ U, v ≥ b0}` the quotient
`r (∂_uφ)²/(-ν)` is bounded by `K`, for `u > U` by `k u`, where `k` has a bounded primitive `Φ`;
and `λ ≥ c`, for `u > U` also `-ν ≥ c`. -/
structure GeoPack (S : CauchyDev) (U b0 K c M : ℝ) (Φ k : ℝ → ℝ) : Prop where
  hb : U < b0
  hK : 0 ≤ K
  hc : 0 < c
  nu_neg : ∀ u v, b0 ≤ v → (u, v) ∈ E → S.nu u v < 0
  lam_ge : ∀ u v, b0 ≤ v → (u, v) ∈ E → c ≤ S.lam u v
  strip : ∀ u v, b0 ≤ v → (u, v) ∈ E → u ≤ U → S.r u v * S.φu u v ^ 2 ≤ K * (-S.nu u v)
  dPhi : ∀ x, U < x → HasDerivAt Φ (k x) x
  k_nonneg : ∀ x, U < x → 0 ≤ k x
  Phi_le : ∀ x, U < x → |Φ x| ≤ M
  nu_ge : ∀ u v, b0 ≤ v → (u, v) ∈ E → U < u → c ≤ -S.nu u v
  late : ∀ u v, b0 ≤ v → (u, v) ∈ E → U < u → S.r u v * S.φu u v ^ 2 ≤ k u * (-S.nu u v)

namespace GeoEnergy

variable {S : CauchyDev} {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}

/-- `-∂_u r` -/
def nn (S : CauchyDev) (u v : ℝ) : ℝ := -S.nu u v

/-- the energy `λ v' - ν u'` -/
def en (S : CauchyDev) (p q p' q' : ℝ → ℝ) (s : ℝ) : ℝ :=
  glue S.lam (nn S) (p s) (q s) * q' s + glue (nn S) S.lam (p s) (q s) * p' s

/-- its derivative `r (∂_uφ)² u'² - r (∂_vφ)² v'²` -/
def enD (S : CauchyDev) (p q p' q' : ℝ → ℝ) (s : ℝ) : ℝ :=
  if p s ≤ q s then
    S.r (p s) (q s) * (S.φu (p s) (q s) ^ 2 * p' s ^ 2 - S.φv (p s) (q s) ^ 2 * q' s ^ 2)
  else S.r (q s) (p s) * (S.φu (q s) (p s) ^ 2 * q' s ^ 2 - S.φv (q s) (p s) ^ 2 * p' s ^ 2)

/-! ### Monotonicity -/

lemma mono_p (g : S.CausalGeodesic b a p q p' q' J2) {s t : ℝ} (hs : s ∈ Ioo b a)
    (ht : t ∈ Ioo b a) (hst : s ≤ t) : p s ≤ p t := by
  have hm : ∀ x ∈ Icc s t, x ∈ Ioo b a := fun x hx => ⟨hs.1.trans_le hx.1, hx.2.trans_lt ht.2⟩
  exact le_of_deriv_nonneg (F' := p') hst
    (fun x hx => (g.deriv_p x (hm x hx)).continuousAt.continuousWithinAt)
    (fun x hx => g.deriv_p x (hm x ⟨hx.1.le, hx.2.le⟩))
    (fun x hx => (g.future x (hm x ⟨hx.1.le, hx.2.le⟩)).1)

lemma mono_q (g : S.CausalGeodesic b a p q p' q' J2) {s t : ℝ} (hs : s ∈ Ioo b a)
    (ht : t ∈ Ioo b a) (hst : s ≤ t) : q s ≤ q t := by
  have hm : ∀ x ∈ Icc s t, x ∈ Ioo b a := fun x hx => ⟨hs.1.trans_le hx.1, hx.2.trans_lt ht.2⟩
  exact le_of_deriv_nonneg (F' := q') hst
    (fun x hx => (g.deriv_q x (hm x hx)).continuousAt.continuousWithinAt)
    (fun x hx => g.deriv_q x (hm x ⟨hx.1.le, hx.2.le⟩))
    (fun x hx => (g.future x (hm x ⟨hx.1.le, hx.2.le⟩)).2.1)

lemma mem_E (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    0 ≤ p s + q s := by
  have h := (S.D_sub (g.mem s hs)).1
  simp only at h
  rwa [min_add_max] at h

/-- A causal geodesic leaves `Σ` at once. -/
lemma sum_pos (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ} (hs : s ∈ Ioo b a) :
    0 < p s + q s := by
  have hs' : (b + s) / 2 ∈ Ioo b a := ⟨by linarith [hs.1], by linarith [hs.1, hs.2]⟩
  have hlt : (b + s) / 2 < s := by linarith [hs.1]
  have hm : ∀ x ∈ Icc ((b + s) / 2) s, x ∈ Ioo b a :=
    fun x hx => ⟨hs'.1.trans_le hx.1, hx.2.trans_lt hs.2⟩
  have h1 := lt_of_deriv_pos (F := fun x => p x + q x) (F' := fun x => p' x + q' x) hlt
    (fun x hx => ((g.deriv_p x (hm x hx)).add
      (g.deriv_q x (hm x hx))).continuousAt.continuousWithinAt)
    (fun x hx => (g.deriv_p x (hm x ⟨hx.1.le, hx.2.le⟩)).add
      (g.deriv_q x (hm x ⟨hx.1.le, hx.2.le⟩)))
    (fun x hx => (g.future x (hm x ⟨hx.1.le, hx.2.le⟩)).2.2)
  have h2 := mem_E g hs'
  linarith

/-! ### The derivative of the energy -/

lemma nn_C1E (S : CauchyDev) : C1E S.D (nn S) (fun u v => -S.nuu u v) (fun u v => -S.ruv u v) where
  cont := S.nu_C1.cont.neg
  cont_u := S.nu_C1.cont_u.neg
  cont_v := S.nu_C1.cont_v.neg
  deriv_u := fun u v h h0 huv => (S.nu_C1.deriv_u u v h h0 huv).neg
  deriv_v := fun u v h h0 huv => (S.nu_C1.deriv_v u v h h0 huv).neg

/-- The algebra at one point. -/
lemma alg {r l n ruv lv nu2 O Ou Ov fu fv x y j : ℝ} (hO : 0 < O)
    (e1 : nu2 * O - n * Ou = -(r * fu ^ 2 * O)) (e2 : lv * O - l * Ov = -(r * fv ^ 2 * O)) :
    (ruv * x + lv * y) * y + l * (-(Ov * y ^ 2 + 2 * j * n / r ^ 3) / O) +
      ((-nu2 * x + -ruv * y) * x + -n * (-(Ou * x ^ 2 + 2 * j * l / r ^ 3) / O)) =
      r * (fu ^ 2 * x ^ 2 - fv ^ 2 * y ^ 2) := by
  have k1 : lv - l * Ov / O = -(r * fv ^ 2) := by
    field_simp
    linarith
  have k2 : nu2 - n * Ou / O = -(r * fu ^ 2) := by
    field_simp
    linarith
  linear_combination y ^ 2 * k1 - x ^ 2 * k2

lemma en_deriv (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) {s : ℝ}
    (hs : s ∈ Ioo b a) : HasDerivAt (en S p q p' q') (enD S p q p' q' s) s := by
  have h0 := sum_pos g hs
  have hmem := g.mem s hs
  have hcE : ∀ c : ℝ, 0 < c → ((c, c) : ℝ × ℝ) ∈ S.D := fun c hc => by
    rw [hD]; exact ⟨by show 0 ≤ c + c; linarith, le_rfl⟩
  have hl : C1E E S.lam S.ruv S.lamv := hD ▸ S.lam_C1
  have hn : C1E E (nn S) (fun u v => -S.nuu u v) (fun u v => -S.ruv u v) := hD ▸ nn_C1E S
  have c1 : ∀ c, 0 < c → S.lam c c = nn S c c := fun c hc => NakedAux.lam_centre S hc (hcE c hc)
  have c2 : ∀ c, 0 < c → S.ruv c c = -S.ruv c c := fun c hc => by
    rw [S.ruv_centre hD hc, neg_zero]
  have c3 : ∀ c, 0 < c → S.lamv c c = -S.nuu c c := fun c hc => S.lamv_centre hD hc
  have hA := Glue.glue_along hl hn c1 c2 c3 (g.deriv_p s hs) (g.deriv_q s hs) h0
  have hB := Glue.glue_along hn hl (fun c hc => (c1 c hc).symm) (fun c hc => (c3 c hc).symm)
    (fun c hc => (c2 c hc).symm) (g.deriv_p s hs) (g.deriv_q s hs) h0
  refine ((hA.mul (g.geod_q s hs)).add (hB.mul (g.geod_p s hs))).congr_deriv ?_
  unfold enD
  by_cases h : p s ≤ q s
  · rw [min_eq_left h, max_eq_right h] at hmem
    simp only [glue, h, ite_true]
    exact alg (S.Om_pos _ _ hmem) (S.eq_uu _ _ hmem) (S.eq_vv _ _ hmem)
  · have h' : q s ≤ p s := (not_le.1 h).le
    rw [min_eq_right h', max_eq_left h'] at hmem
    simp only [glue, h, ite_false]
    have := alg (ruv := S.ruv (q s) (p s)) (x := q' s) (y := p' s) (j := J2)
      (S.Om_pos _ _ hmem) (S.eq_uu _ _ hmem) (S.eq_vv _ _ hmem)
    rw [← this]
    unfold nn
    ring

/-! ### The growth of the energy -/

/-- The algebra of the energy inequality. -/
lemma alg_le {r l n fu fv x y k W' : ℝ} (hr : 0 ≤ r) (hl : 0 ≤ l) (hn : 0 ≤ n) (hx : 0 ≤ x)
    (hy : 0 ≤ y) (hk : 0 ≤ k) (h : r * fu ^ 2 ≤ k * n) (hW : k * x ≤ W') :
    r * (fu ^ 2 * x ^ 2 - fv ^ 2 * y ^ 2) ≤ W' * (l * y + n * x) := by
  have h1 : 0 ≤ r * fv ^ 2 * y ^ 2 := by positivity
  have h2 : r * fu ^ 2 * x ^ 2 ≤ k * n * x ^ 2 := mul_le_mul_of_nonneg_right h (sq_nonneg x)
  have h3 : 0 ≤ l * y := mul_nonneg hl hy
  have h4 : 0 ≤ n * x := mul_nonneg hn hx
  have h5 : k * x * (n * x) ≤ W' * (l * y + n * x) := by
    calc k * x * (n * x) ≤ k * x * (l * y + n * x) :=
          mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hk hx)
      _ ≤ W' * (l * y + n * x) := mul_le_mul_of_nonneg_right hW (by linarith)
  nlinarith

/-- Gronwall's inequality for the energy. -/
lemma growth (hD : S.D = E) (g : S.CausalGeodesic b a p q p' q' J2) {W W' : ℝ → ℝ} {s0 : ℝ}
    (hs0 : s0 ∈ Ioo b a) (hW : ∀ s ∈ Ico s0 a, HasDerivAt W (W' s) s)
    (h : ∀ s ∈ Ico s0 a, enD S p q p' q' s ≤ W' s * en S p q p' q' s) {s : ℝ}
    (hs : s ∈ Ico s0 a) :
    en S p q p' q' s ≤ en S p q p' q' s0 * Real.exp (W s - W s0) := by
  have hm : ∀ x ∈ Icc s0 s, x ∈ Ioo b a ∧ x ∈ Ico s0 a := fun x hx =>
    ⟨⟨hs0.1.trans_le hx.1, hx.2.trans_lt hs.2⟩, ⟨hx.1, hx.2.trans_lt hs.2⟩⟩
  have hd : ∀ x ∈ Icc s0 s, HasDerivAt (fun x => en S p q p' q' x * Real.exp (-W x))
      (enD S p q p' q' x * Real.exp (-W x) +
        en S p q p' q' x * (Real.exp (-W x) * (-W' x))) x := fun x hx =>
    (en_deriv hD g (hm x hx).1).mul ((hW x (hm x hx).2).neg.exp)
  have h1 := le_of_deriv_nonpos (F := fun x => en S p q p' q' x * Real.exp (-W x)) hs.1
    (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
    (fun x hx => hd x ⟨hx.1.le, hx.2.le⟩)
    (fun x hx => by
      have h2 := h x (hm x ⟨hx.1.le, hx.2.le⟩).2
      have h3 := Real.exp_pos (-W x)
      have h4 : enD S p q p' q' x * Real.exp (-W x) +
          en S p q p' q' x * (Real.exp (-W x) * (-W' x)) =
          -(W' x * en S p q p' q' x - enD S p q p' q' x) * Real.exp (-W x) := by ring
      rw [h4]
      exact mul_nonpos_of_nonpos_of_nonneg (by linarith) h3.le)
  have h5 := mul_le_mul_of_nonneg_right h1 (Real.exp_pos (W s)).le
  rw [mul_assoc, mul_assoc, ← Real.exp_add, ← Real.exp_add, neg_add_cancel, Real.exp_zero,
    mul_one] at h5
  refine h5.trans (le_of_eq ?_)
  congr 2
  ring

/-- A function with bounded derivative is bounded on a bounded interval. -/
lemma le_lin {f f' : ℝ → ℝ} {s0 s C : ℝ} (hs : s ∈ Ico s0 a) (hC : 0 ≤ C)
    (hf : ∀ x ∈ Ico s0 a, HasDerivAt f (f' x) x) (h : ∀ x ∈ Ico s0 a, f' x ≤ C) :
    f s ≤ f s0 + C * (a - s0) := by
  have hm : ∀ x ∈ Icc s0 s, x ∈ Ico s0 a := fun x hx => ⟨hx.1, hx.2.trans_lt hs.2⟩
  have hd : ∀ x ∈ Icc s0 s, HasDerivAt (fun x => C * x - f x) (C - f' x) x := fun x hx =>
    (((hasDerivAt_id x).const_mul C).congr_deriv (mul_one C)).sub (hf x (hm x hx))
  have h1 := le_of_deriv_nonneg (F := fun x => C * x - f x) hs.1
    (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
    (fun x hx => hd x ⟨hx.1.le, hx.2.le⟩)
    (fun x hx => by linarith [h x (hm x ⟨hx.1.le, hx.2.le⟩)])
  have h2 : C * s ≤ C * a := mul_le_mul_of_nonneg_left hs.2.le hC
  linarith

/-! ### End points -/

/-- A causal geodesic that stays in a bounded region has an end point. -/
lemma endpoint (hD : S.D = E) (hba : b < a) (g : S.CausalGeodesic b a p q p' q' J2) {R : ℝ}
    (h : ∀ s ∈ Ioo b a, p s ≤ R ∧ q s ≤ R) :
    ∃ P Q : ℝ, (min P Q, max P Q) ∈ S.D ∧ Tendsto p (𝓝[<] a) (𝓝 P) ∧
      Tendsto q (𝓝[<] a) (𝓝 Q) := by
  have hne : (Ioo b a).Nonempty := nonempty_Ioo.2 hba
  have tp := MonotoneOn.tendsto_nhdsWithin_Ioo_left hne
    (fun s hs t ht hst => mono_p g hs ht hst) ⟨R, by rintro _ ⟨s, hs, rfl⟩; exact (h s hs).1⟩
  have tq := MonotoneOn.tendsto_nhdsWithin_Ioo_left hne
    (fun s hs t ht hst => mono_q g hs ht hst) ⟨R, by rintro _ ⟨s, hs, rfl⟩; exact (h s hs).2⟩
  refine ⟨_, _, ?_, tp, tq⟩
  rw [hD]
  have hne' : (𝓝[<] a).NeBot := inferInstance
  refine Glue.isClosed_E.mem_of_tendsto ((tp.min tq).prodMk_nhds (tp.max tq)) ?_
  filter_upwards [Ioo_mem_nhdsLT hba] with s hs
  have := g.mem s hs
  rwa [hD] at this

end GeoEnergy

open GeoEnergy in
/-- Lemma 8 for Cauchy data, with the bounds as hypotheses. -/
theorem GeoPack.causallyComplete {S : CauchyDev} (hD : S.D = E) {U b0 K c M : ℝ} {Φ k : ℝ → ℝ}
    (hP : S.GeoPack U b0 K c M Φ k) : S.CausallyComplete := by
  intro b a p q p' q' J2 hba g
  have hr0 : ∀ u v, (u, v) ∈ E → 0 ≤ S.r u v := fun u v h => by
    have h' : (u, v) ∈ S.D := by rw [hD]; exact h
    rcases (show u ≤ v from h.2).eq_or_lt with h1 | h1
    · subst h1
      exact (S.r_centre u h').ge
    · exact (S.r_pos u v h' h1).le
  have hE1 : ∀ s ∈ Ioo b a, p s ≤ q s → (p s, q s) ∈ E := fun s hs h => by
    have := g.mem s hs
    rwa [hD, min_eq_left h, max_eq_right h] at this
  have hE2 : ∀ s ∈ Ioo b a, q s ≤ p s → (q s, p s) ∈ E := fun s hs h => by
    have := g.mem s hs
    rwa [hD, min_eq_right h, max_eq_left h] at this
  -- the region `{v < b0}` is bounded
  by_cases hv : ∀ s ∈ Ioo b a, max (p s) (q s) < b0
  · exact endpoint hD hba g (fun s hs => ⟨(le_max_left _ _).trans (hv s hs).le,
      (le_max_right _ _).trans (hv s hs).le⟩)
  push Not at hv
  obtain ⟨s1, hs1, hv1⟩ := hv
  -- bounds after the time `s0` give bounds on the whole interval
  have hall : ∀ s0 ∈ Ioo b a, (∃ R, ∀ s ∈ Ico s0 a, p s ≤ R ∧ q s ≤ R) →
      ∃ P Q : ℝ, (min P Q, max P Q) ∈ S.D ∧ Tendsto p (𝓝[<] a) (𝓝 P) ∧
        Tendsto q (𝓝[<] a) (𝓝 Q) := by
    rintro s0 hs0 ⟨R, hR⟩
    refine endpoint hD hba g (R := R) (fun s hs => ?_)
    rcases le_total s0 s with h | h
    · exact hR s ⟨h, hs.2⟩
    · have h1 := hR s0 ⟨le_rfl, hs0.2⟩
      exact ⟨(mono_p g hs hs0 h).trans h1.1, (mono_q g hs hs0 h).trans h1.2⟩
  by_cases hu : ∃ s ∈ Ioo b a, U < min (p s) (q s)
  · -- the geodesic enters the region `{u > U}` and stays there
    obtain ⟨s2, hs2, hu2⟩ := hu
    obtain ⟨s0, hs0⟩ : ∃ s0, s0 = max s1 s2 := ⟨_, rfl⟩
    have h1 : s1 ≤ s0 := hs0 ▸ le_max_left _ _
    have h2 : s2 ≤ s0 := hs0 ▸ le_max_right _ _
    have hs0' : s0 ∈ Ioo b a := ⟨hs1.1.trans_le h1, by rw [hs0]; exact max_lt hs1.2 hs2.2⟩
    have hm : ∀ s ∈ Ico s0 a, s ∈ Ioo b a := fun s hs => ⟨hs0'.1.trans_le hs.1, hs.2⟩
    have hpU : ∀ s ∈ Ico s0 a, U < p s := fun s hs =>
      (hu2.trans_le (min_le_left _ _)).trans_le (mono_p g hs2 (hm s hs) (h2.trans hs.1))
    have hqU : ∀ s ∈ Ico s0 a, U < q s := fun s hs =>
      (hu2.trans_le (min_le_right _ _)).trans_le (mono_q g hs2 (hm s hs) (h2.trans hs.1))
    have hvb : ∀ s ∈ Ico s0 a, b0 ≤ max (p s) (q s) := fun s hs =>
      hv1.trans (max_le_max (mono_p g hs1 (hm s hs) (h1.trans hs.1))
        (mono_q g hs1 (hm s hs) (h1.trans hs.1)))
    have hgr := fun s hs => growth hD g (W := fun s => Φ (p s) + Φ (q s))
      (W' := fun s => k (p s) * p' s + k (q s) * q' s) hs0'
      (fun s hs => (HasDerivAt.comp s (hP.dPhi (p s) (hpU s hs)) (g.deriv_p s (hm s hs))).add
        (HasDerivAt.comp s (hP.dPhi (q s) (hqU s hs)) (g.deriv_q s (hm s hs))))
      (fun s hs => by
        obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
        have k1 := mul_nonneg (hP.k_nonneg _ (hpU s hs)) f1
        have k2 := mul_nonneg (hP.k_nonneg _ (hqU s hs)) f2
        have hb := hvb s hs
        unfold enD en
        by_cases h : p s ≤ q s
        · have hE := hE1 s (hm s hs) h
          rw [max_eq_right h] at hb
          simp only [glue, h, ite_true]
          exact alg_le (hr0 _ _ hE) (hP.hc.le.trans (hP.lam_ge _ _ hb hE))
            (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f1 f2 (hP.k_nonneg _ (hpU s hs))
            (hP.late _ _ hb hE (hpU s hs)) (by linarith)
        · have h' : q s ≤ p s := (not_le.1 h).le
          have hE := hE2 s (hm s hs) h'
          rw [max_eq_left h'] at hb
          simp only [glue, h, ite_false]
          rw [add_comm (nn S (q s) (p s) * q' s)]
          exact alg_le (hr0 _ _ hE) (hP.hc.le.trans (hP.lam_ge _ _ hb hE))
            (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f2 f1 (hP.k_nonneg _ (hqU s hs))
            (hP.late _ _ hb hE (hqU s hs)) (by linarith))
      (s := s) hs
    have hen0 : ∀ s ∈ Ico s0 a, c * (p' s + q' s) ≤ en S p q p' q' s := fun s hs => by
      obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
      have hb := hvb s hs
      unfold en
      by_cases h : p s ≤ q s
      · have hE := hE1 s (hm s hs) h
        rw [max_eq_right h] at hb
        simp only [glue, h, ite_true]
        have i1 := mul_le_mul_of_nonneg_right (hP.lam_ge _ _ hb hE) f2
        have i2 := mul_le_mul_of_nonneg_right (hP.nu_ge _ _ hb hE (hpU s hs)) f1
        unfold nn
        linarith
      · have h' : q s ≤ p s := (not_le.1 h).le
        have hE := hE2 s (hm s hs) h'
        rw [max_eq_left h'] at hb
        simp only [glue, h, ite_false]
        have i1 := mul_le_mul_of_nonneg_right (hP.lam_ge _ _ hb hE) f1
        have i2 := mul_le_mul_of_nonneg_right (hP.nu_ge _ _ hb hE (hqU s hs)) f2
        unfold nn
        linarith
    obtain ⟨C, hC⟩ : ∃ C, C = en S p q p' q' s0 * Real.exp (4 * M) := ⟨_, rfl⟩
    have hs00 : s0 ∈ Ico s0 a := ⟨le_rfl, hs0'.2⟩
    have hen00 : 0 ≤ en S p q p' q' s0 := by
      obtain ⟨f1, f2, -⟩ := g.future s0 hs0'
      exact (mul_nonneg hP.hc.le (add_nonneg f1 f2)).trans (hen0 s0 hs00)
    have hbd : ∀ s ∈ Ico s0 a, p' s ≤ C / c ∧ q' s ≤ C / c := fun s hs => by
      obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
      have i1 := hgr s hs
      have i2 : en S p q p' q' s0 *
          Real.exp (Φ (p s) + Φ (q s) - (Φ (p s0) + Φ (q s0))) ≤ C := by
        rw [hC]
        refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) hen00
        have j1 := (abs_le.1 (hP.Phi_le _ (hpU s hs))).2
        have j2 := (abs_le.1 (hP.Phi_le _ (hqU s hs))).2
        have j3 := (abs_le.1 (hP.Phi_le _ (hpU s0 hs00))).1
        have j4 := (abs_le.1 (hP.Phi_le _ (hqU s0 hs00))).1
        linarith
      have i3 := hen0 s hs
      have hc := hP.hc
      constructor <;> rw [le_div_iff₀ hc] <;> nlinarith
    have hC0 : 0 ≤ C / c := (g.future s0 hs0').1.trans (hbd s0 hs00).1
    refine hall s0 hs0' ⟨max (p s0) (q s0) + C / c * (a - s0), fun s hs => ⟨?_, ?_⟩⟩
    · exact (le_lin hs hC0 (fun x hx => g.deriv_p x (hm x hx)) (fun x hx => (hbd x hx).1)).trans
        (by linarith [le_max_left (p s0) (q s0)])
    · exact (le_lin hs hC0 (fun x hx => g.deriv_q x (hm x hx)) (fun x hx => (hbd x hx).2)).trans
        (by linarith [le_max_right (p s0) (q s0)])
  · -- the geodesic stays in the strip `{u ≤ U}`; after the time `s1` it does not meet the centre
    push Not at hu
    have hm : ∀ s ∈ Ico s1 a, s ∈ Ioo b a := fun s hs => ⟨hs1.1.trans_le hs.1, hs.2⟩
    have hs11 : s1 ∈ Ico s1 a := ⟨le_rfl, hs1.2⟩
    have hc := hP.hc
    rcases le_total (p s1) (q s1) with h0 | h0
    · -- `u = p`, `v = q`
      rw [max_eq_right h0] at hv1
      have hqb : ∀ s ∈ Ico s1 a, b0 ≤ q s := fun s hs => hv1.trans (mono_q g hs1 (hm s hs) hs.1)
      have hpU : ∀ s ∈ Ico s1 a, p s ≤ U := fun s hs => by
        rcases min_le_iff.1 (hu s (hm s hs)) with h | h
        · exact h
        · exact absurd ((hqb s hs).trans h) (not_le.2 hP.hb)
      have hpq : ∀ s ∈ Ico s1 a, p s ≤ q s := fun s hs =>
        (hpU s hs).trans (hP.hb.le.trans (hqb s hs))
      have hgr := fun s hs => growth hD g (W := fun s => K * p s) (W' := fun s => K * p' s) hs1
        (fun s hs => (g.deriv_p s (hm s hs)).const_mul K)
        (fun s hs => by
          obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
          have h := hpq s hs
          have hE := hE1 s (hm s hs) h
          have hb := hqb s hs
          unfold enD en
          simp only [glue, h, ite_true]
          exact alg_le (hr0 _ _ hE) (hc.le.trans (hP.lam_ge _ _ hb hE))
            (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f1 f2 hP.hK
            (hP.strip _ _ hb hE (hpU s hs)) le_rfl) (s := s) hs
      have hen0 : ∀ s ∈ Ico s1 a, c * q' s ≤ en S p q p' q' s := fun s hs => by
        obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
        have h := hpq s hs
        have hE := hE1 s (hm s hs) h
        have hb := hqb s hs
        unfold en
        simp only [glue, h, ite_true]
        have i1 := mul_le_mul_of_nonneg_right (hP.lam_ge _ _ hb hE) f2
        have i2 := mul_nonneg (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f1
        unfold nn
        linarith
      obtain ⟨C, hC⟩ : ∃ C, C = en S p q p' q' s1 * Real.exp (K * (U - p s1)) := ⟨_, rfl⟩
      have hen00 : 0 ≤ en S p q p' q' s1 :=
        (mul_nonneg hc.le (g.future s1 hs1).2.1).trans (hen0 s1 hs11)
      have hbd : ∀ s ∈ Ico s1 a, q' s ≤ C / c := fun s hs => by
        have i1 := hgr s hs
        have i2 : en S p q p' q' s1 * Real.exp (K * p s - K * p s1) ≤ C := by
          rw [hC]
          refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) hen00
          have := mul_le_mul_of_nonneg_left (hpU s hs) hP.hK
          linarith
        have i3 := hen0 s hs
        rw [le_div_iff₀ hc]
        linarith
      have hC0 : 0 ≤ C / c := (g.future s1 hs1).2.1.trans (hbd s1 hs11)
      refine hall s1 hs1 ⟨max U (q s1 + C / c * (a - s1)), fun s hs => ⟨?_, ?_⟩⟩
      · exact (hpU s hs).trans (le_max_left _ _)
      · exact (le_lin hs hC0 (fun x hx => g.deriv_q x (hm x hx)) hbd).trans (le_max_right _ _)
    · -- `u = q`, `v = p`
      rw [max_eq_left h0] at hv1
      have hqb : ∀ s ∈ Ico s1 a, b0 ≤ p s := fun s hs => hv1.trans (mono_p g hs1 (hm s hs) hs.1)
      have hpU : ∀ s ∈ Ico s1 a, q s ≤ U := fun s hs => by
        rcases min_le_iff.1 (hu s (hm s hs)) with h | h
        · exact absurd ((hqb s hs).trans h) (not_le.2 hP.hb)
        · exact h
      have hpq : ∀ s ∈ Ico s1 a, q s ≤ p s := fun s hs =>
        (hpU s hs).trans (hP.hb.le.trans (hqb s hs))
      have hnpq : ∀ s ∈ Ico s1 a, ¬ p s ≤ q s := fun s hs =>
        not_le.2 ((hpU s hs).trans_lt (hP.hb.trans_le (hqb s hs)))
      have hgr := fun s hs => growth hD g (W := fun s => K * q s) (W' := fun s => K * q' s) hs1
        (fun s hs => (g.deriv_q s (hm s hs)).const_mul K)
        (fun s hs => by
          obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
          have h := hnpq s hs
          have hE := hE2 s (hm s hs) (hpq s hs)
          have hb := hqb s hs
          unfold enD en
          simp only [glue, h, ite_false]
          rw [add_comm (nn S (q s) (p s) * q' s)]
          exact alg_le (hr0 _ _ hE) (hc.le.trans (hP.lam_ge _ _ hb hE))
            (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f2 f1 hP.hK
            (hP.strip _ _ hb hE (hpU s hs)) le_rfl) (s := s) hs
      have hen0 : ∀ s ∈ Ico s1 a, c * p' s ≤ en S p q p' q' s := fun s hs => by
        obtain ⟨f1, f2, -⟩ := g.future s (hm s hs)
        have h := hnpq s hs
        have hE := hE2 s (hm s hs) (hpq s hs)
        have hb := hqb s hs
        unfold en
        simp only [glue, h, ite_false]
        have i1 := mul_le_mul_of_nonneg_right (hP.lam_ge _ _ hb hE) f1
        have i2 := mul_nonneg (neg_pos.2 (hP.nu_neg _ _ hb hE)).le f2
        unfold nn
        linarith
      obtain ⟨C, hC⟩ : ∃ C, C = en S p q p' q' s1 * Real.exp (K * (U - q s1)) := ⟨_, rfl⟩
      have hen00 : 0 ≤ en S p q p' q' s1 :=
        (mul_nonneg hc.le (g.future s1 hs1).1).trans (hen0 s1 hs11)
      have hbd : ∀ s ∈ Ico s1 a, p' s ≤ C / c := fun s hs => by
        have i1 := hgr s hs
        have i2 : en S p q p' q' s1 * Real.exp (K * q s - K * q s1) ≤ C := by
          rw [hC]
          refine mul_le_mul_of_nonneg_left (Real.exp_le_exp.2 ?_) hen00
          have := mul_le_mul_of_nonneg_left (hpU s hs) hP.hK
          linarith
        have i3 := hen0 s hs
        rw [le_div_iff₀ hc]
        linarith
      have hC0 : 0 ≤ C / c := (g.future s1 hs1).1.trans (hbd s1 hs11)
      refine hall s1 hs1 ⟨max U (p s1 + C / c * (a - s1)), fun s hs => ⟨?_, ?_⟩⟩
      · exact (le_lin hs hC0 (fun x hx => g.deriv_p x (hm x hx)) hbd).trans (le_max_right _ _)
      · exact (hpU s hs).trans (le_max_left _ _)

end CauchyDev

end ScalarCollapse
