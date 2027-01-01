import ScalarCollapse.DataUnique

/-!
# The values of a `Development` at the centre

`φ` extends continuously to the centre, by `∂_v(rφ)/∂_v r`; `2m/r → 0` there; `Ω²` and `γ` are
continuous and positive on the whole domain.

Written by the referee of `reviews/review49_lean_data_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.deprecated false
noncomputable section

namespace ScalarCollapse

namespace Trapped

variable (S : Development)

lemma ray_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D) {u v : ℝ}
    (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ)) (by fun_prop)
    (fun _ hy => S.D_past u v u _ h (S.D_sub h).1 le_rfl hy.1 hy.2)

lemma mem_v {u v y : ℝ} (h : (u, v) ∈ S.D) (hy : y ∈ Icc u v) : (u, y) ∈ S.D :=
  S.D_past u v u y h (S.D_sub h).1 le_rfl hy.1 hy.2

/-- `φ(u,v) = ∂_v(rφ)/∂_v r` at an intermediate point of the cone -/
lemma phi_mvt {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    ∃ y ∈ Ioo u v, S.φ u v = S.P u y / S.lam u y := by
  obtain ⟨y, hy, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun y => S.r u y * S.φ u y)
    (fun y => S.P u y) huv (ray_v S (F := fun u v => S.r u v * S.φ u v) S.rφ_C1.cont h)
    (fun y hy => S.rφ_C1.deriv_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1) (fun y => S.r u y)
    (fun y => S.lam u y) (ray_v S S.r_C1.cont h)
    (fun y hy => S.r_C1.deriv_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1)
  refine ⟨y, hy, ?_⟩
  have h1 := S.lam_pos u y (mem_v S h ⟨hy.1.le, hy.2.le⟩)
  have h2 := Development.r_pos h huv
  rw [S.r_centre u (mem_v S h ⟨le_rfl, huv.le⟩)] at he
  rw [eq_div_iff h1.ne']
  have h3 : S.r u v * S.P u y = S.r u v * (S.φ u v * S.lam u y) := by linarith
  exact (mul_left_cancel₀ h2.ne' h3).symm

/-- `φ`, with the value `∂_v(rφ)/∂_v r` on the centre -/
def phiC (u v : ℝ) : ℝ := if u < v then S.φ u v else S.P u v / S.lam u v

lemma alpha_cont : ContinuousOn (fun p : ℝ × ℝ => S.P p.1 p.2 / S.lam p.1 p.2) S.D :=
  S.P_C1.cont.div S.lam_C1.cont (fun p hp => (S.lam_pos p.1 p.2 hp).ne')

lemma close {p : ℝ × ℝ} (hc : p.1 = p.2) {u v y δ : ℝ} (hq : dist (u, v) p < δ) (h1 : u ≤ y) (h2 : y ≤ v) :
    dist (u, y) p < δ := by
  rw [Prod.dist_eq, max_lt_iff] at hq ⊢
  refine ⟨hq.1, ?_⟩
  have a := hq.1; have b := hq.2
  simp only [Real.dist_eq, abs_lt] at a b ⊢
  constructor <;> [linarith [a.1]; linarith [b.2]]

/-- **`φ` extends continuously to the centre**: so the value on the centre that `Development` leaves
open is determined by the condition of continuity. -/
theorem phi_extends : ContinuousOn (fun p : ℝ × ℝ => phiC S p.1 p.2) S.D := by
  intro p hp
  rcases (S.D_sub hp).2.eq_or_lt with hc | hlt
  · -- on the centre
    have hc : p.1 = p.2 := hc
    rw [Metric.continuousWithinAt_iff]
    intro ε hε
    obtain ⟨δ, hδ, h1⟩ := Metric.continuousWithinAt_iff.1 (alpha_cont S p hp) ε hε
    refine ⟨δ, hδ, fun {q} hq hqd => ?_⟩
    have e1 : phiC S p.1 p.2 = S.P p.1 p.2 / S.lam p.1 p.2 := by
      unfold phiC; rw [if_neg (by rw [hc]; exact lt_irrefl _)]
    change dist (phiC S q.1 q.2) (phiC S p.1 p.2) < ε
    rw [e1]
    by_cases h : q.1 < q.2
    · obtain ⟨y, hy, e2⟩ := phi_mvt S hq h
      have e3 : phiC S q.1 q.2 = S.P q.1 y / S.lam q.1 y := by unfold phiC; rw [if_pos h, e2]
      rw [e3]
      exact h1 (x := (q.1, y)) (mem_v S hq ⟨hy.1.le, hy.2.le⟩) (close hc hqd hy.1.le hy.2.le)
    · have e3 : phiC S q.1 q.2 = S.P q.1 q.2 / S.lam q.1 q.2 := by unfold phiC; rw [if_neg h]
      rw [e3]
      exact h1 hq hqd
  · -- off the centre
    have hlt : p.1 < p.2 := hlt
    have hop : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
    have h1 : ContinuousWithinAt (fun p : ℝ × ℝ => S.r p.1 p.2 * S.φ p.1 p.2 / S.r p.1 p.2) S.D p :=
      (S.rφ_C1.cont p hp).div (S.r_C1.cont p hp) (Development.r_pos (S := S) hp hlt).ne'
    refine h1.congr_of_eventuallyEq ?_ ?_
    · filter_upwards [nhdsWithin_le_nhds (hop.mem_nhds hlt), self_mem_nhdsWithin] with q hq hqD
      have hr := (Development.r_pos (S := S) (u := q.1) (v := q.2) hqD hq).ne'
      unfold phiC; rw [if_pos hq]; field_simp
    · have hr := (Development.r_pos (S := S) (u := p.1) (v := p.2) hp hlt).ne'
      unfold phiC; rw [if_pos hlt]; field_simp

/-- `r ∂_vφ = ∂_v(rφ) - λφ` -/
lemma r_phiv {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    S.r u v * S.φ_v u v = S.P u v - S.lam u v * S.φ u v := by
  have h1 := (S.r_C1.deriv_v u v h huv).mul (S.hφ_v u v h huv)
  have h2 := h1.unique (S.rφ_C1.deriv_v u v h huv)
  linarith

/-- `r ∂_uφ = ∂_u(rφ) - νφ` -/
lemma r_phiu {u v : ℝ} (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    S.r u v * S.φ_u u v = S.W u v - S.nu u v * S.φ u v := by
  have h1 := (S.r_C1.deriv_u u v h hu huv).mul (S.hφ_u u v h hu huv)
  have h2 := h1.unique (S.rφ_C1.deriv_u u v h hu huv)
  linarith

/-- the mass is nonnegative -/
lemma m_nonneg {u v : ℝ} (h : (u, v) ∈ S.D) : 0 ≤ S.m u v := by
  rcases (S.D_sub h).2.eq_or_lt with hc | hlt
  · have hc : u = v := hc
    subst hc; exact (S.m_centre u h).ge
  · have hlt : u < v := hlt
    obtain ⟨y, hy, he⟩ := exists_hasDerivAt_eq_slope (fun y => S.m u y) _ hlt (ray_v S S.m_cont h)
      (fun y hy => S.eq_m_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1)
    have hyD := mem_v S h ⟨hy.1.le, hy.2.le⟩
    rw [S.m_centre u (mem_v S h ⟨le_rfl, hlt.le⟩), sub_zero, eq_div_iff (sub_pos.2 hlt).ne'] at he
    have h1 := S.mu_lt u y hyD hy.1
    have h2 := S.lam_pos u y hyD
    rw [← he]
    refine mul_nonneg (div_nonneg (mul_nonneg (mul_nonneg (by linarith) (sq_nonneg _)) (sq_nonneg _))
      (by linarith)) (by linarith)

/-- `2m/r` at `(u,v)` is at most `(∂_v(rφ)/∂_v r - φ)²` at an intermediate point of the cone -/
lemma mu_mvt {u v : ℝ} (h : (u, v) ∈ S.D) (huv : u < v) :
    ∃ y ∈ Ioo u v, 2 * S.m u v / S.r u v ≤ (S.P u y / S.lam u y - S.φ u y) ^ 2 := by
  obtain ⟨y, hy, he⟩ := exists_ratio_hasDerivAt_eq_ratio_slope (fun y => S.m u y) _ huv
    (ray_v S S.m_cont h) (fun y hy => S.eq_m_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1)
    (fun y => S.r u y) (fun y => S.lam u y) (ray_v S S.r_C1.cont h)
    (fun y hy => S.r_C1.deriv_v u y (mem_v S h ⟨hy.1.le, hy.2.le⟩) hy.1)
  refine ⟨y, hy, ?_⟩
  have hyD := mem_v S h ⟨hy.1.le, hy.2.le⟩
  have h1 := S.lam_pos u y hyD
  have h2 := Development.r_pos h huv
  have h2' := Development.r_pos hyD hy.1
  have h3 := S.mu_lt u y hyD hy.1
  have h4 := m_nonneg S hyD
  have h5 : 0 ≤ 2 * S.m u y / S.r u y := by positivity
  rw [S.r_centre u (mem_v S h ⟨le_rfl, huv.le⟩), S.m_centre u (mem_v S h ⟨le_rfl, huv.le⟩),
    sub_zero, sub_zero] at he
  have h6 : S.r u y ^ 2 * S.φ_v u y ^ 2 = (S.lam u y * (S.P u y / S.lam u y - S.φ u y)) ^ 2 := by
    rw [← mul_pow, r_phiv S hyD hy.1]
    congr 1
    field_simp
  have h7 : 2 * S.m u v / S.r u v =
      (1 - 2 * S.m u y / S.r u y) * (S.P u y / S.lam u y - S.φ u y) ^ 2 := by
    rw [mul_assoc, h6] at he
    rw [div_eq_iff h2.ne']
    have h8 : S.m u v * S.lam u y = S.r u v * ((1 - 2 * S.m u y / S.r u y) *
        (S.lam u y * (S.P u y / S.lam u y - S.φ u y)) ^ 2 / (2 * S.lam u y)) := he.symm
    have h9 : (1 - 2 * S.m u y / S.r u y) *
        (S.lam u y * (S.P u y / S.lam u y - S.φ u y)) ^ 2 / (2 * S.lam u y) =
        S.lam u y * ((1 - 2 * S.m u y / S.r u y) * (S.P u y / S.lam u y - S.φ u y) ^ 2 / 2) := by
      generalize S.P u y / S.lam u y - S.φ u y = X
      generalize (1 - 2 * S.m u y / S.r u y) = Y
      field_simp
    rw [h9] at h8
    have h10 : S.lam u y * S.m u v = S.lam u y * (S.r u v *
        ((1 - 2 * S.m u y / S.r u y) * (S.P u y / S.lam u y - S.φ u y) ^ 2 / 2)) := by linarith
    have h11 := mul_left_cancel₀ h1.ne' h10
    rw [h11]; ring
  rw [h7]
  exact mul_le_of_le_one_left (sq_nonneg _) (by linarith)

/-- `1 - 2m/r` is continuous on `D` with the value `1` on the centre -/
theorem f_cont : ContinuousOn (fun p : ℝ × ℝ => 1 - 2 * S.m p.1 p.2 / S.r p.1 p.2) S.D := by
  intro p hp
  rcases (S.D_sub hp).2.eq_or_lt with hc | hlt
  · have hc : p.1 = p.2 := hc
    have hz : ∀ q : ℝ × ℝ, q ∈ S.D → q.1 = q.2 → 2 * S.m q.1 q.2 / S.r q.1 q.2 = 0 := by
      intro q hq h
      have : (q.1, q.1) ∈ S.D := by
        have h' : q = (q.1, q.1) := Prod.ext rfl h.symm
        rw [← h']; exact hq
      rw [← h, S.m_centre q.1 this]; simp
    have hd : ContinuousOn (fun p : ℝ × ℝ => (S.P p.1 p.2 / S.lam p.1 p.2 - phiC S p.1 p.2) ^ 2) S.D :=
      ((alpha_cont S).sub (phi_extends S)).pow 2
    have hd0 : (S.P p.1 p.2 / S.lam p.1 p.2 - phiC S p.1 p.2) ^ 2 = 0 := by
      unfold phiC; rw [if_neg (by rw [hc]; exact lt_irrefl _)]; ring
    refine ContinuousWithinAt.sub continuousWithinAt_const ?_
    rw [Metric.continuousWithinAt_iff]
    intro ε hε
    obtain ⟨δ, hδ, h1⟩ := Metric.continuousWithinAt_iff.1 (hd p hp) ε hε
    refine ⟨δ, hδ, fun {q} hq hqd => ?_⟩
    change dist (2 * S.m q.1 q.2 / S.r q.1 q.2) (2 * S.m p.1 p.2 / S.r p.1 p.2) < ε
    rw [hz p hp hc]
    rcases (S.D_sub hq).2.eq_or_lt with h | h
    · rw [hz q hq h, dist_self]; exact hε
    · have h : q.1 < q.2 := h
      obtain ⟨y, hy, e2⟩ := mu_mvt S hq h
      have h2 := h1 (x := (q.1, y)) (mem_v S hq ⟨hy.1.le, hy.2.le⟩) (close hc hqd hy.1.le hy.2.le)
      change dist ((S.P q.1 y / S.lam q.1 y - phiC S q.1 y) ^ 2)
        ((S.P p.1 p.2 / S.lam p.1 p.2 - phiC S p.1 p.2) ^ 2) < ε at h2
      rw [hd0, Real.dist_eq, sub_zero, abs_of_nonneg (sq_nonneg _)] at h2
      have e3 : phiC S q.1 y = S.φ q.1 y := by unfold phiC; rw [if_pos hy.1]
      rw [e3] at h2
      have h3 : 0 ≤ 2 * S.m q.1 q.2 / S.r q.1 q.2 := by
        have a := m_nonneg S (u := q.1) (v := q.2) hq
        have b := Development.r_pos (S := S) (u := q.1) (v := q.2) hq h
        positivity
      rw [Real.dist_eq, sub_zero, abs_of_nonneg h3]
      exact e2.trans_lt h2
  · exact continuousWithinAt_const.sub (((S.m_cont p hp).const_mul 2).div (S.r_C1.cont p hp)
      (Development.r_pos (S := S) hp hlt).ne')

lemma f_pos {u v : ℝ} (h : (u, v) ∈ S.D) : 0 < 1 - 2 * S.m u v / S.r u v := by
  rcases (S.D_sub h).2.eq_or_lt with hc | hlt
  · have hc : u = v := hc
    subst hc; rw [S.m_centre u h]; simp
  · have := S.mu_lt u v h hlt; linarith

/-- `Ω²` is continuous and positive on all of `D`, also on the centre -/
theorem Om_cont : ContinuousOn (fun p : ℝ × ℝ => S.Omega2 p.1 p.2) S.D :=
  ((continuousOn_const.mul S.lam_C1.cont).mul S.nu_C1.cont.neg).div (f_cont S)
    (fun p hp => (f_pos S (u := p.1) (v := p.2) hp).ne')

theorem Om_pos {u v : ℝ} (h : (u, v) ∈ S.D) : 0 < S.Omega2 u v := by
  have h1 := S.lam_pos u v h; have h2 := S.nu_neg u v h
  exact div_pos (mul_pos (by linarith) (by linarith)) (f_pos S h)

theorem gamma_cont : ContinuousOn (fun p : ℝ × ℝ => S.gamma p.1 p.2) S.D :=
  S.nu_C1.cont.neg.div (f_cont S) (fun p hp => (f_pos S (u := p.1) (v := p.2) hp).ne')

end Trapped

end ScalarCollapse
