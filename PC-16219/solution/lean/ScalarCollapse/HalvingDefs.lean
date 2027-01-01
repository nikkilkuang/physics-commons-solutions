import ScalarCollapse.Cone

/-!
# Definitions for Proposition 4

`A = b^4`, `R = 2 b^4`, `δ = 10^4/b^6`, `ℓ = 1` (after scaling).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse
namespace Sol

variable (S : Sol)

/-- `(H_ℓ)` at `u`: `m(u, r = 2Aℓ) ≤ ℓ` and `Z(u,r) ≤ δ` for `r ≥ Aℓ`. -/
def Hyp (b ℓ u : ℝ) : Prop :=
  (∀ v, u ≤ v → S.r u v ≤ 2 * b ^ 4 * ℓ → S.m u v ≤ ℓ) ∧
  (∀ v, u < v → b ^ 4 * ℓ ≤ S.r u v → S.Z u v ≤ 10 ^ 4 / b ^ 6)

/-- The ledger `G = (R/2) (1 - f exp(-(φ-c)²))` at `r = R`. -/
def Gled (R c u : ℝ) : ℝ :=
  R / 2 * (1 - S.f u (S.V u R) * Real.exp (-(S.phi u (S.V u R) - c) ^ 2))

/-- What Step 1 of the proof of Proposition 4 gives on `[u0, um]`. -/
structure Step1 (b c u0 um : ℝ) : Prop where
  G_le : ∀ u ∈ Icc u0 um, S.Gled (2 * b ^ 4) c u ≤ 4
  m_le : ∀ u ∈ Icc u0 um, S.m u (S.V u (2 * b ^ 4)) ≤ 4
  Z_le : ∀ u ∈ Icc u0 um, ∀ v, u < v → b ^ 4 ≤ S.r u v → S.Z u v ≤ 10 ^ 4 / b ^ 6
  al_le : ∀ u ∈ Icc u0 um, |S.al u (S.V u (2 * b ^ 4)) - c| ≤ 2 * 10 ^ 5 / b ^ 5
  ray : ∀ v, u0 ≤ v → √(2 * b ^ 4) + b ^ 7 ≤ √(S.r u0 v) →
    ∀ u ∈ Icc u0 um, u < v ∧ √(S.r u0 v) - b ^ 7 ≤ √(S.r u v)

/-- What Step 2 gives. `tau` is the exterior time along `{r = 2b^4}`. -/
structure Step2 (b c u0 um : ℝ) : Prop where
  /-- the mass ratio is small -/
  f_ge : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
    999 / 1000 ≤ S.f u v ∧ S.q u v ≤ 81 / 10 / S.r u v ^ 2
  /-- the speed of the rays in exterior time is nearly one -/
  speed : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
    998 / 1000 * S.ga u (S.V u (2 * b ^ 4)) ≤ -S.nu u v ∧
      -S.nu u v ≤ S.ga u (S.V u (2 * b ^ 4))
  phi_le : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
    |S.phi u v - c| ≤ 6 / √(S.r u v)
  /-- rays seen in `{10^4 ≤ r}` a time `5A` after `u1` were outside `{r < R}` at `u1` -/
  cross : ∀ u1 ∈ Icc u0 um, ∀ u ∈ Icc u1 um,
    5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u1 →
    ∀ v, u < v → 10 ^ 4 ≤ S.r u v → 2 * b ^ 4 ≤ S.r u1 v
  al_le : ∀ u ∈ Icc u0 um, ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
    2 * b ^ 4 ≤ S.r u0 v →
    |S.al u v - c| ≤ 4 * 10 ^ 5 / b ^ 5 + 33 / (S.r u v * √(S.r u v))
  N_le : ∀ u ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 →
    ∀ v, u < v → 10 ^ 4 ≤ S.r u v → S.r u v ≤ 2 * b ^ 4 →
    |S.r u v * (S.phi u v - c)| ≤ 601
  Z_half : ∀ u ∈ Icc u0 um, 5 * b ^ 4 ≤ S.tau (2 * b ^ 4) u - S.tau (2 * b ^ 4) u0 →
    ∀ v, u < v → b ^ 4 / 2 ≤ S.r u v → S.Z u v ≤ 10 ^ 4 / b ^ 6

variable {S}

/-- `f` is continuous off the centre. -/
private lemma cont_f_aux : ContinuousOn (fun p : ℝ × ℝ => S.f p.1 p.2) Qo := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => S.m p.1 p.2) Qo := S.cont_m.mono Qo_subset_Q
  have h2 : ContinuousOn (fun p : ℝ × ℝ => S.r p.1 p.2) Qo := S.cont_r.mono Qo_subset_Q
  have h3 : ContinuousOn (fun p : ℝ × ℝ => 1 - 2 * S.m p.1 p.2 / S.r p.1 p.2) Qo :=
    continuousOn_const.sub ((continuousOn_const.mul h1).div h2
      (fun p hp => (S.r_pos hp.1 hp.2).ne'))
  exact h3

/-- On the curve `{r = R}`: `f = 1 - 2 m / R`. -/
private lemma f_at_V (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) {u : ℝ} (hu : 1 ≤ u) :
    S.f u (S.V u R) = 1 - 2 * S.m u (S.V u R) / R := by
  have h := S.r_V hR hu hR0.le
  unfold f fOf
  rw [h]

/-- Derivative of `f` along the curve `{r = R}`. -/
private lemma f_V_deriv (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) {u : ℝ} (hu : 1 < u) :
    HasDerivAt (fun x => S.f x (S.V x R))
      (-(2 * (1 / 2 * S.f u (S.V u R) * (-S.nu u (S.V u R)) *
        (S.th u (S.V u R) ^ 2 - S.ze u (S.V u R) ^ 2)) / R)) u := by
  have h1 := (((S.m_V_deriv hR hR0 hu).const_mul 2).div_const R).const_sub 1
  refine h1.congr_of_eventuallyEq ?_
  filter_upwards [Ioi_mem_nhds hu] with x hx
  exact f_at_V hR hR0 (le_of_lt hx)

/-- Derivative of the ledger along `{r = R}`, formula (4.1). -/
lemma Gled_deriv (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (c : ℝ) {u : ℝ} (hu : 1 < u) :
    HasDerivAt (S.Gled R c)
      (1 / 2 * Real.exp (-(S.phi u (S.V u R) - c) ^ 2) * S.f u (S.V u R) ^ 2 *
        ((S.al u (S.V u R) - c) ^ 2 - (S.be u (S.V u R) - c) ^ 2) * S.ga u (S.V u R)) u := by
  have hf := f_V_deriv hR hR0 hu
  have hp := (((S.phi_V_deriv hR hR0 hu).sub_const c).fun_pow 2).fun_neg.exp
  have h := ((hf.fun_mul hp).const_sub 1).const_mul (R / 2)
  have hnu := S.neg_nu_eq hu.le (S.lt_V hR hu.le hR0)
  refine h.congr_deriv ?_
  rw [hnu]
  unfold al be
  field_simp
  ring

lemma contOn_Gled (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (c : ℝ) :
    ContinuousOn (S.Gled R c) (Ici 1) := by
  have h1 := S.contOn_comp_V hR hR0 (F := S.f) cont_f_aux
  have h2 := S.contOn_comp_V hR hR0 (F := S.phi) S.cont_phi
  have h3 : ContinuousOn (fun x => Real.exp (-(S.phi x (S.V x R) - c) ^ 2)) (Ici 1) :=
    Real.continuous_exp.comp_continuousOn ((h2.sub continuousOn_const).pow 2).neg
  exact continuousOn_const.mul (continuousOn_const.sub (h1.mul h3))

lemma m_le_Gled (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (c : ℝ) {u : ℝ} (hu : 1 ≤ u) :
    S.m u (S.V u R) ≤ S.Gled R c u := by
  have h1 := f_at_V hR hR0 hu
  have h2 := S.f_pos' hu (S.lt_V hR hu hR0)
  have h3 : Real.exp (-(S.phi u (S.V u R) - c) ^ 2) ≤ 1 :=
    Real.exp_le_one_iff.2 (by nlinarith [sq_nonneg (S.phi u (S.V u R) - c)])
  have h4 : S.f u (S.V u R) * Real.exp (-(S.phi u (S.V u R) - c) ^ 2) ≤ S.f u (S.V u R) := by
    nlinarith
  have h5 : S.m u (S.V u R) = R / 2 * (1 - S.f u (S.V u R)) := by
    rw [h1]
    field_simp
    ring
  rw [h5]
  unfold Gled
  have h6 : 0 ≤ R / 2 := by positivity
  exact mul_le_mul_of_nonneg_left (by linarith) h6

lemma Gled_le (hR : S.RInf) {R : ℝ} (hR0 : 0 < R) (c : ℝ) {u : ℝ} (hu : 1 ≤ u) :
    S.Gled R c u ≤ S.m u (S.V u R) + R / 2 * (S.phi u (S.V u R) - c) ^ 2 := by
  have h1 := f_at_V hR hR0 hu
  have hlt := S.lt_V hR hu hR0
  have h2 := S.f_pos' hu hlt
  have h2' := S.f_le_one hu hlt
  set x : ℝ := (S.phi u (S.V u R) - c) ^ 2 with hx
  have hx0 : 0 ≤ x := sq_nonneg _
  have h3 : 1 - x ≤ Real.exp (-x) := by linarith [Real.add_one_le_exp (-x)]
  have h3' : Real.exp (-x) ≤ 1 := Real.exp_le_one_iff.2 (by linarith)
  have h4 : S.f u (S.V u R) * (1 - Real.exp (-x)) ≤ x := by nlinarith
  have h5 : S.m u (S.V u R) = R / 2 * (1 - S.f u (S.V u R)) := by
    rw [h1]
    field_simp
    ring
  rw [h5]
  unfold Gled
  have h6 : 0 ≤ R / 2 := by positivity
  have h7 : R / 2 * (1 - S.f u (S.V u R) * Real.exp (-x)) =
      R / 2 * (1 - S.f u (S.V u R)) + R / 2 * (S.f u (S.V u R) * (1 - Real.exp (-x))) := by ring
  rw [h7]
  have h8 := mul_le_mul_of_nonneg_left h4 h6
  linarith

end Sol
end ScalarCollapse
