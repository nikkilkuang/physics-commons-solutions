import ScalarCollapse.EinsteinEq

/-!
# Einstein's equations and `CauchyDev`, first direction

`CauchyDev.of_einstein`: let `D` be a domain as in `CauchyDev`, and let `r`, `φ`, `Ω²` be `C²` on an open set that contains `D`,
with `Ω² > 0` on `D`, `Ω = 1` on `Σ`, `r = 0` on the centre and `r > 0` elsewhere on `D`. If they satisfy Einstein's equations
with a massless scalar field for the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` at the points of `D` off `Σ`, off the centre and
off the axis of the coordinates, then they are the functions of a term of `CauchyDev`, and the first derivatives in this term
are the partial derivatives of these functions. On `Σ` and on the centre the equations follow by continuity.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

open ScalarCollapse.Einstein

variable {U D : Set (ℝ × ℝ)} {R Φ O : ℝ × ℝ → ℝ}

/-- An identity between continuous functions that holds on `D` off `Σ` and off the centre holds on all of `D`. -/
lemma eq_of_interior {G : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U) (hG : ContinuousOn G U) (hDE : D ⊆ E)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D) (h : ∀ q ∈ D, 0 < q.1 + q.2 → q.1 < q.2 → G q = 0) {p : ℝ × ℝ}
    (hp : p ∈ D) : G p = 0 := by
  obtain ⟨p1, p2⟩ := hDE hp
  have hin : ∀ t : ℝ, 0 < t → 0 < p.1 + (p.2 + t) ∧ p.1 < p.2 + t := fun t ht => ⟨by linarith, by linarith⟩
  have hc0 : Tendsto (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝 p) := by
    have h0 : Continuous fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ) := by fun_prop
    have := (h0.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
    simpa using this
  have hc : Tendsto (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[E] p) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨hc0, ?_⟩
    filter_upwards [self_mem_nhdsWithin] with t ht
    exact ⟨(hin t ht).1.le, (hin t ht).2.le⟩
  have h1 : Tendsto (fun t : ℝ => G (p.1, p.2 + t)) (𝓝[>] 0) (𝓝 (G p)) :=
    (hG.continuousAt (hU.mem_nhds (hDU hp))).tendsto.comp hc0
  have h2 : (fun t : ℝ => G (p.1, p.2 + t)) =ᶠ[𝓝[>] 0] fun _ => 0 := by
    filter_upwards [hc.eventually (hopen p hp), self_mem_nhdsWithin] with t ht ht0
    exact h _ ht (hin t ht0).1 (hin t ht0).2
  exact tendsto_nhds_unique_of_eventuallyEq h1 tendsto_const_nhds h2

/-- The reduced equations on all of `D` (with `Σ` and the centre) from Einstein's equations at the points off `Σ`,
off the centre and off the axis of the coordinates. -/
lemma equations_of_einstein (hU : IsOpen U) (hDU : D ⊆ U) (hDE : D ⊆ E) (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    (∀ p ∈ D, R p * pu (pv R) p + pv R p * pu R p = -O p / 4) ∧
    (∀ p ∈ D, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p)) ∧
    (∀ p ∈ D, pv (pv R) p * O p - pv R p * pv O p = -(R p * pv Φ p ^ 2 * O p)) ∧
    (∀ p ∈ D, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0) := by
  have c1 : ∀ {F : ℝ × ℝ → ℝ}, ContDiffOn ℝ 2 F U → ContDiffOn ℝ 1 (pu F) U ∧ ContDiffOn ℝ 1 (pv F) U := fun hF =>
    ⟨by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hF),
      by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hF)⟩
  have c0 : ∀ {F : ℝ × ℝ → ℝ}, ContDiffOn ℝ 1 F U → ContinuousOn (pu F) U ∧ ContinuousOn (pv F) U := fun hF =>
    ⟨(smooth_pu (n := 0) hU (by simpa using hF)).continuousOn, (smooth_pv (n := 0) hU (by simpa using hF)).continuousOn⟩
  have kR := hR.continuousOn
  have kO := hO.continuousOn
  have kRu := (c1 hR).1.continuousOn
  have kRv := (c1 hR).2.continuousOn
  have kΦu := (c1 hΦ).1.continuousOn
  have kΦv := (c1 hΦ).2.continuousOn
  have kOu := (c1 hO).1.continuousOn
  have kOv := (c1 hO).2.continuousOn
  have kRuu := (c0 (c1 hR).1).1
  have kRuv := (c0 (c1 hR).2).1
  have kRvv := (c0 (c1 hR).2).2
  have kΦuv := (c0 (c1 hΦ).2).1
  -- the equations at the points off `Σ` and off the centre
  have key : ∀ q ∈ D, 0 < q.1 + q.2 → q.1 < q.2 →
      R q * pu (pv R) q + pv R q * pu R q = -O q / 4 ∧
      pu (pu R) q * O q - pu R q * pu O q = -(R q * pu Φ q ^ 2 * O q) ∧
      pv (pv R) q * O q - pv R q * pv O q = -(R q * pv Φ q ^ 2 * O q) ∧
      R q * pu (pv Φ) q + pv R q * pu Φ q + pu R q * pv Φ q = 0 := by
    intro q hq h1 h2
    obtain ⟨V, hV, eV⟩ : ∃ V, IsOpen V ∧ U ∩ {p | 0 < O p} ∩ {p | 0 < R p} = V := by
      refine ⟨_, ?_, rfl⟩
      have o1 : IsOpen (U ∩ O ⁻¹' Ioi 0) := kO.isOpen_inter_preimage hU isOpen_Ioi
      have o2 : IsOpen (U ∩ R ⁻¹' Ioi 0) := kR.isOpen_inter_preimage hU isOpen_Ioi
      have e : U ∩ {p | 0 < O p} ∩ {p | 0 < R p} = (U ∩ O ⁻¹' Ioi 0) ∩ (U ∩ R ⁻¹' Ioi 0) := by
        ext p; simp only [mem_inter_iff, mem_ofPred_eq, mem_preimage, mem_Ioi]; tauto
      rw [e]; exact o1.inter o2
    have hVU : V ⊆ U := by rw [← eV]; exact fun p hp => hp.1.1
    have hqV : ((q.1, q.2) : ℝ × ℝ) ∈ V := by rw [← eV]; exact ⟨⟨hDU hq, hOpos q hq⟩, hRpos q hq h2⟩
    have := (einsteinScalar_iff hV (hR.mono hVU) (hΦ.mono hVU) (hO.mono hVU)
      (fun p hp => by rw [← eV] at hp; exact hp.1.2) (fun p hp => by rw [← eV] at hp; exact hp.2)
      (θ := Real.pi / 2) (χ := 0) hqV (by simp)).mp (hE q.1 q.2 _ _ hq h1 h2 (by simp))
    exact ⟨this.1, this.2.1, this.2.2.1, this.2.2.2.1⟩
  have cont : ∀ {G H : ℝ × ℝ → ℝ}, ContinuousOn G U → ContinuousOn H U →
      (∀ q ∈ D, 0 < q.1 + q.2 → q.1 < q.2 → G q = H q) → ∀ p ∈ D, G p = H p := fun hG hH h p hp =>
    sub_eq_zero.mp (eq_of_interior hU hDU (hG.sub hH) hDE hopen (fun q hq h1 h2 => sub_eq_zero.mpr (h q hq h1 h2)) hp)
  refine ⟨cont ?_ ?_ fun q h h1 h2 => (key q h h1 h2).1, cont ?_ ?_ fun q h h1 h2 => (key q h h1 h2).2.1,
    cont ?_ ?_ fun q h h1 h2 => (key q h h1 h2).2.2.1, cont ?_ ?_ fun q h h1 h2 => (key q h h1 h2).2.2.2⟩ <;> fun_prop

/-- The first partial derivatives in a `CauchyDev` are determined by the function, also on `Σ` and on the centre: a `C1E` function
has only one pair of partial derivatives on the domain. -/
theorem partials_unique (S : CauchyDev) {F Fu Fv Gu Gv : ℝ → ℝ → ℝ} (h1 : C1E S.D F Fu Fv) (h2 : C1E S.D F Gu Gv) :
    ∀ p ∈ S.D, Fu p.1 p.2 = Gu p.1 p.2 ∧ Fv p.1 p.2 = Gv p.1 p.2 := by
  have gen : ∀ {A B : ℝ → ℝ → ℝ}, ContinuousOn (fun p : ℝ × ℝ => A p.1 p.2) S.D →
      ContinuousOn (fun p : ℝ × ℝ => B p.1 p.2) S.D → (∀ q ∈ S.D, 0 < q.1 + q.2 → q.1 < q.2 → A q.1 q.2 = B q.1 q.2) →
      ∀ p ∈ S.D, A p.1 p.2 = B p.1 p.2 := by
    intro A B hA hB h p hp
    obtain ⟨p1, p2⟩ := S.D_sub hp
    have hc0 : Tendsto (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝 p) := by
      have h0 : Continuous fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ) := by fun_prop
      have := (h0.tendsto 0).mono_left (nhdsWithin_le_nhds (s := Ioi 0))
      simpa using this
    have hcE : Tendsto (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[E] p) := by
      refine tendsto_nhdsWithin_iff.mpr ⟨hc0, ?_⟩
      filter_upwards [self_mem_nhdsWithin] with t ht
      have ht' : 0 < t := ht
      exact ⟨by show 0 ≤ p.1 + (p.2 + t); linarith, by show p.1 ≤ p.2 + t; linarith⟩
    have hD := hcE.eventually (S.D_open p hp)
    have hc : Tendsto (fun t : ℝ => ((p.1, p.2 + t) : ℝ × ℝ)) (𝓝[>] 0) (𝓝[S.D] p) :=
      tendsto_nhdsWithin_iff.mpr ⟨hc0, hD⟩
    refine tendsto_nhds_unique_of_eventuallyEq ((hA p hp).tendsto.comp hc) ((hB p hp).tendsto.comp hc) ?_
    filter_upwards [hD, self_mem_nhdsWithin] with t ht ht0
    have ht' : 0 < t := ht0
    exact h _ ht (by show 0 < p.1 + (p.2 + t); linarith) (by show p.1 < p.2 + t; linarith)
  exact fun p hp => ⟨gen h1.cont_u h2.cont_u (fun q hq a b => (h1.deriv_u _ _ hq a b).unique (h2.deriv_u _ _ hq a b)) p hp,
    gen h1.cont_v h2.cont_v (fun q hq a b => (h1.deriv_v _ _ hq a b).unique (h2.deriv_v _ _ hq a b)) p hp⟩

/-- If the functions of a `CauchyDev` are restrictions of `C²` functions on an open set, then its first derivatives are the partial
derivatives of these functions, on the whole domain. -/
theorem fields_eq {U : Set (ℝ × ℝ)} {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U)
    (hO : ContDiffOn ℝ 2 O U) (S : CauchyDev) (hDU : S.D ⊆ U) (h1 : ∀ u v, S.r u v = R (u, v))
    (h2 : ∀ u v, S.φ u v = Φ (u, v)) (h3 : ∀ u v, S.Om u v = O (u, v)) :
    ∀ p ∈ S.D, (S.nu p.1 p.2 = pu R p ∧ S.lam p.1 p.2 = pv R p) ∧ (S.φu p.1 p.2 = pu Φ p ∧ S.φv p.1 p.2 = pv Φ p) ∧
      (S.Omu p.1 p.2 = pu O p ∧ S.Omv p.1 p.2 = pv O p) := by
  have e1 : S.r = fun u v => R (u, v) := by funext u v; exact h1 u v
  have e2 : S.φ = fun u v => Φ (u, v) := by funext u v; exact h2 u v
  have e3 : S.Om = fun u v => O (u, v) := by funext u v; exact h3 u v
  have c1 := c1e_of hU hDU (hR.of_le (by norm_num) : ContDiffOn ℝ 1 R U)
  have c2 := c1e_of hU hDU (hΦ.of_le (by norm_num) : ContDiffOn ℝ 1 Φ U)
  have c3 := c1e_of hU hDU (hO.of_le (by norm_num) : ContDiffOn ℝ 1 O U)
  rw [← e1] at c1; rw [← e2] at c2; rw [← e3] at c3
  exact fun p hp => ⟨partials_unique S S.r_C1 c1 p hp, partials_unique S S.φ_C1 c2 p hp, partials_unique S S.Om_C1 c3 p hp⟩

/-- **A smooth development of Einstein's equations with a massless scalar field is a term of `CauchyDev`.**
The metric is `-Ω² du dv + r² (dθ² + sin²θ dχ²)`; `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field. Einstein's
equations are assumed at the points of `D` off `Σ`, off the centre and off the axis of the coordinates. The last part of the
conclusion says that the first derivatives in `S` are the partial derivatives of `R`, `Φ`, `O`, on all of `D`; so the data of
`S` on `Σ` are those of the given functions. -/
theorem _root_.ScalarCollapse.CauchyDev.of_einstein (hU : IsOpen U) (hDU : D ⊆ U)
    -- the shape of the domain
    (hDE : D ⊆ E) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    -- the functions
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    ∃ S : CauchyDev, S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧
      (∀ u v, S.Om u v = O (u, v)) ∧
      ∀ p ∈ D, (S.nu p.1 p.2 = pu R p ∧ S.lam p.1 p.2 = pv R p) ∧ (S.φu p.1 p.2 = pu Φ p ∧ S.φv p.1 p.2 = pv Φ p) ∧
        (S.Omu p.1 p.2 = pu O p ∧ S.Omv p.1 p.2 = pv O p) := by
  obtain ⟨e1, e2, e3, e4⟩ := equations_of_einstein hU hDU hDE hopen hR hΦ hO hOpos hRpos hE
  obtain ⟨S, h0, h1, h2, h3⟩ :=
    ofSmooth hU hDU hDE hinit hpast hopen hR hΦ (hO.of_le (by norm_num)) hOpos hOinit hRc hRpos e1 e2 e3 e4
  exact ⟨S, h0, h1, h2, h3, fun p hp => fields_eq hU hR hΦ hO S (h0 ▸ hDU) h1 h2 h3 p (h0 ▸ hp)⟩

end ScalarCollapse.CauchyCheck
