import ScalarCollapse.CauchyEinsteinGeo
import ScalarCollapse.CauchyEinsteinPlain
import ScalarCollapse.EinsteinCheck
import ScalarCollapse.EinsteinCurv

/-!
# More tests of the definitions in `Einstein.lean` and of the theorems about them

Most of them were written by the agent of review 60. All hypotheses of `CauchyDev.of_einstein` hold for an expanding universe with
a scalar field, and those of `plain_statement_einstein` for flat space. The factor 2 in the equations is fixed, and flat space
with the scalar field `φ = u` is no solution. The two theorems on geodesics fit together; a straight line in flat space outside
the plane `θ = π/2` is a geodesic and gives a `CausalGeodesic` with `J2 = 1/4`. On the axis of the coordinates Lean's inverse
matrix is `0`, so there the definitions have no meaning. And the Kretschmann scalar of the product of a flat plane and the unit
sphere is 4.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.EinsteinCheck

open ScalarCollapse.Einstein ScalarCollapse.CauchyCheck

/-- All hypotheses of `CauchyDev.of_einstein` hold for the expanding universe (the scalar field is not constant). -/
theorem of_einstein_nontrivial :
    ∃ (U D : Set (ℝ × ℝ)) (R Φ O : ℝ × ℝ → ℝ), IsOpen U ∧ D ⊆ U ∧ D = E ∧
      ContDiffOn ℝ 2 R U ∧ ContDiffOn ℝ 2 Φ U ∧ ContDiffOn ℝ 2 O U ∧ Φ (0, 0) ≠ Φ (0, 2) ∧
      (∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
        EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) ∧
      ∃ S : CauchyDev, S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧
        (∀ u v, S.Om u v = O (u, v)) := by
  have hU : IsOpen {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := isOpen_lt continuous_const (by fun_prop)
  have hDU : E ⊆ {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := fun p hp => by
    have := hp.1; show 0 < 1 + (p.1 + p.2) / 2; linarith
  have hlin : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => 1 + (p.1 + p.2) / 2) {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := by
    fun_prop
  have hlin' : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => (p.2 - p.1) / 2) {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := by
    fun_prop
  have hR : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => (p.2 - p.1) / 2 * √(1 + (p.1 + p.2) / 2))
      {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := hlin'.mul (hlin.sqrt (fun p hp => ne_of_gt hp))
  have hΦ : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => √3 / 2 * Real.log (1 + (p.1 + p.2) / 2))
      {p : ℝ × ℝ | 0 < 1 + (p.1 + p.2) / 2} := contDiffOn_const.mul (hlin.log (fun p hp => ne_of_gt hp))
  have hE : ∀ u v θ χ : ℝ, (u, v) ∈ E → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric (fun p : ℝ × ℝ => (p.2 - p.1) / 2 * √(1 + (p.1 + p.2) / 2))
        (fun p : ℝ × ℝ => 1 + (p.1 + p.2) / 2))
        (fun y => (fun p : ℝ × ℝ => √3 / 2 * Real.log (1 + (p.1 + p.2) / 2)) (y 0, y 1)) ![u, v, θ, χ] :=
    fun u v θ χ _ h0 huv hs => EinsteinCheck.cosmology_einstein h0 huv hs
  refine ⟨_, E, _, _, _, hU, hDU, rfl, hR, hΦ, hlin, CauchyDev.cosmology_facts.2.2.1, hE, ?_⟩
  obtain ⟨S, h0, h1, h2, h3, -⟩ := CauchyDev.of_einstein hU hDU le_rfl CauchyExamples.E_init (fun _ _ _ _ _ h _ _ => h)
    (fun _ _ => self_mem_nhdsWithin) hR hΦ hlin (fun p hp => hDU hp) (fun s _ => by simp)
    (fun u _ => by simp) (fun p hp h => mul_pos (by linarith) (Real.sqrt_pos.mpr (hDU hp))) hE
  exact ⟨S, h0, h1, h2, h3⟩

/-- The normalisation is fixed: if the metric solves the equations with `ψ` and with `k ψ`, and `∂_u ψ ≠ 0`, then `k² = 1`. -/
theorem normalisation {U : Set (ℝ × ℝ)} {R O Φ : ℝ × ℝ → ℝ} (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U)
    (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p)
    {u v θ χ k : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0) (hne : pu Φ (u, v) ≠ 0)
    (h1 : EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ])
    (h2 : EinsteinScalar (metric R O) (fun y => (fun p => k * Φ p) (y 0, y 1)) ![u, v, θ, χ]) : k ^ 2 = 1 := by
  have a := ((einsteinScalar_iff hU hR hΦ hO hO0 hR0 hp hs).mp h1).2.1
  have b := ((einsteinScalar_iff hU hR (contDiffOn_const.mul hΦ) hO hO0 hR0 hp hs).mp h2).2.1
  have c : pu (fun p => k * Φ p) (u, v) = k * pu Φ (u, v) := by simp only [pu]; exact deriv_const_mul_field k
  rw [c, a] at b
  have r0 := hR0 _ hp
  have o0 := hO0 _ hp
  have h3 : R (u, v) * O (u, v) * pu Φ (u, v) ^ 2 * (k ^ 2 - 1) = 0 := by linear_combination b
  have h4 : R (u, v) * O (u, v) * pu Φ (u, v) ^ 2 ≠ 0 := by positivity
  linarith [(mul_eq_zero.mp h3).resolve_left h4]

/-- `EinsteinScalar` is not empty of content: flat space with the scalar field `φ = u` does not satisfy it, at any point. -/
theorem flat_with_field {u v θ χ : ℝ} (huv : u < v) (hs : Real.sin θ ≠ 0) :
    ¬ EinsteinScalar (metric (fun p => (p.2 - p.1) / 2) (fun _ => 1)) (fun y => (fun p : ℝ × ℝ => p.1) (y 0, y 1))
      ![u, v, θ, χ] := by
  intro h
  have hU : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  have := ((einsteinScalar_iff hU (by fun_prop) (by fun_prop) contDiffOn_const (fun _ _ => one_pos)
    (fun p hp => by have : p.1 < p.2 := hp; linarith) (show (u, v) ∈ {p : ℝ × ℝ | p.1 < p.2} from huv) hs).mp h).2.2.2.1
  have e1 : pu (fun p : ℝ × ℝ => p.1) = fun _ => 1 := by funext p; simp [pu]
  have e2 : pv (fun p : ℝ × ℝ => p.1) = fun _ => 0 := by funext p; simp [pv]
  have e3 : pv (fun p : ℝ × ℝ => (p.2 - p.1) / 2) (u, v) = 1 / 2 := by
    simp only [pv]; rw [deriv_div_const, deriv_sub_const]; simp
  have e4 : pu (fun _ : ℝ × ℝ => (0 : ℝ)) (u, v) = 0 := by simp [pu]
  rw [e2, e1, e3, e4] at this
  norm_num at this

/-- The two geodesic theorems fit together: from a `CausalGeodesic` on the first side to the geodesic of the metric and back
gives the same path, the same parameter and the same `J2`. -/
theorem round_trip (S : CauchyDev) {b a : ℝ} (hba : b < a) {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : S.CausalGeodesic b a p q p' q' J2) (hpq : ∀ s ∈ Ioo b a, p s < q s) :
    ∃ x x' : ℝ → Fin 4 → ℝ, Geodesic S.metric4 b a x x' ∧ (∀ s ∈ Ioo b a, x s 0 = p s ∧ x s 1 = q s) ∧
      S.CausalGeodesic b a (fun s => x s 0) (fun s => x s 1) (fun s => x' s 0) (fun s => x' s 1) J2 := by
  obtain ⟨x, x', h1, h2⟩ := CauchyDev.geodesic_of_causalGeodesic S hba g (fun s hs => (hpq s hs).ne)
  have e : ∀ s ∈ Ioo b a, x s 0 = p s ∧ x s 1 = q s := fun s hs =>
    ⟨(h2 s hs).1.1.trans (min_eq_left (hpq s hs).le), (h2 s hs).1.2.1.trans (max_eq_right (hpq s hs).le)⟩
  have hD : ∀ s ∈ Ioo b a, (x s 0, x s 1) ∈ S.D ∧ x s 0 < x s 1 ∧ Real.sin (x s 2) ≠ 0 := fun s hs => by
    have h := g.mem s hs
    rw [min_eq_left (hpq s hs).le, max_eq_right (hpq s hs).le] at h
    rw [(e s hs).1, (e s hs).2, (h2 s hs).1.2.2]
    exact ⟨h, hpq s hs, by simp⟩
  obtain ⟨J, hJ, hJ'⟩ := CauchyDev.causalGeodesic_of_geodesic S hba h1 hD (fun s hs => (h2 s hs).2.2.1)
    (fun s hs => (h2 s hs).2.2.2)
  obtain ⟨s, hs⟩ : (Ioo b a).Nonempty := nonempty_Ioo.mpr hba
  have : J = J2 := by
    rw [hJ' s hs, (h2 s hs).2.1.1, (h2 s hs).2.1.2, (h2 s hs).1.2.2]
    have r0 := (S.r_pos _ _ (hD s hs).1 (hD s hs).2.1).ne'
    rw [div_pow, Real.sq_sqrt g.J2_nonneg, Real.sin_pi_div_two]
    field_simp
    ring
  exact ⟨x, x', h1, e, this ▸ hJ⟩

/-- All hypotheses of `plain_statement_einstein` hold together for flat space (`φ = 0`), and the conclusion follows. -/
theorem plain_flat : ∃ T : C1Solution, T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering := by
  have hE : ∀ u v θ χ : ℝ, (u, v) ∈ E → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric (fun p : ℝ × ℝ => (p.2 - p.1) / 2) (fun _ : ℝ × ℝ => (1 : ℝ)))
        (fun y => (fun _ : ℝ × ℝ => (0 : ℝ)) (y 0, y 1)) ![u, v, θ, χ] :=
    fun u v θ χ _ h0 huv hs => EinsteinCheck.flat_einstein h0 huv hs
  have e3 : ∀ q, pv (fun p : ℝ × ℝ => (p.2 - p.1) / 2) q = 1 / 2 := fun q => by
    simp only [pv]; rw [deriv_div_const, deriv_sub_const]; simp
  have e4 : ∀ q, pu (fun p : ℝ × ℝ => (p.2 - p.1) / 2) q = -1 / 2 := fun q => by
    simp only [pu]; rw [deriv_div_const, deriv_const_sub]; simp
  have e5 : ∀ q, pv (fun _ : ℝ × ℝ => (0 : ℝ)) q = 0 := fun q => by simp [pv]
  have e6 : ∀ q, pu (fun _ : ℝ × ℝ => (0 : ℝ)) q = 0 := fun q => by simp [pu]
  obtain ⟨-, T, h, -, -, -, -, h1, h2, h3⟩ := plain_statement_einstein (U := univ) (D := E)
    (R := fun p => (p.2 - p.1) / 2) (Φ := fun _ => 0) (O := fun _ => 1) isOpen_univ (subset_univ _) (by fun_prop)
    contDiffOn_const contDiffOn_const (fun _ hp => hp) CauchyExamples.E_init (fun _ _ _ _ _ h1 h2 _ _ => ⟨h1, h2⟩)
    ⟨univ, isOpen_univ, (univ_inter _).symm⟩ (fun _ _ => one_pos) (fun _ _ => rfl) (fun _ _ => by simp)
    (fun p _ h => by linarith) hE CauchyDev.minkowski_hyp.1 (fun v hv h => absurd (CauchyExamples.E_diag hv) h)
    ⟨1, by norm_num, 2, 1, by norm_num, by norm_num, fun s hs => by
      have hp : (0 : ℝ) < s ^ (-1 : ℝ) := Real.rpow_pos_of_pos (by linarith) _
      have hp' : (0 : ℝ) < s ^ (-1 - 1 : ℝ) := Real.rpow_pos_of_pos (by linarith) _
      simp only [e3, e4, e5, e6]
      refine ⟨by norm_num, by norm_num, ?_, ?_, ?_, 0, ?_, ?_⟩
      · simp; positivity
      · simp; positivity
      · simp; positivity
      · simpa using hasDerivAt_const s (0 : ℝ)
      · simp; positivity⟩
  exact ⟨T, h1, h2, h3⟩

/-- On the axis of the coordinates Lean's inverse matrix is `0`, so there `EinsteinScalar` has no meaning (the theorems
exclude these points). -/
theorem axis_inverse {R O : ℝ × ℝ → ℝ} {x : Fin 4 → ℝ} (hs : Real.sin (x 2) = 0) : (metric R O x)⁻¹ = 0 := by
  apply Matrix.nonsing_inv_apply_not_isUnit
  rw [isUnit_iff_ne_zero, not_not]
  simp [metric, hs, Matrix.det_succ_row_zero, Fin.sum_univ_succ, Fin.succAbove]

/-! ### A straight line in flat space

The point with the position `(1, 0, s/2)` at the time `s` moves on a straight line with the velocity `1/2`. In polar coordinates
`r = √(1 + s²/4)`, `θ = π/2 - arctan (s/2)`, `χ = 0`, and `|X × V|² = 1/4`. -/

def ρ (s : ℝ) : ℝ := √(1 + s ^ 2 / 4)

lemma ρ_pos (s : ℝ) : 0 < ρ s := Real.sqrt_pos.mpr (by positivity)
lemma ρ_sq (s : ℝ) : ρ s ^ 2 = 1 + s ^ 2 / 4 := Real.sq_sqrt (by positivity)

lemma ρ_deriv (s : ℝ) : HasDerivAt ρ (s / (4 * ρ s)) s := by
  have h : HasDerivAt (fun s : ℝ => 1 + s ^ 2 / 4) (s / 2) s := by
    refine ((((hasDerivAt_id s).pow 2).div_const 4).const_add 1).congr_deriv ?_
    simp; ring
  refine (h.sqrt (by positivity)).congr_deriv ?_
  have := (ρ_pos s).ne'
  show s / 2 / (2 * ρ s) = _
  field_simp; norm_num

lemma ρ'_deriv (s : ℝ) : HasDerivAt (fun s => s / (4 * ρ s)) (1 / (4 * ρ s ^ 3)) s := by
  have h0 := (ρ_pos s).ne'
  refine ((hasDerivAt_id s).div ((ρ_deriv s).const_mul 4) (by positivity)).congr_deriv ?_
  simp only [id]
  have := ρ_sq s
  field_simp
  nlinarith [this]

lemma θ_deriv (s : ℝ) : HasDerivAt (fun s : ℝ => Real.pi / 2 - Real.arctan (s / 2)) (-1 / (2 * ρ s ^ 2)) s := by
  refine ((((hasDerivAt_id s).div_const 2).arctan).const_sub (Real.pi / 2)).congr_deriv ?_
  rw [ρ_sq]; simp only [id]
  have : 1 + (s / 2) ^ 2 ≠ 0 := by positivity
  have : 1 + s ^ 2 / 4 ≠ 0 := by positivity
  field_simp; ring

lemma θ'_deriv (s : ℝ) : HasDerivAt (fun s : ℝ => -1 / (2 * ρ s ^ 2)) (s / (4 * ρ s ^ 4)) s := by
  have h0 := (ρ_pos s).ne'
  refine ((hasDerivAt_const s (-1 : ℝ)).div (((ρ_deriv s).pow 2).const_mul 2)
    (show 2 * ρ s ^ 2 ≠ 0 by positivity)).congr_deriv ?_
  simp only [Pi.pow_apply]
  field_simp; norm_num

def X (s : ℝ) : Fin 4 → ℝ := ![s - ρ s, s + ρ s, Real.pi / 2 - Real.arctan (s / 2), 0]
def X' (s : ℝ) : Fin 4 → ℝ := ![1 - s / (4 * ρ s), 1 + s / (4 * ρ s), -1 / (2 * ρ s ^ 2), 0]

lemma X_sin (s : ℝ) : Real.sin (X s 2) ≠ 0 := by
  have : X s 2 = Real.pi / 2 - Real.arctan (s / 2) := rfl
  rw [this, Real.sin_pi_div_two_sub]; exact (Real.cos_arctan_pos _).ne'

lemma X_mem {s : ℝ} (hs : 0 < s) : (X s 0, X s 1) ∈ CauchyDev.minkowski.innerD := by
  have h := ρ_pos s
  refine ⟨⟨?_, ?_⟩, ?_, ?_⟩
  · show 0 ≤ (s - ρ s) + (s + ρ s); linarith
  · show s - ρ s ≤ s + ρ s; linarith
  · show 0 < (s - ρ s) + (s + ρ s); linarith
  · show s - ρ s < s + ρ s; linarith

/-- The straight line satisfies the definition `Geodesic`. -/
theorem line_geodesic : Geodesic CauchyDev.minkowski.metric4 0 1 X X' := by
  intro s hs i
  have h0 := (ρ_pos s).ne'
  rw [geodesic_rhs CauchyDev.minkowski (X_mem hs.1) (X_sin s)]
  have hr : CauchyDev.minkowski.r (X s 0) (X s 1) = ρ s := by
    show ((s + ρ s) - (s - ρ s)) / 2 = ρ s; ring
  have hl : CauchyDev.minkowski.lam (X s 0) (X s 1) = 1 / 2 := rfl
  have hn : CauchyDev.minkowski.nu (X s 0) (X s 1) = -1 / 2 := rfl
  have ho : CauchyDev.minkowski.Om (X s 0) (X s 1) = 1 := rfl
  have hou : CauchyDev.minkowski.Omu (X s 0) (X s 1) = 0 := rfl
  have hov : CauchyDev.minkowski.Omv (X s 0) (X s 1) = 0 := rfl
  have w0 : X' s 0 = 1 - s / (4 * ρ s) := rfl
  have w1 : X' s 1 = 1 + s / (4 * ρ s) := rfl
  have w2 : X' s 2 = -1 / (2 * ρ s ^ 2) := rfl
  have w3 : X' s 3 = 0 := rfl
  rw [hr, hl, hn, ho, hou, hov, w0, w1, w2, w3]
  fin_cases i
  · refine ⟨(hasDerivAt_id s).sub (ρ_deriv s), ?_⟩
    refine ((ρ'_deriv s).const_sub 1).congr_deriv ?_
    simp; field_simp; ring
  · refine ⟨(hasDerivAt_id s).add (ρ_deriv s), ?_⟩
    refine ((ρ'_deriv s).const_add 1).congr_deriv ?_
    simp; field_simp; ring
  · refine ⟨θ_deriv s, ?_⟩
    refine (θ'_deriv s).congr_deriv ?_
    simp; field_simp; ring
  · refine ⟨hasDerivAt_const s (0 : ℝ), ?_⟩
    refine (hasDerivAt_const s (0 : ℝ)).congr_deriv ?_
    simp

/-- All hypotheses of `causalGeodesic_of_geodesic` hold for it, and `J2 = |X × V|² = 1/4`. -/
theorem line_causal : CauchyDev.minkowski.CausalGeodesic 0 1 (fun s => s - ρ s) (fun s => s + ρ s)
    (fun s => 1 - s / (4 * ρ s)) (fun s => 1 + s / (4 * ρ s)) (1 / 4) := by
  have key : ∀ s ∈ Ioo (0 : ℝ) 1, s / (4 * ρ s) ≤ 1 / 4 ∧ 0 ≤ s / (4 * ρ s) := fun s hs => by
    have h := ρ_pos s
    have h1 : 1 ≤ ρ s := by
      have := ρ_sq s
      nlinarith [sq_nonneg s]
    refine ⟨?_, by have := hs.1; positivity⟩
    rw [div_le_iff₀ (by positivity)]; linarith [hs.2]
  obtain ⟨J, h1, h2⟩ := CauchyDev.causalGeodesic_of_geodesic CauchyDev.minkowski (by norm_num : (0 : ℝ) < 1) line_geodesic
    (fun s hs => ⟨(X_mem hs.1).1, (X_mem hs.1).2.2, X_sin s⟩)
    (fun s hs => by
      rw [norm_met]
      have h := ρ_pos s
      have hr : CauchyDev.minkowski.r (X s 0) (X s 1) = ρ s := by
        show ((s + ρ s) - (s - ρ s)) / 2 = ρ s; ring
      have ho : CauchyDev.minkowski.Om (X s 0) (X s 1) = 1 := rfl
      have w0 : X' s 0 = 1 - s / (4 * ρ s) := rfl
      have w1 : X' s 1 = 1 + s / (4 * ρ s) := rfl
      have w2 : X' s 2 = -1 / (2 * ρ s ^ 2) := rfl
      have w3 : X' s 3 = 0 := rfl
      rw [hr, ho, w0, w1, w2, w3]
      have e := ρ_sq s
      have : -(1 * ((1 - s / (4 * ρ s)) * (1 + s / (4 * ρ s)))) + ρ s ^ 2 * ((-1 / (2 * ρ s ^ 2)) ^ 2 +
          Real.sin (X s 2) ^ 2 * 0 ^ 2) = (-16 * ρ s ^ 2 + s ^ 2 + 4) / (16 * ρ s ^ 2) := by
        field_simp; ring
      rw [this]
      apply div_nonpos_of_nonpos_of_nonneg _ (by positivity)
      nlinarith [sq_nonneg s])
    (fun s hs => by
      have := key s hs
      refine ⟨?_, ?_, ?_⟩
      · show 0 ≤ 1 - s / (4 * ρ s); linarith
      · show 0 ≤ 1 + s / (4 * ρ s); linarith
      · show 0 < (1 - s / (4 * ρ s)) + (1 + s / (4 * ρ s)); linarith)
  have hJ : J = 1 / 4 := by
    have hs : (1 / 2 : ℝ) ∈ Ioo (0 : ℝ) 1 := by constructor <;> norm_num
    rw [h2 _ hs]
    have hr : CauchyDev.minkowski.r (X (1 / 2) 0) (X (1 / 2) 1) = ρ (1 / 2) := by
      show ((1 / 2 + ρ (1 / 2)) - (1 / 2 - ρ (1 / 2))) / 2 = ρ (1 / 2); ring
    have w2 : X' (1 / 2) 2 = -1 / (2 * ρ (1 / 2) ^ 2) := rfl
    have w3 : X' (1 / 2) 3 = 0 := rfl
    rw [hr, w2, w3]
    have := (ρ_pos (1 / 2)).ne'
    field_simp; norm_num
  exact hJ ▸ h1

/-! ### The Kretschmann scalar -/

/-- The Kretschmann scalar of the product of the plane with the metric `-du dv` and the unit sphere is 4, as for the unit
sphere alone. -/
theorem kretschmann_sphere {x : Fin 4 → ℝ} (hs : Real.sin (x 2) ≠ 0) :
    kretschmann (metric (fun _ => 1) (fun _ => 1)) x = 4 := by
  have c : pu (fun _ => (1 : ℝ)) = fun _ => 0 := by funext p; simp [pu]
  have d : pv (fun _ => (1 : ℝ)) = fun _ => 0 := by funext p; simp [pv]
  have c0 : ∀ p, pu (fun _ => (0 : ℝ)) p = 0 := fun p => by simp [pu]
  have d0 : ∀ p, pv (fun _ => (0 : ℝ)) p = 0 := fun p => by simp [pv]
  have h := fun i j k l => riemannUp_eq (R := fun _ => 1) (O := fun _ => 1) isOpen_univ contDiffOn_const contDiffOn_const
    (fun _ _ => one_ne_zero) (fun _ _ => one_ne_zero) (x := x) ⟨mem_univ _, hs⟩ rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl i j k l
  unfold kretschmann
  simp only [h, kretschmann_alg, c, d, c0, d0]
  norm_num

end ScalarCollapse.EinsteinCheck
