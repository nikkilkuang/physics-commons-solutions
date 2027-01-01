import ScalarCollapse.DomBasic
import ScalarCollapse.Critical

/-!
# From a `Development` to the internal form `DSol`

The adaptation of `C1Solution.exists_sol` (`LukOh.lean`) to a domain `D ⊆ Q`:
`th = ∂_v(rφ)/λ - φ` and `ze = ∂_u(rφ)/ν - φ` off the centre and `0` on it,
`da = S.a = λ⁻¹ ∂_v(λ⁻¹ ∂_v(rφ))`.

* `D ∩ {1 < u < v}` is open in the plane (`isOpen_Di`), so the lemma about mixed derivatives
  (`LukOh.mixed_deriv`) gives the equation for `∂_u da` and the wave equation for `∂_u(rφ)`.
* The wave equation extends to the initial cone `u = 1` by continuity (`eq_ext`).
* The values at the centre come from Cauchy's mean value theorem along the cones (`centre_v`) and
  along the ingoing rays (`centre_u`). The part of the ray from `(u, v)` to `(v, v)` must lie in
  `D`; near a point of the centre in `D` it does, because `D` is relatively open in `Q`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace DomOfDev

/-! ### The domain -/

section Domain

variable (S : Development) {u v a : ℝ}

/-- The domain without the centre. -/
def Do : Set (ℝ × ℝ) := S.D ∩ {p | p.1 < p.2}

/-- The domain without the centre and without the initial cone. -/
def Di : Set (ℝ × ℝ) := S.D ∩ LukOh.Qi

lemma one_le (h : (u, v) ∈ S.D) : 1 ≤ u := (S.D_sub h).1

lemma le_of_mem (h : (u, v) ∈ S.D) : u ≤ v := (S.D_sub h).2

lemma mem_v {y : ℝ} (h : (u, v) ∈ S.D) (h1 : u ≤ y) (h2 : y ≤ v) : (u, y) ∈ S.D :=
  S.D_past u v u y h (one_le S h) le_rfl h1 h2

lemma mem_u {x : ℝ} (h : (u, v) ∈ S.D) (h1 : 1 ≤ x) (h2 : x ≤ u) : (x, v) ∈ S.D :=
  S.D_past u v x v h h1 h2 (h2.trans (le_of_mem S h)) le_rfl

lemma mem_diag (h : (u, v) ∈ S.D) : (u, u) ∈ S.D := mem_v S h le_rfl (le_of_mem S h)

lemma Do_subset_D : Do S ⊆ S.D := inter_subset_left

lemma Di_subset_Do : Di S ⊆ Do S := fun _ hp => ⟨hp.1, hp.2.2⟩

/-- Near a point with `1 < u < v` all points of the plane are in `Q`. -/
lemma isOpen_Di : IsOpen (Di S) := by
  rw [isOpen_iff_mem_nhds]
  rintro p ⟨h, hp⟩
  filter_upwards [LukOh.isOpen_Qi.mem_nhds hp, eventually_nhdsWithin_iff.1 (S.D_open p h)]
    with q hq hq'
  exact ⟨hq' ⟨hq.1.le, hq.2.le⟩, hq⟩

/-- A point of the domain off the centre is a limit of points with `u > 1`. -/
lemma Do_subset_closure_Di : Do S ⊆ closure (Di S) := by
  rintro ⟨u, v⟩ ⟨h, h2⟩
  have huv : u < v := h2
  have hu := one_le S h
  have hne : (𝓝[Ioo u v] u).NeBot := by
    rw [nhdsWithin_Ioo_eq_nhdsGT huv]; infer_instance
  have hc : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[Ioo u v] u) (𝓝 (u, v)) :=
    ((continuous_id.prodMk continuous_const).continuousWithinAt (s := Ioo u v) (x := u)).tendsto
  have hQ : Tendsto (fun x : ℝ => ((x, v) : ℝ × ℝ)) (𝓝[Ioo u v] u) (𝓝[Q] (u, v)) :=
    tendsto_nhdsWithin_iff.2 ⟨hc, by
      filter_upwards [self_mem_nhdsWithin] with x hx
      exact ⟨hu.trans hx.1.le, hx.2.le⟩⟩
  refine mem_closure_of_tendsto hc ?_
  filter_upwards [hQ.eventually (S.D_open _ h), self_mem_nhdsWithin] with x hx hx'
  exact ⟨hx, hu.trans_lt hx'.1, hx'.2⟩

/-- An equation between continuous functions extends from `u > 1` to the initial cone. -/
lemma eq_ext {F G : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Do S))
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) (Do S))
    (h : ∀ u v, (u, v) ∈ S.D → 1 < u → u < v → F u v = G u v) (hD : (u, v) ∈ S.D)
    (huv : u < v) : F u v = G u v := by
  have h1 : EqOn (fun p : ℝ × ℝ => F p.1 p.2) (fun p : ℝ × ℝ => G p.1 p.2) (Di S) :=
    fun p hp => h p.1 p.2 hp.1 hp.2.1 hp.2.2
  exact h1.of_subset_closure hF hG (Di_subset_Do S) (Do_subset_closure_Di S)
    (show ((u, v) : ℝ × ℝ) ∈ Do S from ⟨hD, huv⟩)

variable {S} in
/-- Continuity along the cones. -/
lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => mem_v S h hy.1 hy.2)

variable {S} in
/-- Continuity along the ingoing rays. -/
lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (u, v) ∈ S.D) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  Development.contOn_ray hF h

/-! ### Limits at the centre -/

lemma centre_neBot (h : (a, a) ∈ S.D) : (𝓝[Do S] ((a, a) : ℝ × ℝ)).NeBot := by
  apply mem_closure_iff_nhdsWithin_neBot.1
  have hc : Tendsto (fun y : ℝ => ((a, y) : ℝ × ℝ)) (𝓝[>] a) (𝓝 (a, a)) :=
    ((continuous_const.prodMk continuous_id).continuousWithinAt (s := Ioi a) (x := a)).tendsto
  have hQ : Tendsto (fun y : ℝ => ((a, y) : ℝ × ℝ)) (𝓝[>] a) (𝓝[Q] (a, a)) :=
    tendsto_nhdsWithin_iff.2 ⟨hc, by
      filter_upwards [self_mem_nhdsWithin] with y hy
      exact ⟨one_le S h, le_of_lt hy⟩⟩
  refine mem_closure_of_tendsto hc ?_
  filter_upwards [hQ.eventually (S.D_open _ h), self_mem_nhdsWithin] with y hy hy'
  exact ⟨hy, hy'⟩

/-- Limit of a quotient at the centre, by Cauchy's mean value theorem along the cones. -/
lemma centre_v {F F' G G' : ℝ → ℝ → ℝ} {L : ℝ}
    (hF : ∀ u v, (u, v) ∈ S.D → ContinuousOn (fun y => F u y) (Icc u v))
    (hG : ∀ u v, (u, v) ∈ S.D → ContinuousOn (fun y => G u y) (Icc u v))
    (hF0 : ∀ u, (u, u) ∈ S.D → F u u = 0) (hG0 : ∀ u, (u, u) ∈ S.D → G u u = 0)
    (dF : ∀ u v, (u, v) ∈ S.D → u < v → HasDerivAt (fun y => F u y) (F' u v) v)
    (dG : ∀ u v, (u, v) ∈ S.D → u < v → HasDerivAt (fun y => G u y) (G' u v) v)
    (hGne : ∀ u v, (u, v) ∈ S.D → u < v → G u v ≠ 0)
    (hG' : ∀ u v, (u, v) ∈ S.D → u < v → G' u v ≠ 0)
    (hL : Tendsto (fun p : ℝ × ℝ => F' p.1 p.2 / G' p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 L)) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2 / G p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 L) := by
  rw [Metric.tendsto_nhdsWithin_nhds] at hL ⊢
  intro ε hε
  obtain ⟨δ, hδ, hδ2⟩ := hL ε hε
  refine ⟨δ, hδ, ?_⟩
  rintro ⟨u, v⟩ ⟨h1, h2⟩ hd
  have h2 : u < v := h2
  rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt] at hd
  simp only at hd
  have hmem : ∀ y ∈ Ioo u v, (u, y) ∈ S.D := fun y hy => mem_v S h1 hy.1.le hy.2.le
  obtain ⟨ξ, hξ, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun y => F u y) (fun y => F' u y)
    h2 (hF u v h1) (fun y hy => dF u y (hmem y hy) hy.1)
    (fun y => G u y) (fun y => G' u y) (hG u v h1) (fun y hy => dG u y (hmem y hy) hy.1)
  simp only [hF0 u (mem_diag S h1), hG0 u (mem_diag S h1), sub_zero] at he
  have h3 : F u v / G u v = F' u ξ / G' u ξ := by
    rw [div_eq_div_iff (hGne u v h1 h2) (hG' u ξ (hmem ξ hξ) hξ.1)]
    linarith
  have h4 := hδ2 (x := (u, ξ)) ⟨hmem ξ hξ, hξ.1⟩ (by
    rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    simp only
    refine ⟨hd.1, ?_, ?_⟩ <;> linarith [hξ.1, hξ.2, hd.1.1, hd.2.2])
  simp only at h4 ⊢
  rw [h3]
  exact h4

/-- Limit of a quotient at the centre, by Cauchy's mean value theorem along the ingoing rays.
Here `(a, a)` must be in the domain: then the rays near it reach the centre inside `D`. -/
lemma centre_u {F F' G G' : ℝ → ℝ → ℝ} {L : ℝ} (ha : (a, a) ∈ S.D)
    (hF : ∀ v, (v, v) ∈ S.D → ContinuousOn (fun x => F x v) (Icc 1 v))
    (hG : ∀ v, (v, v) ∈ S.D → ContinuousOn (fun x => G x v) (Icc 1 v))
    (hF0 : ∀ u, (u, u) ∈ S.D → F u u = 0) (hG0 : ∀ u, (u, u) ∈ S.D → G u u = 0)
    (dF : ∀ u v, (u, v) ∈ S.D → 1 < u → u < v → HasDerivAt (fun x => F x v) (F' u v) u)
    (dG : ∀ u v, (u, v) ∈ S.D → 1 < u → u < v → HasDerivAt (fun x => G x v) (G' u v) u)
    (hGne : ∀ u v, (u, v) ∈ S.D → u < v → G u v ≠ 0)
    (hG' : ∀ u v, (u, v) ∈ S.D → u < v → G' u v ≠ 0)
    (hL : Tendsto (fun p : ℝ × ℝ => F' p.1 p.2 / G' p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 L)) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2 / G p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 L) := by
  obtain ⟨δ1, hδ1, hδ1D⟩ := Metric.eventually_nhds_iff.1
    (eventually_nhdsWithin_iff.1 (S.D_open _ ha))
  rw [Metric.tendsto_nhdsWithin_nhds] at hL ⊢
  intro ε hε
  obtain ⟨δ, hδ, hδ2⟩ := hL ε hε
  refine ⟨min δ δ1, lt_min hδ hδ1, ?_⟩
  rintro ⟨u, v⟩ ⟨h, h2⟩ hd
  have h2 : u < v := h2
  have h1 : 1 ≤ u := one_le S h
  have h1v : 1 ≤ v := h1.trans h2.le
  have hdδ1 : dist v a < δ1 := by
    rw [Prod.dist_eq, max_lt_iff] at hd
    exact hd.2.trans_le (min_le_right _ _)
  replace hd := hd.trans_le (min_le_left _ _)
  -- the end point of the ray on the centre
  have hvv : (v, v) ∈ S.D := hδ1D (y := (v, v)) (by
    rw [Prod.dist_eq, max_lt_iff]
    exact ⟨hdδ1, hdδ1⟩) ⟨h1v, le_rfl⟩
  have hmem : ∀ x ∈ Ioo u v, (x, v) ∈ S.D := fun x hx =>
    mem_u S hvv (h1.trans hx.1.le) hx.2.le
  rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt] at hd
  simp only at hd
  have hsub : Icc u v ⊆ Icc 1 v := Icc_subset_Icc_left h1
  obtain ⟨ξ, hξ, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun x => F x v) (fun x => F' x v)
    h2 ((hF v hvv).mono hsub) (fun x hx => dF x v (hmem x hx) (h1.trans_lt hx.1) hx.2)
    (fun x => G x v) (fun x => G' x v) ((hG v hvv).mono hsub)
    (fun x hx => dG x v (hmem x hx) (h1.trans_lt hx.1) hx.2)
  simp only [hF0 v hvv, hG0 v hvv, zero_sub] at he
  have h3 : F u v / G u v = F' ξ v / G' ξ v := by
    rw [div_eq_div_iff (hGne u v h h2) (hG' ξ v (hmem ξ hξ) hξ.2)]
    linarith
  have h4 := hδ2 (x := (ξ, v)) ⟨hmem ξ hξ, hξ.2⟩ (by
    rw [Prod.dist_eq, max_lt_iff, Real.dist_eq, Real.dist_eq, abs_lt, abs_lt]
    simp only
    refine ⟨⟨?_, ?_⟩, hd.2⟩ <;> linarith [hξ.1, hξ.2, hd.1.1, hd.2.2])
  simp only at h4 ⊢
  rw [h3]
  exact h4

/-- A continuous function on `D` without the centre, with limit `0` at the centre, extends. -/
lemma cont_glue {F : ℝ → ℝ → ℝ} (h1 : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Do S))
    (h0 : ∀ a, (a, a) ∈ S.D → F a a = 0)
    (h2 : ∀ a, (a, a) ∈ S.D → Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 0)) :
    ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D := by
  rintro ⟨u, v⟩ hD
  rcases (le_of_mem S hD).eq_or_lt with h | h
  · subst h
    have hQ : S.D ⊆ Do S ∪ {p : ℝ × ℝ | p ∈ S.D ∧ p.1 = p.2} := by
      intro p hp
      rcases (S.D_sub hp).2.eq_or_lt with h | h
      · exact Or.inr ⟨hp, h⟩
      · exact Or.inl ⟨hp, h⟩
    refine ContinuousWithinAt.mono (ContinuousWithinAt.union ?_ ?_) hQ
    · show Tendsto _ _ _
      simp only [h0 u hD]
      exact h2 u hD
    · show Tendsto _ _ _
      simp only [h0 u hD]
      refine tendsto_const_nhds.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with p hp
      obtain ⟨hp1, hp2⟩ := hp
      have hp3 : (p.1, p.1) ∈ S.D := by
        have : p = (p.1, p.1) := Prod.ext rfl hp2.symm
        rwa [this] at hp1
      rw [← hp2]
      exact (h0 p.1 hp3).symm
  · have h3 : ContinuousWithinAt (fun p : ℝ × ℝ => F p.1 p.2) (Do S) (u, v) := h1 _ ⟨hD, h⟩
    refine h3.mono_of_mem_nhdsWithin ?_
    have ho : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
    filter_upwards [self_mem_nhdsWithin, mem_nhdsWithin_of_mem_nhds (ho.mem_nhds h)] with p hp hp'
    exact ⟨hp, hp'⟩

end Domain

/-! ### The fields of the internal form -/

section Fields

variable (S : Development) {u v a : ℝ}

/-- `f = 1 - 2m/r` -/
def f (u v : ℝ) : ℝ := fOf (S.r u v) (S.m u v)
/-- `μ = 2m/r` -/
def mu (u v : ℝ) : ℝ := 2 * S.m u v / S.r u v
/-- `q = μ/(f r)` -/
def q (u v : ℝ) : ℝ := qOf (S.r u v) (S.m u v)
/-- `θ = ∂_v(rφ)/λ - φ`, extended by `0` to the centre -/
def th (u v : ℝ) : ℝ := if u < v then S.P u v / S.lam u v - S.φ u v else 0
/-- `ζ = ∂_u(rφ)/ν - φ`, extended by `0` to the centre -/
def ze (u v : ℝ) : ℝ := if u < v then S.W u v / S.nu u v - S.φ u v else 0

lemma th_eq (huv : u < v) : th S u v = S.P u v / S.lam u v - S.φ u v := ite_eq_left huv
lemma ze_eq (huv : u < v) : ze S u v = S.W u v / S.nu u v - S.φ u v := ite_eq_left huv
lemma th_diag (u : ℝ) : th S u u = 0 := ite_eq_right (lt_irrefl u)
lemma ze_diag (u : ℝ) : ze S u u = 0 := ite_eq_right (lt_irrefl u)

lemma r_pos (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.r u v := Development.r_pos h huv

lemma f_pos (h : (u, v) ∈ S.D) (huv : u < v) : 0 < f S u v := by
  have h := S.mu_lt u v h huv
  unfold f fOf
  linarith

lemma f_eq (u v : ℝ) : f S u v = 1 - mu S u v := rfl
lemma q_eq (u v : ℝ) : q S u v = mu S u v / (f S u v * S.r u v) := rfl
lemma mu_eq (u v : ℝ) : mu S u v = 1 - f S u v := by rw [f_eq]; ring

/-- `∂_v(rφ) = λφ + r ∂_vφ` -/
lemma P_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    S.P u v = S.lam u v * S.φ u v + S.r u v * S.φ_v u v :=
  (S.rφ_C1.deriv_v u v h huv).unique ((S.r_C1.deriv_v u v h huv).mul (S.hφ_v u v h huv))

/-- `∂_u(rφ) = νφ + r ∂_uφ` -/
lemma W_eq (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.W u v = S.nu u v * S.φ u v + S.r u v * S.φ_u u v :=
  (S.rφ_C1.deriv_u u v h hu huv).unique
    ((S.r_C1.deriv_u u v h hu huv).mul (S.hφ_u u v h hu huv))

lemma φ_v_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    S.φ_v u v = S.lam u v * th S u v / S.r u v := by
  have h1 := (r_pos S h huv).ne'
  have h2 := (S.lam_pos u v h).ne'
  rw [th_eq S huv, P_eq S h huv]
  field_simp
  ring

lemma φ_u_eq (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.φ_u u v = S.nu u v * ze S u v / S.r u v := by
  have h1 := (r_pos S h huv).ne'
  have h2 := (S.nu_neg u v h).ne
  rw [ze_eq S huv, W_eq S h hu huv]
  field_simp
  ring

/-! #### Continuity off the centre -/

variable {S} in
/-- continuity on `D` implies continuity off the centre -/
lemma cD {F : ℝ → ℝ → ℝ} (h : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) :
    ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (Do S) := h.mono (Do_subset_D S)

lemma cont_φ : ContinuousOn (fun p : ℝ × ℝ => S.φ p.1 p.2) (Do S) := by
  refine ((S.rφ_C1.cont.mono (Do_subset_D S)).div (cD S.r_C1.cont)
    (fun p hp => (r_pos S hp.1 hp.2).ne')).congr (fun p hp => ?_)
  have h := (r_pos S hp.1 hp.2).ne'
  simp only [Pi.div_apply]
  field_simp

lemma cont_mu : ContinuousOn (fun p : ℝ × ℝ => mu S p.1 p.2) (Do S) :=
  (continuousOn_const.mul (cD S.m_cont)).div (cD S.r_C1.cont)
    (fun _ hp => (r_pos S hp.1 hp.2).ne')

lemma cont_f : ContinuousOn (fun p : ℝ × ℝ => f S p.1 p.2) (Do S) :=
  continuousOn_const.sub (cont_mu S)

lemma cont_q : ContinuousOn (fun p : ℝ × ℝ => q S p.1 p.2) (Do S) :=
  (cont_mu S).div ((cont_f S).mul (cD S.r_C1.cont))
    (fun _ hp => (mul_pos (f_pos S hp.1 hp.2) (r_pos S hp.1 hp.2)).ne')

lemma cont_th_o : ContinuousOn (fun p : ℝ × ℝ => th S p.1 p.2) (Do S) :=
  (((cD S.P_C1.cont).div (cD S.lam_C1.cont)
    (fun p hp => (S.lam_pos p.1 p.2 hp.1).ne')).sub (cont_φ S)).congr
    (fun _ hp => th_eq S hp.2)

lemma cont_ze_o : ContinuousOn (fun p : ℝ × ℝ => ze S p.1 p.2) (Do S) :=
  (((cD S.W_C1.cont).div (cD S.nu_C1.cont)
    (fun p hp => (S.nu_neg p.1 p.2 hp.1).ne)).sub (cont_φ S)).congr
    (fun _ hp => ze_eq S hp.2)

lemma cont_a : ContinuousOn (fun p : ℝ × ℝ => S.a p.1 p.2) S.D :=
  ((S.P_C1.cont_v.mul S.lam_C1.cont).sub (S.P_C1.cont.mul S.lam_C1.cont_v)).div
    (S.lam_C1.cont.pow 3) (fun p hp => pow_ne_zero 3 (S.lam_pos p.1 p.2 hp).ne')

/-! #### The wave equation for `∂_u(rφ)` -/

lemma P_u_eq_W_v (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) : S.P_u u v = S.W_v u v :=
  (S.P_C1.deriv_u u v h hu huv).unique
    (LukOh.mixed_deriv (F := fun u v => S.r u v * S.φ u v) (G := S.W) (H := S.P) (K := S.W_v)
      (isOpen_Di S) (fun u v h => S.rφ_C1.deriv_u u v h.1 h.2.1 h.2.2)
      (fun u v h => S.rφ_C1.deriv_v u v h.1 h.2.2) (fun u v h => S.W_C1.deriv_v u v h.1 h.2.2)
      (S.W_C1.cont_v.mono ((Di_subset_Do S).trans (Do_subset_D S))) ⟨h, hu, huv⟩)

lemma P_u_eq (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.P_u u v = q S u v * S.lam u v * S.nu u v * S.φ u v := S.eq_φ u v h hu huv

lemma lam_u_eq (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.lam_u u v = q S u v * S.lam u v * S.nu u v := S.eq_lam u v h hu huv

lemma nu_v_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    S.nu_v u v = q S u v * S.lam u v * S.nu u v := S.eq_nu u v h huv

/-- The wave equation in the form `∂_v ∂_u(rφ) = q λ ν φ`, also on the initial cone. -/
lemma W_v_eq (h : (u, v) ∈ S.D) (huv : u < v) :
    S.W_v u v = q S u v * S.lam u v * S.nu u v * S.φ u v :=
  eq_ext S (F := S.W_v) (G := fun u v => q S u v * S.lam u v * S.nu u v * S.φ u v)
    (cD S.W_C1.cont_v)
    ((((cont_q S).mul (cD S.lam_C1.cont)).mul (cD S.nu_C1.cont)).mul (cont_φ S))
    (fun u v h hu huv => by rw [← P_u_eq_W_v S h hu huv, P_u_eq S h hu huv]) h huv

/-! #### First derivatives -/

lemma m_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.m u y) (1 / 2 * f S u v * S.lam u v * th S u v ^ 2) v := by
  have h1 := (r_pos S h huv).ne'
  have h2 := (S.lam_pos u v h).ne'
  refine (S.eq_m_v u v h huv).congr_deriv ?_
  rw [φ_v_eq S h huv]
  change f S u v * _ * _ / _ = _
  field_simp

lemma m_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.m x v) (1 / 2 * f S u v * S.nu u v * ze S u v ^ 2) u := by
  have h1 := (r_pos S h huv).ne'
  have h2 := (S.nu_neg u v h).ne
  refine (S.eq_m_u u v h hu huv).congr_deriv ?_
  rw [φ_u_eq S h hu huv]
  change f S u v * _ * _ / _ = _
  field_simp

/-- `∂_v (∂_v(rφ)/λ) = λ a` -/
lemma al_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.P u y / S.lam u y) (S.lam u v * S.a u v) v := by
  have h2 := (S.lam_pos u v h).ne'
  refine ((S.P_C1.deriv_v u v h huv).div (S.lam_C1.deriv_v u v h huv) h2).congr_deriv ?_
  unfold Development.a
  field_simp

/-- `∂_u (∂_v(rφ)/λ) = -ν q θ` -/
lemma al_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.P x v / S.lam x v) (-S.nu u v * q S u v * th S u v) u := by
  have h2 := (S.lam_pos u v h).ne'
  refine ((S.P_C1.deriv_u u v h hu huv).div (S.lam_C1.deriv_u u v h hu huv) h2).congr_deriv ?_
  rw [P_u_eq S h hu huv, lam_u_eq S h hu huv, th_eq S huv]
  field_simp
  ring

/-- `∂_v (∂_u(rφ)/ν) = -λ q ζ` -/
lemma be_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.W u y / S.nu u y) (-S.lam u v * q S u v * ze S u v) v := by
  have h2 := (S.nu_neg u v h).ne
  refine ((S.W_C1.deriv_v u v h huv).div (S.nu_C1.deriv_v u v h huv) h2).congr_deriv ?_
  rw [W_v_eq S h huv, nu_v_eq S h huv, ze_eq S huv]
  field_simp
  ring

lemma th_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => th S u y) (S.lam u v * (S.a u v - th S u v / S.r u v)) v := by
  have he : (fun y => th S u y) =ᶠ[𝓝 v] fun y => S.P u y / S.lam u y - S.φ u y := by
    filter_upwards [lt_mem_nhds huv] with y hy
    exact th_eq S hy
  refine (((al_v S h huv).sub (S.hφ_v u v h huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_v_eq S h huv]
  ring

lemma th_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => th S x v)
      (-S.nu u v * (q S u v * th S u v + ze S u v / S.r u v)) u := by
  have he : (fun x => th S x v) =ᶠ[𝓝 u] fun x => S.P x v / S.lam x v - S.φ x v := by
    filter_upwards [gt_mem_nhds huv] with y hy
    exact th_eq S hy
  refine (((al_u S h hu huv).sub (S.hφ_u u v h hu huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_u_eq S h hu huv]
  ring

lemma ze_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => ze S u y)
      (-S.lam u v * (q S u v * ze S u v + th S u v / S.r u v)) v := by
  have he : (fun y => ze S u y) =ᶠ[𝓝 v] fun y => S.W u y / S.nu u y - S.φ u y := by
    filter_upwards [lt_mem_nhds huv] with y hy
    exact ze_eq S hy
  refine (((be_v S h huv).sub (S.hφ_v u v h huv)).congr_of_eventuallyEq he).congr_deriv ?_
  rw [φ_v_eq S h huv]
  ring

lemma q_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => q S u y)
      (S.lam u v * (f S u v * th S u v ^ 2 - 2 * mu S u v + mu S u v ^ 2) /
        (f S u v ^ 2 * S.r u v ^ 2)) v :=
  LukOh.hasDerivAt_qOf (r := fun y => S.r u y) (m := fun y => S.m u y)
    (S.r_C1.deriv_v u v h huv) (m_v S h huv) (r_pos S h huv).ne' (f_pos S h huv).ne'

/-! #### The equation for `∂_u a` -/

/-- The source term of the equation for `a` is continuous off the centre. -/
lemma cont_src : ContinuousOn (fun p : ℝ × ℝ => th S p.1 p.2 *
    (th S p.1 p.2 ^ 2 - 3 * mu S p.1 p.2) / (f S p.1 p.2 * S.r p.1 p.2 ^ 2)) (Do S) :=
  ((cont_th_o S).mul (((cont_th_o S).pow 2).sub (continuousOn_const.mul (cont_mu S)))).div
    ((cont_f S).mul ((cD S.r_C1.cont).pow 2))
    (fun _ hp => mul_ne_zero (f_pos S hp.1 hp.2).ne' (pow_ne_zero 2 (r_pos S hp.1 hp.2).ne'))

/-- `∂_u (λ a) = ∂_v (-ν q θ)`. -/
lemma lama_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.lam x v * S.a x v)
      (-S.nu u v * S.lam u v * (q S u v * S.a u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) u := by
  refine LukOh.mixed_deriv (F := fun u v => S.P u v / S.lam u v)
    (G := fun u v => -S.nu u v * q S u v * th S u v) (H := fun u v => S.lam u v * S.a u v)
    (K := fun u v => -S.nu u v * S.lam u v * (q S u v * S.a u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) (isOpen_Di S)
    (fun u v h => al_u S h.1 h.2.1 h.2.2) (fun u v h => al_v S h.1 h.2.2) ?_ ?_ ⟨h, hu, huv⟩
  · rintro u v ⟨h, h1, h2⟩
    simp only at h1 h2
    have hr := (r_pos S h h2).ne'
    have hf := (f_pos S h h2).ne'
    refine (((S.nu_C1.deriv_v u v h h2).neg.mul (q_v S h h2)).mul
      (th_v S h h2)).congr_deriv ?_
    simp only [Pi.mul_apply, Pi.neg_apply]
    rw [nu_v_eq S h h2, q_eq, mu_eq]
    field_simp
    ring
  · exact ((((cD S.nu_C1.cont).neg.mul (cD S.lam_C1.cont))).mul
      (((cont_q S).mul (cD (cont_a S))).add (cont_src S))).mono (Di_subset_Do S)

lemma a_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.a x v)
      (-S.nu u v * (2 * q S u v * S.a u v +
        th S u v * (th S u v ^ 2 - 3 * mu S u v) / (f S u v * S.r u v ^ 2))) u := by
  have hl := (S.lam_pos u v h).ne'
  -- near `(u, v)` all points `(x, v)` are in the domain
  have hev : ∀ᶠ x in 𝓝 u, (x, v) ∈ Di S :=
    (continuous_id.prodMk continuous_const).continuousAt.eventually
      ((isOpen_Di S).mem_nhds (show ((u, v) : ℝ × ℝ) ∈ Di S from ⟨h, hu, huv⟩))
  have he : (fun x => S.a x v) =ᶠ[𝓝 u] fun x => S.lam x v * S.a x v / S.lam x v := by
    filter_upwards [hev] with x hx
    have := (S.lam_pos x v hx.1).ne'
    field_simp
  refine (((lama_u S h hu huv).div (S.lam_C1.deriv_u u v h hu huv) hl).congr_of_eventuallyEq
    he).congr_deriv ?_
  rw [lam_u_eq S h hu huv]
  have hr := (r_pos S h huv).ne'
  have hf := (f_pos S h huv).ne'
  field_simp
  ring

/-! #### Behaviour at the centre -/

variable {S} in
/-- A continuous function on `D` tends to its value on the centre. -/
lemma lim_diag {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (a, a) ∈ S.D) :
    Tendsto (fun p : ℝ × ℝ => F p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 (F a a)) :=
  (hF (a, a) h).mono_left (nhdsWithin_mono _ (Do_subset_D S))

/-- `φ → ∂_v(rφ)/λ` at the centre. -/
lemma lim_φ_v (h : (a, a) ∈ S.D) : Tendsto (fun p : ℝ × ℝ => S.φ p.1 p.2) (𝓝[Do S] (a, a))
    (𝓝 (S.P a a / S.lam a a)) := by
  have h := centre_v S (F := fun u v => S.r u v * S.φ u v) (F' := S.P) (G := S.r) (G' := S.lam)
    (L := S.P a a / S.lam a a) (a := a)
    (fun u v h => contOn_v (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont h)
    (fun u v h => contOn_v S.r_C1.cont h)
    (fun u h => by simp only [S.r_centre u h, zero_mul]) S.r_centre
    S.rφ_C1.deriv_v S.r_C1.deriv_v
    (fun u v h huv => (r_pos S h huv).ne') (fun u v h _ => (S.lam_pos u v h).ne')
    ((lim_diag S.P_C1.cont h).div (lim_diag S.lam_C1.cont h) (S.lam_pos a a h).ne')
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `φ → ∂_u(rφ)/ν` at the centre. -/
lemma lim_φ_u (h : (a, a) ∈ S.D) : Tendsto (fun p : ℝ × ℝ => S.φ p.1 p.2) (𝓝[Do S] (a, a))
    (𝓝 (S.W a a / S.nu a a)) := by
  have h := centre_u S (F := fun u v => S.r u v * S.φ u v) (F' := S.W) (G := S.r) (G' := S.nu)
    (L := S.W a a / S.nu a a) h
    (fun v h => contOn_u (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont h)
    (fun v h => contOn_u S.r_C1.cont h)
    (fun u h => by simp only [S.r_centre u h, zero_mul]) S.r_centre
    S.rφ_C1.deriv_u S.r_C1.deriv_u
    (fun u v h huv => (r_pos S h huv).ne') (fun u v h _ => (S.nu_neg u v h).ne)
    ((lim_diag S.W_C1.cont h).div (lim_diag S.nu_C1.cont h) (S.nu_neg a a h).ne)
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  have := (r_pos S hp.1 hp.2).ne'
  field_simp

/-- `λ = -ν` on the centre. -/
lemma lam_diag (h : (a, a) ∈ S.D) : S.lam a a = - S.nu a a := by
  have hl := (S.lam_pos a a h).ne'
  have hn := (S.nu_neg a a h).ne
  have h1 := centre_v S (F := fun u v => v - u) (F' := fun _ _ => 1) (G := S.r) (G' := S.lam)
    (L := 1 / S.lam a a) (a := a)
    (fun u _ _ => (continuous_id.sub continuous_const).continuousOn)
    (fun u v h => contOn_v S.r_C1.cont h) (fun u _ => sub_self u) S.r_centre
    (fun u v _ _ => (hasDerivAt_id v).sub_const u) S.r_C1.deriv_v
    (fun u v h huv => (r_pos S h huv).ne') (fun u v h _ => (S.lam_pos u v h).ne')
    (tendsto_const_nhds.div (lim_diag S.lam_C1.cont h) hl)
  have h2 := centre_u S (F := fun u v => v - u) (F' := fun _ _ => -1) (G := S.r) (G' := S.nu)
    (L := -1 / S.nu a a) h
    (fun v _ => (continuous_const.sub continuous_id).continuousOn)
    (fun v h => contOn_u S.r_C1.cont h) (fun u _ => sub_self u) S.r_centre
    (fun u v _ _ _ => (hasDerivAt_id u).const_sub v) S.r_C1.deriv_u
    (fun u v h huv => (r_pos S h huv).ne') (fun u v h _ => (S.nu_neg u v h).ne)
    (tendsto_const_nhds.div (lim_diag S.nu_C1.cont h) hn)
  have := centre_neBot S h
  have h3 := tendsto_nhds_unique h1 h2
  rw [div_eq_div_iff hl hn] at h3
  linarith

lemma lim_th (h : (a, a) ∈ S.D) :
    Tendsto (fun p : ℝ × ℝ => th S p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 0) := by
  have h := ((lim_diag S.P_C1.cont h).div (lim_diag S.lam_C1.cont h)
    (S.lam_pos a a h).ne').sub (lim_φ_v S h)
  rw [sub_self] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  exact (th_eq S hp.2).symm

lemma lim_ze (h : (a, a) ∈ S.D) :
    Tendsto (fun p : ℝ × ℝ => ze S p.1 p.2) (𝓝[Do S] (a, a)) (𝓝 0) := by
  have h := ((lim_diag S.W_C1.cont h).div (lim_diag S.nu_C1.cont h)
    (S.nu_neg a a h).ne).sub (lim_φ_u S h)
  rw [sub_self] at h
  refine h.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with p hp
  exact (ze_eq S hp.2).symm

lemma cont_th : ContinuousOn (fun p : ℝ × ℝ => th S p.1 p.2) S.D :=
  cont_glue S (cont_th_o S) (fun a _ => th_diag S a) (fun _ h => lim_th S h)

lemma cont_ze : ContinuousOn (fun p : ℝ × ℝ => ze S p.1 p.2) S.D :=
  cont_glue S (cont_ze_o S) (fun a _ => ze_diag S a) (fun _ h => lim_ze S h)

/-! #### The structure -/

/-- The internal form of a development. -/
def dsol : DSol where
  D := S.D
  D_sub := S.D_sub
  D_init := S.D_init
  D_past := S.D_past
  D_open := S.D_open
  r := S.r
  lam := S.lam
  nu := S.nu
  m := S.m
  phi := S.φ
  th := th S
  ze := ze S
  da := S.a
  cont_r := S.r_C1.cont
  cont_lam := S.lam_C1.cont
  cont_nu := S.nu_C1.cont
  cont_m := S.m_cont
  cont_phi := cont_φ S
  cont_th := cont_th S
  cont_ze := cont_ze S
  cont_da := cont_a S
  r_diag := S.r_centre
  m_diag := S.m_centre
  th_diag := fun u _ => th_diag S u
  ze_diag := fun u _ => ze_diag S u
  lam_diag := fun _ h => lam_diag S h
  lam_pos := S.lam_pos
  nu_neg := S.nu_neg
  f_pos := fun _ _ h huv => f_pos S h huv
  r_v := S.r_C1.deriv_v
  nu_v := fun u v h huv => (S.nu_C1.deriv_v u v h huv).congr_deriv (S.eq_nu u v h huv)
  m_v := fun _ _ h huv => m_v S h huv
  phi_v := fun u v h huv => (S.hφ_v u v h huv).congr_deriv (φ_v_eq S h huv)
  th_v := fun _ _ h huv => th_v S h huv
  ze_v := fun _ _ h huv => ze_v S h huv
  r_u := S.r_C1.deriv_u
  lam_u := fun u v h hu huv => (S.lam_C1.deriv_u u v h hu huv).congr_deriv (S.eq_lam u v h hu huv)
  m_u := fun _ _ h hu huv => m_u S h hu huv
  phi_u := fun u v h hu huv => (S.hφ_u u v h hu huv).congr_deriv (φ_u_eq S h hu huv)
  th_u := fun _ _ h hu huv => th_u S h hu huv
  da_u := fun _ _ h hu huv => a_u S h hu huv

end Fields

end DomOfDev

/-- A development gives a solution in the internal form on the same domain. -/
theorem Development.exists_dsol (S : Development) : ∃ T : DSol, T.D = S.D ∧ T.r = S.r ∧
    T.lam = S.lam ∧ T.nu = S.nu ∧ T.m = S.m ∧ T.da = S.a :=
  ⟨DomOfDev.dsol S, rfl, rfl, rfl, rfl, rfl, rfl⟩

end ScalarCollapse
