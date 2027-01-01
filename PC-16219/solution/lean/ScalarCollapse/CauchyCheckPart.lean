import ScalarCollapse.CauchyMain

/-!
# Check: the part in the coordinates of Luk–Oh is unique

`IsPart S T h` determines `h` on `[0,∞)` and `T` on all of `Q`
(all functions, also the derivatives), so `BlowsUpAtInfinity`, `GloballyBVScattering`, `AsympFlat`,
`Normalised` have the same truth value for every pair `(T, h)`.

Written by the referee of `reviews/review47_lean_cauchy_statement.md`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

def Qi' : Set (ℝ × ℝ) := {p | 1 < p.1 ∧ p.1 < p.2}

lemma Q_sub_closure : Q ⊆ closure Qi' := by
  rintro ⟨u, v⟩ ⟨h1, h2⟩
  simp only at h1 h2
  rw [Metric.mem_closure_iff]
  intro ε hε
  refine ⟨(u + ε / 4, v + ε / 2), ⟨by show 1 < u + ε / 4; linarith, by show u + ε / 4 < v + ε / 2; linarith⟩, ?_⟩
  rw [Prod.dist_eq]
  refine max_lt ?_ ?_
  · rw [Real.dist_eq, show u - (u + ε / 4) = -(ε / 4) by ring, abs_neg, abs_of_pos (by linarith)]; linarith
  · rw [Real.dist_eq, show v - (v + ε / 2) = -(ε / 2) by ring, abs_neg, abs_of_pos (by linarith)]; linarith

lemma ext_Q {F G : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q)
    (hG : ContinuousOn (fun p : ℝ × ℝ => G p.1 p.2) Q)
    (h : ∀ u v, 1 < u → u < v → F u v = G u v) : ∀ u v, 1 ≤ u → u ≤ v → F u v = G u v := by
  have h1 : EqOn (fun p : ℝ × ℝ => F p.1 p.2) (fun p : ℝ × ℝ => G p.1 p.2) Qi' :=
    fun p hp => h p.1 p.2 hp.1 hp.2
  have hsub : Qi' ⊆ Q := fun p hp => ⟨hp.1.le, hp.2.le⟩
  have h2 := h1.of_subset_closure hF hG hsub Q_sub_closure
  exact fun u v hu huv => h2 (show ((u, v) : ℝ × ℝ) ∈ Q from ⟨hu, huv⟩)

/-- Equal functions have equal derivatives, up to the boundary. -/
lemma C1_unique {F Fu Fv G Gu Gv : ℝ → ℝ → ℝ} (hF : C1 F Fu Fv) (hG : C1 G Gu Gv)
    (h : ∀ u v, 1 ≤ u → u ≤ v → F u v = G u v) :
    (∀ u v, 1 ≤ u → u ≤ v → Fu u v = Gu u v) ∧ (∀ u v, 1 ≤ u → u ≤ v → Fv u v = Gv u v) := by
  constructor
  · refine ext_Q hF.cont_u hG.cont_u (fun u v hu huv => ?_)
    refine (hF.deriv_u u v hu huv).unique ((hG.deriv_u u v hu huv).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hu, gt_mem_nhds huv] with x h1 h2
    exact h x v h1.le h2.le
  · refine ext_Q hF.cont_v hG.cont_v (fun u v hu huv => ?_)
    refine (hF.deriv_v u v hu.le huv).unique ((hG.deriv_v u v hu.le huv).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds huv] with y h1
    exact h u y hu.le h1.le

variable {S : CauchyDev} {T T' : C1Solution} {h h' : ℝ → ℝ}

theorem h_unique (H : S.IsPart T h) (H' : S.IsPart T' h') {v : ℝ} (hv : 0 ≤ v) : h v = h' v := by
  rw [H.h_eq v hv, H'.h_eq v hv]

theorem fields_unique (H : S.IsPart T h) (H' : S.IsPart T' h') :
    (∀ U V, 1 ≤ U → U ≤ V → T.r U V = T'.r U V) ∧ (∀ U V, 1 ≤ U → U ≤ V → T.φ U V = T'.φ U V) ∧
    (∀ U V, 1 ≤ U → U ≤ V → T.m U V = T'.m U V) := by
  have key : ∀ U V, 1 ≤ U → U ≤ V → ∃ u v, 0 ≤ u ∧ u ≤ v ∧ h u = U ∧ h v = V := by
    intro U V hU hUV
    obtain ⟨u, hu, rfl⟩ : U ∈ h '' Ici 0 := by rw [H.surj]; exact hU
    obtain ⟨v, hv, rfl⟩ : V ∈ h '' Ici 0 := by rw [H.surj]; exact le_trans hU hUV
    exact ⟨u, v, hu, (H.mono.le_iff_le hu hv).1 hUV, rfl, rfl⟩
  refine ⟨fun U V hU hUV => ?_, fun U V hU hUV => ?_, fun U V hU hUV => ?_⟩ <;>
    obtain ⟨u, v, hu, huv, rfl, rfl⟩ := key U V hU hUV
  · rw [H.r_eq u v hu huv, h_unique H H' hu, h_unique H H' (hu.trans huv), H'.r_eq u v hu huv]
  · rw [H.φ_eq u v hu huv, h_unique H H' hu, h_unique H H' (hu.trans huv), H'.φ_eq u v hu huv]
  · rw [H.m_eq u v hu huv, h_unique H H' hu, h_unique H H' (hu.trans huv), H'.m_eq u v hu huv]

/-- The notions of Luk–Oh have the same truth value for all parts `(T, h)` of the same development. -/
theorem notions_unique (H : S.IsPart T h) (H' : S.IsPart T' h') :
    (T.BlowsUpAtInfinity ↔ T'.BlowsUpAtInfinity) ∧ (T.GloballyBVScattering ↔ T'.GloballyBVScattering) ∧
    (T.Normalised ↔ T'.Normalised) ∧ ∀ w, T.AsympFlat w ↔ T'.AsympFlat w := by
  obtain ⟨er, ep, em⟩ := fields_unique H H'
  obtain ⟨en, el⟩ := C1_unique T.r_C1 T'.r_C1 er
  obtain ⟨elu, elv⟩ := C1_unique T.lam_C1 T'.lam_C1 el
  obtain ⟨eW, eP⟩ := C1_unique T.rφ_C1 T'.rφ_C1 (fun u v h1 h2 => by rw [er u v h1 h2, ep u v h1 h2])
  obtain ⟨ePu, ePv⟩ := C1_unique T.P_C1 T'.P_C1 eP
  have epu : ∀ u v, 1 < u → u < v → T.φ_u u v = T'.φ_u u v := fun u v hu huv => by
    refine (T.hφ_u u v hu huv).unique ((T'.hφ_u u v hu huv).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds hu, gt_mem_nhds huv] with x h1 h2
    exact ep x v h1.le h2.le
  have epv : ∀ u v, 1 < u → u < v → T.φ_v u v = T'.φ_v u v := fun u v hu huv => by
    refine (T.hφ_v u v hu.le huv).unique ((T'.hφ_v u v hu.le huv).congr_of_eventuallyEq ?_)
    filter_upwards [lt_mem_nhds huv] with y h1
    exact ep u y hu.le h1.le
  have d1 : ∀ u v, 1 < u → u < v → deriv (fun y => (T.nu u y)⁻¹ * T.W u y) v =
      deriv (fun y => (T'.nu u y)⁻¹ * T'.W u y) v := fun u v hu huv => by
    refine Filter.EventuallyEq.deriv_eq ?_
    filter_upwards [lt_mem_nhds huv] with y h1
    rw [en u y hu.le h1.le, eW u y hu.le h1.le]
  have d2 : ∀ u v, 1 < u → u < v → deriv (fun x => (T.nu x v)⁻¹ * T.W x v) u =
      deriv (fun x => (T'.nu x v)⁻¹ * T'.W x v) u := fun u v hu huv => by
    refine Filter.EventuallyEq.deriv_eq ?_
    filter_upwards [lt_mem_nhds hu, gt_mem_nhds huv] with x h1 h2
    rw [en x v h1.le h2.le, eW x v h1.le h2.le]
  refine ⟨?_, ?_, ?_, ?_⟩
  · have i1 : (∃ Λ : ℝ, ∀ u, 1 ≤ u → (T.lam u u)⁻¹ ≤ Λ) ↔ (∃ Λ : ℝ, ∀ u, 1 ≤ u → (T'.lam u u)⁻¹ ≤ Λ) :=
      exists_congr fun Λ => forall_congr' fun u => imp_congr_right fun hu => by rw [el u u hu le_rfl]
    have i2 : (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
        ENNReal.ofReal |T.lam_v u v * T.φ_u u v - T.lam_u u v * T.φ_v u v|) =
        ∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
        ENNReal.ofReal |T'.lam_v u v * T'.φ_u u v - T'.lam_u u v * T'.φ_v u v| := by
      refine setLIntegral_congr_fun measurableSet_Ioi (fun u hu => ?_)
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hu' : (1 : ℝ) < u := hu
      have hv' : u < v := hv
      simp only [elv u v hu'.le hv'.le, elu u v hu'.le hv'.le, epu u v hu' hv', epv u v hu' hv']
    have i3 : (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
        ENNReal.ofReal |T.φ_u u v * deriv (fun y => (T.nu u y)⁻¹ * T.W u y) v -
          T.φ_v u v * deriv (fun x => (T.nu x v)⁻¹ * T.W x v) u|) =
        ∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
        ENNReal.ofReal |T'.φ_u u v * deriv (fun y => (T'.nu u y)⁻¹ * T'.W u y) v -
          T'.φ_v u v * deriv (fun x => (T'.nu x v)⁻¹ * T'.W x v) u| := by
      refine setLIntegral_congr_fun measurableSet_Ioi (fun u hu => ?_)
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hu' : (1 : ℝ) < u := hu
      have hv' : u < v := hv
      simp only [d1 u v hu' hv', d2 u v hu' hv', epu u v hu' hv', epv u v hu' hv']
    unfold C1Solution.BlowsUpAtInfinity
    rw [i1, i2, i3]
  · unfold C1Solution.GloballyBVScattering
    have j1 : (∀ ε > 0, ∃ U : ℝ, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ T.m u v ≤ ε) ↔
        (∀ ε > 0, ∃ U : ℝ, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ T'.m u v ≤ ε) :=
      forall_congr' fun ε => imp_congr_right fun _ => exists_congr fun U => forall_congr' fun u =>
        forall_congr' fun v => imp_congr_right fun _ => imp_congr_right fun huv =>
          and_congr_right fun hu => by rw [em u v hu huv.le]
    have j2 : (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |T.P_v u v|) =ᶠ[atTop]
        (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |T'.P_v u v|) := by
      filter_upwards [eventually_ge_atTop (1 : ℝ)] with u hu
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hv' : u < v := hv
      simp only [ePv u v hu hv'.le]
    have j3 : (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |T.lam_v u v / T.lam u v|) =ᶠ[atTop]
        (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |T'.lam_v u v / T'.lam u v|) := by
      filter_upwards [eventually_ge_atTop (1 : ℝ)] with u hu
      refine setLIntegral_congr_fun measurableSet_Ioi (fun v hv => ?_)
      have hv' : u < v := hv
      simp only [elv u v hu hv'.le, el u v hu hv'.le]
    rw [j1, tendsto_congr' j2, tendsto_congr' j3]
  · exact forall_congr' fun v => imp_congr_right fun hv => by rw [el 1 v le_rfl hv]
  · intro w
    exact exists_congr fun I => forall_congr' fun v => imp_congr_right fun hv => by
      rw [er 1 v le_rfl hv, eP 1 v le_rfl hv, ePv 1 v le_rfl hv]

end ScalarCollapse.CauchyCheck
