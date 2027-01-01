import ScalarCollapse.CauchyCrit

/-!
# Auxiliary facts about developments of Cauchy data that need not be complete
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- The past of `(u0, v0)` in `E`. -/
def pastE (u0 v0 : ℝ) : Set (ℝ × ℝ) := {p | p ∈ E ∧ p.1 ≤ u0 ∧ p.2 ≤ v0}

theorem isClosed_E : IsClosed E :=
  (isClosed_le continuous_const (continuous_fst.add continuous_snd)).inter
    (isClosed_le continuous_fst continuous_snd)

theorem isClosed_pastE (u0 v0 : ℝ) : IsClosed (pastE u0 v0) :=
  isClosed_E.inter ((isClosed_le continuous_fst continuous_const).inter
    (isClosed_le continuous_snd continuous_const))

theorem isCompact_pastE (u0 v0 : ℝ) : IsCompact (pastE u0 v0) := by
  refine (isCompact_Icc (a := ((-v0, -u0) : ℝ × ℝ)) (b := (u0, v0))).of_isClosed_subset
    (isClosed_pastE u0 v0) (fun p hp => ?_)
  have h1 : 0 ≤ p.1 + p.2 := hp.1.1
  have h2 := hp.2.1
  have h3 := hp.2.2
  exact ⟨⟨by show -v0 ≤ p.1; linarith, by show -u0 ≤ p.2; linarith⟩, ⟨h2, h3⟩⟩

/-- A first point of `E` outside a relatively open set. -/
theorem exists_first {A : Set (ℝ × ℝ)} (hA : ∀ p ∈ A, p ∈ E → ∀ᶠ q in 𝓝[E] p, q ∈ A)
    {u0 v0 : ℝ} (h0 : (u0, v0) ∈ E) (h : (u0, v0) ∉ A) :
    ∃ u1 v1, (u1, v1) ∈ E ∧ u1 ≤ u0 ∧ v1 ≤ v0 ∧ (u1, v1) ∉ A ∧
      ∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ v1 → (u, v) ≠ (u1, v1) → (u, v) ∈ A := by
  obtain ⟨K, hK⟩ : ∃ K : Set (ℝ × ℝ), K = {p | p ∈ E ∧ p.1 ≤ u0 ∧ p.2 ≤ v0 ∧ p ∉ A} := ⟨_, rfl⟩
  have hKc : IsClosed K := by
    rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
    intro p hp
    by_cases hpA : p ∈ A ∧ p ∈ E
    · have h1 := mem_nhdsWithin_iff_eventually.1 (hA p hpA.1 hpA.2)
      filter_upwards [h1] with q hq hqK
      rw [hK] at hqK
      exact hqK.2.2.2 (hq hqK.1)
    · by_cases hpE : p ∈ (pastE u0 v0)
      · exact absurd (by rw [hK]; exact ⟨hpE.1, hpE.2.1, hpE.2.2, fun h => hpA ⟨h, hpE.1⟩⟩) hp
      · filter_upwards [(isClosed_pastE u0 v0).isOpen_compl.mem_nhds hpE] with q hq hqK
        rw [hK] at hqK
        exact hq ⟨hqK.1, hqK.2.1, hqK.2.2.1⟩
  have hKk : IsCompact K := (isCompact_pastE u0 v0).of_isClosed_subset hKc (fun p hp => by
    rw [hK] at hp
    exact ⟨hp.1, hp.2.1, hp.2.2.1⟩)
  have hne : K.Nonempty := ⟨(u0, v0), by rw [hK]; exact ⟨h0, le_rfl, le_rfl, h⟩⟩
  obtain ⟨p, hp, hmin⟩ := hKk.exists_isMinOn hne
    (continuous_fst.add continuous_snd : Continuous fun p : ℝ × ℝ => p.1 + p.2).continuousOn
  have hp' := hp
  rw [hK] at hp'
  refine ⟨p.1, p.2, hp'.1, hp'.2.1, hp'.2.2.1, hp'.2.2.2, fun u v huv hu hv hne => ?_⟩
  by_contra hA'
  have h1 : ((u, v) : ℝ × ℝ) ∈ K := by
    rw [hK]
    exact ⟨huv, hu.trans hp'.2.1, hv.trans hp'.2.2.1, hA'⟩
  have h2 : p.1 + p.2 ≤ u + v := hmin h1
  exact hne (by rw [show u = p.1 by linarith, show v = p.2 by linarith])

/-- The derivative along `Σ` of a function that is `C¹` on a relatively open set `D ⊆ E`. -/
theorem C1E.along' {D : Set (ℝ × ℝ)} (hD : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    {F Fu Fv : ℝ → ℝ → ℝ} (hF : C1E D F Fu Fv) {s : ℝ} (hs : 0 < s) (hsD : (-s, s) ∈ D) :
    HasDerivAt (fun t => F (-t) t) (Fv (-s) s - Fu (-s) s) s := by
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  -- a neighbourhood on which `Fu`, `Fv` are close to their values at `(-s, s)`
  obtain ⟨δ1, hδ1, h1⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_u _ hsD) (ε / 2) (by linarith)
  obtain ⟨δ2, hδ2, h2⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_v _ hsD) (ε / 2) (by linarith)
  obtain ⟨δ3, hδ3, h3⟩ := Metric.eventually_nhds_iff.1
    (mem_nhdsWithin_iff_eventually.1 (hD _ hsD))
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = min (min δ1 δ2) (min s δ3) := ⟨_, rfl⟩
  have hδ0 : 0 < δ := by rw [hδ]; exact lt_min (lt_min hδ1 hδ2) (lt_min hs hδ3)
  have hd1 : δ ≤ δ1 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_left _ _)
  have hd2 : δ ≤ δ2 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_right _ _)
  have hd3 : δ ≤ s := by rw [hδ]; exact (min_le_right _ _).trans (min_le_left _ _)
  have hd4 : δ ≤ δ3 := by rw [hδ]; exact (min_le_right _ _).trans (min_le_right _ _)
  have hdist : ∀ x y, |x - -s| < δ → |y - s| < δ → dist ((x, y) : ℝ × ℝ) (-s, s) < δ := by
    intro x y hx hy
    rw [Prod.dist_eq]
    exact max_lt (by rwa [Real.dist_eq]) (by rwa [Real.dist_eq])
  -- a step in `v` at `u = -p`, and a step in `u` at `v = q`
  have key : ∀ p q, 0 < p → p ≤ q → |p - s| < δ → |q - s| < δ →
      |F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p)| ≤ ε * (q - p) := by
    intro p q hp hpq hpδ hqδ
    have hpp := abs_lt.1 hpδ
    have hqq := abs_lt.1 hqδ
    have m1 : ∀ y, p ≤ y → y ≤ q → ((-p, y) : ℝ × ℝ) ∈ D := fun y hy hy' =>
      h3 ((hdist _ _ (by rw [abs_lt]; constructor <;> linarith)
        (by rw [abs_lt]; constructor <;> linarith)).trans_le hd4)
      ⟨by show 0 ≤ -p + y; linarith, by show -p ≤ y; linarith⟩
    have m2 : ∀ x, -q ≤ x → x ≤ -p → ((x, q) : ℝ × ℝ) ∈ D := fun x hx hx' =>
      h3 ((hdist _ _ (by rw [abs_lt]; constructor <;> linarith)
        (by rw [abs_lt]; constructor <;> linarith)).trans_le hd4)
      ⟨by show 0 ≤ x + q; linarith, by show x ≤ q; linarith⟩
    have c1 : ContinuousOn (fun y => F (-p) y) (Icc p q) :=
      hF.cont.comp (f := fun y : ℝ => ((-p, y) : ℝ × ℝ))
        (continuous_const.prodMk continuous_id).continuousOn (fun y hy => m1 y hy.1 hy.2)
    have c2 : ContinuousOn (fun x => F x q) (Icc (-q) (-p)) :=
      hF.cont.comp (f := fun x : ℝ => ((x, q) : ℝ × ℝ))
        (continuous_id.prodMk continuous_const).continuousOn (fun x hx => m2 x hx.1 hx.2)
    have e1 : |F (-p) q - F (-p) p - Fv (-s) s * (q - p)| ≤ ε / 2 * (q - p) := by
      refine step_bound hpq c1 (fun y hy => hF.deriv_v (-p) y (m1 y hy.1.le hy.2.le) (by linarith [hy.1])
        (by linarith [hy.1])) (fun y hy => ?_)
      have h3 := h2 (x := (-p, y)) (m1 y hy.1.le hy.2.le) ((hdist _ _
        (by rw [abs_lt]; constructor <;> linarith)
        (by rw [abs_lt]; constructor <;> linarith [hy.1, hy.2])).trans_le hd2)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e2 : |F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)| ≤ ε / 2 * (-p - -q) := by
      refine step_bound (F := fun x => F x q) (F' := fun x => Fu x q) (by linarith) c2
        (fun x hx => hF.deriv_u x q (m2 x hx.1.le hx.2.le) (by linarith [hx.1])
        (by linarith [hx.2])) (fun x hx => ?_)
      have h3 := h1 (x := (x, q)) (m2 x hx.1.le hx.2.le) ((hdist _ _
        (by rw [abs_lt]; constructor <;> linarith [hx.1, hx.2])
        (by rw [abs_lt]; constructor <;> linarith)).trans_le hd1)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e3 : F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p) =
        (F (-p) q - F (-p) p - Fv (-s) s * (q - p)) -
        (F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)) := by ring
    rw [e3]
    refine (abs_sub _ _).trans ?_
    linarith
  filter_upwards [Metric.ball_mem_nhds s hδ0] with t ht
  rw [Metric.mem_ball, Real.dist_eq] at ht
  have ht' := abs_lt.1 ht
  have hss : |s - s| < δ := by rw [sub_self, abs_zero]; exact hδ0
  simp only [Real.norm_eq_abs, smul_eq_mul]
  rcases le_total s t with h | h
  · have := key s t hs h hss ht
    rw [abs_of_nonneg (by linarith : 0 ≤ t - s)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        F (-t) t - F (-s) s - (Fv (-s) s - Fu (-s) s) * (t - s) := by ring
    rw [e]
    exact this
  · have := key t s (by linarith) h ht hss
    rw [abs_of_nonpos (by linarith : t - s ≤ 0)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        -(F (-s) s - F (-t) t - (Fv (-s) s - Fu (-s) s) * (s - t)) := by ring
    rw [e, abs_neg]
    have e' : ε * -(t - s) = ε * (s - t) := by ring
    rw [e']
    exact this

namespace CauchyDev

/-- The past of `(u0, v0)` in `E` is contained in the domain, and `∂_v r > 0` there. -/
def Good (S : CauchyDev) (u0 v0 : ℝ) : Prop :=
  ∀ u v, (u, v) ∈ E → u ≤ u0 → v ≤ v0 → (u, v) ∈ S.D ∧ 0 < S.lam u v

/-- `D ∩ {∂_v r > 0}` is relatively open in `E`. -/
theorem lamPos_open (S : CauchyDev) : ∀ p ∈ S.D ∩ {p | 0 < S.lam p.1 p.2},
    ∀ᶠ q in 𝓝[E] p, q ∈ S.D ∩ {p | 0 < S.lam p.1 p.2} := by
  rintro p ⟨hp, hl⟩
  have h1 := mem_nhdsWithin_iff_eventually.1 (S.D_open p hp)
  have h2 := mem_nhdsWithin_iff_eventually.1
    ((S.lam_C1.cont p hp).preimage_mem_nhdsWithin (Ioi_mem_nhds (show (0 : ℝ) < S.lam p.1 p.2 from hl)))
  refine mem_nhdsWithin_iff_eventually.2 ?_
  filter_upwards [h1, h2] with q hq1 hq2 hqE
  exact ⟨hq1 hqE, hq2 (hq1 hqE)⟩

/-- With a point, slightly later points are good. -/
theorem Good.exists_later {S : CauchyDev} {u0 v0 : ℝ} (hu0 : 0 ≤ u0) (huv0 : u0 ≤ v0)
    (h : S.Good u0 v0) : ∃ δ : ℝ, 0 < δ ∧ S.Good (u0 + δ) (v0 + δ) := by
  obtain ⟨A, hA⟩ : ∃ A : Set (ℝ × ℝ), A = S.D ∩ {p | 0 < S.lam p.1 p.2} := ⟨_, rfl⟩
  have hsub : pastE u0 v0 ⊆ interior {q | q ∈ E → q ∈ A} := by
    intro p hp
    rw [mem_interior_iff_mem_nhds, hA]
    have h1 := h p.1 p.2 hp.1 hp.2.1 hp.2.2
    exact mem_nhdsWithin_iff_eventually.1 (S.lamPos_open p ⟨h1.1, h1.2⟩)
  obtain ⟨δ, hδ, hδU⟩ := (isCompact_pastE u0 v0).exists_thickening_subset_open isOpen_interior hsub
  refine ⟨δ / 2, by linarith, fun u v huv hu hv => ?_⟩
  have e1 : 0 ≤ u + v := huv.1
  have e2 : u ≤ v := huv.2
  have hmem : ((u, v) : ℝ × ℝ) ∈ Metric.thickening δ (pastE u0 v0) := by
    rw [Metric.mem_thickening_iff]
    rcases le_total v v0 with hv0 | hv0
    · rcases le_total u u0 with hu0 | hu0
      · exact ⟨(u, v), ⟨huv, hu0, hv0⟩, by rw [dist_self]; exact hδ⟩
      · refine ⟨(u0, v), ⟨⟨by show 0 ≤ u0 + v; linarith, by show u0 ≤ v; linarith⟩, le_rfl, hv0⟩, ?_⟩
        rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
        refine max_lt ?_ ?_ <;> rw [abs_lt] <;> constructor <;> simp only <;> linarith
    · rcases le_total u u0 with hu0 | hu0
      · rcases le_total (-v0) u with hu1 | hu1
        · refine ⟨(u, v0), ⟨⟨by show 0 ≤ u + v0; linarith, by show u ≤ v0; linarith⟩, hu0, le_rfl⟩, ?_⟩
          rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
          refine max_lt ?_ ?_ <;> rw [abs_lt] <;> constructor <;> simp only <;> linarith
        · refine ⟨(-v0, v0), ⟨⟨by show 0 ≤ -v0 + v0; linarith, by show -v0 ≤ v0; linarith⟩,
            by show -v0 ≤ u0; linarith, le_rfl⟩, ?_⟩
          rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
          refine max_lt ?_ ?_ <;> rw [abs_lt] <;> constructor <;> simp only <;> linarith
      · refine ⟨(u0, v0), ⟨⟨by show 0 ≤ u0 + v0; linarith, huv0⟩, le_rfl, le_rfl⟩, ?_⟩
        rw [Prod.dist_eq, Real.dist_eq, Real.dist_eq]
        refine max_lt ?_ ?_ <;> rw [abs_lt] <;> constructor <;> simp only <;> linarith
  have h2 := interior_subset (hδU hmem) huv
  rw [hA] at h2
  exact ⟨h2.1, h2.2⟩

/-- `∂_u r < 0` off the centre where `u ≥ 0`, without an assumption about `∂_v r`. -/
theorem nu_neg_off (S : CauchyDev) {u v : ℝ} (h : (u, v) ∈ S.D) (hu : 0 ≤ u) (huv : u < v) :
    S.nu u v < 0 := by
  have hc : (u, u) ∈ S.D := S.mem_v (v0 := u) h (by linarith) le_rfl ⟨le_rfl, huv.le⟩
  have h1 := lt_of_deriv_pos (F := fun y => -(S.r u y * S.nu u y)) (F' := fun y => -(-S.Om u y / 4))
    huv ((S.cont_line_v S.r_C1.cont h (by linarith) le_rfl).mul
      (S.cont_line_v S.nu_C1.cont h (by linarith) le_rfl)).neg
    (fun y hy => (S.rnu_v (S.mem_v h (by linarith) le_rfl ⟨hy.1.le, hy.2.le⟩)
      (by linarith [hy.1]) hy.1).neg)
    (fun y hy => by
      have := S.Om_pos u y (S.mem_v (v0 := u) h (by linarith) le_rfl ⟨hy.1.le, hy.2.le⟩)
      linarith)
  have h2 := S.r_centre u hc
  have h3 := S.r_pos u v h huv
  simp only [h2, zero_mul, neg_zero] at h1
  by_contra h4
  push Not at h4
  have := mul_nonneg h3.le h4
  linarith

/-- `∂_u r < 0` where `u ≥ 0`, on the centre, too, if `∂_v r > 0` there. -/
theorem nu_neg_lam (S : CauchyDev) {u v : ℝ} (h : (u, v) ∈ S.D) (hu : 0 ≤ u)
    (hl : 0 < S.lam u v) : S.nu u v < 0 := by
  have huv : u ≤ v := (S.D_sub h).2
  rcases huv.eq_or_lt with h' | h'
  · subst h'
    have h1 := S.lam_mul_nu_centre h
    have h3 := S.Om_pos u u h
    by_contra h4
    push Not at h4
    have := mul_nonneg hl.le h4
    linarith
  · exact S.nu_neg_off h hu h'

/-- What is known on `Σ` for `s ≥ s0`, with constants that will not depend on the solution. -/
structure SigmaB (S : CauchyDev) (ω K s0 : ℝ) : Prop where
  lam_ge : ∀ s, s0 ≤ s → 1 / K ≤ S.lam (-s) s
  lam_le : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K
  nu_ge : ∀ s, s0 ≤ s → 1 / K ≤ -S.nu (-s) s
  nu_le : ∀ s, s0 ≤ s → -S.nu (-s) s ≤ K
  m_le : ∀ s, s0 ≤ s → S.m (-s) s ≤ K
  kappa_le : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K * (1 - 2 * S.m (-s) s / S.r (-s) s)
  phi_le : ∀ s, s0 ≤ s → |S.φ (-s) s| ≤ K * s ^ (-ω)
  al_le : ∀ s, s0 ≤ s → |S.al (-s) s| ≤ K * s ^ (-ω)
  be_le : ∀ s, s0 ≤ s → |S.be (-s) s| ≤ K * s ^ (-ω)
  da_le : ∀ s, s0 ≤ s → |S.da (-s) s| ≤ K * s ^ (-(1 + ω))
  r_ge : ∀ s, s0 ≤ s → 2 / K * (s - s0) ≤ S.r (-s) s
  r_le : ∀ s, s0 ≤ s → S.r (-s) s ≤ K * s

end CauchyDev

end ScalarCollapse
