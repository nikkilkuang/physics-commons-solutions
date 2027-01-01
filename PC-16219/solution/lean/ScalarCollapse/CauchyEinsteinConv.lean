import ScalarCollapse.CauchyEinstein
import ScalarCollapse.EinsteinLog

/-!
# Einstein's equations and `CauchyDev`, second direction

A term of `CauchyDev` whose function `Ω²` is `C²` satisfies Einstein's equations with a massless scalar field at all points
off `Σ`, off the centre and off the axis of the coordinates (`CauchyDev.einsteinScalar`). So for `C²` functions the equations
in the definition of `CauchyDev` are equivalent to Einstein's equations at these points; the first direction is
`CauchyDev.of_einstein`. (Nothing is proved here about Einstein's equations on `Σ`, on the centre and on the axis.)
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse.CauchyCheck

open ScalarCollapse.Einstein

variable {V : Set (ℝ × ℝ)}

/-! ### Continuous partial derivatives -/

/-- the linear map `(x, y) ↦ a x + b y` -/
def lin (a b : ℝ) : ℝ × ℝ →L[ℝ] ℝ := a • ContinuousLinearMap.fst ℝ ℝ ℝ + b • ContinuousLinearMap.snd ℝ ℝ ℝ

lemma lin_apply (a b : ℝ) (q : ℝ × ℝ) : lin a b q = a * q.1 + b * q.2 := by simp [lin]

/-- continuous partial derivatives on an open set give the total derivative -/
lemma hasFDerivAt_of_partials (hV : IsOpen V) {F Fu Fv : ℝ → ℝ → ℝ}
    (du : ∀ u v, (u, v) ∈ V → HasDerivAt (fun x => F x v) (Fu u v) u)
    (dv : ∀ u v, (u, v) ∈ V → HasDerivAt (fun y => F u y) (Fv u v) v)
    (cu : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) V) (cv : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) V)
    {p : ℝ × ℝ} (hp : p ∈ V) : HasFDerivAt (fun p : ℝ × ℝ => F p.1 p.2) (lin (Fu p.1 p.2) (Fv p.1 p.2)) p := by
  obtain ⟨u, v⟩ := p
  rw [hasFDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  have hO : V ∈ 𝓝 ((u, v) : ℝ × ℝ) := hV.mem_nhds hp
  have c1 := (cu.continuousAt hO).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  have c2 := (cv.continuousAt hO).eventually (Metric.closedBall_mem_nhds _ (half_pos hε))
  obtain ⟨δ, hδ, hball⟩ := Metric.eventually_nhds_iff_ball.1 ((c1.and c2).and hO)
  have hsq : ∀ x y, x ∈ Metric.ball u δ → y ∈ Metric.ball v δ →
      |Fu x y - Fu u v| ≤ ε / 2 ∧ |Fv x y - Fv u v| ≤ ε / 2 ∧ (x, y) ∈ V := by
    intro x y hx hy
    have := hball (x, y) (by rw [← ball_prod_same]; exact ⟨hx, hy⟩)
    exact ⟨this.1.1, this.1.2, this.2⟩
  have hub : u ∈ Metric.ball u δ := Metric.mem_ball_self hδ
  have hvb : v ∈ Metric.ball v δ := Metric.mem_ball_self hδ
  filter_upwards [Metric.ball_mem_nhds ((u, v) : ℝ × ℝ) hδ] with q hq
  obtain ⟨x, y⟩ := q
  rw [← ball_prod_same] at hq
  have hx : x ∈ Metric.ball u δ := hq.1
  have hy : y ∈ Metric.ball v δ := hq.2
  have e1 := (convex_ball u δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F t y - Fu u v * t) (f' := fun t => Fu t y - Fu u v) (C := ε / 2)
    (fun t ht => ((du t y (hsq t y ht hy).2.2).sub
      (((hasDerivAt_id t).const_mul (Fu u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq t y ht hy).1) hub hx
  have e2 := (convex_ball v δ).norm_image_sub_le_of_norm_hasDerivWithin_le
    (f := fun t => F u t - Fv u v * t) (f' := fun t => Fv u t - Fv u v) (C := ε / 2)
    (fun t ht => ((dv u t (hsq u t hub ht).2.2).sub
      (((hasDerivAt_id t).const_mul (Fv u v)).congr_deriv (mul_one _))).hasDerivWithinAt)
    (fun t ht => (hsq u t hub ht).2.1) hvb hy
  rw [lin_apply]
  simp only [Real.norm_eq_abs, Prod.fst_sub, Prod.snd_sub] at e1 e2 ⊢
  have n1 : |x - u| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_fst_le (((x, y) : ℝ × ℝ) - (u, v))
  have n2 : |y - v| ≤ ‖((x, y) : ℝ × ℝ) - (u, v)‖ := norm_snd_le (((x, y) : ℝ × ℝ) - (u, v))
  calc |F x y - F u v - (Fu u v * (x - u) + Fv u v * (y - v))|
      = |(F x y - Fu u v * x - (F u y - Fu u v * u)) + (F u y - Fv u v * y - (F u v - Fv u v * v))| := by congr 1; ring
    _ ≤ ε / 2 * |x - u| + ε / 2 * |y - v| := (abs_add_le _ _).trans (add_le_add e1 e2)
    _ ≤ ε * ‖((x, y) : ℝ × ℝ) - (u, v)‖ := by nlinarith

/-- A function whose partial derivatives are `Cⁿ` on an open set is `Cⁿ⁺¹` there. -/
lemma contDiffOn_of_partials (hV : IsOpen V) {F Fu Fv : ℝ → ℝ → ℝ} (n : ℕ)
    (hu : ∀ u v, (u, v) ∈ V → HasDerivAt (fun x => F x v) (Fu u v) u)
    (hv : ∀ u v, (u, v) ∈ V → HasDerivAt (fun y => F u y) (Fv u v) v)
    (cu : ContDiffOn ℝ n (fun p : ℝ × ℝ => Fu p.1 p.2) V) (cv : ContDiffOn ℝ n (fun p : ℝ × ℝ => Fv p.1 p.2) V) :
    ContDiffOn ℝ (n + 1) (fun p : ℝ × ℝ => F p.1 p.2) V := by
  refine (contDiffOn_succ_iff_hasFDerivWithinAt_of_uniqueDiffOn hV.uniqueDiffOn).2
    ⟨fun h => by simp at h, fun p => lin (Fu p.1 p.2) (Fv p.1 p.2), ?_, fun p hp =>
      (hasFDerivAt_of_partials hV hu hv cu.continuousOn cv.continuousOn hp).hasFDerivWithinAt⟩
  exact (cu.smul contDiffOn_const).add (cv.smul contDiffOn_const)

/-! ### The functions of a development -/

/-- the points of the domain off `Σ` and off the centre -/
def _root_.ScalarCollapse.CauchyDev.innerD (S : CauchyDev) : Set (ℝ × ℝ) := {p | p ∈ S.D ∧ 0 < p.1 + p.2 ∧ p.1 < p.2}

lemma inner_subset (S : CauchyDev) : S.innerD ⊆ S.D := fun _ hp => hp.1

lemma isOpen_inner (S : CauchyDev) : IsOpen S.innerD := by
  rw [isOpen_iff_mem_nhds]
  rintro p ⟨hp, h1, h2⟩
  have o1 : IsOpen {p : ℝ × ℝ | 0 < p.1 + p.2} := isOpen_lt continuous_const (by fun_prop)
  have o2 : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  have hE : E ∈ 𝓝 p := by
    filter_upwards [o1.mem_nhds h1, o2.mem_nhds h2] with q q1 q2 using ⟨le_of_lt q1, le_of_lt q2⟩
  have hD := S.D_open p hp
  rw [nhdsWithin_eq_nhds.mpr hE] at hD
  filter_upwards [hD, o1.mem_nhds h1, o2.mem_nhds h2] with q q0 q1 q2 using ⟨q0, q1, q2⟩

/-- the partial derivatives of a `C1E` function are the ones that are named in the structure -/
lemma C1E.pu_eq {D : Set (ℝ × ℝ)} {F Fu Fv : ℝ → ℝ → ℝ} (h : C1E D F Fu Fv) {u v : ℝ} (hp : (u, v) ∈ D) (h0 : 0 < u + v)
    (huv : u < v) : pu (fun p => F p.1 p.2) (u, v) = Fu u v := (h.deriv_u u v hp h0 huv).deriv

lemma C1E.pv_eq {D : Set (ℝ × ℝ)} {F Fu Fv : ℝ → ℝ → ℝ} (h : C1E D F Fu Fv) {u v : ℝ} (hp : (u, v) ∈ D) (h0 : 0 < u + v)
    (huv : u < v) : pv (fun p => F p.1 p.2) (u, v) = Fv u v := (h.deriv_v u v hp h0 huv).deriv

lemma C1E.contDiffOn_one {S : CauchyDev} {F Fu Fv : ℝ → ℝ → ℝ} (h : C1E S.D F Fu Fv) :
    ContDiffOn ℝ 1 (fun p : ℝ × ℝ => F p.1 p.2) S.innerD := by
  have := contDiffOn_of_partials (isOpen_inner S) 0 (fun u v h' => h.deriv_u u v h'.1 h'.2.1 h'.2.2)
    (fun u v h' => h.deriv_v u v h'.1 h'.2.1 h'.2.2) (by simpa using h.cont_u.mono (inner_subset S))
    (by simpa using h.cont_v.mono (inner_subset S))
  simpa using this

lemma C1E.contDiffOn_two {S : CauchyDev} {F Fu Fv Fuu Fuv Fvu Fvv : ℝ → ℝ → ℝ} (h : C1E S.D F Fu Fv)
    (hu : C1E S.D Fu Fuu Fuv) (hv : C1E S.D Fv Fvu Fvv) :
    ContDiffOn ℝ 2 (fun p : ℝ × ℝ => F p.1 p.2) S.innerD := by
  have := contDiffOn_of_partials (isOpen_inner S) 1 (fun u v h' => h.deriv_u u v h'.1 h'.2.1 h'.2.2)
    (fun u v h' => h.deriv_v u v h'.1 h'.2.1 h'.2.2) (by simpa using C1E.contDiffOn_one hu)
    (by simpa using C1E.contDiffOn_one hv)
  exact_mod_cast this

/-- partial derivatives agree for functions that agree on an open set -/
lemma pv_congr {U : Set (ℝ × ℝ)} (hU : IsOpen U) {F G : ℝ × ℝ → ℝ} (h : ∀ p ∈ U, F p = G p) {p : ℝ × ℝ} (hp : p ∈ U) :
    pv F p = pv G p := by
  have hc : Continuous fun t : ℝ => ((p.1, t) : ℝ × ℝ) := by fun_prop
  have : (fun t => F (p.1, t)) =ᶠ[𝓝 p.2] fun t => G (p.1, t) := by
    filter_upwards [(hU.preimage hc).mem_nhds (show (p.1, p.2) ∈ U from hp)] with t ht using h _ ht
  exact this.deriv_eq

/-- the second partial derivatives of a function of a development are the ones that are named in the structure -/
lemma second_derivs {S : CauchyDev} {F Fu Fv Fuu Fuv Fvu Fvv : ℝ → ℝ → ℝ} (h : C1E S.D F Fu Fv)
    (hu : C1E S.D Fu Fuu Fuv) (hv : C1E S.D Fv Fvu Fvv) {p : ℝ × ℝ} (hp : p ∈ S.innerD) :
    pu (pu fun p => F p.1 p.2) p = Fuu p.1 p.2 ∧ pu (pv fun p => F p.1 p.2) p = Fvu p.1 p.2 ∧
      pv (pv fun p => F p.1 p.2) p = Fvv p.1 p.2 := by
  have h1 : ∀ q ∈ S.innerD, pu (fun p => F p.1 p.2) q = (fun p : ℝ × ℝ => Fu p.1 p.2) q := fun q hq =>
    C1E.pu_eq h hq.1 hq.2.1 hq.2.2
  have h2 : ∀ q ∈ S.innerD, pv (fun p => F p.1 p.2) q = (fun p : ℝ × ℝ => Fv p.1 p.2) q := fun q hq =>
    C1E.pv_eq h hq.1 hq.2.1 hq.2.2
  exact ⟨(pu_congr (isOpen_inner S) h1 hp).trans (C1E.pu_eq hu hp.1 hp.2.1 hp.2.2),
    (pu_congr (isOpen_inner S) h2 hp).trans (C1E.pu_eq hv hp.1 hp.2.1 hp.2.2),
    (pv_congr (isOpen_inner S) h2 hp).trans (C1E.pv_eq hv hp.1 hp.2.1 hp.2.2)⟩

/-- The four-dimensional metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` of a development, in the coordinates `(u, v, θ, χ)`. -/
def _root_.ScalarCollapse.CauchyDev.metric4 (S : CauchyDev) : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  metric (fun p => S.r p.1 p.2) (fun p => S.Om p.1 p.2)

/-- **The converse of `CauchyDev.of_einstein`.** A development whose function `Ω²` is `C²` (for `r` and `φ` this is part of the
definition) satisfies Einstein's equations with a massless scalar field for the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)`, at all points off `Σ`, off the centre and off the axis of the coordinates. -/
theorem _root_.ScalarCollapse.CauchyDev.einsteinScalar (S : CauchyDev) (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD)
    {u v θ χ : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar S.metric4 (fun y => S.φ (y 0) (y 1)) ![u, v, θ, χ] := by
  have a : ∀ p ∈ S.innerD, pu (fun p => S.r p.1 p.2) p = S.nu p.1 p.2 := fun p h => C1E.pu_eq S.r_C1 h.1 h.2.1 h.2.2
  have b : ∀ p ∈ S.innerD, pv (fun p => S.r p.1 p.2) p = S.lam p.1 p.2 := fun p h => C1E.pv_eq S.r_C1 h.1 h.2.1 h.2.2
  have c : ∀ p ∈ S.innerD, pu (fun p => S.φ p.1 p.2) p = S.φu p.1 p.2 := fun p h => C1E.pu_eq S.φ_C1 h.1 h.2.1 h.2.2
  have d : ∀ p ∈ S.innerD, pv (fun p => S.φ p.1 p.2) p = S.φv p.1 p.2 := fun p h => C1E.pv_eq S.φ_C1 h.1 h.2.1 h.2.2
  have a' : ∀ p ∈ S.innerD, pu (fun p => S.Om p.1 p.2) p = S.Omu p.1 p.2 := fun p h => C1E.pu_eq S.Om_C1 h.1 h.2.1 h.2.2
  have b' : ∀ p ∈ S.innerD, pv (fun p => S.Om p.1 p.2) p = S.Omv p.1 p.2 := fun p h => C1E.pv_eq S.Om_C1 h.1 h.2.1 h.2.2
  have r2 := fun p (hp : p ∈ S.innerD) => second_derivs S.r_C1 S.nu_C1 S.lam_C1 hp
  have f2 := fun p (hp : p ∈ S.innerD) => second_derivs S.φ_C1 S.φu_C1 S.φv_C1 hp
  exact einsteinScalar_of_reduced (isOpen_inner S) (C1E.contDiffOn_two S.r_C1 S.nu_C1 S.lam_C1)
    (C1E.contDiffOn_two S.φ_C1 S.φu_C1 S.φv_C1) hO (fun p hp => S.Om_pos _ _ hp.1)
    (fun p hp => S.r_pos _ _ hp.1 hp.2.2)
    (fun p hp => by rw [(r2 p hp).2.1, a p hp, b p hp]; exact S.eq_uv _ _ hp.1)
    (fun p hp => by rw [(r2 p hp).1, a p hp, a' p hp, c p hp]; exact S.eq_uu _ _ hp.1)
    (fun p hp => by rw [(r2 p hp).2.2, b p hp, b' p hp, d p hp]; exact S.eq_vv _ _ hp.1)
    (fun p hp => by rw [(f2 p hp).2.1, a p hp, b p hp, c p hp, d p hp]; exact S.eq_φ _ _ hp.1) ⟨h, h0, huv⟩ hs

end ScalarCollapse.CauchyCheck
