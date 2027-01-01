import ScalarCollapse.CauchyEinsteinConv
import ScalarCollapse.CauchyCrit

/-!
# The curvature of `-Ω² du dv + r² (dθ² + sin²θ dχ²)`

The Riemann tensor and the Kretschmann scalar are defined by their usual formulas in coordinates. `riemannUp_eq` lists all
components `R^{ab}_{cd}`, and `kretschmann_eq` is the formula (6.3) of the text for solutions of Einstein's equations with a
massless scalar field. All terms in it are squares, so `R_{abcd} R^{abcd} ≥ 4 (2m/r³)²` (`CauchyDev.kretschmann_ge`).
-/

open Set Filter Topology
open ScalarCollapse.CauchyCheck

noncomputable section

namespace ScalarCollapse.Einstein

section Definitions

variable (g : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ)

/-- The Riemann tensor `R^a_{bcd} = ∂_c Γ^a_{bd} - ∂_d Γ^a_{bc} + Γ^a_{ce} Γ^e_{bd} - Γ^a_{de} Γ^e_{bc}`. -/
def riemann (a b c d : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  pd c (christoffel g a b d) x - pd d (christoffel g a b c) x +
    ∑ e, (christoffel g a c e x * christoffel g e b d x - christoffel g a d e x * christoffel g e b c x)

/-- The Riemann tensor with two upper indices, `R^{ab}_{cd} = g^{be} R^a_{ecd}`. -/
def riemannUp (a b c d : Fin 4) (x : Fin 4 → ℝ) : ℝ := ∑ e, (g x)⁻¹ b e * riemann g a e c d x

/-- The Kretschmann scalar `R_{abcd} R^{abcd} = R^{ab}_{cd} R^{cd}_{ab}` (the second form uses `R_{abcd} = R_{cdab}`). -/
def kretschmann (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, ∑ b, ∑ c, ∑ d, riemannUp g a b c d x * riemannUp g c d a b x

/-- The Ricci tensor is the contraction `R_{bc} = R^a_{bac}`. -/
lemma ricci_eq_contraction (b c : Fin 4) (x : Fin 4 → ℝ) : ricci g b c x = ∑ a, riemann g a b a c x := rfl

end Definitions

variable {R O Φ : ℝ × ℝ → ℝ} {U : Set (ℝ × ℝ)}

/-! ### The components -/

/-- antisymmetric matrices: the entry `(0, 1)` -/
def aL (x : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := !![0, x, 0, 0; -x, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, 0]

/-- antisymmetric matrices: the entries `(0, 2)` and `(1, 2)` -/
def aP (x y : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := !![0, 0, x, 0; 0, 0, y, 0; -x, -y, 0, 0; 0, 0, 0, 0]

/-- antisymmetric matrices: the entries `(0, 3)` and `(1, 3)` -/
def aQ (x y : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := !![0, 0, 0, x; 0, 0, 0, y; 0, 0, 0, 0; -x, -y, 0, 0]

/-- antisymmetric matrices: the entry `(2, 3)` -/
def aW (x : ℝ) : Matrix (Fin 4) (Fin 4) ℝ := !![0, 0, 0, 0; 0, 0, 0, 0; 0, 0, 0, x; 0, 0, -x, 0]

/-- the components `R^a_{bcd}`, as matrices in `c, d` -/
def RieL (o ρ s A M N N' B : ℝ) (a b : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  (![![aL (-(o / 2 * A)), 0, aP (ρ ^ 2 * M) (ρ ^ 2 * N), aQ (ρ ^ 2 * s ^ 2 * M) (ρ ^ 2 * s ^ 2 * N)],
     ![0, aL (o / 2 * A), aP (ρ ^ 2 * N') (ρ ^ 2 * M), aQ (ρ ^ 2 * s ^ 2 * N') (ρ ^ 2 * s ^ 2 * M)],
     ![aP (o / 2 * N') (o / 2 * M), aP (o / 2 * M) (o / 2 * N), 0, aW (ρ ^ 2 * s ^ 2 * B)],
     ![aQ (o / 2 * N') (o / 2 * M), aQ (o / 2 * M) (o / 2 * N), aW (-(ρ ^ 2 * B)), 0]] :
    Fin 4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) a b

/-- the components `R^{ab}_{cd}`, as matrices in `c, d` -/
def RieU (A M N N' B : ℝ) (a b : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  (![![0, aL A, aP M N, aQ M N], ![aL (-A), 0, aP N' M, aQ N' M],
     ![aP (-M) (-N), aP (-N') (-M), 0, aW B], ![aQ (-M) (-N), aQ (-N') (-M), aW (-B), 0]] :
    Fin 4 → Fin 4 → Matrix (Fin 4) (Fin 4) ℝ) a b

lemma raise_alg {o ρ s : ℝ} (ho : o ≠ 0) (hρ : ρ ≠ 0) (hs : s ≠ 0) (A M N N' B : ℝ) (a b c d : Fin 4) :
    ∑ e, ginv o ρ s b e * RieL o ρ s A M N N' B a e c d = RieU A M N N' B a b c d := by
  fin_cases a <;> fin_cases b <;>
    simp only [Fin.sum_univ_four, ginv, RieL, RieU, Matrix.cons_val, Matrix.of_apply, Fin.zero_eta, Fin.mk_one,
      Fin.reduceFinMk, zero_mul, add_zero, zero_add, Matrix.zero_apply, mul_zero] <;>
    fin_cases c <;> fin_cases d <;> simp [aL, aP, aQ, aW] <;> field_simp

lemma kretschmann_alg (A M N N' B : ℝ) :
    ∑ a, ∑ b, ∑ c, ∑ d, RieU A M N N' B a b c d * RieU A M N N' B c d a b =
      4 * A ^ 2 + 4 * B ^ 2 + 16 * M ^ 2 + 16 * (N * N') := by
  simp [Fin.sum_univ_four, RieU, aL, aP, aQ, aW]
  ring

set_option maxHeartbeats 1600000 in
/-- the components `R^a_{bcd}` at a point, from the definitions -/
lemma riemann_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, O p ≠ 0)
    (hR0 : ∀ p ∈ U, R p ≠ 0) {x : Fin 4 → ℝ} (hx : x ∈ dom U) {o ou ov ouv ρ ru rv ruu ruv rvv s : ℝ}
    (ho : O (x 0, x 1) = o) (hou : pu O (x 0, x 1) = ou) (hov : pv O (x 0, x 1) = ov)
    (houv : pu (pv O) (x 0, x 1) = ouv) (hρ : R (x 0, x 1) = ρ) (hru : pu R (x 0, x 1) = ru)
    (hrv : pv R (x 0, x 1) = rv) (hruu : pu (pu R) (x 0, x 1) = ruu) (hruv : pu (pv R) (x 0, x 1) = ruv)
    (hrvv : pv (pv R) (x 0, x 1) = rvv) (hs' : Real.sin (x 2) = s) (a b k l : Fin 4) :
    riemann (metric R O) a b k l x = RieL o ρ s (2 * (ouv * o - ou * ov) / o ^ 3) (2 * ruv / (o * ρ))
      (2 * (rvv * o - rv * ov) / (o ^ 2 * ρ)) (2 * (ruu * o - ru * ou) / (o ^ 2 * ρ)) ((1 + 4 * ru * rv / o) / ρ ^ 2)
      a b k l := by
  have hR1 : ContDiffOn ℝ 1 R U := hR.of_le (by norm_num)
  have hO1 : ContDiffOn ℝ 1 O U := hO.of_le (by norm_num)
  have hRu : ContDiffOn ℝ 1 (pu R) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hR)
  have hRv : ContDiffOn ℝ 1 (pv R) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hR)
  have hOu : ContDiffOn ℝ 1 (pu O) U := by exact_mod_cast smooth_pu (n := 1) hU (by exact_mod_cast hO)
  have hOv : ContDiffOn ℝ 1 (pv O) U := by exact_mod_cast smooth_pv (n := 1) hU (by exact_mod_cast hO)
  obtain ⟨hp, hs⟩ := hx
  have o0 := hO0 _ hp
  have r0 := hR0 _ hp
  have sR : pv (pu R) (x 0, x 1) = pu (pv R) (x 0, x 1) := (pu_pv hU hR hp).symm
  have sO : pv (pu O) (x 0, x 1) = pu (pv O) (x 0, x 1) := (pu_pv hU hO hp).symm
  unfold riemann
  simp only [pd_christoffel hU hR1 hO0 hR0 (show x ∈ dom U from ⟨hp, hs⟩), christoffel_eq hU hR1 hp o0 r0 hs]
  have a1 := pu_div hU hOu hO1 hp o0
  have a2 := pv_div hU hOu hO1 hp o0
  have a3 := pu_div hU hOv hO1 hp o0
  have a4 := pv_div hU hOv hO1 hp o0
  have b1 := pu_div hU hRu hR1 hp r0
  have b2 := pv_div hU hRu hR1 hp r0
  have b3 := pu_div hU hRv hR1 hp r0
  have b4 := pv_div hU hRv hR1 hp r0
  have c1 := pu_mul_div hU hR1 hRv hO1 hp o0
  have c2 := pv_mul_div hU hR1 hRu hO1 hp o0
  have c3 := pu_mul_div hU hR1 hRu hO1 hp o0
  have c4 := pv_mul_div hU hR1 hRv hO1 hp o0
  have d1 := deriv_sc (x 2)
  have d2 := deriv_cot hs
  have d3 := deriv_sin_sq (x 2)
  have pyth := Real.sin_sq_add_cos_sq (x 2)
  rw [sO] at a2
  rw [sR] at b2 c2
  clear hRu hRv hOu hOv hR1 hO1 sR sO
  rw [ho, hou, hov, houv] at a3
  rw [ho, hou, hov, houv] at a2
  rw [hρ, hru, hruu] at b1
  rw [hρ, hru, hrv, hruv] at b2 b3
  rw [hρ, hrv, hrvv] at b4
  rw [ho, hρ, hou, hru, hrv, hruv] at c1
  rw [ho, hρ, hov, hru, hrv, hruv] at c2
  rw [ho, hρ, hou, hru, hruu] at c3
  rw [ho, hρ, hov, hrv, hrvv] at c4
  rw [hs'] at d1 d2 d3 pyth hs
  rw [ho] at o0
  rw [hρ] at r0
  rw [ho, hou, hov, hρ, hru, hrv, hs']
  generalize Real.cos (x 2) = c at *
  fin_cases a <;> fin_cases b <;>
    simp only [Fin.sum_univ_four, GamF, Gam, RieL, Matrix.cons_val, Matrix.of_apply, Fin.zero_eta, Fin.mk_one,
      Fin.reduceFinMk] <;>
    fin_cases k <;> fin_cases l <;>
    simp [aL, aP, aQ, aW, pd0_lift, pd1_lift, pd2_lift, pd3_lift, pd_zero, a2, a3, b1, b2, b3, b4, c1, c2, c3, c4, d1,
      d2, d3, hρ, hru, hrv, hs', ho, pu_const, pv_const]
  all_goals field_simp
  all_goals ring

/-- All components `R^{ab}_{cd}` at a point off the centre and off the axis of the coordinates. With `o = Ω²`, `ρ = r` they
are, up to the antisymmetry in `a, b` and in `c, d`: `R^{01}_{01} = 2 (Ω² ∂_u∂_v Ω² - ∂_uΩ² ∂_vΩ²)/Ω⁶`,
`R^{02}_{02} = R^{03}_{03} = R^{12}_{12} = R^{13}_{13} = 2 ∂_u∂_v r/(r Ω²)`, `R^{02}_{12} = R^{03}_{13}`,
`R^{12}_{02} = R^{13}_{03}` and `R^{23}_{23} = (1 + 4 ∂_u r ∂_v r/Ω²)/r² = 2m/r³`. -/
lemma riemannUp_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hO : ContDiffOn ℝ 2 O U) (hO0 : ∀ p ∈ U, O p ≠ 0)
    (hR0 : ∀ p ∈ U, R p ≠ 0) {x : Fin 4 → ℝ} (hx : x ∈ dom U) {o ou ov ouv ρ ru rv ruu ruv rvv : ℝ}
    (ho : O (x 0, x 1) = o) (hou : pu O (x 0, x 1) = ou) (hov : pv O (x 0, x 1) = ov)
    (houv : pu (pv O) (x 0, x 1) = ouv) (hρ : R (x 0, x 1) = ρ) (hru : pu R (x 0, x 1) = ru)
    (hrv : pv R (x 0, x 1) = rv) (hruu : pu (pu R) (x 0, x 1) = ruu) (hruv : pu (pv R) (x 0, x 1) = ruv)
    (hrvv : pv (pv R) (x 0, x 1) = rvv) (a b c d : Fin 4) :
    riemannUp (metric R O) a b c d x = RieU (2 * (ouv * o - ou * ov) / o ^ 3) (2 * ruv / (o * ρ))
      (2 * (rvv * o - rv * ov) / (o ^ 2 * ρ)) (2 * (ruu * o - ru * ou) / (o ^ 2 * ρ)) ((1 + 4 * ru * rv / o) / ρ ^ 2)
      a b c d := by
  unfold riemannUp
  simp only [riemann_eq hU hR hO hO0 hR0 hx ho hou hov houv hρ hru hrv hruu hruv hrvv rfl,
    metric_inv (hO0 _ hx.1) (hR0 _ hx.1) hx.2, ho, hρ]
  exact raise_alg (ho ▸ hO0 _ hx.1) (hρ ▸ hR0 _ hx.1) hx.2 _ _ _ _ _ a b c d

/-- **The Kretschmann scalar of a solution of Einstein's equations with a massless scalar field** for the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)` (formula (6.3) of the text). `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field. The
first term is `4 (2m/r³)²` with the Hawking mass `m = (r/2) (1 + 4 ∂_u r ∂_v r/Ω²)`; the last one is four times the square of
the Gauss curvature of `-Ω² du dv`. -/
theorem kretschmann_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p) {u v θ χ : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0)
    (h : EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    kretschmann (metric R O) ![u, v, θ, χ] =
      4 * ((1 + 4 * pu R (u, v) * pv R (u, v) / O (u, v)) / R (u, v) ^ 2) ^ 2 +
      64 / (R (u, v) ^ 2 * O (u, v) ^ 2) *
        (pu (pv R) (u, v) ^ 2 + R (u, v) ^ 2 * pu Φ (u, v) ^ 2 * pv Φ (u, v) ^ 2) +
      4 * (2 * (pu (pv O) (u, v) * O (u, v) - pu O (u, v) * pv O (u, v)) / O (u, v) ^ 3) ^ 2 := by
  have o0 := (hO0 _ hp).ne'
  have r0 := (hR0 _ hp).ne'
  have hx : (![u, v, θ, χ] : Fin 4 → ℝ) ∈ dom U := ⟨by simpa using hp, by simpa using hs⟩
  obtain ⟨-, e2, e3, -, -⟩ := (einsteinScalar_iff hU hR hΦ hO hO0 hR0 hp hs).1 h
  unfold kretschmann
  simp only [riemannUp_eq (x := ![u, v, θ, χ]) hU hR hO (fun p h => (hO0 p h).ne') (fun p h => (hR0 p h).ne') hx
    rfl rfl rfl rfl rfl rfl rfl rfl rfl rfl, kretschmann_alg]
  simp only [Matrix.cons_val_zero, Matrix.cons_val_one, e2, e3]
  field_simp
  ring

/-- The Kretschmann scalar is at least `4 (2m/r³)²`, where `2m/r = 1 + 4 ∂_u r ∂_v r/Ω²`. -/
lemma kretschmann_ge (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p) {u v θ χ : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0)
    (h : EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    4 * ((1 + 4 * pu R (u, v) * pv R (u, v) / O (u, v)) / R (u, v) ^ 2) ^ 2 ≤ kretschmann (metric R O) ![u, v, θ, χ] := by
  rw [kretschmann_eq hU hR hΦ hO hO0 hR0 hp hs h, add_assoc]
  exact le_add_of_nonneg_right (by positivity)

end ScalarCollapse.Einstein

namespace ScalarCollapse.CauchyDev

open ScalarCollapse.Einstein

/-- For a development with `Ω²` of class `C²` the Kretschmann scalar of the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` is at least
`4 (2m/r³)²`, at all points off `Σ`, off the centre and off the axis of the coordinates. -/
theorem kretschmann_ge (S : CauchyDev) (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD) {u v θ χ : ℝ}
    (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    4 * (2 * S.m u v / S.r u v ^ 3) ^ 2 ≤ kretschmann S.metric4 ![u, v, θ, χ] := by
  have hp : (u, v) ∈ S.innerD := ⟨h, h0, huv⟩
  have r0 := S.r_pos _ _ h huv
  have key := Einstein.kretschmann_ge (isOpen_inner S) (C1E.contDiffOn_two S.r_C1 S.nu_C1 S.lam_C1)
    (C1E.contDiffOn_two S.φ_C1 S.φu_C1 S.φv_C1) hO (fun p hp => S.Om_pos _ _ hp.1)
    (fun p hp => S.r_pos _ _ hp.1 hp.2.2) hp hs (S.einsteinScalar (χ := χ) hO h h0 huv hs)
  rw [C1E.pu_eq S.r_C1 h h0 huv, C1E.pv_eq S.r_C1 h h0 huv] at key
  refine le_trans (le_of_eq ?_) key
  congr 2
  unfold m
  field_simp

lemma lt_four_sq {C k : ℝ} (h1 : C < k) (h2 : 1 < k) : C < 4 * k ^ 2 := by nlinarith

/-- In type (N), if `Ω²` is `C²` off `Σ` and off the centre, the curvature of the spacetime is unbounded near the point at which
the centre ends: the Kretschmann scalar takes arbitrarily large values there. (In the definition of `NakedSingularity` this is
said of `2m/r³`.) -/
theorem NakedSingularity.kretschmann_unbounded {S : CauchyDev} {us : ℝ} (h : S.NakedSingularity us)
    (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD) (C ε : ℝ) (hε : 0 < ε) :
    ∃ u v, (u, v) ∈ S.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧
      ∀ θ χ : ℝ, Real.sin θ ≠ 0 → C < kretschmann S.metric4 ![u, v, θ, χ] := by
  obtain ⟨u, v, hD, h1, huv, h2, h3⟩ := h.curvature (max C 1) (min ε us) (lt_min hε h.pos)
  have hu : 0 < u := by linarith [min_le_right ε us]
  refine ⟨u, v, hD, by linarith [min_le_left ε us], huv, by linarith [min_le_left ε us], fun θ χ hs => ?_⟩
  have k1 := lt_four_sq (lt_of_le_of_lt (le_max_left C 1) h3) (lt_of_le_of_lt (le_max_right C 1) h3)
  have k2 := CauchyDev.kretschmann_ge (χ := χ) S hO hD (by linarith) huv hs
  generalize kretschmann S.metric4 ![u, v, θ, χ] = k at *
  exact lt_of_lt_of_le k1 k2

end ScalarCollapse.CauchyDev
