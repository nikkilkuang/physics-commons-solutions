import ScalarCollapse.TrappedNaked
import ScalarCollapse.CauchyMain
import ScalarCollapse.CauchyNaked

/-!
# Null infinity and black holes

The words in which Kehle–Unger state the problem: null infinity `𝓘⁺`, its completeness, and the black hole
region `𝓜 ∖ J⁻(𝓘⁺)`; as definitions for characteristic data (`DevOm`) and for Cauchy data (`CauchyDev`).

* A complete solution with asymptotically flat data: every outgoing cone reaches infinity, there is no black
  hole region, and `𝓘⁺` is complete. This is the part of alternative (S) of Theorem A that concerns null infinity.
* A naked singularity in the sense of the final theorems: there is no black hole region, and `𝓘⁺` is
  incomplete.
* A development of asymptotically flat data that contains a black hole region is not complete. For
  characteristic data: if the maximal development contains a black hole region, then the data have no complete
  development.
* So Theorem B holds with the assumptions that Kehle–Unger make for the two ends of an interpolating family: the
  data for `t = 0` have a complete development, and the maximal development of the data for `t = 1` contains a
  black hole region (`interpolating_family_naked_singularity`, `CauchyDev.interpolating_family_naked_singularity`;
  the other hypotheses, on the family as a whole, are those of Theorem B).

For characteristic data only one property of "the maximal development" is used: it contains every solution
without trapped spheres that has the same data (`DevOm.ContainsRegular`). For the usual maximal globally
hyperbolic development of smooth data this is proved in `solution.md`, section 1.

`NullInfinityCheck.lean` contains examples. `NullInfinityAgree.lean` compares the definitions for
characteristic data with those of Luk–Oh (null infinity) and of Christodoulou (completeness of `𝓘⁺`), and
`NullInfinityCauchy.lean` contains checks of the definition of a complete `𝓘⁺` for Cauchy data.
-/

open Set Filter Topology MeasureTheory
noncomputable section
namespace ScalarCollapse

/-! ### Solutions with a gap -/

/-- With a gap and bounded mass the integrals of `γ` are unbounded (internal form). -/
theorem Sol.bondi_unbounded (S : Sol) {g M : ℝ} (hg : 0 < g) (hG : S.Gap g) (hM : S.MassBdd M) (hR : S.RInf) (T : ℝ) :
    ∃ u v0, 1 < u ∧ u < v0 ∧ ∀ v, v0 ≤ v → T < ∫ x in (1 : ℝ)..u, S.ga x v := by
  obtain ⟨u, hu, hT⟩ := S.tau_unbounded hg hG hM hR one_pos le_rfl T
  have h1 : S.tau 1 1 = 0 := by unfold Sol.tau; exact intervalIntegral.integral_same
  rw [h1, sub_zero] at hT
  refine ⟨u, S.V u 1, hu, S.lt_V hR hu.le one_pos, fun v hv => hT.trans_le ?_⟩
  have huv : u < v := (S.lt_V hR hu.le one_pos).trans_le hv
  have hi : IntervalIntegrable (fun x => S.ga x (S.V x 1)) volume 1 u :=
    ((S.contOn_comp_V hR one_pos S.cont_ga).mono (fun x (hx : x ∈ Icc 1 u) => hx.1)).intervalIntegrable_of_Icc hu.le
  refine intervalIntegral.integral_mono_on hu.le hi ?_ (fun x hx => ?_)
  · exact ((contOn_u' S.cont_ga v).mono (fun x (hx : x ∈ Icc 1 u) => ⟨hx.1, hx.2.trans_lt huv⟩)).intervalIntegrable_of_Icc hu.le
  · exact S.ga_mono_v hx.1 (S.lt_V hR hx.1 one_pos) ((S.V_mono_u hR hx.1 hx.2 zero_le_one).trans hv)

/-- `γ = -∂_u r/(1 - 2m/r)` is continuous along the ingoing rays, up to the centre (not included). -/
theorem C1Solution.gamma_cont (S : C1Solution) (v : ℝ) :
    ContinuousOn (fun x => -S.nu x v / (1 - 2 * S.m x v / S.r x v)) (Ico 1 v) := by
  obtain ⟨T, hr, hm, -, -, hnu, -⟩ := S.exists_sol
  have h5 : (fun x => -S.nu x v / (1 - 2 * S.m x v / S.r x v)) = fun x => T.ga x v := funext fun x => by
    rw [← hr, ← hm, ← hnu]; rfl
  rw [h5]; exact contOn_u' T.cont_ga v

/-- Under the hypotheses of `no_blow_up_at_infinity` every outgoing cone reaches infinity, and the integrals
`∫ γ du`, `γ = -∂_u r/(1 - 2m/r)`, along the ingoing rays `v = const` from the initial cone to `C_u` are
larger than any given number if `u` and `v` are large. -/
theorem C1Solution.complete_null_infinity (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlat ω) :
    (∀ u, 1 ≤ u → Tendsto (fun v => S.r u v) atTop atTop) ∧
      ∀ T : ℝ, ∃ u v0, 1 < u ∧ u < v0 ∧ ∀ v, v0 ≤ v →
        T < ∫ x in (1 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) := by
  obtain ⟨T, hr, hm, hphi, hl, hnu, hP, hlv, hPv, hφu, hφv, hβv, hβu⟩ := S.exists_sol
  obtain ⟨M, p, hp, hp1, hM, hr1, hdata, hal1⟩ := data_pack S hn hω hA T hr hl hP hPv
  have hR : T.RInf := T.rInf_of_gap gStar_pos (gap T) hM (tendsto_r_one hr1)
  refine ⟨fun u hu => by rw [← hr]; exact hR u hu, fun B => ?_⟩
  obtain ⟨u, v0, h1, h2, h3⟩ := T.bondi_unbounded gStar_pos (gap T) hM hR B
  refine ⟨u, v0, h1, h2, fun v hv => ?_⟩
  have h4 := h3 v hv
  have h5 : ∀ x, T.ga x v = -S.nu x v / (1 - 2 * S.m x v / S.r x v) := fun x => by
    rw [← hr, ← hm, ← hnu]; rfl
  simpa only [h5] using h4

/-- Under the same hypotheses `γ` is bounded on every strip `{u ≤ U}`. -/
theorem C1Solution.gamma_bdd (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) (U : ℝ) :
    ∃ C, ∀ u v, 1 ≤ u → u ≤ U → u < v → -S.nu u v / (1 - 2 * S.m u v / S.r u v) ≤ C := by
  obtain ⟨T, hr, hm, -, hl, hnu, hP, -, hPv, -⟩ := S.exists_sol
  obtain ⟨M, p, -, -, hM, -, -, -⟩ := data_pack S hn hω hA T hr hl hP hPv
  obtain ⟨C, hC⟩ := T.ga_bdd gStar_pos (gap T) hM U
  refine ⟨C, fun u v h1 h2 h3 => ?_⟩
  have h5 : T.ga u v = -S.nu u v / (1 - 2 * S.m u v / S.r u v) := by rw [← hr, ← hm, ← hnu]; rfl
  rw [← h5]; exact hC u v h1 h2 h3

/-! ### Characteristic data -/

namespace DevOm

/-- The outgoing cone `C_u` belongs to the development and reaches infinity, `r → ∞`. Null infinity `𝓘⁺`
consists of the endpoints `(u, ∞)` of these cones. -/
def ReachesInfinity (M : DevOm) (u : ℝ) : Prop :=
  1 ≤ u ∧ (∀ v, u ≤ v → (u, v) ∈ M.D) ∧ Tendsto (fun v => M.r u v) atTop atTop

/-- The development contains a black hole region, `𝓜 ∖ J⁻(𝓘⁺) ≠ ∅`: it contains a point `(u0, v0)` such that
no cone `C_u` with `u ≥ u0` reaches infinity. This is the usual notion only for a maximal development; a part of
Minkowski space can have this property (`NullInfinityCheck.cut_flat_black_hole`). It is enough that `M` contains
all solutions without trapped spheres (`ContainsRegular`; see `DevOm.hasBlackHole_indep`). -/
def HasBlackHole (M : DevOm) : Prop := ∃ u0 v0, (u0, v0) ∈ M.D ∧ ∀ u, u0 ≤ u → ¬ M.ReachesInfinity u

/-- Null infinity is complete to the future: for every `T` there is a cone `C_u` that reaches infinity
such that `∫ γ du > T` along the ingoing rays `v = const`, `v` large, between the initial cone and `C_u`.
Here `γ = Ω²/(4 ∂_v r)`; `2 γ du` is the differential of the Bondi time at infinity. (If any cone reaches
infinity, then the initial cone does.) For complete solutions with normalised, asymptotically flat data and for
naked singularities this agrees with Christodoulou's condition, see `christodoulou_of_complete` and
`NakedSingularity.not_christodoulou`. -/
def NullInfinityComplete (M : DevOm) : Prop := ∀ T : ℝ, ∃ u v0, u < v0 ∧ M.ReachesInfinity u ∧
  ∀ v, v0 ≤ v → T < ∫ x in (1 : ℝ)..u, M.Om2 x v / (4 * M.lam x v)

variable {M : DevOm}

/-- **Null infinity of a complete solution.** Let `M` be a development in which the ingoing radial null
geodesics are complete, with data that are normalised by `∂_v r = 1/2` on the initial cone and asymptotically
flat of some order `ω > 1/2` (trapped spheres are not excluded by assumption). Then every outgoing cone reaches
infinity, there is no black hole region, and null infinity is complete. -/
theorem complete_null_infinity (M : DevOm) (hc : M.IngoingComplete) (hn : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I) :
    (∀ u, 1 ≤ u → M.ReachesInfinity u) ∧ ¬ M.HasBlackHole ∧ M.NullInfinityComplete := by
  obtain ⟨h1, h2⟩ := (M.toC1 hc).complete_null_infinity hn hω hA
  have hI : ∀ u, 1 ≤ u → M.ReachesInfinity u := fun u hu =>
    ⟨hu, fun v hv => by rw [D_eq hc]; exact ⟨hu, hv⟩, h1 u hu⟩
  refine ⟨hI, fun ⟨u0, v0, h0, hB⟩ => hB u0 le_rfl (hI u0 (M.D_sub h0).1), fun T => ?_⟩
  obtain ⟨u, v0, a, b, c⟩ := h2 T
  refine ⟨u, v0, b, hI u a.le, fun v hv => (c v hv).trans_eq (intervalIntegral.integral_congr (fun x hx => ?_))⟩
  rw [uIcc_of_le a.le] at hx
  have huv : x < v := hx.2.trans_lt (b.trans_le hv)
  have hD : (x, v) ∈ M.D := by rw [D_eq hc]; exact ⟨hx.1, huv.le⟩
  show -M.nu x v / (1 - 2 * M.mass x v / M.r x v) = M.Om2 x v / (4 * M.lam x v)
  rw [f_eq hD huv]
  have k1 := (M.Om2_pos x v hD).ne'
  have k2 : M.nu x v ≠ 0 := ((M.toC1 hc).nu_neg x v hx.1 huv.le).ne
  have k3 : M.lam x v ≠ 0 := ((M.toC1 hc).lam_pos x v hx.1 huv.le).ne'
  field_simp

/-- The asymptotic flatness of the data `d`, written for a complete development of these data. -/
lemma asympFlat_of_data (d : Data) {ω I : ℝ}
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧ (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    (hM : DevOm.HasData M d.ψ) (hc : M.IngoingComplete) : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I := by
  have hD : M.D = Q := D_eq hc
  obtain ⟨T, hr, -, -, hl, -⟩ := (M.toC1 hc).exists_sol
  have hr1 : ∀ v, 1 ≤ v → M.r 1 v = (v - 1) / 2 := fun v hv => by
    have := Data.r_one T (fun v hv => by rw [hl]; exact hM.norm v hv) hv
    rw [hr] at this; exact this
  have hPv : ∀ v, 1 ≤ v → M.P_v 1 v = d.dψ v := by
    have h1 : ∀ y, 1 < y → M.P_v 1 y = d.dψ y := fun y hy => by
      have e1 := M.P_C1.deriv_v 1 y (by rw [hD]; exact ⟨le_rfl, hy.le⟩) hy
      refine e1.unique ((d.deriv y hy).congr_of_eventuallyEq ?_)
      filter_upwards [lt_mem_nhds hy] with x hx using hM.data x hx.le
    have hcv : ContinuousOn (fun y => M.P_v 1 y) (Ici 1) :=
      M.P_C1.cont_v.comp (f := fun y : ℝ => ((1, y) : ℝ × ℝ)) (by fun_prop)
        (fun y hy => by rw [hD]; exact ⟨le_rfl, hy⟩)
    intro v hv
    have h2 : EqOn (fun y => M.P_v 1 y) d.dψ (closure (Ioi 1)) := by
      refine EqOn.of_subset_closure (s := Ioi 1) (fun y hy => h1 y hy) ?_ ?_ subset_closure le_rfl
      · rw [closure_Ioi]; exact hcv
      · rw [closure_Ioi]; exact d.dcont
    exact h2 (by rw [closure_Ioi]; exact hv)
  exact ⟨I, fun v hv => by rw [hr1 v hv, hM.data v hv, hPv v hv]; exact hA v hv⟩

/-- `M` contains every solution without trapped spheres that has the data `ψ`, that is, the set `𝒫` of
`solution.md`. The usual maximal globally hyperbolic development of smooth data has this property
(`solution.md`, section 1), and so has every maximal development in the sense of `IsMaximalOf`
(`IsMaximalOf.containsRegular`). -/
def ContainsRegular (M : DevOm) (ψ : ℝ → ℝ) : Prop :=
  ∀ S : Development, S.Normalised → (∀ v, 1 ≤ v → S.P 1 v = ψ v) → S.D ⊆ M.D

theorem IsMaximalOf.containsRegular {ψ : ℝ → ℝ} (h : DevOm.IsMaximalOf M ψ) : M.ContainsRegular ψ :=
  fun S hn hP => h.maximal (Trapped.toDevOm S) (Trapped.hasData_toDevOm hn hP)

/-- **Data that form a black hole have no complete development.** Let `M` be the maximal development of
asymptotically flat data `d` (only `ContainsRegular` is used). If `M` contains a black hole region, then no
development of these data is complete, not even in the sense that the ingoing radial null geodesics are
complete. -/
theorem black_hole_not_complete (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧ (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    {M : DevOm} (hM : DevOm.HasData M d.ψ) (hR : M.ContainsRegular d.ψ) (hB : M.HasBlackHole) :
    ¬ HasCompleteDevelopment d.ψ := by
  rintro ⟨M', hM', hc'⟩
  have hl : ∀ u v, (u, v) ∈ M'.D → u < v → 0 < M'.lam u v := fun u v h _ =>
    lam_pos_of_centre (by rw [D_eq hc'] at h ⊢; exact ⟨h.1.trans h.2, le_rfl⟩) h
  have hD : M.D = Q := by
    refine Subset.antisymm M.D_sub ?_
    rw [← D_eq hc']; exact hR (M'.toDev hl) hM'.norm hM'.data
  have hc : M.IngoingComplete := fun v hv hn => absurd (by rw [hD]; exact ⟨hv, le_rfl⟩) hn
  exact (M.complete_null_infinity hc hM.norm hω (asympFlat_of_data d hA hM hc)).2.1 hB

/-- A trapped or marginally trapped sphere `(u0, v0)` belongs to the black hole region: no cone `C_u` with
`u ≥ u0` reaches infinity (Kehle–Unger, arXiv:2402.10190, "Fact 1" in the section on the location of the event
horizon). So the assumption of `black_hole_not_complete` holds if a trapped surface forms. -/
theorem hasBlackHole_of_trapped {u0 v0 : ℝ} (h : (u0, v0) ∈ M.D) (hl : M.lam u0 v0 ≤ 0) :
    M.HasBlackHole ∧ ∀ u, u0 ≤ u → ¬ M.ReachesInfinity u := by
  suffices key : ∀ u, u0 ≤ u → ¬ M.ReachesInfinity u from ⟨⟨u0, v0, h, key⟩, key⟩
  rintro u hu ⟨h1, h2, h3⟩
  have hb : ∀ v, max u v0 ≤ v → M.lam u v ≤ 0 := fun v hv => by
    by_contra hcon
    exact absurd (Trapped.lam_pos_past M (h2 v ((le_max_left _ _).trans hv)) (not_le.1 hcon) (M.D_sub h).1 hu
      (M.D_sub h).2 ((le_max_right _ _).trans hv)) (not_lt.2 hl)
  have hr : ∀ v, max u v0 ≤ v → M.r u v ≤ M.r u (max u v0) := fun v hv =>
    le_of_deriv_nonpos (F := fun y => M.r u y) (F' := fun y => M.lam u y) hv
      (M.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => h2 y ((le_max_left _ _).trans hy.1)))
      (fun y hy => M.r_C1.deriv_v u y (h2 y ((le_max_left _ _).trans hy.1.le)) ((le_max_left _ _).trans_lt hy.1))
      (fun y hy => hb y hy.1.le)
  obtain ⟨v, hv1, hv2⟩ := ((h3.eventually_gt_atTop (M.r u (max u v0))).and (eventually_ge_atTop (max u v0))).exists
  exact absurd (hr v hv2) (not_le.2 hv1)

namespace NakedSingularity

variable {us : ℝ}

/-- In a naked singularity every outgoing cone reaches infinity. -/
theorem reachesInfinity (h : DevOm.NakedSingularity M us) {u : ℝ} (h1 : 1 ≤ u) (h2 : u < us) : M.ReachesInfinity u :=
  ⟨h1, fun _ hv => mem_domain h h1 h2 hv, h.r_infty u h1 h2⟩

/-- A naked singularity has no black hole region. -/
theorem no_black_hole (h : DevOm.NakedSingularity M us) : ¬ M.HasBlackHole := by
  rintro ⟨u0, v0, h0, hB⟩
  rw [h.domain] at h0
  exact hB u0 le_rfl (reachesInfinity h h0.1 h0.2.1)

/-- Null infinity of a naked singularity is incomplete. -/
theorem null_infinity_incomplete (h : DevOm.NakedSingularity M us) : ¬ M.NullInfinityComplete := by
  intro hc
  obtain ⟨T, hT⟩ := h.bondi
  obtain ⟨u, v0, h1, ⟨h2, h3, -⟩, h4⟩ := hc T
  have h5 := h3 u le_rfl
  rw [h.domain] at h5
  exact lt_irrefl _ ((h4 v0 le_rfl).trans_le (hT u v0 h2 h5.2.1 h1))

end NakedSingularity

end DevOm

/-- **Theorem B with Kehle–Unger's assumptions for the two ends of the family, characteristic data.** Let `d t`, `t ∈ [0,1]`, be a
family of data as in `critical_data_naked_singularity`: they depend continuously on `t` in `C¹` on compact sets
and have a uniform fall-off of an order `ω > 1/2`. Suppose that the data for `t = 0` have a complete
development, and that the maximal development of the data for `t = 1` contains a black hole region. Let `ts` be
the critical parameter, the least upper bound of all parameters with a complete development. Then `0 < ts < 1`,
and the maximal development of the critical data is not complete, contains no black hole region, has an
incomplete null infinity, and is a naked singularity in the sense of `DevOm.NakedSingularity`.

Trapped spheres are allowed in all developments. "The maximal development of the data" may be any development
`M` of these data that contains all solutions without trapped spheres (`DevOm.ContainsRegular`). For the
critical data there is even a development that contains every other one (`DevOm.IsMaximalOf`). -/
theorem interpolating_family_naked_singularity (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ)
    (h1 : ∃ M : DevOm, DevOm.HasData M (d 1).ψ ∧ M.ContainsRegular (d 1).ψ ∧ M.HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ) ∧
      ∀ M : DevOm, DevOm.HasData M (d ts).ψ → M.ContainsRegular (d ts).ψ →
        ¬ M.IngoingComplete ∧ ¬ M.HasBlackHole ∧ ¬ M.NullInfinityComplete ∧ ∃ us, DevOm.NakedSingularity M us := by
  obtain ⟨M1, hM1, hR1, hB⟩ := h1
  have h1' := DevOm.black_hole_not_complete (d 1) hω (hA 1 ⟨zero_le_one, le_rfl⟩) hM1 hR1 hB
  obtain ⟨ts, hts, hn, ⟨M0, hM0⟩, hall⟩ := critical_data_naked_singularity d hc hω hA h0 h1'
  -- every development that contains the solutions without trapped spheres is maximal
  have hall' : ∀ M : DevOm, DevOm.HasData M (d ts).ψ → M.ContainsRegular (d ts).ψ → ∃ us, DevOm.NakedSingularity M us := by
    intro M hM hR
    obtain ⟨us, h⟩ := hall M0 hM0
    have hsub : M0.D ⊆ M.D := hR (M0.toDev (DevOm.NakedSingularity.lam_pos_off h)) hM0.norm hM0.data
    exact hall M ⟨hM, fun M' h' => (hM0.maximal M' h').trans hsub⟩
  have k0 : 0 ≤ ts := hts.1 ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have k1 : ts ≤ 1 := hts.2 (fun t ht => ht.1.2)
  refine ⟨ts, k0.lt_of_ne ?_, k1.lt_of_ne ?_, hts, ⟨M0, hM0⟩, fun M hM hR => ?_⟩
  · rintro rfl; exact hn h0
  · rintro rfl
    obtain ⟨us, h⟩ := hall' M1 hM1 hR1
    exact h.no_black_hole hB
  · obtain ⟨us, h⟩ := hall' M hM hR
    exact ⟨h.not_complete, h.no_black_hole, h.null_infinity_incomplete, us, h⟩

/-! ### Cauchy data -/

namespace CauchyDev

/-- The outgoing cone `C_u` (its part in `E`) belongs to the development and reaches infinity, `r → ∞`. Null
infinity `𝓘⁺` consists of the endpoints `(u, ∞)` of these cones. -/
def ReachesInfinity (S : CauchyDev) (u : ℝ) : Prop :=
  (∀ v, (u, v) ∈ E → (u, v) ∈ S.D) ∧ Tendsto (fun v => S.r u v) atTop atTop

/-- The development contains a black hole region, `𝓜 ∖ J⁻(𝓘⁺) ≠ ∅`: it contains a point `(u0, v0)` such that
no cone `C_u` with `u ≥ u0` reaches infinity. This is the usual notion only for a maximal development; a part of
Minkowski space can have this property (`NullInfinityCheck.cut_flat_black_hole`). -/
def HasBlackHole (S : CauchyDev) : Prop := ∃ u0 v0, (u0, v0) ∈ S.D ∧ ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u

/-- Null infinity is complete to the future: for every cone `C_{u1}` that reaches infinity and every `B` there is
a later cone `C_u` that reaches infinity, such that `∫ γ du > B` along the ingoing rays `v = const`, `v` large,
between `C_{u1}` and `C_u`. Here `γ = -∂_u r/(1 - 2m/r)`; `2 γ du` is the differential of the Bondi time at
infinity. There is no first cone: `u1` can be negative. This is the usual notion only for a maximal development
of asymptotically flat data. In such a development the cones `C_u` with `-u` large reach infinity, so the
condition is not empty (`NullInfinityCauchy.far_cones`); if no cone reaches infinity, it holds trivially. -/
def NullInfinityComplete (S : CauchyDev) : Prop := ∀ u1, S.ReachesInfinity u1 → ∀ B : ℝ, ∃ u v0, u1 ≤ u ∧ u < v0 ∧
  S.ReachesInfinity u ∧ ∀ v, v0 ≤ v → B < ∫ x in u1..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v)

/-- `γ = Ω²/(4 ∂_v r)` where `∂_v r > 0` and `∂_u r < 0` -/
lemma gamma_eq (S : CauchyDev) {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) (hl : 0 < S.lam u v) (hn : S.nu u v < 0) :
    -S.nu u v / (1 - 2 * S.m u v / S.r u v) = S.Om u v / (4 * S.lam u v) := by
  rw [S.f_eq (S.r_pos u v h huv).ne']
  have h1 := (S.Om_pos u v h).ne'
  have h2 := hl.ne'
  have h3 := hn.ne
  field_simp

/-- the integrals of `γ` do not depend on the coordinates -/
lemma bondi_part {S : CauchyDev} (hD : S.D = E) {T : C1Solution} {h : ℝ → ℝ} (hT : S.IsPart T h) {u v : ℝ} (hu : 0 ≤ u) (huv : u < v) :
    ∫ y in (h 0)..(h u), -T.nu y (h v) / (1 - 2 * T.m y (h v) / T.r y (h v)) =
      ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) := by
  have mE : ∀ x, 0 ≤ x → ((0, x) : ℝ × ℝ) ∈ S.D := fun x hx => by
    rw [hD]; exact ⟨by show (0 : ℝ) ≤ 0 + x; linarith, hx⟩
  have hder : ∀ x, 0 < x → HasDerivAt h (2 * S.lam 0 x) x := fun x hx => by
    have e1 := ((S.r_C1.deriv_v 0 x (mE x hx.le) (by linarith) hx).const_mul 2).const_add 1
    refine e1.congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hx] with y hy using hT.h_eq y hy.le
  have hc1 : ContinuousOn h (uIcc 0 u) := by
    rw [uIcc_of_le hu]
    have e1 : ContinuousOn (fun x => 1 + 2 * S.r 0 x) (Icc 0 u) :=
      continuousOn_const.add (continuousOn_const.mul (S.r_C1.cont.comp (f := fun x : ℝ => ((0, x) : ℝ × ℝ)) (by fun_prop)
        (fun x hx => mE x hx.1)))
    exact e1.congr (fun x hx => hT.h_eq x hx.1)
  have hc2 : ContinuousOn (fun x => 2 * S.lam 0 x) (uIcc 0 u) := by
    rw [uIcc_of_le hu]
    exact continuousOn_const.mul (S.r_C1.cont_v.comp (f := fun x : ℝ => ((0, x) : ℝ × ℝ)) (by fun_prop)
        (fun x hx => mE x hx.1))
  have h1 : ∀ x, 0 ≤ x → 1 ≤ h x := fun x hx => by
    have : h x ∈ h '' Ici 0 := ⟨x, hx, rfl⟩
    rw [hT.surj] at this; exact this
  have hmaps : h '' uIcc 0 u ⊆ Ico 1 (h v) := by
    rintro _ ⟨x, hx, rfl⟩
    rw [uIcc_of_le hu] at hx
    exact ⟨h1 x hx.1, hT.mono (show (0 : ℝ) ≤ x from hx.1) (show (0 : ℝ) ≤ v from hu.trans huv.le) (hx.2.trans_lt huv)⟩
  have hsub := intervalIntegral.integral_comp_mul_deriv'' (g := fun y => -T.nu y (h v) / (1 - 2 * T.m y (h v) / T.r y (h v)))
    hc1 (fun x hx => (hder x (by rw [min_eq_left hu] at hx; exact hx.1)).hasDerivWithinAt) hc2
    ((T.gamma_cont (h v)).mono hmaps)
  rw [← hsub]
  refine intervalIntegral.integral_congr_Ioo_of_le hu (fun x hx => ?_)
  have hxv : x < v := hx.2.trans huv
  have hv : 0 < v := hx.1.trans hxv
  have d1 : HasDerivAt (fun y => S.r y v) (S.nu x v) x := S.r_C1.deriv_u x v
    (by rw [hD]; exact ⟨by show (0 : ℝ) ≤ x + v; linarith [hx.1], hxv.le⟩) (by linarith [hx.1]) hxv
  have d2 : HasDerivAt (fun y => T.r y (h v)) (T.nu (h x) (h v)) (h x) := by
    have k1 : 1 < h x := (h1 0 le_rfl).trans_lt (hT.mono (show (0 : ℝ) ≤ 0 from le_rfl) (show (0 : ℝ) ≤ x from hx.1.le) hx.1)
    exact T.r_C1.deriv_u (h x) (h v) k1 (hT.mono (show (0 : ℝ) ≤ x from hx.1.le) (show (0 : ℝ) ≤ v from hv.le) hxv)
  have d3 := d2.comp x (hder x hx.1)
  have d4 : HasDerivAt (fun y => S.r y v) (T.nu (h x) (h v) * (2 * S.lam 0 x)) x := by
    refine d3.congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hx.1, gt_mem_nhds hxv] with y hy1 hy2 using (hT.r_eq y v hy1.le hy2.le).symm
  have e := d1.unique d4
  show -T.nu (h x) (h v) / (1 - 2 * T.m (h x) (h v) / T.r (h x) (h v)) * (2 * S.lam 0 x) = _
  rw [hT.r_eq x v hx.1.le hxv.le, hT.m_eq x v hx.1.le hxv.le, e]
  ring

/-- **Null infinity of a complete solution, for Cauchy data.** Under the hypotheses of
`CauchyDev.complete_scatters` every outgoing cone reaches infinity (also those with `u < 0`, which start on
`Σ`), there is no black hole region, and null infinity is complete. -/
theorem complete_null_infinity (S : CauchyDev) (hc : S.Complete) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    (∀ u, S.ReachesInfinity u) ∧ ¬ S.HasBlackHole ∧ S.NullInfinityComplete := by
  obtain ⟨hD, -, ⟨T, h, hT⟩, hall⟩ := S.complete_scatters hc.1 hc.2 hω hA
  have hmin : (1 : ℝ) / 2 < min ω (3 / 4) := lt_min hω (by norm_num)
  obtain ⟨h1, h2⟩ := T.complete_null_infinity (hall T h hT).1 hmin (hall T h hT).2.1
  have him : ∀ v, 0 ≤ v → 1 ≤ h v := fun v hv => by
    have : h v ∈ h '' Ici 0 := ⟨v, hv, rfl⟩
    rw [hT.surj] at this; exact this
  have hinf : Tendsto h atTop atTop := by
    refine tendsto_atTop.2 (fun b => ?_)
    have hb : max b 1 ∈ h '' Ici 0 := by rw [hT.surj]; exact le_max_right b 1
    obtain ⟨x, hx, hxb⟩ := hb
    have hx0 : (0 : ℝ) ≤ x := hx
    filter_upwards [eventually_ge_atTop x] with y hy
    have h2 : h x ≤ h y := hT.mono.monotoneOn hx (show (0 : ℝ) ≤ y from hx0.trans hy) hy
    exact (le_max_left b 1).trans (hxb.symm.le.trans h2)
  have hr : ∀ u, 0 ≤ u → Tendsto (fun v => S.r u v) atTop atTop := fun u hu => by
    refine ((h1 (h u) (him u hu)).comp hinf).congr' ?_
    filter_upwards [eventually_ge_atTop u] with v hv using hT.r_eq u v hu hv
  have hI : ∀ u, S.ReachesInfinity u := fun u => by
    refine ⟨fun v hv => by rw [hD]; exact hv, ?_⟩
    rcases le_total 0 u with hu | hu
    · exact hr u hu
    -- the cones that start on `Σ`: `∂_u r < 0` along the ingoing rays from the far part of `Σ`
    obtain ⟨K, s0, hK, hs0, hb⟩ := hA
    refine tendsto_atTop_mono' atTop ?_ (hr 0 le_rfl)
    filter_upwards [eventually_ge_atTop s0, eventually_ge_atTop (-u + 1)] with v hv hv'
    have hK0 : 0 < 1 / K := by positivity
    have hnv : S.nu (-v) v < 0 := by linarith [(hb v hv).2.2.1]
    have hmem : ∀ x ∈ Icc u 0, (x, v) ∈ S.D := fun x hx => by
      rw [hD]; exact ⟨by show 0 ≤ x + v; linarith [hx.1], by show x ≤ v; linarith [hx.2]⟩
    exact le_of_deriv_nonpos (F := fun x => S.r x v) (F' := fun x => S.nu x v) hu
      (S.r_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) hmem)
      (fun x hx => S.r_C1.deriv_u x v (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (by linarith [hx.2]))
      (fun x hx => (S.nu_neg_of_init (hmem x ⟨hx.1.le, hx.2.le⟩) hnv).le)
  have hh0 : h 0 = 1 := by
    rw [hT.h_eq 0 le_rfl, S.r_centre 0 (by rw [hD]; exact ⟨by norm_num, le_rfl⟩)]; norm_num
  -- the integrals from the cone `{u = 0}`
  have hB0 : ∀ B, ∃ u v0, 0 ≤ u ∧ u < v0 ∧ ∀ v, v0 ≤ v →
      B < ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) := fun B => by
    obtain ⟨u1, v1, a, b, c⟩ := h2 B
    have mu : u1 ∈ h '' Ici 0 := by rw [hT.surj]; exact a.le
    have mv : v1 ∈ h '' Ici 0 := by rw [hT.surj]; exact (a.trans b).le
    obtain ⟨u, hu, rfl⟩ := mu
    obtain ⟨v0, hv0, rfl⟩ := mv
    have hu0 : (0 : ℝ) ≤ u := hu
    have huv : u < v0 := (hT.mono.lt_iff_lt hu hv0).1 b
    refine ⟨u, v0, hu0, huv, fun v hv => ?_⟩
    have h3 := c (h v) (hT.mono.monotoneOn hv0 (show (0 : ℝ) ≤ v from (hu0.trans huv.le).trans hv) hv)
    have h4 := bondi_part hD hT hu0 (huv.trans_le hv)
    rw [hh0] at h4
    rw [h4] at h3
    exact h3
  -- `γ > 0` is continuous along the rays from the far part of `Σ`
  obtain ⟨K, s0, hK, hs0, hfar⟩ := hA
  have hmem : ∀ {x v : ℝ}, -v ≤ x → x < v → (x, v) ∈ S.D := fun {x v} h3 h4 => by
    rw [hD]; exact ⟨by show 0 ≤ x + v; linarith, h4.le⟩
  have hga : ∀ {x v : ℝ}, s0 ≤ v → -v ≤ x → x < v →
      -S.nu x v / (1 - 2 * S.m x v / S.r x v) = S.Om x v / (4 * S.lam x v) := fun {x v} h3 h4 h5 => by
    have hK0 : 0 < 1 / K := by positivity
    exact S.gamma_eq (hmem h4 h5) h5 (NakedAux.complete_lam_pos S hc (hmem h4 h5) h5)
      (S.nu_neg_of_init (hmem h4 h5) (by linarith [(hfar v h3).2.2.1]))
  have hpos : ∀ {x v : ℝ}, s0 ≤ v → -v ≤ x → x < v → 0 ≤ -S.nu x v / (1 - 2 * S.m x v / S.r x v) :=
    fun {x v} h3 h4 h5 => by
      rw [hga h3 h4 h5]
      have k1 := S.Om_pos x v (hmem h4 h5)
      have k2 := NakedAux.complete_lam_pos S hc (hmem h4 h5) h5
      positivity
  have hint : ∀ {a b v : ℝ}, s0 ≤ v → -v ≤ a → a ≤ b → b < v →
      IntervalIntegrable (fun x => -S.nu x v / (1 - 2 * S.m x v / S.r x v)) volume a b := fun {a b v} h3 h4 h5 h6 => by
    have hray : ∀ x ∈ Icc a b, (x, v) ∈ S.D := fun x hx => hmem (h4.trans hx.1) (hx.2.trans_lt h6)
    refine ContinuousOn.intervalIntegrable_of_Icc h5 (ContinuousOn.congr (f := fun x => S.Om x v / (4 * S.lam x v)) ?_
      (fun x hx => hga h3 (h4.trans hx.1) (hx.2.trans_lt h6)))
    refine (S.Om_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) hray).div
      (continuousOn_const.mul (S.lam_C1.cont.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) hray)) (fun x hx => ?_)
    have := NakedAux.complete_lam_pos S hc (hray x hx) (hx.2.trans_lt h6)
    show 4 * S.lam x v ≠ 0
    positivity
  refine ⟨hI, fun ⟨u0, v0, h0, hB⟩ => hB u0 le_rfl (hI u0), fun u1 _ B => ?_⟩
  -- between `{u = 0}` and `C_{u1}` the integrals are bounded
  obtain ⟨C, hC⟩ : ∃ C, ∀ v, s0 ≤ v → |u1| < v → ∫ x in (0 : ℝ)..u1, -S.nu x v / (1 - 2 * S.m x v / S.r x v) ≤ C := by
    rcases le_total 0 u1 with hu | hu
    · obtain ⟨C, hC⟩ := T.gamma_bdd (hall T h hT).1 hmin (hall T h hT).2.1 (h u1)
      refine ⟨C * (h u1 - 1), fun v _ hv' => ?_⟩
      have huv : u1 < v := (le_abs_self u1).trans_lt hv'
      have h4 := bondi_part hD hT hu huv
      have hle : 1 ≤ h u1 := him u1 hu
      have hlt : h u1 < h v := hT.mono (show (0 : ℝ) ≤ u1 from hu) (show (0 : ℝ) ≤ v from hu.trans huv.le) huv
      rw [hh0] at h4
      rw [← h4]
      have e : ∫ y in (1 : ℝ)..(h u1), -T.nu y (h v) / (1 - 2 * T.m y (h v) / T.r y (h v)) ≤ ∫ _y in (1 : ℝ)..(h u1), C :=
        intervalIntegral.integral_mono_on hle
          (((T.gamma_cont (h v)).mono (fun y (hy : y ∈ Icc 1 (h u1)) => ⟨hy.1, hy.2.trans_lt hlt⟩)).intervalIntegrable_of_Icc hle)
          (by simp) (fun y hy => hC y (h v) hy.1 hy.2 (hy.2.trans_lt hlt))
      rw [intervalIntegral.integral_const, smul_eq_mul] at e
      linarith
    · refine ⟨0, fun v hv hv' => ?_⟩
      have h3 : -v < u1 := (abs_lt.1 hv').1
      rw [intervalIntegral.integral_symm, neg_nonpos]
      exact intervalIntegral.integral_nonneg hu (fun x hx => hpos hv (h3.le.trans hx.1) (hx.2.trans_lt (by linarith)))
  obtain ⟨u, v0, a, b, c⟩ := hB0 (max (B + C) C)
  obtain ⟨V, hV⟩ : ∃ V, V = max (max v0 s0) (|u1| + 1) := ⟨_, rfl⟩
  have V1 : v0 ≤ V := by rw [hV]; exact (le_max_left _ _).trans (le_max_left _ _)
  have V2 : s0 ≤ V := by rw [hV]; exact (le_max_right _ _).trans (le_max_left _ _)
  have V3 : |u1| < V := by rw [hV]; exact (lt_add_one _).trans_le (le_max_right _ _)
  have hu1u : u1 ≤ u := by
    by_contra hcon
    have hcon : u < u1 := not_le.1 hcon
    have huV : u1 < V := (le_abs_self u1).trans_lt V3
    have e1 := intervalIntegral.integral_add_adjacent_intervals (hint V2 (by linarith [b.trans_le V1]) a (hcon.trans huV))
      (hint V2 (by linarith [b.trans_le V1]) hcon.le huV)
    have e2 : 0 ≤ ∫ x in u..u1, -S.nu x V / (1 - 2 * S.m x V / S.r x V) :=
      intervalIntegral.integral_nonneg hcon.le (fun x hx => hpos V2 (by linarith [hx.1, b.trans_le V1]) (hx.2.trans_lt huV))
    have e3 := hC V V2 V3
    have e4 := c V V1
    linarith [le_max_right (B + C) C]
  refine ⟨u, V, hu1u, b.trans_le V1, hI u, fun v hv => ?_⟩
  have huv : u < v := (b.trans_le V1).trans_le hv
  have hv1 : |u1| < v := V3.trans_le hv
  have hs : s0 ≤ v := V2.trans hv
  have h3 : -v < u1 := (abs_lt.1 hv1).1
  have h4 : u1 < v := (abs_lt.1 hv1).2
  have e3 := hC v hs hv1
  have e4 := c v (V1.trans hv)
  have e1 : (∫ x in (0 : ℝ)..u1, -S.nu x v / (1 - 2 * S.m x v / S.r x v)) + ∫ x in u1..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) =
      ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) := by
    refine intervalIntegral.integral_add_adjacent_intervals ?_ (hint hs h3.le hu1u huv)
    rcases le_total 0 u1 with hu | hu
    · exact hint hs (by linarith) hu h4
    · exact (hint hs h3.le hu (by linarith)).symm
  linarith [le_max_left (B + C) C]

/-- **A development of asymptotically flat Cauchy data that contains a black hole region is not complete**,
not even in the sense that the radial null geodesics are complete. -/
theorem black_hole_not_complete (S : CauchyDev) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω)
    (hB : S.HasBlackHole) : ¬ S.Complete := fun hc => (S.complete_null_infinity hc hω hA).2.1 hB

/-- A trapped or marginally trapped sphere `(u0, v0)` belongs to the black hole region: no cone `C_u` with
`u ≥ u0` reaches infinity (Kehle–Unger, arXiv:2402.10190, "Fact 1" in the section on the location of the event
horizon). -/
theorem hasBlackHole_of_trapped (S : CauchyDev) {u0 v0 : ℝ} (h : (u0, v0) ∈ S.D) (hl : S.lam u0 v0 ≤ 0) :
    S.HasBlackHole ∧ ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u := by
  have hE1 : 0 ≤ u0 + v0 := (S.D_sub h).1
  have hE2 : u0 ≤ v0 := (S.D_sub h).2
  suffices key : ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u from ⟨⟨u0, v0, h, key⟩, key⟩
  rintro u hu ⟨h2, h3⟩
  obtain ⟨b, hb0⟩ : ∃ b, b = max (max u v0) (-u) + 1 := ⟨_, rfl⟩
  have b1 : u < b := by rw [hb0]; linarith [le_max_left (max u v0) (-u), le_max_left u v0]
  have b2 : v0 < b := by rw [hb0]; linarith [le_max_left (max u v0) (-u), le_max_right u v0]
  have b3 : 0 < u + b := by rw [hb0]; linarith [le_max_right (max u v0) (-u)]
  have hm : ∀ y, b ≤ y → (u, y) ∈ S.D := fun y hy => h2 y ⟨by show 0 ≤ u + y; linarith, by show u ≤ y; linarith⟩
  have hb : ∀ v, b ≤ v → S.lam u v ≤ 0 := fun v hv => by
    have m0 : (u0, v) ∈ S.D := S.D_past u v u0 v (hm v hv) ⟨by show 0 ≤ u0 + v; linarith, by show u0 ≤ v; linarith⟩ hu le_rfl
    have k1 : S.lam u0 v / S.Om u0 v ≤ 0 := (NakedAux.lamOm_anti S h m0 (by linarith)).trans
      (div_nonpos_of_nonpos_of_nonneg hl (S.Om_pos u0 v0 h).le)
    have k2 : S.lam u0 v ≤ 0 := by
      by_contra hcon
      exact absurd k1 (not_le.2 (div_pos (not_le.1 hcon) (S.Om_pos u0 v m0)))
    have hray : ∀ x ∈ Icc u0 u, (x, v) ∈ S.D := NakedAux.rayMem S (S.D_sub m0) (hm v hv)
    have k3 : S.r u v * S.lam u v ≤ S.r u0 v * S.lam u0 v :=
      le_of_deriv_nonpos (F := fun x => S.r x v * S.lam x v) (F' := fun x => -S.Om x v / 4) hu
        ((S.r_C1.cont.mul S.lam_C1.cont).comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ)) (by fun_prop) hray)
        (fun x hx => S.rlam_u (hray x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (by linarith [hx.2]))
        (fun x hx => by have := S.Om_pos x v (hray x ⟨hx.1.le, hx.2.le⟩); linarith)
    have k4 : 0 < S.r u v := S.r_pos u v (hm v hv) (by linarith)
    have k5 : 0 < S.r u0 v := S.r_pos u0 v m0 (by linarith)
    by_contra hcon
    have k6 := mul_pos k4 (not_le.1 hcon)
    have k7 := mul_nonpos_of_nonneg_of_nonpos k5.le k2
    linarith
  have hr : ∀ v, b ≤ v → S.r u v ≤ S.r u b := fun v hv =>
    le_of_deriv_nonpos (F := fun y => S.r u y) (F' := fun y => S.lam u y) hv
      (S.r_C1.cont.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop) (fun y hy => hm y hy.1))
      (fun y hy => S.r_C1.deriv_v u y (hm y hy.1.le) (by linarith [hy.1]) (by linarith [hy.1]))
      (fun y hy => hb y hy.1.le)
  obtain ⟨v, hv1, hv2⟩ := ((h3.eventually_gt_atTop (S.r u b)).and (eventually_ge_atTop b)).exists
  exact absurd (hr v hv2) (not_le.2 hv1)

namespace NakedSingularity

variable {S : CauchyDev} {us : ℝ}

/-- In a naked singularity every outgoing cone reaches infinity. -/
theorem reachesInfinity (h : S.NakedSingularity us) {u : ℝ} (h1 : u < us) : S.ReachesInfinity u :=
  ⟨fun v hv => by rw [h.domain]; exact ⟨hv, h1⟩, h.r_infty u h1⟩

/-- A naked singularity has no black hole region. -/
theorem no_black_hole (h : S.NakedSingularity us) : ¬ S.HasBlackHole := by
  rintro ⟨u0, v0, h0, hB⟩
  rw [h.domain] at h0
  exact hB u0 le_rfl (reachesInfinity h h0.2)

/-- Null infinity of a naked singularity is incomplete. -/
theorem null_infinity_incomplete (h : S.NakedSingularity us) : ¬ S.NullInfinityComplete := by
  intro hc
  obtain ⟨T, hT⟩ := h.bondi
  obtain ⟨u, v0, h0, h1, ⟨h2, -⟩, h4⟩ := hc 0 (reachesInfinity h h.pos) T
  have h5 := h2 u ⟨by show 0 ≤ u + u; linarith, le_rfl⟩
  rw [h.domain] at h5
  exact lt_irrefl _ ((h4 v0 le_rfl).trans_le (hT u v0 h0 h5.2 h1))

end NakedSingularity

/-- **Theorem B with Kehle–Unger's assumptions for the two ends of the family, Cauchy data on `ℝ³`.** Let `S t`, `t ∈ [0,1]`, be a
family of developments as in `CauchyDev.critical_naked_singularity`: the data are asymptotically flat of an order
`ω > 1/2` with constants that do not depend on `t` (`AsympFlatWith`), and `Maximal` and `ContDepAt` hold (these two
are proved on paper only). Suppose that `S 0` is complete and that `S 1` contains a black hole region. Let `ts`
be the critical parameter, the supremum of all parameters with a complete development. Then `0 < ts < 1`, and
the critical solution `S ts` is not complete, contains no black hole region, has an incomplete null infinity,
and is a naked singularity in the sense of `CauchyDev.NakedSingularity`. -/
theorem interpolating_family_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (h0 : (S 0).Complete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).Complete} ts ∧
      ¬ (S ts).Complete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧ ∃ us, (S ts).NakedSingularity us := by
  have h1' : ¬ (S 1).Complete :=
    (S 1).black_hole_not_complete hω ⟨K, s0, hK, hs0, hA 1 ⟨zero_le_one, le_rfl⟩⟩ h1
  obtain ⟨us, h⟩ := critical_naked_singularity S hmax hdep hω hK hs0 hA h0 h1'
  set A : Set ℝ := {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} with hAdef
  have m0 : (0 : ℝ) ∈ A := ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hb : BddAbove A := ⟨1, fun t ht => ht.1.2⟩
  have hts : IsLUB A (sSup A) := isLUB_csSup ⟨0, m0⟩ hb
  have k0 : 0 ≤ sSup A := hts.1 m0
  have k1 : sSup A ≤ 1 := hts.2 (fun t ht => ht.1.2)
  refine ⟨sSup A, k0.lt_of_ne (fun h' => ?_), k1.lt_of_ne (fun h' => ?_), hts, h.not_complete, h.no_black_hole,
    h.null_infinity_incomplete, us, h⟩
  · rw [← h'] at h; exact h.not_complete h0
  · rw [h'] at h; exact h.no_black_hole h1

end CauchyDev

end ScalarCollapse
