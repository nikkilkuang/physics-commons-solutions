import ScalarCollapse.Prelude

/-!
# General calculus lemmas

Everything here is about real functions of one or two variables. Derivatives are only needed in
open intervals, together with continuity on the closed ones.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- Monotonicity from a nonnegative derivative. -/
lemma le_of_deriv_nonneg {F F' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hc : ContinuousOn F (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x)
    (h : ∀ x ∈ Ioo a b, 0 ≤ F' x) : F a ≤ F b := by
  have hm : MonotoneOn F (Icc a b) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc a b) hc
    · intro x hx
      rw [interior_Icc] at hx
      exact (hd x hx).differentiableAt.differentiableWithinAt
    · intro x hx
      rw [interior_Icc] at hx
      rw [(hd x hx).deriv]
      exact h x hx
  exact hm (left_mem_Icc.2 hab) (right_mem_Icc.2 hab) hab

/-- Monotonicity from a nonpositive derivative. -/
lemma le_of_deriv_nonpos {F F' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hc : ContinuousOn F (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x)
    (h : ∀ x ∈ Ioo a b, F' x ≤ 0) : F b ≤ F a := by
  have := le_of_deriv_nonneg (F := fun x => -F x) (F' := fun x => -F' x) hab hc.neg
    (fun x hx => (hd x hx).neg) (fun x hx => by linarith [h x hx])
  linarith

/-- Strict monotonicity from a positive derivative. -/
lemma lt_of_deriv_pos {F F' : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hc : ContinuousOn F (Icc a b)) (hd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x)
    (h : ∀ x ∈ Ioo a b, 0 < F' x) : F a < F b := by
  have hm : StrictMonoOn F (Icc a b) := by
    apply strictMonoOn_of_deriv_pos (convex_Icc a b) hc
    intro x hx
    rw [interior_Icc] at hx
    rw [(hd x hx).deriv]
    exact h x hx
  exact hm (left_mem_Icc.2 hab.le) (right_mem_Icc.2 hab.le) hab

/-- Comparison of two functions: if `|F'| ≤ G'` then `|F b - F a| ≤ G b - G a`. -/
lemma abs_sub_le_of_deriv_le {F F' G G' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (h : ∀ x ∈ Ioo a b, |F' x| ≤ G' x) : |F b - F a| ≤ G b - G a := by
  have h1 := le_of_deriv_nonneg (F := fun x => G x - F x) (F' := fun x => G' x - F' x) hab
    (hGc.sub hFc) (fun x hx => (hGd x hx).sub (hFd x hx))
    (fun x hx => by linarith [(abs_le.1 (h x hx)).2])
  have h2 := le_of_deriv_nonneg (F := fun x => G x + F x) (F' := fun x => G' x + F' x) hab
    (hGc.add hFc) (fun x hx => (hGd x hx).add (hFd x hx))
    (fun x hx => by linarith [(abs_le.1 (h x hx)).1])
  rw [abs_le]
  constructor <;> linarith

/-- Cauchy–Schwarz inequality in derivative form. -/
lemma cs_deriv {I J K I' J' K' : ℝ → ℝ} {a b : ℝ} (hab : a ≤ b)
    (hI : ContinuousOn I (Icc a b)) (hJ : ContinuousOn J (Icc a b)) (hK : ContinuousOn K (Icc a b))
    (dI : ∀ x ∈ Ioo a b, HasDerivAt I (I' x) x) (dJ : ∀ x ∈ Ioo a b, HasDerivAt J (J' x) x)
    (dK : ∀ x ∈ Ioo a b, HasDerivAt K (K' x) x)
    (pJ : ∀ x ∈ Ioo a b, 0 ≤ J' x) (pK : ∀ x ∈ Ioo a b, 0 ≤ K' x)
    (h : ∀ x ∈ Ioo a b, (I' x) ^ 2 ≤ J' x * K' x) :
    (I b - I a) ^ 2 ≤ (J b - J a) * (K b - K a) := by
  have key : ∀ t : ℝ, 0 ≤ (J b - J a) * (t * t) + (-2 * (I b - I a)) * t + (K b - K a) := by
    intro t
    have h1 := le_of_deriv_nonneg (F := fun x => J x * (t * t) + (-2 * I x) * t + K x)
      (F' := fun x => J' x * (t * t) + (-2 * I' x) * t + K' x) hab
      (((hJ.mul continuousOn_const).add ((continuousOn_const.mul hI).mul continuousOn_const)).add hK)
      (fun x hx => (((dJ x hx).mul_const _).add (((dI x hx).const_mul _).mul_const _)).add (dK x hx))
      (fun x hx => by
        have h1 := h x hx
        have h2 := pJ x hx
        have h3 := pK x hx
        rcases h2.eq_or_lt with h0 | h0
        · have hI0 : I' x = 0 := by
            have : (I' x) ^ 2 ≤ 0 := by rw [← h0] at h1; simpa using h1
            exact pow_eq_zero_iff (two_ne_zero) |>.1 (le_antisymm this (sq_nonneg _))
          rw [← h0, hI0]; simpa using h3
        · have : 0 ≤ J' x * (J' x * (t * t) + (-2 * I' x) * t + K' x) := by
            nlinarith [sq_nonneg (J' x * t - I' x)]
          exact nonneg_of_mul_nonneg_right (by linarith) h0)
    nlinarith [h1]
  have h2 := discrim_le_zero key
  unfold discrim at h2
  nlinarith [h2]

/-- Barrier lemma: `F ≤ G` at the left end, and `F' ≤ G'` wherever `G < F`. -/
lemma barrier {F G F' G' : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (h0 : F a ≤ G a) (h : ∀ x ∈ Ioo a b, G x < F x → F' x ≤ G' x) :
    ∀ x ∈ Icc a b, F x ≤ G x := by
  intro x hx
  by_contra hlt
  push Not at hlt
  set A : Set ℝ := Icc a x ∩ (fun y => F y - G y) ⁻¹' Iic 0 with hA
  have hAne : A.Nonempty := ⟨a, left_mem_Icc.2 hx.1, by simpa using h0⟩
  have hAb : BddAbove A := ⟨x, fun y hy => hy.1.2⟩
  have hAc : IsClosed A :=
    ((hFc.sub hGc).mono (Icc_subset_Icc_right hx.2)).preimage_isClosed_of_isClosed
      isClosed_Icc isClosed_Iic
  have hc := hAc.csSup_mem hAne hAb
  set c := sSup A with hcdef
  have hc2 : F c - G c ≤ 0 := hc.2
  have hcx : c < x := lt_of_le_of_ne hc.1.2 (by
    intro he
    rw [he] at hc2
    linarith)
  have hpos : ∀ y ∈ Ioc c x, G y < F y := by
    intro y hy
    by_contra hn
    push Not at hn
    exact absurd (le_csSup hAb ⟨⟨hc.1.1.trans hy.1.le, hy.2⟩, by simpa using hn⟩) (not_le.2 hy.1)
  have hsub : Icc c x ⊆ Icc a b := Icc_subset_Icc hc.1.1 hx.2
  have h3 := le_of_deriv_nonpos (F := fun y => F y - G y) (F' := fun y => F' y - G' y) hcx.le
    ((hFc.sub hGc).mono hsub)
    (fun y hy => (hFd y ⟨hc.1.1.trans_lt hy.1, hy.2.trans_le hx.2⟩).sub
      (hGd y ⟨hc.1.1.trans_lt hy.1, hy.2.trans_le hx.2⟩))
    (fun y hy => by
      have := h y ⟨hc.1.1.trans_lt hy.1, hy.2.trans_le hx.2⟩ (hpos y ⟨hy.1, hy.2.le⟩)
      linarith)
  linarith

/-- Barrier lemma with a strict start; the differential inequality is needed only where the two
functions touch. -/
lemma barrier_strict {F G F' G' : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (h0 : F a < G a) (h : ∀ x ∈ Ioo a b, F x = G x → F' x < G' x) :
    ∀ x ∈ Icc a b, F x ≤ G x := by
  intro x hx
  by_contra hlt
  push Not at hlt
  set A : Set ℝ := Icc a x ∩ (fun y => F y - G y) ⁻¹' Ici 0 with hA
  have hAne : A.Nonempty := ⟨x, right_mem_Icc.2 hx.1, by simpa using hlt.le⟩
  have hAb : BddBelow A := ⟨a, fun y hy => hy.1.1⟩
  have hAc : IsClosed A :=
    ((hFc.sub hGc).mono (Icc_subset_Icc_right hx.2)).preimage_isClosed_of_isClosed
      isClosed_Icc isClosed_Ici
  have hc := hAc.csInf_mem hAne hAb
  set c := sInf A with hcdef
  have hc2 : 0 ≤ F c - G c := hc.2
  have hac : a < c := lt_of_le_of_ne hc.1.1 (by
    intro he
    rw [← he] at hc2
    linarith)
  have hneg : ∀ y ∈ Ico a c, F y < G y := by
    intro y hy
    by_contra hn
    push Not at hn
    exact absurd (csInf_le hAb ⟨⟨hy.1, hy.2.le.trans hc.1.2⟩, by simpa using hn⟩) (not_le.2 hy.2)
  have hcont : ContinuousOn (fun y => F y - G y) (Icc a b) := hFc.sub hGc
  have hc_le : F c - G c ≤ 0 := by
    have h1 : ContinuousWithinAt (fun y => F y - G y) (Ico a c) c :=
      (hcont c ⟨hc.1.1, hc.1.2.trans hx.2⟩).mono
        (fun y hy => ⟨hy.1, hy.2.le.trans (hc.1.2.trans hx.2)⟩)
    have h2 : c ∈ closure (Ico a c) := by
      rw [closure_Ico hac.ne]; exact right_mem_Icc.2 hac.le
    have h3 : (𝓝[Ico a c] c).NeBot := mem_closure_iff_nhdsWithin_neBot.1 h2
    refine le_of_tendsto h1 ?_
    filter_upwards [self_mem_nhdsWithin] with y hy
    linarith [hneg y hy]
  have hceq : F c = G c := by linarith
  have hcx : c < x := lt_of_le_of_ne hc.1.2 (by
    intro he
    rw [he] at hceq
    linarith)
  have hcI : c ∈ Ioo a b := ⟨hac, hcx.trans_le hx.2⟩
  have hd := (hFd c hcI).sub (hGd c hcI)
  have hlt' := h c hcI hceq
  have hs := hd.tendsto_slope
  have hev : ∀ᶠ y in 𝓝[≠] c, slope (F - G) c y < 0 :=
    hs.eventually (gt_mem_nhds (by linarith : F' c - G' c < 0))
  have hev2 : ∀ᶠ y in 𝓝[<] c, slope (F - G) c y < 0 :=
    hev.filter_mono (nhdsWithin_mono _ (fun y hy => ne_of_lt hy))
  have hev3 : ∀ᶠ y in 𝓝[<] c, y ∈ Ico a c := by
    have : Ico a c ∈ 𝓝[<] c := Ico_mem_nhdsLT hac
    exact this
  obtain ⟨y, hy1, hy2⟩ := (hev2.and hev3).exists
  rw [slope_def_field] at hy1
  have h5 : (F - G) y - (F - G) c < 0 := by
    have := hneg y hy2
    simp only [Pi.sub_apply]
    linarith
  have h6 : y - c < 0 := by linarith [hy2.2]
  have := div_pos_of_neg_of_neg h5 h6
  linarith

/-- Two-sided version of `barrier`. -/
lemma abs_barrier {F G F' G' : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (h0 : |F a| ≤ G a)
    (h1 : ∀ x ∈ Ioo a b, G x < F x → F' x ≤ G' x)
    (h2 : ∀ x ∈ Ioo a b, G x < -F x → -F' x ≤ G' x) :
    ∀ x ∈ Icc a b, |F x| ≤ G x := by
  intro x hx
  have e1 := barrier hFc hGc hFd hGd ((le_abs_self _).trans h0) h1 x hx
  have e2 := barrier (F := fun y => -F y) (F' := fun y => -F' y) hFc.neg hGc
    (fun y hy => (hFd y hy).neg) hGd ((neg_le_abs _).trans h0) h2 x hx
  exact abs_le.2 ⟨by linarith, e1⟩

/-- Two-sided version of `barrier_strict`. -/
lemma abs_barrier_strict {F G F' G' : ℝ → ℝ} {a b : ℝ}
    (hFc : ContinuousOn F (Icc a b)) (hGc : ContinuousOn G (Icc a b))
    (hFd : ∀ x ∈ Ioo a b, HasDerivAt F (F' x) x) (hGd : ∀ x ∈ Ioo a b, HasDerivAt G (G' x) x)
    (hG : ∀ x ∈ Icc a b, 0 ≤ G x)
    (h0 : |F a| < G a) (h : ∀ x ∈ Ioo a b, |F x| = G x → |F' x| < G' x) :
    ∀ x ∈ Icc a b, |F x| ≤ G x := by
  intro x hx
  have e1 := barrier_strict hFc hGc hFd hGd ((le_abs_self _).trans_lt h0)
    (fun y hy he => (le_abs_self _).trans_lt
      (h y hy (by rw [he]; exact abs_of_nonneg (hG y ⟨hy.1.le, hy.2.le⟩)))) x hx
  have e2 := barrier_strict (F := fun y => -F y) (F' := fun y => -F' y) hFc.neg hGc
    (fun y hy => (hFd y hy).neg) hGd ((neg_le_abs _).trans_lt h0)
    (fun y hy he => (neg_le_abs _).trans_lt
      (h y hy (by
        rw [← abs_neg]
        rw [he]
        exact abs_of_nonneg (hG y ⟨hy.1.le, hy.2.le⟩)))) x hx
  exact abs_le.2 ⟨by linarith, e1⟩

/-- Bootstrap on a compact set `K` of points `(u,v)` that is closed under going back in `u`:
if `F ≤ 1` at the start, and `F ≤ 2` up to `u` implies `F ≤ 1` at `u`, then `F ≤ 1` on `K`. -/
lemma bootstrap_compact {K : Set (ℝ × ℝ)} (hK : IsCompact K) {a b : ℝ}
    (hKab : ∀ u v, (u, v) ∈ K → a ≤ u ∧ u ≤ b)
    (hback : ∀ u v, (u, v) ∈ K → ∀ x, a ≤ x → x ≤ u → (x, v) ∈ K)
    {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) K)
    (h0 : ∀ v, (a, v) ∈ K → F a v ≤ 1)
    (hstep : ∀ u, a < u → u ≤ b → (∀ x v, x ≤ u → (x, v) ∈ K → F x v ≤ 2) →
      ∀ v, (u, v) ∈ K → F u v ≤ 1) :
    ∀ u v, (u, v) ∈ K → F u v ≤ 1 := by
  by_cases hab : a ≤ b
  swap
  · intro u v huv
    have := hKab u v huv
    exact absurd (this.1.trans this.2) hab
  let P : ℝ → Prop := fun u => ∀ x v, x ≤ u → (x, v) ∈ K → F x v ≤ 1
  have hPa : P a := by
    intro x v hx hxv
    have : x = a := le_antisymm hx (hKab x v hxv).1
    subst this
    exact h0 v hxv
  set A : Set ℝ := {u ∈ Icc a b | P u} with hA
  have hAne : A.Nonempty := ⟨a, left_mem_Icc.2 hab, hPa⟩
  have hAb : BddAbove A := ⟨b, fun y hy => hy.1.2⟩
  set s := sSup A with hs
  have has : a ≤ s := le_csSup hAb ⟨left_mem_Icc.2 hab, hPa⟩
  have hsb : s ≤ b := csSup_le hAne (fun y hy => hy.1.2)
  have hlt : ∀ x v, x < s → (x, v) ∈ K → F x v ≤ 1 := by
    intro x v hx hxv
    obtain ⟨y, hy, hxy⟩ := exists_lt_of_lt_csSup hAne hx
    exact hy.2 x v hxy.le hxv
  have hPs : P s := by
    intro x v hx hxv
    rcases hx.lt_or_eq with h | h
    · exact hlt x v h hxv
    · rw [h] at hxv ⊢
      rcases has.eq_or_lt with h' | h'
      · have : F a v ≤ 1 := h0 v (by rw [h']; exact hxv)
        rw [← h']; exact this
      · -- limit from the left
        have hcw : ContinuousWithinAt (fun y => F y v) (Ico a s) s := by
          have h1 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) K (s, v) := hF _ hxv
          have h2 : ContinuousWithinAt (fun y : ℝ => ((y, v) : ℝ × ℝ)) (Ico a s) s :=
            (continuous_id.prodMk continuous_const).continuousWithinAt
          exact ContinuousWithinAt.comp (g := fun p : ℝ × ℝ => F p.1 p.2)
            (f := fun y : ℝ => ((y, v) : ℝ × ℝ)) h1 h2
            (fun y hy => hback s v hxv y hy.1 hy.2.le)
        have hcl : s ∈ closure (Ico a s) := by
          rw [closure_Ico h'.ne]; exact right_mem_Icc.2 h'.le
        have : (𝓝[Ico a s] s).NeBot := mem_closure_iff_nhdsWithin_neBot.1 hcl
        refine le_of_tendsto hcw ?_
        filter_upwards [self_mem_nhdsWithin] with y hy
        exact hlt y v hy.2 (hback s v hxv y hy.1 hy.2.le)
  have hsb' : s = b := by
    by_contra hne
    have hslt : s < b := lt_of_le_of_ne hsb hne
    have huc := hK.uniformContinuousOn_of_continuous hF
    rw [Metric.uniformContinuousOn_iff] at huc
    obtain ⟨η, hη, hη2⟩ := huc 1 one_pos
    set u' := min b (s + η / 2) with hu'
    have hsu' : s < u' := lt_min hslt (by linarith)
    have hu'b : u' ≤ b := min_le_left _ _
    have hu'η : u' ≤ s + η / 2 := min_le_right _ _
    have h2 : ∀ x v, x ≤ u' → (x, v) ∈ K → F x v ≤ 2 := by
      intro x v hx hxv
      rcases le_or_gt x s with h | h
      · linarith [hPs x v h hxv]
      · have hsK : (s, v) ∈ K := hback x v hxv s has h.le
        have hd : dist ((x, v) : ℝ × ℝ) (s, v) < η := by
          rw [Prod.dist_eq]
          simp only [dist_self, Real.dist_eq]
          rw [max_lt_iff]
          refine ⟨?_, hη⟩
          rw [abs_of_pos (by linarith)]
          linarith
        have := hη2 (x, v) hxv (s, v) hsK hd
        rw [Real.dist_eq] at this
        have h3 := (abs_lt.1 this).2
        have h4 := hPs s v le_rfl hsK
        linarith
    have hPu' : P u' := by
      intro x v hx hxv
      rcases le_or_gt x s with h | h
      · exact hPs x v h hxv
      · exact hstep x (has.trans_lt h) (hx.trans hu'b)
          (fun y w hy hyw => h2 y w (hy.trans hx) hyw) v hxv
    have : u' ≤ s := le_csSup hAb ⟨⟨has.trans hsu'.le, hu'b⟩, hPu'⟩
    linarith
  intro u v huv
  exact hPs u v (by rw [hsb']; exact (hKab u v huv).2) huv

end ScalarCollapse
