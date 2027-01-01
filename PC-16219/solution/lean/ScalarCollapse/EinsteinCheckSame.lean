import ScalarCollapse.CauchyEinsteinPlain
import ScalarCollapse.EinsteinCheckMore
import ScalarCollapse.CauchyGeodesicCheck

/-!
# Tests of `CauchyDev.alternative_b_excluded_of_einstein`

Written by the agent of review 61. The theorem says that there is a development `S` with the given functions for which an
implication holds. `no_choice`, `Same.isPart`: completeness, fall-off and the part `{u ≥ 0}` are the same for all developments
with the same domain and the same functions `r`, `φ`, `Ω²`; so `S` cannot be chosen such that the implication says nothing.
`flat_all`: for flat space all hypotheses of the theorem and both premises of the implication hold. `flat_kretschmann`: the
Kretschmann scalar of flat space is 0.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse.EinsteinCheck

open ScalarCollapse.Einstein ScalarCollapse.CauchyCheck

lemma glue_congr {D : Set (ℝ × ℝ)} {F G F' G' : ℝ → ℝ → ℝ} (h1 : ∀ p ∈ D, F p.1 p.2 = F' p.1 p.2)
    (h2 : ∀ p ∈ D, G p.1 p.2 = G' p.1 p.2) {p q : ℝ} (h : (min p q, max p q) ∈ D) : glue F G p q = glue F' G' p q := by
  unfold glue
  split_ifs with hpq
  · rw [min_eq_left hpq, max_eq_right hpq] at h; exact h1 _ h
  · have hpq' : q ≤ p := (not_le.mp hpq).le
    rw [min_eq_right hpq', max_eq_left hpq'] at h; exact h2 _ h

/-- two developments with the same domain and the same functions `r`, `φ`, `Ω²` (what the conclusion of the theorem fixes, without
its part on the derivatives) -/
structure Same (S1 S2 : CauchyDev) : Prop where
  D : S1.D = S2.D
  r : ∀ u v, S1.r u v = S2.r u v
  φ : ∀ u v, S1.φ u v = S2.φ u v
  Om : ∀ u v, S1.Om u v = S2.Om u v

lemma Same.symm {S1 S2 : CauchyDev} (h : Same S1 S2) : Same S2 S1 :=
  ⟨h.D.symm, fun u v => (h.r u v).symm, fun u v => (h.φ u v).symm, fun u v => (h.Om u v).symm⟩

lemma Same.fields {S1 S2 : CauchyDev} (h : Same S1 S2) : ∀ p ∈ S1.D,
    (S1.nu p.1 p.2 = S2.nu p.1 p.2 ∧ S1.lam p.1 p.2 = S2.lam p.1 p.2) ∧
    (S1.φu p.1 p.2 = S2.φu p.1 p.2 ∧ S1.φv p.1 p.2 = S2.φv p.1 p.2) ∧
    (S1.Omu p.1 p.2 = S2.Omu p.1 p.2 ∧ S1.Omv p.1 p.2 = S2.Omv p.1 p.2) := by
  have er : S2.r = S1.r := by funext u v; exact (h.r u v).symm
  have ep : S2.φ = S1.φ := by funext u v; exact (h.φ u v).symm
  have eO : S2.Om = S1.Om := by funext u v; exact (h.Om u v).symm
  have c1 := S2.r_C1; rw [er, ← h.D] at c1
  have c2 := S2.φ_C1; rw [ep, ← h.D] at c2
  have c3 := S2.Om_C1; rw [eO, ← h.D] at c3
  exact fun p hp => ⟨partials_unique S1 S1.r_C1 c1 p hp, partials_unique S1 S1.φ_C1 c2 p hp, partials_unique S1 S1.Om_C1 c3 p hp⟩

lemma Same.geod {S1 S2 : CauchyDev} (h : Same S1 S2) {b a : ℝ} {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : S1.CausalGeodesic b a p q p' q' J2) : S2.CausalGeodesic b a p q p' q' J2 := by
  have f := h.fields
  have gr : ∀ s ∈ Ioo b a, glue S1.r S1.r (p s) (q s) = glue S2.r S2.r (p s) (q s) := fun s hs =>
    glue_congr (fun p _ => h.r _ _) (fun p _ => h.r _ _) (g.mem s hs)
  have gO : ∀ s ∈ Ioo b a, glue S1.Om S1.Om (p s) (q s) = glue S2.Om S2.Om (p s) (q s) := fun s hs =>
    glue_congr (fun p _ => h.Om _ _) (fun p _ => h.Om _ _) (g.mem s hs)
  have gOu : ∀ s ∈ Ioo b a, glue S1.Omu S1.Omv (p s) (q s) = glue S2.Omu S2.Omv (p s) (q s) := fun s hs =>
    glue_congr (fun p hp => (f p hp).2.2.1) (fun p hp => (f p hp).2.2.2) (g.mem s hs)
  have gOv : ∀ s ∈ Ioo b a, glue S1.Omv S1.Omu (p s) (q s) = glue S2.Omv S2.Omu (p s) (q s) := fun s hs =>
    glue_congr (fun p hp => (f p hp).2.2.2) (fun p hp => (f p hp).2.2.1) (g.mem s hs)
  have gl : ∀ s ∈ Ioo b a, glue S1.lam S1.nu (p s) (q s) = glue S2.lam S2.nu (p s) (q s) := fun s hs =>
    glue_congr (fun p hp => (f p hp).1.2) (fun p hp => (f p hp).1.1) (g.mem s hs)
  have gn : ∀ s ∈ Ioo b a, glue S1.nu S1.lam (p s) (q s) = glue S2.nu S2.lam (p s) (q s) := fun s hs =>
    glue_congr (fun p hp => (f p hp).1.1) (fun p hp => (f p hp).1.2) (g.mem s hs)
  exact
    { J2_nonneg := g.J2_nonneg
      mem := fun s hs => h.D ▸ g.mem s hs
      deriv_p := g.deriv_p
      deriv_q := g.deriv_q
      future := g.future
      causal := fun s hs => by rw [← gr s hs, ← gO s hs]; exact g.causal s hs
      geod_p := fun s hs => by rw [← gOu s hs, ← gl s hs, ← gr s hs, ← gO s hs]; exact g.geod_p s hs
      geod_q := fun s hs => by rw [← gOv s hs, ← gn s hs, ← gr s hs, ← gO s hs]; exact g.geod_q s hs }

/-- completeness depends only on `D`, `r`, `Ω²` -/
theorem Same.complete {S1 S2 : CauchyDev} (h : Same S1 S2) (hc : S1.CausallyComplete) : S2.CausallyComplete := by
  intro b a p q p' q' J2 hba g
  obtain ⟨P, Q, h1, h2, h3⟩ := hc b a p q p' q' J2 hba (h.symm.geod g)
  exact ⟨P, Q, h.D ▸ h1, h2, h3⟩

/-- the fall-off condition depends only on `D`, `r`, `φ`, `Ω²` -/
theorem Same.fallOff {S1 S2 : CauchyDev} (h : Same S1 S2) {ω K s0 : ℝ} (hs0 : 0 < s0) (hA : S1.FallOff ω K s0) :
    S2.FallOff ω K s0 := by
  have f := h.fields
  have er : S1.r = S2.r := by funext u v; exact h.r u v
  have ep : S1.φ = S2.φ := by funext u v; exact h.φ u v
  have g1 : ∀ s, 0 ≤ s → S1.nu (-s) s + S1.lam (-s) s = S2.nu (-s) s + S2.lam (-s) s := fun s hs => by
    have := (f _ (S1.D_init s hs)).1
    simp only at this; rw [this.1, this.2]
  have g2 : ∀ s, 0 ≤ s → S1.φu (-s) s + S1.φv (-s) s = S2.φu (-s) s + S2.φv (-s) s := fun s hs => by
    have := (f _ (S1.D_init s hs)).2.1
    simp only at this; rw [this.1, this.2]
  intro s hs
  have hs' : 0 < s := lt_of_lt_of_le hs0 hs
  have d1 : deriv (fun t => S1.nu (-t) t + S1.lam (-t) t) s = deriv (fun t => S2.nu (-t) t + S2.lam (-t) t) s :=
    Filter.EventuallyEq.deriv_eq (by filter_upwards [Ioi_mem_nhds hs'] with t ht using g1 t (le_of_lt ht))
  have d2 : deriv (fun t => S1.φu (-t) t + S1.φv (-t) t) s = deriv (fun t => S2.φu (-t) t + S2.φv (-t) t) s :=
    Filter.EventuallyEq.deriv_eq (by filter_upwards [Ioi_mem_nhds hs'] with t ht using g2 t (le_of_lt ht))
  have := hA s hs
  rw [er, ep, g1 s hs'.le, g2 s hs'.le, d1, d2] at this
  exact this

/-- So for every `S` with the given functions (not only for the one that the theorem provides) completeness and fall-off are the
same conditions as for the `S` of the theorem: `S` cannot be chosen so that the implication is empty. -/
theorem no_choice {S1 S2 : CauchyDev} (h : Same S1 S2) :
    (S1.CausallyComplete ↔ S2.CausallyComplete) ∧
    ∀ ω K s0 : ℝ, 0 < ω → (S1.FallOff ω K s0 ↔ S2.FallOff ω K s0) := by
  refine ⟨⟨h.complete, h.symm.complete⟩, fun ω K s0 hω => ?_⟩
  by_cases hs : 0 < s0
  · exact ⟨h.fallOff hs, h.symm.fallOff hs⟩
  · exact ⟨fun hA => absurd hA (by
        intro hA
        have := hA 0 (not_lt.mp hs)
        have h1 := this.1
        rw [Real.zero_rpow (by linarith)] at h1
        norm_num at h1), fun hA => absurd hA (by
        intro hA
        have := hA 0 (not_lt.mp hs)
        have h1 := this.1
        rw [Real.zero_rpow (by linarith)] at h1
        norm_num at h1)⟩

/-- the parts `{u ≥ 0}` are the same, too -/
theorem Same.isPart {S1 S2 : CauchyDev} (h : Same S1 S2) (hD : S1.D = E) {T : C1Solution} {k : ℝ → ℝ} (hT : S1.IsPart T k) :
    S2.IsPart T k := by
  have f := h.fields
  refine ⟨fun v hv => by rw [hT.h_eq v hv, h.r], hT.mono, hT.surj, fun u v h1 h2 => by rw [hT.r_eq u v h1 h2, h.r],
    fun u v h1 h2 => by rw [hT.φ_eq u v h1 h2, h.φ], fun u v h1 h2 => ?_⟩
  have hp : (u, v) ∈ S1.D := by rw [hD]; exact ⟨by show 0 ≤ u + v; linarith, h2⟩
  have := (f _ hp).1
  simp only at this
  rw [hT.m_eq u v h1 h2]
  unfold CauchyDev.m
  rw [h.r, h.Om, this.1, this.2]

/-- for flat space both premises hold, for every `S` with these functions -/
theorem flat_premises (S : CauchyDev) (hD : S.D = E) (h1 : ∀ u v, S.r u v = (v - u) / 2) (h2 : ∀ u v, S.φ u v = 0)
    (h3 : ∀ u v, S.Om u v = 1) : S.CausallyComplete ∧ S.FallOff 1 0 1 := by
  have h : Same CauchyCritCheckFlat.flat S :=
    ⟨hD.symm, fun u v => (h1 u v).symm, fun u v => (h2 u v).symm, fun u v => (h3 u v).symm⟩
  exact ⟨h.complete CauchyGeodesicCheck.flat_hyp.1, h.fallOff one_pos CauchyGeodesicCheck.flat_hyp.2⟩

/-- all hypotheses of the theorem and both premises of its implication hold together -/
theorem flat_all : ∃ S : CauchyDev, S.D = E ∧ (S.CausallyComplete ∧ S.FallOff 1 0 1) ∧
    ∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  have hE : ∀ u v θ χ : ℝ, (u, v) ∈ E → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric (fun p : ℝ × ℝ => (p.2 - p.1) / 2) (fun _ : ℝ × ℝ => (1 : ℝ)))
        (fun y => (fun _ : ℝ × ℝ => (0 : ℝ)) (y 0, y 1)) ![u, v, θ, χ] :=
    fun u v θ χ _ h0 huv hs => EinsteinCheck.flat_einstein h0 huv hs
  obtain ⟨S, ⟨h0, h1, h2, h3, -⟩, hS⟩ := CauchyDev.alternative_b_excluded_of_einstein (U := univ) (D := E)
    (R := fun p => (p.2 - p.1) / 2) (Φ := fun _ => 0) (O := fun _ => 1) isOpen_univ (subset_univ _) le_rfl
    CauchyExamples.E_init (fun _ _ _ _ _ h _ _ => h) (fun _ _ => self_mem_nhdsWithin) (by fun_prop) contDiffOn_const
    contDiffOn_const (fun _ _ => one_pos) (fun _ _ => rfl) (fun _ _ => by simp) (fun p _ h => by linarith) hE
  have hp := flat_premises S h0 h1 h2 h3
  obtain ⟨-, ⟨T, h, hT⟩, g⟩ := hS hp.1 1 0 1 (by norm_num) hp.2
  exact ⟨S, h0, hp, T, h, hT, (g T h hT).1, (g T h hT).2.1⟩

/-- flat space has Kretschmann scalar 0 -/
theorem flat_kretschmann {R O : ℝ × ℝ → ℝ} (hR' : R = fun p : ℝ × ℝ => (p.2 - p.1) / 2) (hO' : O = fun _ : ℝ × ℝ => (1 : ℝ))
    {u v θ χ : ℝ} (h0 : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) : kretschmann (metric R O) ![u, v, θ, χ] = 0 := by
  have hU : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  have e1 : pu R = fun _ => -1 / 2 := by
    rw [hR']; funext q; simp only [pu]; rw [deriv_div_const, deriv_const_sub]; simp
  have e2 : pv R = fun _ => 1 / 2 := by
    rw [hR']; funext q; simp only [pv]; rw [deriv_div_const, deriv_sub_const]; simp
  have e3 : ∀ c : ℝ, pu (fun _ : ℝ × ℝ => c) = fun _ => 0 := fun c => by funext q; simp [pu]
  have e4 : ∀ c : ℝ, pv (fun _ : ℝ × ℝ => c) = fun _ => 0 := fun c => by funext q; simp [pv]
  have e5 : pu O = fun _ => 0 := by rw [hO']; exact e3 1
  have e6 : pv O = fun _ => 0 := by rw [hO']; exact e4 1
  have hE : EinsteinScalar (metric R O) (fun y => (fun _ : ℝ × ℝ => (0 : ℝ)) (y 0, y 1)) ![u, v, θ, χ] := by
    rw [hR', hO']; exact EinsteinCheck.flat_einstein h0 huv hs
  have cR : ContDiffOn ℝ 2 R {p : ℝ × ℝ | p.1 < p.2} := by rw [hR']; fun_prop
  have cO : ContDiffOn ℝ 2 O {p : ℝ × ℝ | p.1 < p.2} := by rw [hO']; exact contDiffOn_const
  have key := kretschmann_eq (Φ := fun _ => 0) hU cR contDiffOn_const cO
    (fun p _ => by rw [hO']; exact one_pos) (fun p hp => by have : p.1 < p.2 := hp; rw [hR']; show 0 < (p.2 - p.1) / 2; linarith)
    (show (u, v) ∈ {p : ℝ × ℝ | p.1 < p.2} from huv) hs hE
  rw [key, e1, e2, e5, e6]
  simp only [e3, e4]
  have o1 : O (u, v) = 1 := by rw [hO']
  rw [o1]
  norm_num

end ScalarCollapse.EinsteinCheck
