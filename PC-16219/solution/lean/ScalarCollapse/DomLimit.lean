import ScalarCollapse.DomFam
import ScalarCollapse.DomCurv
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

/-!
# Limits of complete solutions that are not complete (Proposition 9 (a), section 6.4)
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace DomLimit

/-! ### The shape of the domain -/

/-- With a point of the centre, later points of the centre are in the domain. -/
lemma centre_open (S : DSol) {x : ℝ} (h : (x, x) ∈ S.D) : ∃ y, x < y ∧ (y, y) ∈ S.D := by
  have h1 : Tendsto (fun y : ℝ => ((y, y) : ℝ × ℝ)) (𝓝[>] x) (𝓝[Q] (x, x)) := by
    refine tendsto_nhdsWithin_iff.2 ⟨?_, ?_⟩
    · exact ((continuous_id.prodMk continuous_id).tendsto x).mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with y hy
      exact ⟨(S.one_le h).trans (le_of_lt hy), le_rfl⟩
  have h2 := h1.eventually (S.D_open _ h)
  obtain ⟨y, hy1, hy2⟩ := (h2.and self_mem_nhdsWithin).exists
  exact ⟨y, hy2, hy1⟩

/-- Lemma 2 (1): the domain of a solution with a gap that is not complete. -/
lemma domain_shape (S : DSol) (hmax : S.Maximal) {g : ℝ} (hg : 0 < g)
    (hG : ∀ u v, (u, v) ∈ S.D → u < v → g ≤ S.f u v) (hne : S.D ≠ Q) :
    ∃ us, 1 < us ∧ S.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2} := by
  -- a point of the centre that is not in the domain
  obtain ⟨U, hU1, hU⟩ : ∃ U, 1 ≤ U ∧ (U, U) ∉ S.D := by
    by_contra hcon
    push Not at hcon
    refine hne (Subset.antisymm S.D_sub (fun p hp => ?_))
    exact S.D_past p.2 p.2 p.1 p.2 (hcon p.2 (hp.1.trans hp.2)) hp.1 hp.2 hp.2 le_rfl
  set A : Set ℝ := {u | (u, u) ∈ S.D} with hA
  have h1A : (1 : ℝ) ∈ A := S.D_init 1 le_rfl
  have hbdd : BddAbove A := by
    refine ⟨U, fun u hu => ?_⟩
    by_contra hlt
    push Not at hlt
    exact hU (S.D_past u u U U hu hU1 hlt.le le_rfl hlt.le)
  have hnot : (sSup A, sSup A) ∉ S.D := by
    intro h
    obtain ⟨y, hy1, hy2⟩ := centre_open S h
    exact absurd (le_csSup hbdd hy2) (not_le.2 hy1)
  have hsup1 : 1 < sSup A := by
    obtain ⟨y, hy1, hy2⟩ := centre_open S h1A
    exact hy1.trans_le (le_csSup hbdd hy2)
  refine ⟨sSup A, hsup1, ?_⟩
  ext p
  constructor
  · intro hp
    have h1 : (p.1, p.1) ∈ S.D := S.mem_diag (u := p.1) (v := p.2) hp
    have h2 : p.1 ≤ sSup A := le_csSup hbdd h1
    refine ⟨(S.D_sub hp).1, lt_of_le_of_ne h2 (fun h => hnot ?_), (S.D_sub hp).2⟩
    rw [← h]
    exact h1
  · rintro ⟨h1, h2, h3⟩
    obtain ⟨y, hy1, hy2⟩ := exists_lt_of_lt_csSup ⟨1, h1A⟩ h2
    have h4 : (p.1, p.1) ∈ S.D := S.D_past y y p.1 p.1 hy1 h1 hy2.le le_rfl hy2.le
    exact S.cones_of_gap hmax hg (fun u v h _ huv => hG u v h huv) h4 p.1 p.2 h1 le_rfl h3

/-! ### The gap passes to the limit -/

variable {J : Set ℝ} {T : ℝ → DSol} {M p R1 v0 : ℝ}

lemma gap_lim (H : Fam J T M p R1 v0) {t0 : ℝ} (ht0 : t0 ∈ J)
    (hf : ∃ᶠ s in 𝓝[J] t0, (T s).D = Q) :
    ∀ u v, (u, v) ∈ (T t0).D → u < v → gStar ≤ (T t0).f u v := by
  intro u v huv hlt
  by_contra hcon
  rw [DomFam.f_ge_iff (T t0) huv hlt] at hcon
  push Not at hcon
  have hu := (T t0).one_le huv
  obtain ⟨ε, hε⟩ : ∃ ε, ε = (2 * (T t0).m u v - (1 - gStar) * (T t0).r u v) / 8 := ⟨_, rfl⟩
  have hε0 : 0 < ε := by rw [hε]; linarith
  obtain ⟨s, hs1, hs2, hsJ⟩ := (hf.and_eventually ((H.dep t0 ht0 u v huv ε hε0).and
    self_mem_nhdsWithin)).exists
  obtain ⟨c1, c2, -⟩ := hs2.2 u v hu le_rfl hlt.le le_rfl
  have h1 := (DomFam.f_ge_iff (T s) hs2.1 hlt).1 (H.gap s hsJ hs1 u v hu hlt)
  have h2 := (abs_le.1 c1).2
  have h3 := (abs_le.1 c2).1
  have h4 := gStar_pos
  have h5 := gStar_lt_one
  have h6 : (1 - gStar) * (T s).r u v ≤ (1 - gStar) * ((T t0).r u v + ε) :=
    mul_le_mul_of_nonneg_left (by linarith) (by linarith)
  nlinarith

/-! ### The good cones of the approximating solutions leave every compact set -/

lemma r_ge (H : Fam J T M p R1 v0) {t0 : ℝ} (ht0 : t0 ∈ J)
    (hf : ∃ᶠ s in 𝓝[J] t0, (T s).D = Q) (hne : (T t0).D ≠ Q) {us : ℝ}
    (hD : (T t0).D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2}) :
    ∀ u, 1 ≤ u → u < us → u < v0 ∧ 20 * M ≤ (T t0).r u v0 := by
  intro u2 hu21 hu2s
  by_contra hcon
  have hmem : ∀ {u v : ℝ}, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ (T t0).D := fun h1 h2 h3 => by
    rw [hD]; exact ⟨h1, h2, h3⟩
  -- the good cones
  have hcone : ∀ s, s ∈ J ∧ (T s).D = Q → ∃ w, 1 ≤ w ∧ w < v0 ∧
      20 * M ≤ (T s).r w v0 ∧ ∀ v, w < v → (T s).Z w v ≤ 1 / 50 := fun s hs => H.cone s hs.1 hs.2
  choose! w hw using hcone
  -- they stay before `u2`
  have hle : ∀ᶠ s in 𝓝[J] t0, (T s).D = Q → w s ≤ u2 := by
    rcases le_or_gt v0 u2 with h | h
    · filter_upwards [self_mem_nhdsWithin] with s hsJ hsQ
      exact (hw s ⟨hsJ, hsQ⟩).2.1.le.trans h
    · have hlt : (T t0).r u2 v0 < 20 * M := by
        by_contra h'
        push Not at h'
        exact hcon ⟨h, h'⟩
      have h2D : (u2, v0) ∈ (T t0).D := hmem hu21 hu2s h.le
      filter_upwards [H.dep t0 ht0 u2 v0 h2D ((20 * M - (T t0).r u2 v0) / 2) (by linarith),
        self_mem_nhdsWithin] with s hs hsJ hsQ
      by_contra hlt2
      push Not at hlt2
      obtain ⟨h3, h4, h5, -⟩ := hw s ⟨hsJ, hsQ⟩
      have h6 := (abs_le.1 (hs.2 u2 v0 hu21 le_rfl h.le le_rfl).1).2
      have h7 : (T s).r (w s) v0 ≤ (T s).r u2 v0 :=
        (T s).r_le_u (by rw [hsQ]; exact ⟨h3, h4.le⟩) hu21 hlt2.le
      linarith
  -- an ultrafilter of complete parameters that converges to `t0`
  have hF : (𝓝[J] t0 ⊓ 𝓟 {s | (T s).D = Q}).NeBot := frequently_iff_neBot.1 hf
  set F := 𝓝[J] t0 ⊓ 𝓟 {s | (T s).D = Q} with hFdef
  have hU : (Ultrafilter.of F : Filter ℝ) ≤ F := Ultrafilter.of_le F
  set 𝓤' := Ultrafilter.of F with hU'
  have hUn : (𝓤' : Filter ℝ) ≤ 𝓝[J] t0 := hU.trans inf_le_left
  have hUQ : ∀ᶠ s in (𝓤' : Filter ℝ), (T s).D = Q :=
    hU (mem_inf_of_right (mem_principal_self _))
  have hUJ : ∀ᶠ s in (𝓤' : Filter ℝ), s ∈ J := hUn self_mem_nhdsWithin
  have hw1 : ∀ᶠ s in (𝓤' : Filter ℝ), w s ∈ Icc 1 u2 := by
    filter_upwards [hUQ, hUJ, hUn hle] with s h1 h2 h3
    exact ⟨(hw s ⟨h2, h1⟩).1, h3 h1⟩
  obtain ⟨u0, hu0, hlim⟩ := isCompact_Icc.ultrafilter_le_nhds (𝓤'.map w)
    (le_principal_iff.2 hw1)
  have hlim' : Tendsto w (𝓤' : Filter ℝ) (𝓝 u0) := hlim
  have hu0s : u0 < us := hu0.2.trans_lt hu2s
  -- `Z ≤ 1/50` on the limit cone
  have hZ : ∀ v, u0 < v → (T t0).Z u0 v ≤ 1 / 50 := by
    intro v hv
    refine le_of_forall_pos_le_add (fun δ hδ => ?_)
    have hVD : (u2, max v u2) ∈ (T t0).D := hmem hu21 hu2s (le_max_right _ _)
    have h0D : (u0, v) ∈ (T t0).D := hmem hu0.1 hu0s hv.le
    have hev : ∀ᶠ s in (𝓤' : Filter ℝ), (T t0).Z (w s) v ≤ 1 / 50 + δ := by
      filter_upwards [hUQ, hUJ, hw1, hUn (DomFam.Z_close H ht0 hVD hδ),
        hlim'.eventually (gt_mem_nhds hv)] with s h1 h2 h3 h4 h5
      have h6 := (hw s ⟨h2, h1⟩).2.2.2 v h5
      have h7 := (abs_le.1 (h4.2 (w s) v h3.1 h3.2 h5.le (le_max_left _ _))).1
      linarith
    have hcont : Tendsto (fun s => (T t0).Z (w s) v) (𝓤' : Filter ℝ) (𝓝 ((T t0).Z u0 v)) := by
      have h1 : ContinuousWithinAt (fun q : ℝ × ℝ => (T t0).Z q.1 q.2) (T t0).D (u0, v) :=
        (T t0).cont_Z _ h0D
      have h2 : Tendsto (fun s => ((w s, v) : ℝ × ℝ)) (𝓤' : Filter ℝ) (𝓝[(T t0).D] (u0, v)) := by
        refine tendsto_nhdsWithin_iff.2 ⟨hlim'.prodMk_nhds tendsto_const_nhds, ?_⟩
        filter_upwards [hw1, hlim'.eventually (gt_mem_nhds hv)] with s h3 h5
        exact hmem h3.1 (h3.2.trans_lt hu2s) h5.le
      exact h1.tendsto.comp h2
    exact le_of_tendsto hcont hev
  exact hne ((T t0).eq_Q_of_small (H.cont t0 ht0) hu0.1
    (fun u v h1 h2 h3 => hmem h1 (h2.trans_lt hu0s) h3) hZ)

/-! ### The Bondi time -/

/-- `γ(x, y) ≤ 2 (-ν)(x, v0)` for all `y`, if `r(x, v0) ≥ 20 M`. -/
lemma ga_le (S : DSol) (hM1 : 1 ≤ M) (hM : S.MassBdd M) {x y : ℝ} (hx : x < v0)
    (h0 : (x, v0) ∈ S.D) (hy : (x, y) ∈ S.D) (hxy : x < y) (hr : 20 * M ≤ S.r x v0) :
    S.ga x y ≤ 2 * (-S.nu x v0) := by
  -- `f ≥ 9/10` for `r ≥ 20 M`
  have hf : ∀ z, (x, z) ∈ S.D → v0 ≤ z → 9 / 10 ≤ S.f x z := by
    intro z hz hvz
    have h1 : 20 * M ≤ S.r x z := hr.trans (S.r_le_v hz hx.le hvz)
    have h2 := hM x z hz
    rw [DomFam.f_ge_iff S hz (hx.trans_le hvz)]
    linarith
  have hnu := S.nu_neg x v0 h0
  have hga0 := S.ga_pos h0 hx
  -- at `v0`
  have h1 : S.ga x v0 ≤ 10 / 9 * (-S.nu x v0) := by
    have h2 := hf v0 h0 le_rfl
    rw [S.neg_nu_eq h0 hx]
    nlinarith
  rcases le_total y v0 with h | h
  · have h2 := S.ga_mono_v h0 hxy h
    linarith
  · -- growth of `γ` after `v0`
    have hr0 : 0 < S.r x v0 := by linarith
    have key := le_of_deriv_nonneg
      (F := fun z => 1 / (9 * M) * S.m x z - Real.log (S.ga x z))
      (F' := fun z => 1 / (9 * M) * (1 / 2 * fOf (S.r x z) (S.m x z) * S.lam x z * S.th x z ^ 2) -
        S.lam x z * S.th x z ^ 2 / S.r x z) h
      (fun z hz => by
        have hzD := S.mem_v hy (hx.le.trans hz.1) hz.2
        have hlt := hx.trans_le hz.1
        exact ((((S.m_v x z hzD hlt).const_mul _).sub
          (S.log_ga_v hzD hlt)).continuousAt).continuousWithinAt)
      (fun z hz => by
        have hzD := S.mem_v hy (hx.le.trans hz.1.le) hz.2.le
        have hlt := hx.trans hz.1
        exact ((S.m_v x z hzD hlt).const_mul _).sub (S.log_ga_v hzD hlt))
      (fun z hz => by
        have hzD := S.mem_v hy (hx.le.trans hz.1.le) hz.2.le
        have hlt := hx.trans hz.1
        have a1 := hf z hzD hz.1.le
        have a2 : 20 * M ≤ S.r x z := hr.trans (S.r_le_v hzD hx.le hz.1.le)
        have a3 := S.lam_pos x z hzD
        have a4 : 0 ≤ S.lam x z * S.th x z ^ 2 := by positivity
        have a5 : 0 < S.r x z := S.r_pos hzD hlt
        have a6 : S.lam x z * S.th x z ^ 2 / S.r x z ≤ S.lam x z * S.th x z ^ 2 / (20 * M) :=
          div_le_div_of_nonneg_left a4 (by positivity) a2
        have a7 : 1 / (9 * M) * (1 / 2 * fOf (S.r x z) (S.m x z) * S.lam x z * S.th x z ^ 2) =
            S.lam x z * S.th x z ^ 2 / (20 * M) * (10 / 9 * S.f x z) := by
          change 1 / (9 * M) * (1 / 2 * S.f x z * S.lam x z * S.th x z ^ 2) = _
          field_simp
          ring
        have a8 : S.lam x z * S.th x z ^ 2 / (20 * M) ≤
            S.lam x z * S.th x z ^ 2 / (20 * M) * (10 / 9 * S.f x z) :=
          le_mul_of_one_le_right (by positivity) (by linarith)
        linarith)
    have h2 := hM x y hy
    have h3 := S.m_nonneg h0
    have h4 : 1 / (9 * M) * S.m x y ≤ 1 / 9 := by
      rw [one_div_mul_eq_div, div_le_iff₀ (by positivity)]
      linarith
    have h5 : 0 ≤ 1 / (9 * M) * S.m x v0 := by positivity
    have h6 : Real.log (S.ga x y) ≤ 1 / 9 + Real.log (S.ga x v0) := by
      linarith
    have h7 : S.ga x y ≤ Real.exp (1 / 9) * S.ga x v0 := by
      have h8 := Real.exp_le_exp.2 h6
      rwa [Real.exp_log (S.ga_pos hy hxy), Real.exp_add, Real.exp_log hga0] at h8
    have h9 : Real.exp (1 / 9) ≤ 9 / 8 := by
      have h10 : 1 - 1 / 9 ≤ Real.exp (-(1 / 9)) := by
        have := Real.add_one_le_exp (-(1 / 9) : ℝ)
        linarith
      rw [Real.exp_neg] at h10
      have h11 : 0 < Real.exp (1 / 9) := Real.exp_pos _
      have h12 : Real.exp (1 / 9) * (Real.exp (1 / 9))⁻¹ = 1 := mul_inv_cancel₀ h11.ne'
      nlinarith
    have h13 : Real.exp (1 / 9) * S.ga x v0 ≤ 9 / 8 * S.ga x v0 :=
      mul_le_mul_of_nonneg_right h9 hga0.le
    linarith

end DomLimit

open DomLimit

/-- Theorem B for a family in the internal form: a limit of complete solutions that is not complete
is a naked singularity. -/
theorem Fam.naked {J : Set ℝ} {T : ℝ → DSol} {M p R1 v0 : ℝ} (H : Fam J T M p R1 v0) {t0 : ℝ}
    (ht0 : t0 ∈ J) (hf : ∃ᶠ s in 𝓝[J] t0, (T s).D = Q)
    (hne : (T t0).D ≠ Q) : ∃ us, 1 < us ∧
      (T t0).D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2} ∧
      (∀ u v, (u, v) ∈ (T t0).D → u < v → gStar ≤ (T t0).f u v) ∧
      (∀ u, 1 ≤ u → u < us → Tendsto (fun v => (T t0).r u v) atTop atTop) ∧
      (∃ B : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, (T t0).ga x v ≤ B) ∧
      ∀ C ε : ℝ, 0 < ε → ∃ u v, (u, v) ∈ (T t0).D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧
        C < 2 * (T t0).m u v / (T t0).r u v ^ 3 := by
  have hG := gap_lim H ht0 hf
  obtain ⟨us, hus, hD⟩ := domain_shape (T t0) (H.cont t0 ht0) gStar_pos hG hne
  have hr := r_ge H ht0 hf hne hD
  have hmem : ∀ {u v : ℝ}, 1 ≤ u → u < us → u ≤ v → (u, v) ∈ (T t0).D := fun h1 h2 h3 => by
    rw [hD]; exact ⟨h1, h2, h3⟩
  have hga : ∀ {x y : ℝ}, 1 ≤ x → x < us → x < y →
      (T t0).ga x y ≤ 2 * (-(T t0).nu x v0) := by
    intro x y hx1 hx2 hxy
    obtain ⟨h1, h2⟩ := hr x hx1 hx2
    exact ga_le (T t0) H.hM (H.mass t0 ht0) h1 (hmem hx1 hx2 h1.le) (hmem hx1 hx2 hxy.le) hxy h2
  refine ⟨us, hus, hD, hG, ?_, ⟨2 * (T t0).r 1 v0, ?_⟩, fun C ε hε =>
    (T t0).curvature_unbounded (H.cont t0 ht0) gStar_pos hG hus hD C hε⟩
  · -- `r → ∞`
    intro u hu1 hu2
    have huv0 := (hr u hu1 hu2).1
    have key : ∀ v, u < v → (T t0).r 1 v + -(2 * (T t0).r 1 v0) ≤ (T t0).r u v := by
      intro v huv
      have h0 : (u, v0) ∈ (T t0).D := hmem hu1 hu2 huv0.le
      have h1 : (u, v) ∈ (T t0).D := hmem hu1 hu2 huv.le
      have h2 := le_of_deriv_nonneg (F := fun x => (T t0).r x v - 2 * (T t0).r x v0)
        (F' := fun x => (T t0).nu x v - 2 * (T t0).nu x v0) hu1
        ((DSol.contOn_u (T t0).cont_r h1).sub
          (continuousOn_const.mul (DSol.contOn_u (T t0).cont_r h0)))
        (fun x hx => ((T t0).r_u x v ((T t0).mem_u h1 hx.1.le hx.2.le) hx.1
          (hx.2.trans huv)).sub (((T t0).r_u x v0 ((T t0).mem_u h0 hx.1.le hx.2.le) hx.1
          (hx.2.trans huv0)).const_mul 2))
        (fun x hx => by
          have h3 := hga hx.1.le (hx.2.trans hu2) (hx.2.trans huv)
          have h4 := (T t0).neg_nu_le_ga ((T t0).mem_u h1 hx.1.le hx.2.le) (hx.2.trans huv)
          linarith)
      have h5 := (T t0).r_nonneg h0
      linarith
    have h1 : Tendsto (fun v : ℝ => (T t0).r 1 v) atTop atTop := H.r1 t0 ht0
    refine tendsto_atTop_mono' atTop ?_
      (tendsto_atTop_add_const_right atTop (-(2 * (T t0).r 1 v0)) h1)
    filter_upwards [eventually_gt_atTop u] with v hv
    exact key v hv
  · -- the Bondi time
    intro u v hu1 hu2 huv
    have huv0 := (hr u hu1 hu2).1
    have h0 : (u, v0) ∈ (T t0).D := hmem hu1 hu2 huv0.le
    have h1 : (u, v) ∈ (T t0).D := hmem hu1 hu2 huv.le
    have hc1 : ContinuousOn (fun x => (T t0).ga x v) (Icc 1 u) :=
      DSol.contOn_u' (T t0).cont_ga h1 huv
    have hc2 : ContinuousOn (fun x => (T t0).nu x v0) (Icc 1 u) :=
      DSol.contOn_u (T t0).cont_nu h0
    have hc3 : ContinuousOn (fun x => 2 * (-(T t0).nu x v0)) (Icc 1 u) :=
      continuousOn_const.mul hc2.neg
    have hint : ∫ x in (1 : ℝ)..u, 2 * (-(T t0).nu x v0) =
        -2 * (T t0).r u v0 - -2 * (T t0).r 1 v0 :=
      intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hu1
        (f := fun x => -2 * (T t0).r x v0)
        (continuousOn_const.mul (DSol.contOn_u (T t0).cont_r h0))
        (fun x hx => (((T t0).r_u x v0 ((T t0).mem_u h0 hx.1.le hx.2.le) hx.1
          (hx.2.trans huv0)).const_mul (-2)).congr_deriv (by ring))
        (hc3.intervalIntegrable_of_Icc hu1)
    have hle : ∫ x in (1 : ℝ)..u, (T t0).ga x v ≤ ∫ x in (1 : ℝ)..u, 2 * (-(T t0).nu x v0) :=
      intervalIntegral.integral_mono_on hu1 (hc1.intervalIntegrable_of_Icc hu1)
        (hc3.intervalIntegrable_of_Icc hu1)
        (fun x hx => hga hx.1 (hx.2.trans_lt hu2) (hx.2.trans_lt huv))
    have h5 := (T t0).r_nonneg h0
    rw [hint] at hle
    linarith

end ScalarCollapse
