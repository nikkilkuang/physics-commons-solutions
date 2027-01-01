import ScalarCollapse.Trapped

/-!
# Maximal developments with trapped spheres allowed

Let `S` be the maximal `Development` of some data (`Development.IsMaximalOf`: maximal among the
solutions without trapped or marginally trapped spheres), and `M` the maximal development in the usual
sense, with trapped spheres allowed (`DevOm.IsMaximalOf`). Then `S` is the part `{∂_v r > 0}` of `M`;
one is complete iff the other is, and then they are equal; and if `S` is a naked singularity, then `M`
is the same solution. So Theorem B and Corollary C hold for `M`.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

/-- `M` is a development of the data `∂_v (r φ) = ψ` on the initial cone, on which `∂_v r = 1/2`.
Trapped spheres are allowed. -/
structure DevOm.HasData (M : DevOm) (ψ : ℝ → ℝ) : Prop where
  norm : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2
  data : ∀ v, 1 ≤ v → M.P 1 v = ψ v

/-- `M` is a maximal development of the data `ψ`, trapped spheres allowed: it contains every other
development of these data. -/
structure DevOm.IsMaximalOf (M : DevOm) (ψ : ℝ → ℝ) : Prop extends DevOm.HasData M ψ where
  maximal : ∀ M' : DevOm, DevOm.HasData M' ψ → M'.D ⊆ M.D

/-- The development is a naked singularity with the last cone `u = us`: it exists exactly for
`1 ≤ u < us`; it contains no trapped or marginally trapped spheres (this is not assumed in `DevOm`);
even `1 - 2m/r ≥ g_*`; every cone reaches infinity; null infinity is incomplete (the integrals
`∫ γ du`, `γ = Ω²/(4 ∂_v r)`, are bounded; `2 γ du` is the differential of the Bondi time at
infinity); the curvature `2m/r³` is unbounded near the end `(us, us)` of the centre. -/
structure DevOm.NakedSingularity (M : DevOm) (us : ℝ) : Prop where
  one_lt : 1 < us
  domain : M.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2}
  no_trapped : ∀ u v, (u, v) ∈ M.D → 0 < M.lam u v ∧ M.nu u v < 0
  gap : ∀ u v, (u, v) ∈ M.D → u < v → gStar ≤ 1 - 2 * M.mass u v / M.r u v
  r_infty : ∀ u, 1 ≤ u → u < us → Tendsto (fun v => M.r u v) atTop atTop
  bondi : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, M.Om2 x v / (4 * M.lam x v) ≤ T
  curvature : ∀ C ε : ℝ, 0 < ε →
    ∃ u v, (u, v) ∈ M.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧ C < 2 * M.mass u v / M.r u v ^ 3

namespace Trapped

variable {M : DevOm} {S : Development} {ψ : ℝ → ℝ} {d : Data}

lemma _root_.ScalarCollapse.DevOm.HasData.cone (h : DevOm.HasData M ψ) : ∀ v, 1 ≤ v → 0 < M.lam 1 v := fun v hv => by
  rw [h.norm v hv]; norm_num

lemma hasData_toDevOm (hn : S.Normalised) (hP : ∀ v, 1 ≤ v → S.P 1 v = ψ v) : DevOm.HasData (toDevOm S) ψ :=
  ⟨hn, hP⟩

/-- the points of `M` with `∂_v r > 0` belong to `S` -/
lemma reg_sub (h : DevOm.HasData M ψ) (H : S.IsMaximalOf ψ) {p : ℝ × ℝ} (hp : p ∈ M.D)
    (hl : 0 < M.lam p.1 p.2) : p ∈ S.D :=
  H.maximal (regularPart M h.cone) h.norm h.data ⟨hp, hl⟩

/-- completeness of any development, trapped spheres allowed, implies completeness of `S` -/
theorem complete_of_true (h : DevOm.HasData M ψ) (H : S.IsMaximalOf ψ) (hc : M.IngoingComplete) :
    S.IngoingComplete := by
  rw [S.ingoingComplete_iff]
  refine Subset.antisymm S.D_sub (fun p hp => ?_)
  have hD := DevOm.D_eq hc
  have h1 : (p.2, p.2) ∈ M.D := by rw [hD]; exact ⟨hp.1.trans hp.2, le_rfl⟩
  have h2 : p ∈ M.D := by rw [hD]; exact hp
  exact reg_sub h H h2 (DevOm.lam_pos_of_centre h1 h2)

/-- **`S` is complete iff the maximal development with trapped spheres allowed is complete** (in the sense
of `IngoingComplete`) -/
theorem complete_iff_true (h : DevOm.IsMaximalOf M ψ) (H : S.IsMaximalOf ψ) :
    M.IngoingComplete ↔ S.IngoingComplete := by
  refine ⟨complete_of_true h.toHasData H, fun hc v hv hn => absurd ?_ hn⟩
  have h1 : S.D = Q := (S.ingoingComplete_iff).1 hc
  have h2 : S.D ⊆ M.D := h.maximal (toDevOm S) (hasData_toDevOm H.normalised H.data)
  exact h2 (by rw [h1]; exact ⟨hv, le_rfl⟩)

/-- **if `S` is a naked singularity, then every development, trapped spheres allowed, is contained in
it** -/
theorem naked_contains (h : DevOm.HasData M ψ) (H : S.IsMaximalOf ψ) {us : ℝ} (hN : S.NakedSingularity us) :
    M.D ⊆ S.D := by
  intro p hp
  have hq := M.D_sub hp
  rw [hN.domain]
  refine ⟨hq.1, ?_, hq.2⟩
  by_contra hcon
  have hcon : us ≤ p.1 := not_lt.1 hcon
  have h1 : (us, us) ∈ M.D := M.D_past p.1 p.2 us us hp hN.one_lt.le hcon le_rfl (hcon.trans hq.2)
  have h2 : (us, us) ∈ S.D := reg_sub h H h1 (DevOm.lam_pos_of_centre h1 h1)
  rw [hN.domain] at h2
  exact lt_irrefl _ h2.2.1

/-- on `S.D ∩ M.D` the sign of `∂_v r` is positive and the solutions agree -/
theorem agree (h : DevOm.HasData M d.ψ) (H : S.IsMaximalOf d.ψ) {u v : ℝ} (hS : (u, v) ∈ S.D)
    (hM : (u, v) ∈ M.D) : 0 < M.lam u v ∧ M.r u v = S.r u v ∧ M.mass u v = S.m u v ∧
      M.lam u v = S.lam u v ∧ M.nu u v = S.nu u v ∧ (u < v → M.φ u v = S.φ u v) := by
  have hpos : 0 < M.lam u v := by
    by_contra hcon
    have hu : 1 ≤ u := (S.D_sub hS).1
    have hcM : ContinuousOn (fun x => M.lam x v) (Icc 1 u) := DevOm.ray M.lam_C1.cont hM
    have hcS : ContinuousOn (fun x => S.lam x v) (Icc 1 u) := DevOm.ray (S := toDevOm S) S.lam_C1.cont hS
    have hA : IsCompact (Icc 1 u ∩ (fun x => M.lam x v) ⁻¹' Iic 0) :=
      isCompact_Icc.of_isClosed_subset (hcM.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Iic)
        inter_subset_left
    obtain ⟨x0, ⟨hx0, hx0'⟩, hleast⟩ := hA.exists_isLeast ⟨u, ⟨hu, le_rfl⟩, not_lt.1 hcon⟩
    have hx0' : M.lam x0 v ≤ 0 := hx0'
    have h1 : 1 < x0 := by
      rcases hx0.1.eq_or_lt with e | e
      · rw [← e] at hx0'
        have := h.cone v (hu.trans (S.D_sub hS).2); linarith
      · exact e
    have hDM : ∀ x ∈ Icc 1 u, (x, v) ∈ M.D := fun x hx =>
      M.D_past u v x v hM hx.1 hx.2 (hx.2.trans (S.D_sub hS).2) le_rfl
    have hDS : ∀ x ∈ Icc 1 u, (x, v) ∈ S.D := fun x hx =>
      S.D_past u v x v hS hx.1 hx.2 (hx.2.trans (S.D_sub hS).2) le_rfl
    have heq : ∀ x ∈ Ico 1 x0, M.lam x v = S.lam x v := by
      intro x hx
      have hxI : x ∈ Icc 1 u := ⟨hx.1, hx.2.le.trans hx0.2⟩
      have hp : 0 < M.lam x v := by
        by_contra hc
        exact absurd (hleast ⟨hxI, not_lt.1 hc⟩) (not_le.2 hx.2)
      exact (all_fields d (S := regularPart M h.cone) h.norm h.data H.normalised H.data
        ⟨hDM x hxI, hp⟩ (hDS x hxI)).2.2.1
    have hne : (𝓝[Ico 1 x0] x0).NeBot := by
      rw [← mem_closure_iff_nhdsWithin_neBot, closure_Ico h1.ne]; exact ⟨h1.le, le_rfl⟩
    have hsub : Ico 1 x0 ⊆ Icc 1 u := fun x hx => ⟨hx.1, hx.2.le.trans hx0.2⟩
    have t1 : Tendsto (fun x => M.lam x v) (𝓝[Ico 1 x0] x0) (𝓝 (M.lam x0 v)) :=
      ((hcM x0 hx0).mono hsub).tendsto
    have t2 : Tendsto (fun x => S.lam x v) (𝓝[Ico 1 x0] x0) (𝓝 (S.lam x0 v)) :=
      ((hcS x0 hx0).mono hsub).tendsto
    have t3 := tendsto_nhds_unique (t1.congr' (by
      filter_upwards [self_mem_nhdsWithin] with x hx using heq x hx)) t2
    have := S.lam_pos x0 v (hDS x0 hx0)
    linarith
  obtain ⟨b1, b2, b3, b4, -, -, -, -, -, -, -, -, -, -, b5⟩ :=
    all_fields d (S := regularPart M h.cone) h.norm h.data H.normalised H.data ⟨hM, hpos⟩ hS
  exact ⟨hpos, b1, b2, b3, b4, b5⟩

/-- **`S` is exactly the part `{∂_v r > 0}` of the maximal development with trapped spheres allowed** -/
theorem regular_eq (h : DevOm.IsMaximalOf M d.ψ) (H : S.IsMaximalOf d.ψ) :
    S.D = {p | p ∈ M.D ∧ 0 < M.lam p.1 p.2} := by
  have h2 : S.D ⊆ M.D := h.maximal (toDevOm S) (hasData_toDevOm H.normalised H.data)
  ext p
  constructor
  · intro hp
    exact ⟨h2 hp, (agree h.toHasData H (u := p.1) (v := p.2) hp (h2 hp)).1⟩
  · intro hp
    exact reg_sub h.toHasData H hp.1 hp.2

/-- if `S` is a naked singularity, then the maximal development with trapped spheres allowed is the same solution -/
theorem naked_true (h : DevOm.IsMaximalOf M d.ψ) (H : S.IsMaximalOf d.ψ) {us : ℝ} (hN : S.NakedSingularity us) :
    M.D = S.D ∧ DevOm.NakedSingularity M us := by
  have hD : M.D = S.D := Subset.antisymm (naked_contains h.toHasData H hN)
    (h.maximal (toDevOm S) (hasData_toDevOm H.normalised H.data))
  have hA : ∀ {u v : ℝ}, (u, v) ∈ M.D → 0 < M.lam u v ∧ M.r u v = S.r u v ∧ M.mass u v = S.m u v ∧
      M.lam u v = S.lam u v ∧ M.nu u v = S.nu u v ∧ (u < v → M.φ u v = S.φ u v) :=
    fun {u v} hp => agree h.toHasData H (hD ▸ hp) hp
  have hmem : ∀ {u v : ℝ}, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ M.D := fun a b c => by
    rw [hD, hN.domain]; exact ⟨a, b, c⟩
  refine ⟨hD, hN.one_lt, hD.trans hN.domain, fun u v hp => ⟨(hA hp).1, DevOm.nu_neg hp⟩,
    fun u v hp huv => ?_, fun u hu hus => ?_, ?_, fun C ε hε => ?_⟩
  · obtain ⟨-, a1, a2, -⟩ := hA hp
    rw [a1, a2]; exact hN.gap u v (hD ▸ hp) huv
  · refine (hN.r_infty u hu hus).congr' ?_
    filter_upwards [eventually_ge_atTop u] with v hv using ((hA (hmem hu hus hv)).2.1).symm
  · obtain ⟨T, hT⟩ := hN.bondi
    refine ⟨T, fun u v hu hus huv => ?_⟩
    refine le_trans (le_of_eq (intervalIntegral.integral_congr (fun x hx => ?_))) (hT u v hu hus huv)
    rw [uIcc_of_le hu] at hx
    have hx' : x < v := hx.2.trans_lt huv
    have hp : (x, v) ∈ M.D := hmem hx.1 (hx.2.trans_lt hus) hx'.le
    obtain ⟨a0, a1, a2, a3, a4, -⟩ := hA hp
    have e1 := DevOm.f_eq hp hx'
    have hO := M.Om2_pos x v hp
    have hn := DevOm.nu_neg hp
    change M.Om2 x v / (4 * M.lam x v) = S.gamma x v
    unfold Development.gamma
    rw [← a4, ← a2, ← a1, e1]
    have hn' := hn.ne
    field_simp
  · obtain ⟨u, v, c1, c2, c3, c4, c5⟩ := hN.curvature C ε hε
    have hp : (u, v) ∈ M.D := hD ▸ c1
    obtain ⟨-, a1, a2, -⟩ := hA hp
    exact ⟨u, v, hp, c2, c3, c4, by rw [a1, a2]; exact c5⟩

/-- **Theorem B for characteristic data, trapped spheres allowed** in all developments. (A version without
the assumption that maximal developments exist: `critical_data_naked_singularity` in `TrappedMain.lean`.) -/
theorem _root_.ScalarCollapse.DevOm.critical_naked_singularity (d : ℝ → Data) (M : ℝ → DevOm) (hM : ∀ t ∈ Icc (0 : ℝ) 1, DevOm.IsMaximalOf (M t) (d t).ψ)
    (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |(d t).dψ v - (d t0).dψ v| ≤ ε)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : (M 0).IngoingComplete) (h1 : ¬ (M 1).IngoingComplete) :
    ∃ us, DevOm.NakedSingularity (M (sSup {t ∈ Icc (0 : ℝ) 1 | (M t).IngoingComplete})) us := by
  choose S hS using fun t => exists_maximal_development (d t)
  have m0 : (0 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨le_rfl, zero_le_one⟩
  have m1 : (1 : ℝ) ∈ Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  have hiff : ∀ t ∈ Icc (0 : ℝ) 1, ((M t).IngoingComplete ↔ (S t).IngoingComplete) :=
    fun t ht => complete_iff_true (hM t ht) (hS t)
  have hset : {t | t ∈ Icc (0 : ℝ) 1 ∧ (M t).IngoingComplete} =
      {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).IngoingComplete} := by
    ext t; exact and_congr_right (hiff t)
  obtain ⟨us, h⟩ := critical_naked_singularity_of_data d S (fun t _ => hS t) hc hω hA
    ((hiff 0 m0).1 h0) (fun h => h1 ((hiff 1 m1).2 h))
  rw [hset]
  have hmem : sSup {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).IngoingComplete} ∈ Icc (0 : ℝ) 1 := by
    have h2 : (0 : ℝ) ∈ {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).IngoingComplete} := ⟨m0, (hiff 0 m0).1 h0⟩
    exact ⟨le_csSup ⟨1, fun t ht => ht.1.2⟩ h2, csSup_le ⟨0, h2⟩ (fun t ht => ht.1.2)⟩
  exact ⟨us, (naked_true (hM _ hmem) (hS _) h).2⟩

/-- **Corollary C for characteristic data, trapped spheres allowed** -/
theorem _root_.ScalarCollapse.DevOm.exists_naked_singularity (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    (hne : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0) :
    ∃ c : ℝ, 0 < c ∧ (∃ M : DevOm, DevOm.IsMaximalOf M (fun v => c * d.ψ v)) ∧
      ∀ M : DevOm, DevOm.IsMaximalOf M (fun v => c * d.ψ v) → ∃ us, DevOm.NakedSingularity M us := by
  obtain ⟨c, hc, h⟩ := _root_.ScalarCollapse.exists_naked_singularity d hω hA hne
  obtain ⟨S, hS⟩ := exists_maximal_development (d.scale c)
  obtain ⟨us, hN⟩ := h S hS
  refine ⟨c, hc, ⟨toDevOm S, ⟨hS.normalised, hS.data⟩, fun M' h' => naked_contains h' hS hN⟩,
    fun M hM => ⟨us, (naked_true (d := d.scale c) hM hS hN).2⟩⟩

end Trapped

end ScalarCollapse
