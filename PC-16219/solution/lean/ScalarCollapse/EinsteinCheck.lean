import ScalarCollapse.CauchyEinsteinGeo
import ScalarCollapse.CauchyExamples

/-!
# Tests of the definitions in `Einstein.lean`

The sign and the normalisation of the Ricci tensor; and two exact solutions, flat space and an expanding universe with a scalar
field (`a = t^{1/3}`, `φ = (1/√3) log t`, in the time `t` of the comoving observers, up to constants).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse.EinsteinCheck

open ScalarCollapse.Einstein ScalarCollapse.CauchyCheck

/-- The sign and the normalisation of `ricci`: for the product of the plane with the metric `-du dv` and the unit sphere
(`r = 1`, `Ω² = 1`) the Ricci tensor is the metric of the sphere. -/
theorem ricci_sphere {x : Fin 4 → ℝ} (hs : Real.sin (x 2) ≠ 0) :
    ricci (metric (fun _ => 1) (fun _ => 1)) 0 0 x = 0 ∧ ricci (metric (fun _ => 1) (fun _ => 1)) 0 1 x = 0 ∧
    ricci (metric (fun _ => 1) (fun _ => 1)) 1 1 x = 0 ∧ ricci (metric (fun _ => 1) (fun _ => 1)) 2 3 x = 0 ∧
    ricci (metric (fun _ => 1) (fun _ => 1)) 2 2 x = 1 ∧
    ricci (metric (fun _ => 1) (fun _ => 1)) 3 3 x = Real.sin (x 2) ^ 2 ∧
    scalarCurvature (metric (fun _ => 1) (fun _ => 1)) x = 2 := by
  have h := fun b k => ricci_eq (R := fun _ => 1) (O := fun _ => 1) isOpen_univ contDiffOn_const contDiffOn_const
    (fun _ _ => one_ne_zero) (fun _ _ => one_ne_zero) (x := x) ⟨mem_univ _, hs⟩ b k
  have c : pu (fun _ => (1 : ℝ)) = fun _ => 0 := by funext p; simp [pu]
  have d : pv (fun _ => (1 : ℝ)) = fun _ => 0 := by funext p; simp [pv]
  have c0 : ∀ p, pu (fun _ => (0 : ℝ)) p = 0 := fun p => by simp [pu]
  have d0 : ∀ p, pv (fun _ => (0 : ℝ)) p = 0 := fun p => by simp [pv]
  have hi := metric_inv (R := fun _ => 1) (O := fun _ => 1) (x := x) one_ne_zero one_ne_zero hs
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [h]; simp [RicM, c, d, c0]
  · rw [h]; simp [RicM, c, d, c0]
  · rw [h]; simp [RicM, c, d, d0]
  · rw [h]; simp [RicM]
  · rw [h]; simp [RicM, c, d, c0]
  · rw [h]; simp [RicM, c, d, c0]
  · unfold scalarCurvature
    simp only [h, hi]
    simp [Fin.sum_univ_four, RicM, ginv, c, d, c0, d0]
    field_simp
    norm_num

/-- flat space satisfies Einstein's equations -/
theorem flat_einstein {u v θ χ : ℝ} (h : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar CauchyDev.minkowski.metric4 (fun y => CauchyDev.minkowski.φ (y 0) (y 1)) ![u, v, θ, χ] :=
  CauchyDev.einsteinScalar CauchyDev.minkowski contDiffOn_const ⟨h.le, huv.le⟩ h huv hs

/-- the expanding universe of `CauchyExamples.lean`, with the scalar field `(√3/2) log (1 + (u+v)/2)`, satisfies Einstein's
equations -/
theorem cosmology_einstein {u v θ χ : ℝ} (h : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar CauchyDev.cosmology.metric4 (fun y => CauchyDev.cosmology.φ (y 0) (y 1)) ![u, v, θ, χ] :=
  CauchyDev.einsteinScalar CauchyDev.cosmology
    (show ContDiffOn ℝ 2 (fun p : ℝ × ℝ => 1 + (p.1 + p.2) / 2) _ by fun_prop) ⟨h.le, huv.le⟩ h huv hs

end ScalarCollapse.EinsteinCheck
