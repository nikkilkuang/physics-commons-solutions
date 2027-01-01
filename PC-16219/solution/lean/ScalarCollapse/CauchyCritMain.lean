import ScalarCollapse.CauchyNear
import ScalarCollapse.CauchyShift
import ScalarCollapse.CauchyCont
import ScalarCollapse.CauchyPartA
import ScalarCollapse.CauchyFull
import ScalarCollapse.DomLimit

/-!
# Critical solutions of families of Cauchy data on `ℝ³` are naked singularities

Theorem B of `solution.md` for Cauchy data. A family `S t`, `t ∈ [0,1]`, of maximal developments of
spherically symmetric Cauchy data on `ℝ³` with a regular centre is given; the data are
asymptotically flat with constants that do not depend on `t`, and the solutions depend continuously
on `t` on compact sets. If `S 0` is complete and `S 1` is not, then the critical solution, for the
supremum of all complete parameters, is a naked singularity. In particular it is not complete, so
it is not a complete solution that blows up at infinity (alternative (b) of Kehle–Unger, Remark 1.4).

"Complete" means here that the radial null geodesics are complete to the future
(`CauchyDev.Complete`). For the data considered here this is equivalent to future causal geodesic
completeness (`CauchyGeodesicComplete.lean`). So the supremum in the theorem is the supremum of the
parameters with a future causally geodesically complete development. What a
`NakedSingularity` is (not complete, inextendible, and so on) is proved in `CauchyNaked.lean`. The
proof covers every parameter in `[0,1]` that is a limit of complete and of not complete parameters
(`boundary_naked_singularity`), not only the supremum.

The facts about the initial value problem are hypotheses here (`CauchyDev.Maximal`,
`CauchyDev.ContDepAt`). They are proved on paper, not in Lean, see `CauchyCrit.lean`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

namespace CauchyCritMain

variable {S : CauchyDev}

/-! ### Constants -/

/-- The fall-off conditions of order `ω` imply those of a smaller order. -/
lemma asympFlatWith_mono {ω ω' K s0 : ℝ} (hs0 : 1 ≤ s0) (h : ω' ≤ ω)
    (hA : S.AsympFlatWith ω K s0) : S.AsympFlatWith ω' K s0 := by
  intro s hs
  have hs1 : 1 ≤ s := hs0.trans hs
  obtain ⟨a1, a2, a3, a4, a5, a6, a7, a8⟩ := hA s hs
  have h1 : s ^ ω' ≤ s ^ ω := Real.rpow_le_rpow_of_exponent_le hs1 h
  have h2 : s ^ (ω' + 1) ≤ s ^ (ω + 1) := Real.rpow_le_rpow_of_exponent_le hs1 (by linarith)
  exact ⟨a1, a2, a3, a4, (mul_le_mul_of_nonneg_right h1 (abs_nonneg _)).trans a5,
    (mul_le_mul_of_nonneg_right h1 (abs_nonneg _)).trans a6,
    (mul_le_mul_of_nonneg_right h1 (abs_nonneg _)).trans a7,
    (mul_le_mul_of_nonneg_right h2 (abs_nonneg _)).trans a8⟩

/-- `r |∂_r α| ≤ r^{-p}` for large `r`, from the decay in `v` of order `ω > p`. -/
lemma data_const {ω p C : ℝ} (hC : 1 ≤ C) (hω : 0 < ω) (hp : p < ω) : ∃ R, 1 ≤ R ∧
    ∀ r v a : ℝ, R ≤ r → 0 < v → r ≤ C * v → |a| ≤ C * v ^ (-(1 + ω)) →
      r * |a| ≤ r ^ (-p) := by
  have h1 : ∀ᶠ x : ℝ in atTop, C ^ (2 + ω) ≤ x ^ (ω - p) :=
    (tendsto_rpow_atTop (by linarith)).eventually_ge_atTop _
  obtain ⟨R, hR⟩ := eventually_atTop.1 h1
  refine ⟨max 1 R, le_max_left _ _, fun r v a hr hv hrv ha => ?_⟩
  have hr1 : 1 ≤ r := (le_max_left _ _).trans hr
  have hr0 : 0 < r := by linarith
  have hC0 : 0 < C := by linarith
  have h2 := hR r ((le_max_right _ _).trans hr)
  have h3 : v ^ (-(1 + ω)) ≤ (r / C) ^ (-(1 + ω)) :=
    Real.rpow_le_rpow_of_nonpos (by positivity) ((div_le_iff₀ hC0).2 (by linarith)) (by linarith)
  have h4 : (r / C) ^ (-(1 + ω)) = C ^ (1 + ω) * r ^ (-(1 + ω)) := by
    rw [Real.div_rpow hr0.le hC0.le, Real.rpow_neg hC0.le, div_inv_eq_mul, mul_comm]
  have h5 : r * |a| ≤ r * (C * (C ^ (1 + ω) * r ^ (-(1 + ω)))) := by
    rw [h4] at h3
    exact mul_le_mul_of_nonneg_left (ha.trans (mul_le_mul_of_nonneg_left h3 hC0.le)) hr0.le
  refine h5.trans ?_
  have e1 : C ^ (2 + ω) = C * C ^ (1 + ω) := by
    have h : (2 : ℝ) + ω = 1 + (1 + ω) := by ring
    rw [h, Real.rpow_add hC0 1 (1 + ω), Real.rpow_one]
  have e2 : r * r ^ (-(1 + ω)) = r ^ (-ω) := by
    have h : -ω = 1 + -(1 + ω) := by ring
    rw [h, Real.rpow_add hr0 1 (-(1 + ω)), Real.rpow_one]
  have e3 : r ^ (-p) = r ^ (ω - p) * r ^ (-ω) := by
    rw [← Real.rpow_add hr0]
    congr 1
    ring
  have h6 : r * (C * (C ^ (1 + ω) * r ^ (-(1 + ω)))) = C ^ (2 + ω) * r ^ (-ω) := by
    rw [e1, ← e2]
    ring
  rw [h6, e3]
  exact mul_le_mul_of_nonneg_right h2 (Real.rpow_nonneg hr0.le _)

/-! ### Members of the family near `t0` -/

/-- The conclusion of `near_uniform` for one development. -/
def Near (S : CauchyDev) (V M C ω : ℝ) : Prop :=
  (∀ v, 0 ≤ v → S.Good 0 v) ∧ (∀ v, 0 ≤ v → S.m 0 v ≤ M) ∧
    ∀ v, V ≤ v → v ≤ C * S.r 0 v ∧ S.r 0 v ≤ C * v ∧
      |S.al 0 v| ≤ C * v ^ (-ω) ∧ |S.da 0 v| ≤ C * v ^ (-(1 + ω))

lemma Good.mem {u v : ℝ} (hG : S.Good u v) (hu : 0 ≤ u) (huv : u ≤ v) : (u, v) ∈ S.D :=
  (hG u v ⟨by show 0 ≤ u + v; linarith, huv⟩ le_rfl le_rfl).1

lemma r_le_v {u v v' : ℝ} (hG : S.Good u v') (hu : 0 ≤ u) (huv : u ≤ v) (hv : v ≤ v') :
    S.r u v ≤ S.r u v' := by
  have h : (u, v') ∈ S.D := Good.mem hG hu (huv.trans hv)
  have hmem : ∀ y ∈ Icc v v', (u, y) ∈ S.D := fun y hy => S.mem_v h (by linarith) huv hy
  exact le_of_deriv_nonneg (F := fun y => S.r u y) (F' := fun y => S.lam u y) hv
    (S.cont_line_v S.r_C1.cont h (by linarith) huv)
    (fun y hy => S.r_C1.deriv_v u y (hmem y ⟨hy.1.le, hy.2.le⟩) (by linarith [hy.1])
      (by linarith [hy.1]))
    (fun y hy => (hG u y (S.D_sub (hmem y ⟨hy.1.le, hy.2.le⟩)) le_rfl hy.2.le).2.le)

lemma m_anti {u v : ℝ} (hG : S.Good u v) (hu : 0 ≤ u) (huv : u ≤ v) : S.m u v ≤ S.m 0 v := by
  have h : (u, v) ∈ S.D := Good.mem hG hu huv
  have h0 : 0 ≤ 0 + v := by linarith
  have hmem : ∀ x ∈ Icc 0 u, (x, v) ∈ S.D := fun x hx => S.mem_u h h0 hx
  exact le_of_deriv_nonpos (F := fun x => S.m x v) hu (S.cont_line_u S.m_C1E.cont h h0)
    (fun x hx => S.m_u (hmem x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1]) (by linarith [hx.2]))
    (fun x hx => by
      have h1 := (hG x v (S.D_sub (hmem x ⟨hx.1.le, hx.2.le⟩)) hx.2.le le_rfl).2
      have h2 := S.Om_pos x v (hmem x ⟨hx.1.le, hx.2.le⟩)
      have : 0 ≤ 2 * S.r x v ^ 2 * S.lam x v * S.φu x v ^ 2 / S.Om x v := by positivity
      linarith)

lemma tendsto_r_near {V M C ω : ℝ} (hC : 1 ≤ C) (hN : Near S V M C ω) :
    Tendsto (fun v => S.r 0 v) atTop atTop := by
  have hC0 : 0 < C := by linarith
  refine tendsto_atTop_mono' atTop ?_ (tendsto_id.atTop_div_const hC0)
  filter_upwards [eventually_ge_atTop V] with v hv
  rw [id, div_le_iff₀ hC0]
  linarith [(hN.2.2 v hv).1]

/-- The decay of `∂_r α` on the cone `{u = 0}`, in terms of `r`. -/
lemma data_le {V M C ω p R R1 : ℝ} (hV : 1 ≤ V) (hN : Near S V M C ω)
    (hR : ∀ r v a : ℝ, R ≤ r → 0 < v → r ≤ C * v → |a| ≤ C * v ^ (-(1 + ω)) → r * |a| ≤ r ^ (-p))
    (h1 : C * V < R1) (h2 : R ≤ R1) {v : ℝ} (hv : 0 ≤ v) (hr : R1 ≤ S.r 0 v) :
    S.r 0 v * |S.da 0 v| ≤ S.r 0 v ^ (-p) := by
  have hVv : V ≤ v := by
    by_contra h
    push Not at h
    have h3 := r_le_v (hN.1 V (by linarith)) le_rfl hv h.le
    have h4 := (hN.2.2 V le_rfl).2.1
    linarith
  obtain ⟨-, h3, -, h4⟩ := hN.2.2 v hVv
  exact hR _ v _ (h2.trans hr) (by linarith) h3 h4

/-- `α` is bounded on the cone `{u = 0}` of a complete member. -/
lemma al_bdd {V M C ω : ℝ} (hV : 1 ≤ V) (hC : 1 ≤ C) (hω : 0 < ω) (hN : Near S V M C ω)
    (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) :
    ∃ C0, ∀ v, 0 < v → |S.al 0 v| ≤ C0 := by
  have h0V : (0, V) ∈ S.D := Good.mem (hN.1 V (by linarith)) le_rfl (by linarith)
  have h1 := S.cont_line_v (v0 := 0) (S.al_C1E (fun u v h => hl u v (S.D_sub h))).cont h0V
    (by linarith) le_rfl
  obtain ⟨C1, hC1⟩ := isCompact_Icc.exists_bound_of_continuousOn h1
  refine ⟨max C C1, fun v hv => ?_⟩
  rcases le_total v V with h | h
  · have h2 := hC1 v ⟨hv.le, h⟩
    rw [Real.norm_eq_abs] at h2
    exact h2.trans (le_max_right _ _)
  · refine (hN.2.2 v h).2.2.1.trans (le_trans ?_ (le_max_left _ _))
    exact mul_le_of_le_one_right (by linarith)
      (Real.rpow_le_one_of_one_le_of_nonpos (by linarith) (by linarith))

/-- A development that covers `{u < us}` and has the region `{u < us}` good cannot contain a point
with `u ≥ us`: otherwise `(us, us)` would be a good point. -/
lemma good_corner {us : ℝ} (hus : 0 < us) (hin : ∀ u v, (u, v) ∈ E → u < us → S.Good u v)
    (h : (us, us) ∈ S.D) : S.Good us us := by
  have hl0 : 0 ≤ S.lam us us := by
    have h0 : 0 ≤ 0 + us := by linarith
    have hc := S.cont_line_u S.lam_C1.cont h h0
    have hc1 := (hc us ⟨hus.le, le_rfl⟩).mono_left
      (nhdsWithin_mono us (show Ico 0 us ⊆ Icc 0 us from Ico_subset_Icc_self))
    have := right_nhdsWithin_Ico_neBot hus
    refine ge_of_tendsto hc1 ?_
    filter_upwards [self_mem_nhdsWithin] with x hx
    have hxE : (x, us) ∈ E := ⟨by show 0 ≤ x + us; linarith [hx.1], hx.2.le⟩
    exact (hin x us hxE hx.2 x us hxE le_rfl le_rfl).2.le
  have hl1 : 0 < S.lam us us := by
    refine lt_of_le_of_ne hl0 (fun h1 => ?_)
    have h2 := S.lam_mul_nu_centre h
    rw [← h1, zero_mul] at h2
    have h3 := S.Om_pos us us h
    linarith
  intro x y hxy hx hy
  rcases hx.eq_or_lt with h1 | h1
  · have h2 : y = us := le_antisymm hy (by rw [← h1]; exact hxy.2)
    rw [h1, h2]
    exact ⟨h, hl1⟩
  · exact hin x y hxy h1 x y hxy le_rfl le_rfl

end CauchyCritMain

open CauchyCritMain

/-- A development of the family that is a limit of complete developments and also a limit of
developments that are not complete is a naked singularity. -/
theorem boundary_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0) {t0 : ℝ} (ht0 : t0 ∈ Icc (0 : ℝ) 1)
    (h1 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, (S s).Complete)
    (h2 : ∃ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, ¬ (S s).Complete) :
    ∃ us, (S t0).NakedSingularity us := by
  -- an order smaller than one
  obtain ⟨ω', hω', hω1, hωω⟩ : ∃ ω', 1 / 2 < ω' ∧ ω' ≤ 3 / 4 ∧ ω' ≤ ω :=
    ⟨min ω (3 / 4), lt_min hω (by norm_num), min_le_right _ _, min_le_left _ _⟩
  have hA' : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω' K s0 := fun t ht =>
    asympFlatWith_mono hs0 hωω (hA t ht)
  -- the constants
  obtain ⟨V, M, C, hV, hM, hC, hev⟩ :=
    near_uniform S hmax ht0 (hdep t0 ht0) hω' (by linarith) hK hs0 hA' h1
  obtain ⟨p, hp⟩ : ∃ p, p = (1 / 2 + ω') / 2 := ⟨_, rfl⟩
  have hp1 : 1 / 2 < p := by linarith
  have hp2 : p < ω' := by linarith
  have hp3 : p ≤ 7 / 8 := by linarith
  obtain ⟨R, -, hR⟩ := data_const hC (by linarith : 0 < ω') hp2
  obtain ⟨R1, hRa, hRb⟩ : ∃ R1, C * V < R1 ∧ R ≤ R1 :=
    ⟨max (C * V + 1) R, lt_of_lt_of_le (lt_add_one _) (le_max_left _ _), le_max_right _ _⟩
  obtain ⟨ρ0, hρ0, hcf⟩ := complete_facts (R1 := R1) hM hp1 hp3
  obtain ⟨V2, hV2, hV2ρ⟩ : ∃ V2, V ≤ V2 ∧ C * (ρ0 + 1) ≤ V2 :=
    ⟨max V (C * (ρ0 + 1)), le_max_left _ _, le_max_right _ _⟩
  have hC0 : 0 < C := by linarith
  -- the parameters near `t0`
  obtain ⟨J, hJ⟩ : ∃ J : Set ℝ, J = {t | Near (S t) V M C ω'} ∩ Icc (0 : ℝ) 1 := ⟨_, rfl⟩
  have hJn : 𝓝[J] t0 = 𝓝[Icc (0 : ℝ) 1] t0 := by
    rw [hJ]
    exact nhdsWithin_inter_of_mem hev
  have ht0J : t0 ∈ J := by
    rw [hJ]
    exact ⟨hev.self_of_nhdsWithin ht0, ht0⟩
  have hJN : ∀ t ∈ J, Near (S t) V M C ω' := fun t ht => by rw [hJ] at ht; exact ht.1
  have hJI : ∀ t ∈ J, t ∈ Icc (0 : ℝ) 1 := fun t ht => by rw [hJ] at ht; exact ht.2
  -- what is known about the members with `D = E`
  have hfacts : ∀ t ∈ J, (S t).D = E → (∀ u v, (u, v) ∈ E → 0 < (S t).lam u v) → _ :=
    fun t ht hD hl => hcf (S t) hD hl (tendsto_r_near hC (hJN t ht)) (hJN t ht).2.1
      (fun v hv hr => data_le hV (hJN t ht) hR hRa hRb hv.le hr)
      (al_bdd hV hC (by linarith) (hJN t ht) hl)
  -- the parts `{u ≥ 0}`, shifted by one
  have hT : ∀ t, ∃ T : DSol, t ∈ J →
      T.D = {p | 1 ≤ p.1 ∧ p.1 ≤ p.2 ∧ (S t).Good (p.1 - 1) (p.2 - 1)} ∧
      (∀ u v, T.r u v = (S t).r (u - 1) (v - 1)) ∧ (∀ u v, T.m u v = (S t).m (u - 1) (v - 1)) ∧
      (∀ u v, T.lam u v = (S t).lam (u - 1) (v - 1)) ∧
      (∀ u v, T.nu u v = (S t).nu (u - 1) (v - 1)) ∧
      ∀ u v, (u, v) ∈ T.D → T.da u v = (S t).da (u - 1) (v - 1) := by
    intro t
    by_cases h : t ∈ J
    · obtain ⟨T, hT⟩ := (S t).exists_dsol (hJN t h).1
      exact ⟨T, fun _ => hT⟩
    · obtain ⟨T, -⟩ := (S t0).exists_dsol (hJN t0 ht0J).1
      exact ⟨T, fun h' => absurd h' h⟩
  choose T hT using hT
  -- completeness in terms of the domains
  have hfull : ∀ t ∈ J, (S t).Complete → (T t).D = Q := by
    intro t ht hc
    obtain ⟨hD, hl⟩ := full (S t) hc.1 hc.2
    rw [(hT t ht).1]
    ext p
    exact ⟨fun h => ⟨h.1, h.2.1⟩,
      fun h => ⟨h.1, h.2, fun u v huv _ _ => ⟨by rw [hD]; exact huv, hl u v huv⟩⟩⟩
  have hfull' : ∀ t ∈ J, (T t).D = Q →
      (S t).D = E ∧ ∀ u v, (u, v) ∈ E → 0 < (S t).lam u v := by
    intro t ht hQ
    have hgood : ∀ u v, (u, v) ∈ E → (u, v) ∈ (S t).D ∧ 0 < (S t).lam u v := by
      intro u v huv
      have e1 : 0 ≤ u + v := huv.1
      have e2 : u ≤ v := huv.2
      rcases le_total u 0 with h | h
      · exact (hJN t ht).1 v (by linarith) u v huv h le_rfl
      · have h3 : ((u + 1, v + 1) : ℝ × ℝ) ∈ (T t).D := by
          rw [hQ]
          exact ⟨by show 1 ≤ u + 1; linarith, by show u + 1 ≤ v + 1; linarith⟩
        rw [(hT t ht).1] at h3
        exact h3.2.2 u v huv (by show u ≤ u + 1 - 1; linarith) (by show v ≤ v + 1 - 1; linarith)
    exact ⟨Subset.antisymm (S t).D_sub (fun p hp => (hgood p.1 p.2 hp).1),
      fun u v h => (hgood u v h).2⟩
  have hcompl : ∀ t ∈ J, (T t).D = Q → (S t).Complete := by
    intro t ht hQ
    obtain ⟨hD, hl⟩ := hfull' t ht hQ
    refine complete_of_full (S t) hD hl ⟨s0, fun s hs => ?_⟩ (hfacts t ht hD hl).2.2.2
    have h3 := (hA t (hJI t ht) s hs).2.2.1
    have h4 : 0 < 1 / K := by positivity
    linarith
  -- the family in the internal form
  have H : Fam J T M p R1 (V2 + 1) := by
    refine ⟨hM, hp1, hp3, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · -- the continuation criterion
      intro t ht u1 v1 hu1 huv1 hmem hbd
      obtain ⟨b1, -, -, -, -, b6⟩ := hT t ht
      obtain ⟨C1, hC1⟩ := hbd
      have h3 : (S t).Good (u1 - 1) (v1 - 1) := by
        refine (S t).continuation (hmax t (hJI t ht)) (hJN t ht).1 (by linarith) (by linarith)
          (fun u v hu huu huv hvv => ?_) ⟨C1, fun u v hu huu huv hvv => ?_⟩
        · have h4 := hmem (u + 1) (v + 1) (by linarith) (by linarith) (by linarith) (by linarith)
          rw [b1] at h4
          have h5 := h4.2.2
          simpa only [add_sub_cancel_right] using h5
        · have h4 := hmem (u + 1) (v + 1) (by linarith) (by linarith) (by linarith) (by linarith)
          have h5 := hC1 (u + 1) (v + 1) (by linarith) (by linarith) (by linarith) (by linarith)
          rw [b6 _ _ h4, add_sub_cancel_right, add_sub_cancel_right] at h5
          exact h5
      rw [b1]
      exact ⟨hu1.le, huv1, h3⟩
    · -- continuous dependence
      intro t1 ht1 u0 v0 h0 ε hε
      obtain ⟨b1, b2, b3, -, -, b6⟩ := hT t1 ht1
      have h0' := h0
      rw [b1] at h0'
      obtain ⟨c1, c2, c3⟩ := h0'
      have c1' : 1 ≤ u0 := c1
      have c2' : u0 ≤ v0 := c2
      have c4 : (u0 - 1, v0 - 1) ∈ (S t1).D := Good.mem c3 (by show 0 ≤ u0 - 1; linarith)
        (by show u0 - 1 ≤ v0 - 1; linarith)
      have h5 := (hdep t1 (hJI t1 ht1)).after (u0 - 1) (v0 - 1) (by linarith) c4
        (fun u v a b c => (c3 u v a b c).2) ε hε
      have h6 : 𝓝[J] t1 ≤ 𝓝[Icc (0 : ℝ) 1] t1 := nhdsWithin_mono t1 hJI
      filter_upwards [h6 h5, self_mem_nhdsWithin] with t ht htJ
      obtain ⟨d1, d2, d3⟩ := ht
      obtain ⟨e1, e2, e3, -, -, e6⟩ := hT t htJ
      have hG : (S t).Good (u0 - 1) (v0 - 1) := fun u v a b c =>
        ⟨(S t).D_past _ _ u v d1 a b c, d2 u v a b c⟩
      have hm : (u0, v0) ∈ (T t).D := by
        rw [e1]
        exact ⟨c1, c2, hG⟩
      refine ⟨hm, fun u v a b c d => ?_⟩
      have f1 : (u, v) ∈ (T t).D := (T t).D_past u0 v0 u v hm a b c d
      have f2 : (u, v) ∈ (T t1).D := (T t1).D_past u0 v0 u v h0 a b c d
      rw [e2, b2, e3, b3, e6 u v f1, b6 u v f2]
      exact d3 (u - 1) (v - 1) (by linarith) (by linarith) (by linarith) (by linarith)
    · -- the mass
      intro t ht u v huv
      obtain ⟨b1, -, b3, -, -, -⟩ := hT t ht
      rw [b1] at huv
      obtain ⟨c1, c2, c3⟩ := huv
      have c1' : 1 ≤ u := c1
      have c2' : u ≤ v := c2
      rw [b3]
      exact (m_anti c3 (by show 0 ≤ u - 1; linarith) (by show u - 1 ≤ v - 1; linarith)).trans
        ((hJN t ht).2.1 _ (by show 0 ≤ v - 1; linarith))
    · -- `r → ∞` on the initial cone
      intro t ht
      have h3 := (tendsto_r_near hC (hJN t ht)).comp
        (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id)
      refine h3.congr (fun v => ?_)
      rw [(hT t ht).2.1, sub_self, sub_eq_add_neg]
      rfl
    · -- the data
      intro t ht v hv hr
      have hm : (1, v) ∈ (T t).D := (T t).D_init v hv
      unfold DSol.Z
      rw [(hT t ht).2.1, (hT t ht).2.2.2.2.2 1 v hm, sub_self]
      rw [(hT t ht).2.1, sub_self] at hr
      exact data_le hV (hJN t ht) hR hRa hRb (by linarith) hr
    · -- the gap
      intro t ht hQ u v hu huv
      obtain ⟨hD, hl⟩ := hfull' t ht hQ
      have h3 := (hfacts t ht hD hl).1 (u - 1) (v - 1) (by linarith) (by linarith)
      unfold DSol.f fOf
      rw [(hT t ht).2.1, (hT t ht).2.2.1]
      exact h3
    · -- the good cone
      intro t ht hQ
      obtain ⟨hD, hl⟩ := hfull' t ht hQ
      obtain ⟨us, vs, c1, c2, c3, c4, c5⟩ := (hfacts t ht hD hl).2.1
      have hvs : vs < V2 := by
        by_contra h
        push Not at h
        have h3 := r_le_v ((hJN t ht).1 vs (by linarith)) le_rfl (by linarith) h
        have h4 := ((hJN t ht).2.2 V2 hV2).1
        have h5 : C * (S t).r 0 V2 ≤ C * ρ0 := mul_le_mul_of_nonneg_left (by linarith) hC0.le
        linarith
      have hgood : ∀ u v, (S t).Good u v := fun u v x y hxy _ _ =>
        ⟨by rw [hD]; exact hxy, hl x y hxy⟩
      refine ⟨us + 1, by linarith, by linarith, ?_, fun v hv => ?_⟩
      · rw [(hT t ht).2.1, add_sub_cancel_right, add_sub_cancel_right]
        exact c4.trans (r_le_v (hgood us V2) c1 c2.le hvs.le)
      · have hm : (us + 1, v) ∈ (T t).D := by
          rw [hQ]
          exact ⟨by show 1 ≤ us + 1; linarith, hv.le⟩
        unfold DSol.Z
        rw [(hT t ht).2.1, (hT t ht).2.2.2.2.2 _ _ hm, add_sub_cancel_right]
        exact c5 (v - 1) (by linarith)
    · -- a cone on which `Z` is small
      intro t ht hQ
      obtain ⟨hD, hl⟩ := hfull' t ht hQ
      obtain ⟨u1, c1, c2⟩ := (hfacts t ht hD hl).2.2.1
      have h3 := ((hfacts t ht hD hl).2.2.2 u1 c1).comp
        (tendsto_atTop_add_const_right atTop (-1 : ℝ) tendsto_id)
      refine ⟨u1 + 1, by linarith, h3.congr (fun v => ?_), fun v hv => ?_⟩
      · rw [(hT t ht).2.1, add_sub_cancel_right, sub_eq_add_neg]
        rfl
      · have hm : (u1 + 1, v) ∈ (T t).D := by
          rw [hQ]
          exact ⟨by show 1 ≤ u1 + 1; linarith, hv.le⟩
        unfold DSol.Z
        rw [(hT t ht).2.1, (hT t ht).2.2.2.2.2 _ _ hm, add_sub_cancel_right]
        exact c2 (v - 1) (by linarith)
  -- `t0` is a limit of complete parameters, and not complete
  have h1' : ∃ᶠ s in 𝓝[J] t0, (T s).D = Q := by
    rw [hJn]
    have h3 : ∀ᶠ s in 𝓝[Icc (0 : ℝ) 1] t0, s ∈ J := by
      rw [← hJn]
      exact self_mem_nhdsWithin
    exact (h1.and_eventually h3).mono (fun s hs => hfull s hs.2 hs.1)
  have hne : (T t0).D ≠ Q := by
    intro hQ
    have h3 := H.isOpen ht0J hQ
    refine h2 ?_
    rw [← hJn]
    filter_upwards [h3, self_mem_nhdsWithin] with s hs hsJ
    exact not_not.2 (hcompl s hsJ hs)
  obtain ⟨us', a1, a2, a3, a4, ⟨B, a5⟩, a6⟩ := H.naked ht0J h1' hne
  obtain ⟨b1, b2, b3, -, b5, -⟩ := hT t0 ht0J
  have hN := hJN t0 ht0J
  obtain ⟨us, hus⟩ : ∃ us, us = us' - 1 := ⟨_, rfl⟩
  have hus0 : 0 < us := by linarith
  -- the domain
  have hin : ∀ u v, (u, v) ∈ E → u < us → (S t0).Good u v := by
    intro u v huv hu
    have e1 : 0 ≤ u + v := huv.1
    have e2 : u ≤ v := huv.2
    rcases le_total u 0 with h | h
    · exact fun x y hxy hx hy => hN.1 v (by linarith) x y hxy (hx.trans h) hy
    · have h3 : ((u + 1, v + 1) : ℝ × ℝ) ∈ (T t0).D := by
        rw [a2]
        exact ⟨by show 1 ≤ u + 1; linarith, by show u + 1 < us'; linarith,
          by show u + 1 ≤ v + 1; linarith⟩
      rw [b1] at h3
      have h4 := h3.2.2
      simpa only [add_sub_cancel_right] using h4
  have hmem : ∀ u v, (u, v) ∈ E → u < us → (u, v) ∈ (S t0).D := fun u v huv hu =>
    (hin u v huv hu u v huv le_rfl le_rfl).1
  have hout : ∀ u v, (u, v) ∈ (S t0).D → u < us := by
    intro u v huv
    by_contra h
    push Not at h
    have h3 : (us, us) ∈ (S t0).D := (S t0).D_past u v us us huv
      ⟨by show 0 ≤ us + us; linarith, le_rfl⟩ h (h.trans ((S t0).D_sub huv).2)
    have h4 := good_corner hus0 hin h3
    have h5 : ((us', us') : ℝ × ℝ) ∈ (T t0).D := by
      rw [b1]
      refine ⟨a1.le, le_rfl, ?_⟩
      show (S t0).Good (us' - 1) (us' - 1)
      rw [← hus]
      exact h4
    rw [a2] at h5
    exact lt_irrefl _ h5.2.1
  have hshift : ∀ u v, 0 ≤ u → u < us → u ≤ v → ((u + 1, v + 1) : ℝ × ℝ) ∈ (T t0).D := by
    intro u v h3 h4 h5
    rw [a2]
    exact ⟨by show 1 ≤ u + 1; linarith, by show u + 1 < us'; linarith,
      by show u + 1 ≤ v + 1; linarith⟩
  refine ⟨us, hus0, ?_, fun u v h => ?_, fun u v h hu huv => ?_, fun u hu => ?_,
    ⟨B, fun u v hu huus huv => ?_⟩, fun C1 ε hε => ?_⟩
  · -- the domain is `{u < us}`
    ext p
    exact ⟨fun h => ⟨(S t0).D_sub h, hout p.1 p.2 h⟩, fun h => hmem p.1 p.2 h.1 h.2⟩
  · exact (hin u v ((S t0).D_sub h) (hout u v h) u v ((S t0).D_sub h) le_rfl le_rfl).2
  · have h3 := a3 (u + 1) (v + 1) (hshift u v hu (hout u v h) huv.le) (by linarith)
    unfold DSol.f fOf at h3
    rw [b2, b3, add_sub_cancel_right, add_sub_cancel_right] at h3
    exact h3
  · rcases le_total 0 u with h | h
    · have h3 := (a4 (u + 1) (by linarith) (by linarith)).comp
        (tendsto_atTop_add_const_right atTop (1 : ℝ) tendsto_id)
      refine h3.congr (fun v => ?_)
      show (T t0).r (u + 1) (v + 1) = _
      rw [b2, add_sub_cancel_right, add_sub_cancel_right]
    · -- before the cone `{u = 0}`: `r(u,v) ≥ r(0,v)`
      refine tendsto_atTop_mono' atTop ?_ (tendsto_r_near hC hN)
      filter_upwards [eventually_ge_atTop (max s0 (-u))] with v hv
      have hv1 : s0 ≤ v := (le_max_left _ _).trans hv
      have hv2 : -u ≤ v := (le_max_right _ _).trans hv
      have h0v : (0, v) ∈ (S t0).D := Good.mem (hN.1 v (by linarith)) le_rfl (by linarith)
      have h0 : 0 ≤ u + v := by linarith
      have hmem' : ∀ x ∈ Icc u 0, (x, v) ∈ (S t0).D := fun x hx => (S t0).mem_u h0v h0 hx
      have hnv : (S t0).nu (-v) v < 0 := by
        have h3 := (hA t0 ht0 v hv1).2.2.1
        have h4 : 0 < 1 / K := by positivity
        linarith
      exact le_of_deriv_nonpos (F := fun x => (S t0).r x v) (F' := fun x => (S t0).nu x v) h
        ((S t0).cont_line_u (S t0).r_C1.cont h0v h0)
        (fun x hx => (S t0).r_C1.deriv_u x v (hmem' x ⟨hx.1.le, hx.2.le⟩) (by linarith [hx.1])
          (by linarith [hx.2]))
        (fun x hx => ((S t0).nu_neg_of_init (hmem' x ⟨hx.1.le, hx.2.le⟩) hnv).le)
  · -- the Bondi time
    have h3 := a5 (u + 1) (v + 1) (by linarith) (by linarith) (by linarith)
    have h4 := intervalIntegral.integral_comp_add_right (a := 0) (b := u)
      (fun x => (T t0).ga x (v + 1)) (1 : ℝ)
    rw [zero_add] at h4
    rw [← h4] at h3
    refine le_trans (le_of_eq ?_) h3
    refine intervalIntegral.integral_congr (fun x _ => ?_)
    show _ = (T t0).ga (x + 1) (v + 1)
    unfold DSol.ga DSol.f fOf
    rw [b2, b3, b5, add_sub_cancel_right, add_sub_cancel_right]
  · -- the curvature
    obtain ⟨u, v, c1, c2, c3, c4, c5⟩ := a6 C1 (min ε us) (lt_min hε hus0)
    have h3 := min_le_left ε us
    have h4 := min_le_right ε us
    have c1' := c1
    rw [a2] at c1'
    have h5 : 1 ≤ u := c1'.1
    have h6 : u < us' := c1'.2.1
    refine ⟨u - 1, v - 1, hmem _ _ ⟨by show 0 ≤ u - 1 + (v - 1); linarith,
      by show u - 1 ≤ v - 1; linarith⟩ (by linarith), by linarith, by linarith, by linarith, ?_⟩
    rw [b2, b3] at c5
    exact c5

/-- **Theorem B for Cauchy data on `ℝ³`.** The critical solution of the family is a naked
singularity. -/
theorem critical_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (h0 : (S 0).Complete) (h1 : ¬ (S 1).Complete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete})).NakedSingularity us := by
  set A : Set ℝ := {t ∈ Icc (0 : ℝ) 1 | (S t).Complete} with hAdef
  have h0A : (0 : ℝ) ∈ A := ⟨⟨le_rfl, zero_le_one⟩, h0⟩
  have hbdd : BddAbove A := ⟨1, fun t ht => ht.1.2⟩
  have hs0' : 0 ≤ sSup A := le_csSup hbdd h0A
  have hs1 : sSup A ≤ 1 := csSup_le ⟨0, h0A⟩ (fun t ht => ht.1.2)
  refine boundary_naked_singularity S hmax hdep hω hK hs0 hA ⟨hs0', hs1⟩ ?_ ?_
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
        exact ⟨hs0'.trans ht.1.le, ht.2⟩
      have h5 : ∀ᶠ t in 𝓝[>] sSup A, ¬ ¬ (S t).Complete := h4 hev
      obtain ⟨t, ht1, ht2⟩ := (h5.and h3).exists
      rw [not_not] at ht1
      exact absurd (le_csSup hbdd (⟨⟨hs0'.trans ht2.1.le, ht2.2⟩, ht1⟩ : t ∈ A))
        (not_le.2 ht2.1)

end CauchyDev

end ScalarCollapse
