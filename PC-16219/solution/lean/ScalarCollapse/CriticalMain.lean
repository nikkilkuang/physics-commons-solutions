import ScalarCollapse.CriticalAux
import ScalarCollapse.DomOfDev
import ScalarCollapse.DomData
import ScalarCollapse.DomLimit
import ScalarCollapse.IterateU

/-!
# Critical solutions of families are naked singularities (characteristic data)

Theorem B of `solution.md` for characteristic data. A family `S t`, `t ∈ [0,1]`, of maximal
developments of data on a light cone is given; the data are normalised and asymptotically flat of
some order `ω > 1/2`, with constants that do not depend on `t`, and the solutions depend
continuously on `t` on compact sets. If `S 0` is complete and `S 1` is not, then the critical
solution, for the supremum of all complete parameters, is a naked singularity. In particular it is
not complete, so it is not a complete solution that blows up at infinity (alternative (b) of
Kehle–Unger, Remark 1.4).

"Complete" means here that the ingoing radial null geodesics that do not end on the centre are
complete (`IngoingComplete`), which is the same as `D = Q`. For data as in the theorem this is
equivalent to future causal geodesic completeness; both directions are arguments on paper
(`solution.md`, "Completeness implies (i)", Theorem A (a), Lemma 8). The supremum is not the only
boundary point that is covered: `CriticalCheckBoundary.lean` has the statement for every parameter
that is a limit of complete parameters and is not complete, and says that the set of complete
parameters is open.

The two facts about the initial value problem are hypotheses here (`Development.Maximal`,
`ContDepAt`). For maximal developments of `C¹` data they are proved in `LocMain.lean`
(`Development.IsMaximalOf.maximal'`, `contDepAt_of_data`), so the theorem
`critical_naked_singularity_of_data` there does not need them.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- For a `Development`, completeness of the ingoing radial null geodesics that do not end on the
centre means that the solution exists on all of `Q`. -/
lemma Development.ingoingComplete_iff (S : Development) : S.IngoingComplete ↔ S.D = Q := by
  refine ⟨S.domain_eq, fun h v hv hn => absurd ?_ hn⟩
  rw [h]
  exact ⟨hv, le_rfl⟩

namespace CriticalMain

variable (S : Development)

lemma r_one_nonneg {v : ℝ} (hv : 1 ≤ v) : 0 ≤ S.r 1 v := by
  rcases hv.eq_or_lt with h | h
  · rw [← h, S.r_centre 1 (S.D_init 1 le_rfl)]
  · exact (Development.r_pos (S.D_init v hv) h).le

/-- On the initial cone `∂_r α = 4 ∂_v²(rφ)`. -/
lemma a_one (hn : S.Normalised) {v : ℝ} (hv : 1 < v) : S.a 1 v = 4 * S.P_v 1 v := by
  have h1 : HasDerivAt (fun y => S.lam 1 y) 0 v := by
    refine (hasDerivAt_const v (1 / 2 : ℝ)).congr_of_eventuallyEq ?_
    filter_upwards [lt_mem_nhds hv] with y hy
    exact hn y hy.le
  have h2 : S.lam_v 1 v = 0 := (S.lam_C1.deriv_v 1 v (S.D_init v hv.le) hv).unique h1
  unfold Development.a
  rw [h2, hn v hv.le]
  ring

lemma a_one_le (hn : S.Normalised) {ω I : ℝ} (hA : S.AsympFlatWith ω I) {v : ℝ} (hv : 1 < v) :
    |S.a 1 v| ≤ 4 * I * (1 + S.r 1 v) ^ (-(ω + 1)) := by
  have hr := r_one_nonneg S hv.le
  have h0 : 0 < 1 + S.r 1 v := by linarith
  have h1 := (hA v hv.le).2
  have h2 : 0 < (1 + S.r 1 v) ^ (ω + 1) := Real.rpow_pos_of_pos h0 _
  rw [a_one S hn hv, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 4), Real.rpow_neg h0.le,
    mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (by norm_num)
  rw [← div_eq_mul_inv, le_div_iff₀ h2]
  linarith

lemma P_one_le {ω I : ℝ} (hω : 0 ≤ ω) (hA : S.AsympFlatWith ω I) {v : ℝ} (hv : 1 ≤ v) :
    |S.P 1 v| ≤ I := by
  have hr := r_one_nonneg S hv
  have h1 := (hA v hv).1
  have h2 : 1 ≤ (1 + S.r 1 v) ^ ω := Real.one_le_rpow (by linarith) hω
  exact (le_mul_of_one_le_left (abs_nonneg _) h2).trans h1

/-- What has been proved about a complete solution whose data satisfy the uniform bounds. -/
lemma complete_facts (hn : S.Normalised) {ω I M p R1 v0 : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlatWith ω I) (hp : 1 / 2 < p) (hp1 : p ≤ 7 / 8)
    (hv0 : ∀ T : Sol, T.Gap gStar → T.MassBdd M → T.RInf →
      (∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2) →
      (∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p)) →
      ∃ us, 1 ≤ us ∧ us < v0 ∧ 20 * M ≤ T.r us v0 ∧ ∀ v, us < v → T.Z us v ≤ 1 / 50)
    (hD : S.D = Q) (hM : ∀ u v, 1 ≤ u → u ≤ v → S.m u v ≤ M)
    (hr1 : ∀ v, 1 ≤ v → S.r 1 v = (v - 1) / 2)
    (hdata : ∀ v, 1 ≤ v → R1 ≤ S.r 1 v → S.r 1 v * |S.a 1 v| ≤ S.r 1 v ^ (-p)) :
    (∀ u v, 1 ≤ u → u < v → gStar ≤ fOf (S.r u v) (S.m u v)) ∧
    (∃ us, 1 ≤ us ∧ us < v0 ∧ 20 * M ≤ S.r us v0 ∧
      ∀ v, us < v → S.r us v * |S.a us v| ≤ 1 / 50) ∧
    ∃ u1, 1 ≤ u1 ∧ Tendsto (fun v => S.r u1 v) atTop atTop ∧
      ∀ v, u1 < v → S.r u1 v * |S.a u1 v| ≤ 1 / 100 := by
  obtain ⟨T, hr, hm, hl, -, hP, hda⟩ := S.sol_of_complete hD
  have hG : T.Gap gStar := gap T
  have hMT : T.MassBdd M := fun u v hu huv => by rw [hm]; exact hM u v hu huv
  have hrT : ∀ v, 1 ≤ v → T.r 1 v = (v - 1) / 2 := fun v hv => by rw [hr]; exact hr1 v hv
  have hR : T.RInf := T.rInf_of_gap gStar_pos hG hMT (tendsto_r_one hrT)
  have hZ : ∀ u v, 1 ≤ u → u < v → T.Z u v = S.r u v * |S.a u v| := fun u v hu huv => by
    unfold Sol.Z
    rw [hr, hda u v hu huv]
  have hdT : ∀ v, 1 ≤ v → R1 ≤ T.r 1 v → T.Z 1 v ≤ T.r 1 v ^ (-p) := by
    intro v hv hRv
    rcases hv.eq_or_lt with h | h
    · subst h
      have h1 : T.r 1 1 = 0 := T.r_diag 1 le_rfl
      unfold Sol.Z
      rw [h1, zero_mul]
      exact Real.rpow_nonneg le_rfl _
    · rw [hZ 1 v le_rfl h, hr]
      rw [hr] at hRv
      exact hdata v hv hRv
  have hlT : ∀ v, 1 ≤ v → T.lam 1 v = 1 / 2 := fun v hv => by rw [hl]; exact hn v hv
  refine ⟨fun u v hu huv => ?_, ?_, ?_⟩
  · have h1 := hG u v hu huv
    unfold Sol.f at h1
    rwa [hr, hm] at h1
  · obtain ⟨us, h1, h2, h3, h4⟩ := hv0 T hG hMT hR hrT hdT
    refine ⟨us, h1, h2, by rw [← hr]; exact h3, fun v hv => ?_⟩
    rw [← hZ us v h1 hv]
    exact h4 v hv
  · obtain ⟨u1, h1, h2⟩ := T.exists_tiny hp hp1 hMT hrT hlT ⟨R1, hdT⟩
      ⟨2 * I, fun v hv => by
        have h3 := hP 1 v le_rfl hv
        rw [hlT v hv.le] at h3
        have h4 : T.al 1 v = 2 * S.P 1 v := by linarith
        rw [h4, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2)]
        exact mul_le_mul_of_nonneg_left (P_one_le S (by linarith) hA hv.le) (by norm_num)⟩
      (by norm_num : (0 : ℝ) < 1 / 100)
    refine ⟨u1, h1, by rw [← hr]; exact hR u1 h1, fun v hv => ?_⟩
    rw [← hZ u1 v h1 hv]
    exact h2 v hv

/-- The family in the internal form. -/
theorem exists_fam (S : ℝ → Development) (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I) :
    ∃ (T : ℝ → DSol) (M p R1 v0 : ℝ), Fam (Icc 0 1) T M p R1 v0 ∧ ∀ t, (T t).D = (S t).D ∧
      (T t).r = (S t).r ∧ (T t).nu = (S t).nu ∧ (T t).m = (S t).m := by
  choose T hD hr hl hnu hm hda using fun t => (S t).exists_dsol
  obtain ⟨M, p, R1, hM1, hp, hp1, hdat⟩ := DSol.data_uniform (K := 4 * I) hω
  obtain ⟨v0, -, hv0⟩ := good_cone_uniform (R1 := R1) gStar_pos gStar_lt_one hM1
    (by linarith : 0 < p)
  have hdat' : ∀ t ∈ Icc (0 : ℝ) 1, (T t).MassBdd M ∧
      (∀ v, 1 ≤ v → (T t).r 1 v = (v - 1) / 2) ∧
      ∀ v, 1 ≤ v → R1 ≤ (T t).r 1 v → (T t).Z 1 v ≤ (T t).r 1 v ^ (-p) := fun t ht =>
    hdat (T t) (fun v hv => by rw [hl]; exact hn t ht v hv)
      (fun v hv => by rw [hda, hr]; exact a_one_le (S t) (hn t ht) (hA t ht) hv)
  have hZ : ∀ t u v, (T t).Z u v = (S t).r u v * |(S t).a u v| := fun t u v => by
    unfold DSol.Z
    rw [hr, hda]
  have hfacts : ∀ t ∈ Icc (0 : ℝ) 1, (T t).D = Q → _ := fun t ht hQ =>
    complete_facts (S t) (hn t ht) hω (hA t ht) hp hp1 hv0 (by rw [← hD]; exact hQ)
      (fun u v hu huv => by
        rw [← hm]
        exact (hdat' t ht).1 u v (by rw [hQ]; exact ⟨hu, huv⟩))
      (fun v hv => by rw [← hr]; exact (hdat' t ht).2.1 v hv)
      (fun v hv hRv => by
        rw [← hZ, ← hr]
        rw [← hr] at hRv
        exact (hdat' t ht).2.2 v hv hRv)
  refine ⟨T, M, p, R1, v0, ⟨hM1, hp, hp1, ?_, ?_, fun t ht => (hdat' t ht).1,
    fun t ht => ?_, fun t ht => (hdat' t ht).2.2, ?_, ?_, ?_⟩,
    fun t => ⟨hD t, hr t, hnu t, hm t⟩⟩
  · intro t ht u1 v1 h1 h2 h3 h4
    rw [hD]
    refine hmax t ht u1 v1 h1 h2 (fun u v a b c d => by rw [← hD]; exact h3 u v a b c d) ?_
    rw [← hda]
    exact h4
  · intro t0 ht0 u0 v0 h0 ε hε
    rw [hD] at h0
    filter_upwards [hdep t0 ht0 u0 v0 h0 ε hε] with t ht
    refine ⟨by rw [hD]; exact ht.1, fun u v a b c d => ?_⟩
    rw [hr, hr, hm, hm, hda, hda]
    exact ht.2 u v a b c d
  · have h1 : Tendsto (fun v : ℝ => (v - 1) / 2) atTop atTop :=
      (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id).atTop_div_const (by norm_num)
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop (1 : ℝ)] with v hv
    exact ((hdat' t ht).2.1 v hv).symm
  · intro t ht hQ u v hu huv
    have h1 := (hfacts t ht hQ).1 u v hu huv
    unfold DSol.f
    rwa [hr, hm]
  · intro t ht hQ
    obtain ⟨us, h1, h2, h3, h4⟩ := (hfacts t ht hQ).2.1
    exact ⟨us, h1, h2, by rw [hr]; exact h3, fun v hv => by rw [hZ]; exact h4 v hv⟩
  · intro t ht hQ
    obtain ⟨u1, h1, h2, h3⟩ := (hfacts t ht hQ).2.2
    exact ⟨u1, h1, by rw [hr]; exact h2, fun v hv => by rw [hZ]; exact h3 v hv⟩

end CriticalMain

/-- A solution of the family that is a limit of complete solutions and also a limit of solutions
that are not complete is a naked singularity. -/
theorem boundary_naked_singularity (S : ℝ → Development)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (h1 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).IngoingComplete)
    (h2 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ¬ (S s).IngoingComplete) :
    ∃ us, (S t0).NakedSingularity us := by
  obtain ⟨T, M, p, R1, v0, H, hT⟩ := CriticalMain.exists_fam S hmax hdep hn hω hA
  have hiff : ∀ s, (S s).IngoingComplete ↔ (T s).D = Q := fun s => by
    rw [(S s).ingoingComplete_iff, (hT s).1]
  have hne : (T t0).D ≠ Q := by
    intro hQ
    refine h2 ?_
    filter_upwards [H.isOpen ht0 hQ] with s hs
    rw [not_not, hiff]
    exact hs
  obtain ⟨us, a1, a2, a3, a4, ⟨B, a5⟩, a6⟩ :=
    H.naked ht0 (h1.mono (fun s hs => (hiff s).1 hs)) hne
  obtain ⟨b1, b2, b3, b4⟩ := hT t0
  refine ⟨us, a1, by rw [← b1]; exact a2, fun u v huv hlt => ?_, fun u hu hus => ?_,
    ⟨B, fun u v hu hus huv => ?_⟩, fun C ε hε => ?_⟩
  · have h3 := a3 u v (by rw [b1]; exact huv) hlt
    unfold DSol.f fOf at h3
    rwa [b2, b4] at h3
  · rw [← b2]
    exact a4 u hu hus
  · have h3 := a5 u v hu hus huv
    unfold DSol.ga DSol.f fOf at h3
    rw [b2, b3, b4] at h3
    exact h3
  · obtain ⟨u, v, c1, c2, c3, c4, c5⟩ := a6 C ε hε
    rw [b2, b4] at c5
    rw [b1] at c1
    exact ⟨u, v, c1, c2, c3, c4, c5⟩

/-- **Theorem B for characteristic data.** The critical solution of the family is a naked
singularity. -/
theorem critical_naked_singularity (S : ℝ → Development)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I)
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})).NakedSingularity us := by
  set A : Set ℝ := {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete} with hAdef
  have h0A : (0 : ℝ) ∈ A := ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hbdd : BddAbove A := ⟨1, fun t ht => ht.1.2⟩
  have hs0 : 0 ≤ sSup A := le_csSup hbdd h0A
  have hs1 : sSup A ≤ 1 := csSup_le ⟨0, h0A⟩ (fun t ht => ht.1.2)
  refine boundary_naked_singularity S hmax hdep hn hω hA ⟨hs0, hs1⟩ ?_ ?_
  · -- complete parameters accumulate at the supremum
    have h2 : sSup A ∈ closure A := csSup_mem_closure ⟨0, h0A⟩ hbdd
    rw [mem_closure_iff_frequently] at h2
    rw [frequently_nhdsWithin_iff]
    exact h2.mono (fun t ht => ⟨ht.2, ht.1⟩)
  · -- after the supremum there are none
    rcases hs1.eq_or_lt with h | h
    · rw [h]
      intro hev
      have h3 := hev.self_of_nhdsWithin ⟨zero_le_one, le_rfl⟩
      exact h3 h1
    · intro hev
      have h3 : ∀ᶠ t in 𝓝[>] sSup A, t ∈ Ioc (sSup A) 1 := Ioc_mem_nhdsGT h
      have h4 : 𝓝[>] sSup A ≤ 𝓝[Icc (0 : ℝ) 1] sSup A := by
        refine le_inf nhdsWithin_le_nhds (le_principal_iff.2 ?_)
        filter_upwards [h3] with t ht
        exact ⟨hs0.trans ht.1.le, ht.2⟩
      have h5 : ∀ᶠ t in 𝓝[>] sSup A, ¬ ¬ (S t).IngoingComplete := h4 hev
      obtain ⟨t, ht1, ht2⟩ := (h5.and h3).exists
      rw [not_not] at ht1
      exact absurd (le_csSup hbdd (⟨⟨hs0.trans ht2.1.le, ht2.2⟩, ht1⟩ : t ∈ A))
        (not_le.2 ht2.1)

end ScalarCollapse
