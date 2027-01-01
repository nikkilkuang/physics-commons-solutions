import ScalarCollapse.CauchyBasic
import ScalarCollapse.Examples

/-!
# Tests of the definitions in `Cauchy.lean`

* `CauchyDev.minkowski`: flat space, `t = (u+v)/2`, `r = (v-u)/2`, `Ω = 1`.
* `CauchyDev.cosmology`: the spatially flat Robertson–Walker metric with a massless scalar field,
  `a(η)² (-dη² + dρ² + ρ² dS²)` with `a² = η`, `φ = (√3/2) log η`, on `η ≥ 1`; here
  `η = 1 + (u+v)/2`, `ρ = (v-u)/2`. It solves the equations with a nonconstant scalar field, and it
  is complete to the future, but it is not asymptotically flat.
* `asympFlat_of_decay`: the usual fall-off conditions on `r`, `φ` and their derivatives imply
  condition (C).

In the examples here and in `CauchyCheckSlices.lean` that satisfy all hypotheses of the main theorem
the scalar field is zero. Nontrivial complete solutions with asymptotically flat data are known from
the literature (small data, Christodoulou); they are not constructed here.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-! ### Auxiliary lemmas -/

namespace CauchyExamples

/-- A constant function is `C¹` with derivatives `0`. -/
lemma C1E_const (D : Set (ℝ × ℝ)) (c : ℝ) :
    C1E D (fun _ _ => c) (fun _ _ => 0) (fun _ _ => 0) where
  cont := continuousOn_const
  cont_u := continuousOn_const
  cont_v := continuousOn_const
  deriv_u := fun u _ _ _ _ => hasDerivAt_const u c
  deriv_v := fun _ v _ _ _ => hasDerivAt_const v c

lemma E_init (s : ℝ) (hs : 0 ≤ s) : ((-s, s) : ℝ × ℝ) ∈ E :=
  ⟨by show 0 ≤ -s + s; linarith, by show -s ≤ s; linarith⟩

lemma E_diag {v : ℝ} (hv : 0 ≤ v) : ((v, v) : ℝ × ℝ) ∈ E :=
  ⟨by show 0 ≤ v + v; linarith, le_rfl⟩

lemma E_up {u v y : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) (hy : v ≤ y) : ((u, y) : ℝ × ℝ) ∈ E := by
  have h1 : 0 ≤ u + v := h.1
  have h2 : u ≤ v := h.2
  exact ⟨by show 0 ≤ u + y; linarith, by show u ≤ y; linarith⟩

/-! #### The functions `ρ = (v-u)/2`, `η = 1 + (u+v)/2` and `√η` -/

lemma w_u (u v : ℝ) : HasDerivAt (fun x => (v - x) / 2) (-1 / 2) u :=
  ((hasDerivAt_id u).const_sub v).div_const 2

lemma w_v (u v : ℝ) : HasDerivAt (fun y => (y - u) / 2) (1 / 2) v :=
  ((hasDerivAt_id v).sub_const u).div_const 2

lemma eta_u (u v : ℝ) : HasDerivAt (fun x => 1 + (x + v) / 2) (1 / 2) u :=
  (((hasDerivAt_id u).add_const v).div_const 2).const_add 1

lemma eta_v (u v : ℝ) : HasDerivAt (fun y => 1 + (u + y) / 2) (1 / 2) v :=
  (((hasDerivAt_id v).const_add u).div_const 2).const_add 1

lemma eta_ge {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) : 1 ≤ 1 + (u + v) / 2 := by
  have h1 : 0 ≤ u + v := h.1
  linarith

lemma eta_pos {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) : 0 < 1 + (u + v) / 2 := by
  linarith [eta_ge h]

lemma rt_pos {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) : 0 < √(1 + (u + v) / 2) :=
  Real.sqrt_pos.2 (eta_pos h)

lemma eta_eq {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) :
    1 + (u + v) / 2 = √(1 + (u + v) / 2) ^ 2 :=
  (Real.sq_sqrt (eta_pos h).le).symm

lemma rt_u {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) :
    HasDerivAt (fun x => √(1 + (x + v) / 2)) (1 / (4 * √(1 + (u + v) / 2))) u := by
  refine ((eta_u u v).sqrt (eta_pos h).ne').congr_deriv ?_
  have := (rt_pos h).ne'
  field_simp
  norm_num

lemma rt_v {u v : ℝ} (h : ((u, v) : ℝ × ℝ) ∈ E) :
    HasDerivAt (fun y => √(1 + (u + y) / 2)) (1 / (4 * √(1 + (u + v) / 2))) v := by
  refine ((eta_v u v).sqrt (eta_pos h).ne').congr_deriv ?_
  have := (rt_pos h).ne'
  field_simp
  norm_num

/-! #### Continuity on `E` -/

lemma w_cont : ContinuousOn (fun p : ℝ × ℝ => (p.2 - p.1) / 2) E := by fun_prop

lemma eta_cont : ContinuousOn (fun p : ℝ × ℝ => 1 + (p.1 + p.2) / 2) E := by fun_prop

lemma rt_cont : ContinuousOn (fun p : ℝ × ℝ => √(1 + (p.1 + p.2) / 2)) E := eta_cont.sqrt

/-- Division by `k √η`. -/
lemma div_rt_cont {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F E) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => F p / (k * √(1 + (p.1 + p.2) / 2))) E :=
  hF.div (continuousOn_const.mul rt_cont)
    (fun p hp => mul_ne_zero hk (rt_pos (u := p.1) (v := p.2) hp).ne')

/-- Division by `k η √η`. -/
lemma div_eta_rt_cont {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F E) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => F p /
      (k * ((1 + (p.1 + p.2) / 2) * √(1 + (p.1 + p.2) / 2)))) E :=
  hF.div (continuousOn_const.mul (eta_cont.mul rt_cont))
    (fun p hp => mul_ne_zero hk (mul_ne_zero (eta_pos (u := p.1) (v := p.2) hp).ne'
      (rt_pos (u := p.1) (v := p.2) hp).ne'))

/-- Division by `k η^n`. -/
lemma div_eta_pow_cont (c : ℝ) {k : ℝ} (hk : k ≠ 0) (n : ℕ) :
    ContinuousOn (fun p : ℝ × ℝ => c / (k * (1 + (p.1 + p.2) / 2) ^ n)) E :=
  continuousOn_const.div (continuousOn_const.mul (eta_cont.pow n))
    (fun p hp => mul_ne_zero hk (pow_ne_zero n (eta_pos (u := p.1) (v := p.2) hp).ne'))

lemma div_eta_cont (c : ℝ) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => c / (k * (1 + (p.1 + p.2) / 2))) E :=
  continuousOn_const.div (continuousOn_const.mul eta_cont)
    (fun p hp => mul_ne_zero hk (eta_pos (u := p.1) (v := p.2) hp).ne')

/-! #### The fields of the expanding universe -/

lemma cosm_r : C1E E (fun u v => (v - u) / 2 * √(1 + (u + v) / 2))
    (fun u v => -(√(1 + (u + v) / 2) / 2) + (v - u) / 2 / (4 * √(1 + (u + v) / 2)))
    (fun u v => √(1 + (u + v) / 2) / 2 + (v - u) / 2 / (4 * √(1 + (u + v) / 2))) where
  cont := w_cont.mul rt_cont
  cont_u := (rt_cont.div_const 2).neg.add (div_rt_cont w_cont four_ne_zero)
  cont_v := (rt_cont.div_const 2).add (div_rt_cont w_cont four_ne_zero)
  deriv_u := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine ((w_u u v).mul (rt_u h)).congr_deriv ?_
    generalize √(1 + (u + v) / 2) = x at hx ⊢
    field_simp
  deriv_v := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine ((w_v u v).mul (rt_v h)).congr_deriv ?_
    generalize √(1 + (u + v) / 2) = x at hx ⊢
    field_simp

lemma cosm_lam : C1E E
    (fun u v => √(1 + (u + v) / 2) / 2 + (v - u) / 2 / (4 * √(1 + (u + v) / 2)))
    (fun u v => -((v - u) / 2) / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2))))
    (fun u v => 1 / (4 * √(1 + (u + v) / 2)) -
      (v - u) / 2 / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2)))) where
  cont := cosm_r.cont_v
  cont_u := div_eta_rt_cont w_cont.neg (OfNat.ofNat_ne_zero 16)
  cont_v := (div_rt_cont continuousOn_const four_ne_zero).sub
    (div_eta_rt_cont w_cont (OfNat.ofNat_ne_zero 16))
  deriv_u := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine (((rt_u h).div_const 2).add ((w_u u v).div ((rt_u h).const_mul 4)
      (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
    have e := eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    field_simp
    ring
  deriv_v := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine (((rt_v h).div_const 2).add ((w_v u v).div ((rt_v h).const_mul 4)
      (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
    have e := eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    field_simp
    ring

lemma cosm_nu : C1E E
    (fun u v => -(√(1 + (u + v) / 2) / 2) + (v - u) / 2 / (4 * √(1 + (u + v) / 2)))
    (fun u v => -(1 / (4 * √(1 + (u + v) / 2))) -
      (v - u) / 2 / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2))))
    (fun u v => -((v - u) / 2) / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2)))) where
  cont := cosm_r.cont_u
  cont_u := (div_rt_cont continuousOn_const four_ne_zero).neg.sub
    (div_eta_rt_cont w_cont (OfNat.ofNat_ne_zero 16))
  cont_v := div_eta_rt_cont w_cont.neg (OfNat.ofNat_ne_zero 16)
  deriv_u := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine (((rt_u h).div_const 2).neg.add ((w_u u v).div ((rt_u h).const_mul 4)
      (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
    have e := eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    field_simp
    ring
  deriv_v := fun u v h _ _ => by
    have hx := (rt_pos h).ne'
    refine (((rt_v h).div_const 2).neg.add ((w_v u v).div ((rt_v h).const_mul 4)
      (mul_ne_zero four_ne_zero hx))).congr_deriv ?_
    have e := eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    field_simp
    ring

lemma cosm_φ : C1E E (fun u v => √3 / 2 * Real.log (1 + (u + v) / 2))
    (fun u v => √3 / (4 * (1 + (u + v) / 2))) (fun u v => √3 / (4 * (1 + (u + v) / 2))) where
  cont := continuousOn_const.mul
    (eta_cont.log (fun p hp => (eta_pos (u := p.1) (v := p.2) hp).ne'))
  cont_u := div_eta_cont _ four_ne_zero
  cont_v := div_eta_cont _ four_ne_zero
  deriv_u := fun u v h _ _ => by
    have hx := (eta_pos h).ne'
    refine (((eta_u u v).log hx).const_mul (√3 / 2)).congr_deriv ?_
    generalize 1 + (u + v) / 2 = x at hx ⊢
    field_simp
    norm_num
  deriv_v := fun u v h _ _ => by
    have hx := (eta_pos h).ne'
    refine (((eta_v u v).log hx).const_mul (√3 / 2)).congr_deriv ?_
    generalize 1 + (u + v) / 2 = x at hx ⊢
    field_simp
    norm_num

lemma cosm_φ' : C1E E (fun u v => √3 / (4 * (1 + (u + v) / 2)))
    (fun u v => -(√3 / (8 * (1 + (u + v) / 2) ^ 2)))
    (fun u v => -(√3 / (8 * (1 + (u + v) / 2) ^ 2))) where
  cont := div_eta_cont _ four_ne_zero
  cont_u := (div_eta_pow_cont _ (OfNat.ofNat_ne_zero 8) 2).neg
  cont_v := (div_eta_pow_cont _ (OfNat.ofNat_ne_zero 8) 2).neg
  deriv_u := fun u v h _ _ => by
    have hx := (eta_pos h).ne'
    refine ((hasDerivAt_const u (√3)).div ((eta_u u v).const_mul 4)
      (mul_ne_zero four_ne_zero hx)).congr_deriv ?_
    generalize 1 + (u + v) / 2 = x at hx ⊢
    field_simp
    ring
  deriv_v := fun u v h _ _ => by
    have hx := (eta_pos h).ne'
    refine ((hasDerivAt_const v (√3)).div ((eta_v u v).const_mul 4)
      (mul_ne_zero four_ne_zero hx)).congr_deriv ?_
    generalize 1 + (u + v) / 2 = x at hx ⊢
    field_simp
    ring

lemma cosm_Om : C1E E (fun u v => 1 + (u + v) / 2) (fun _ _ => 1 / 2) (fun _ _ => 1 / 2) where
  cont := eta_cont
  cont_u := continuousOn_const
  cont_v := continuousOn_const
  deriv_u := fun u v _ _ _ => eta_u u v
  deriv_v := fun u v _ _ _ => eta_v u v

/-! #### The field equations as identities in `x = √η` and `w = ρ` -/

lemma alg_uv {x w : ℝ} (hx : x ≠ 0) :
    w * x * (-w / (16 * (x ^ 2 * x))) + (x / 2 + w / (4 * x)) * (-(x / 2) + w / (4 * x)) =
      -x ^ 2 / 4 := by
  field_simp
  ring

lemma alg_uu {x w : ℝ} (hx : x ≠ 0) :
    (-(1 / (4 * x)) - w / (16 * (x ^ 2 * x))) * x ^ 2 - (-(x / 2) + w / (4 * x)) * (1 / 2) =
      -(w * x * (√3 / (4 * x ^ 2)) ^ 2 * x ^ 2) := by
  rw [div_pow, Real.sq_sqrt (by norm_num)]
  field_simp
  ring

lemma alg_vv {x w : ℝ} (hx : x ≠ 0) :
    (1 / (4 * x) - w / (16 * (x ^ 2 * x))) * x ^ 2 - (x / 2 + w / (4 * x)) * (1 / 2) =
      -(w * x * (√3 / (4 * x ^ 2)) ^ 2 * x ^ 2) := by
  rw [div_pow, Real.sq_sqrt (by norm_num)]
  field_simp
  ring

lemma alg_φ {x w : ℝ} (hx : x ≠ 0) :
    w * x * (-(√3 / (8 * (x ^ 2) ^ 2))) + (x / 2 + w / (4 * x)) * (√3 / (4 * x ^ 2)) +
      (-(x / 2) + w / (4 * x)) * (√3 / (4 * x ^ 2)) = 0 := by
  field_simp
  ring

/-! #### Estimates for `asympFlat_of_decay` at one point of `Σ` -/

/-- A bound for `|a * b|` from bounds for the factors with weights. -/
lemma abs_mul_le' {a b A B : ℝ} (ha : |a| ≤ A) (hb : |b| ≤ B) : |a * b| ≤ A * B := by
  rw [abs_mul]
  exact mul_le_mul ha hb (abs_nonneg _) ((abs_nonneg _).trans ha)

lemma abs_inv_le {x K : ℝ} (hK : 0 < K) (hx : 1 / K ≤ x) : |1 / x| ≤ K := by
  have h1 : 0 < 1 / K := by positivity
  have h2 : 0 < x := h1.trans_le hx
  rw [abs_of_pos (by positivity), div_le_iff₀ h2]
  rw [div_le_iff₀ hK] at hx
  linarith

/-- `p |φ + r ψ / l| ≤ K + C K²`. -/
lemma bound_al {p s r φ ψ l C K : ℝ} (hK : 0 < K) (hp : 0 ≤ p) (hs : 0 ≤ s) (hr0 : 0 ≤ r)
    (hr : r ≤ C * s) (hl : |1 / l| ≤ K) (hφ : p * |φ| ≤ K) (hψ : s * p * |ψ| ≤ K) (hC : 0 ≤ C) :
    p * |φ + r * ψ / l| ≤ K + C * K ^ 2 := by
  have h1 : |φ + r * ψ / l| ≤ |φ| + r * |ψ| * |1 / l| := by
    refine (abs_add_le _ _).trans ?_
    have : r * ψ / l = r * ψ * (1 / l) := by ring
    rw [this, abs_mul, abs_mul, abs_of_nonneg hr0]
  have h2 : r * |ψ| * |1 / l| ≤ C * s * |ψ| * K :=
    mul_le_mul (mul_le_mul_of_nonneg_right hr (abs_nonneg _)) hl (abs_nonneg _) (by positivity)
  calc p * |φ + r * ψ / l| ≤ p * (|φ| + C * s * |ψ| * K) :=
        mul_le_mul_of_nonneg_left (h1.trans (by linarith)) hp
    _ = p * |φ| + C * K * (s * p * |ψ|) := by ring
    _ ≤ K + C * K * K := add_le_add hφ (mul_le_mul_of_nonneg_left hψ (by positivity))
    _ = K + C * K ^ 2 := by ring

/-- `s p |∂_s α| ≤ 2K + C K² + C K⁴ + 2 K⁵`; here `ψ = ∂_v φ`, `ψ' = ∂_v² φ`, `l = ∂_v r`,
`n = ∂_u r`, `l' = ∂_v² r`. -/
lemma bound_deriv {p s r ψ ψ' l n l' C K : ℝ} (hK : 1 ≤ K) (hp : 0 ≤ p) (hs : 0 ≤ s)
    (hr0 : 0 ≤ r) (hr : r ≤ C * s) (hC : 0 ≤ C) (hl : |1 / l| ≤ K) (hl2 : |l| ≤ K) (hn : |n| ≤ K)
    (hl' : s * |l'| ≤ K) (hψ : s * p * |ψ| ≤ K) (hψ' : s ^ 2 * p * |ψ'| ≤ K) :
    p * s * |2 * ψ + r * ψ' / l - r * ψ * l' / l ^ 2 - ψ * (1 / 4 + l * n) / l ^ 2| ≤
      2 * K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5 := by
  have hK0 : 0 ≤ K := by linarith
  have hps : 0 ≤ p * s := mul_nonneg hp hs
  have hl22 : |1 / l| ^ 2 ≤ K ^ 2 := pow_le_pow_left₀ (abs_nonneg _) hl 2
  -- the four terms
  have t1 : p * s * |2 * ψ| ≤ 2 * K := by
    rw [abs_mul, abs_two]
    linarith
  have t2 : p * s * |r * ψ' / l| ≤ C * K ^ 2 := by
    have e : |r * ψ' / l| = r * |ψ'| * |1 / l| := by
      rw [show r * ψ' / l = r * ψ' * (1 / l) by ring, abs_mul, abs_mul, abs_of_nonneg hr0]
    calc p * s * |r * ψ' / l| = p * s * (r * |ψ'| * |1 / l|) := by rw [e]
      _ ≤ p * s * (C * s * |ψ'| * K) := mul_le_mul_of_nonneg_left
          (mul_le_mul (mul_le_mul_of_nonneg_right hr (abs_nonneg _)) hl (abs_nonneg _)
            (by positivity)) hps
      _ = C * K * (s ^ 2 * p * |ψ'|) := by ring
      _ ≤ C * K * K := mul_le_mul_of_nonneg_left hψ' (by positivity)
      _ = C * K ^ 2 := by ring
  have t3 : p * s * |r * ψ * l' / l ^ 2| ≤ C * K ^ 4 := by
    have e : |r * ψ * l' / l ^ 2| = r * (|ψ| * |l'|) * |1 / l| ^ 2 := by
      rw [show r * ψ * l' / l ^ 2 = r * (ψ * l') * (1 / l) ^ 2 by ring, abs_mul, abs_mul, abs_mul,
        abs_pow, abs_of_nonneg hr0]
    calc p * s * |r * ψ * l' / l ^ 2| = p * s * (r * (|ψ| * |l'|) * |1 / l| ^ 2) := by rw [e]
      _ ≤ p * s * (C * s * (|ψ| * |l'|) * K ^ 2) := mul_le_mul_of_nonneg_left
          (mul_le_mul (mul_le_mul_of_nonneg_right hr (by positivity)) hl22 (by positivity)
            (by positivity)) hps
      _ = C * K ^ 2 * ((s * p * |ψ|) * (s * |l'|)) := by ring
      _ ≤ C * K ^ 2 * (K * K) := mul_le_mul_of_nonneg_left
          (mul_le_mul hψ hl' (by positivity) hK0) (by positivity)
      _ = C * K ^ 4 := by ring
  have t4 : p * s * |ψ * (1 / 4 + l * n) / l ^ 2| ≤ 2 * K ^ 5 := by
    have e : |ψ * (1 / 4 + l * n) / l ^ 2| = |ψ| * |1 / 4 + l * n| * |1 / l| ^ 2 := by
      rw [show ψ * (1 / 4 + l * n) / l ^ 2 = ψ * (1 / 4 + l * n) * (1 / l) ^ 2 by ring, abs_mul,
        abs_mul, abs_pow]
    have h1 : |1 / 4 + l * n| ≤ 2 * K ^ 2 := by
      have h2 : |l * n| ≤ K * K := abs_mul_le' hl2 hn
      have h3 : |(1 : ℝ) / 4| = 1 / 4 := abs_of_pos (by norm_num)
      have h4 : 1 ≤ K * K := one_le_mul_of_one_le_of_one_le hK hK
      have h5 := abs_add_le (1 / 4) (l * n)
      rw [h3] at h5
      rw [pow_two]
      linarith
    calc p * s * |ψ * (1 / 4 + l * n) / l ^ 2|
        = (s * p * |ψ|) * (|1 / 4 + l * n| * |1 / l| ^ 2) := by rw [e]; ring
      _ ≤ K * (2 * K ^ 2 * K ^ 2) := mul_le_mul hψ
          (mul_le_mul h1 hl22 (by positivity) (by positivity)) (by positivity) hK0
      _ = 2 * K ^ 5 := by ring
  have h5 : |2 * ψ + r * ψ' / l - r * ψ * l' / l ^ 2 - ψ * (1 / 4 + l * n) / l ^ 2| ≤
      |2 * ψ| + |r * ψ' / l| + |r * ψ * l' / l ^ 2| + |ψ * (1 / 4 + l * n) / l ^ 2| :=
    (abs_sub _ _).trans (add_le_add_left ((abs_sub _ _).trans
      (add_le_add_left (abs_add_le _ _) _)) _)
  calc _ ≤ p * s * (|2 * ψ| + |r * ψ' / l| + |r * ψ * l' / l ^ 2| +
        |ψ * (1 / 4 + l * n) / l ^ 2|) := mul_le_mul_of_nonneg_left h5 hps
    _ = p * s * |2 * ψ| + p * s * |r * ψ' / l| + p * s * |r * ψ * l' / l ^ 2| +
        p * s * |ψ * (1 / 4 + l * n) / l ^ 2| := by ring
    _ ≤ _ := by linarith

end CauchyExamples

namespace CauchyDev

/-- Flat space. -/
def minkowski : CauchyDev where
  D := E
  D_sub := le_rfl
  D_init := CauchyExamples.E_init
  D_past := fun _ _ _ _ _ h _ _ => h
  D_open := fun _ _ => self_mem_nhdsWithin
  r := fun u v => (v - u) / 2
  φ := fun _ _ => 0
  Om := fun _ _ => 1
  lam := fun _ _ => 1 / 2
  nu := fun _ _ => -1 / 2
  ruv := fun _ _ => 0
  lamv := fun _ _ => 0
  nuu := fun _ _ => 0
  φu := fun _ _ => 0
  φv := fun _ _ => 0
  φuu := fun _ _ => 0
  φuv := fun _ _ => 0
  φvv := fun _ _ => 0
  Omu := fun _ _ => 0
  Omv := fun _ _ => 0
  r_C1 :=
    { cont := by fun_prop
      cont_u := continuousOn_const
      cont_v := continuousOn_const
      deriv_u := fun u v _ _ _ => CauchyExamples.w_u u v
      deriv_v := fun u v _ _ _ => CauchyExamples.w_v u v }
  lam_C1 := CauchyExamples.C1E_const _ _
  nu_C1 := CauchyExamples.C1E_const _ _
  φ_C1 := CauchyExamples.C1E_const _ _
  φu_C1 := CauchyExamples.C1E_const _ _
  φv_C1 := CauchyExamples.C1E_const _ _
  Om_C1 := CauchyExamples.C1E_const _ _
  Om_pos := fun _ _ _ => one_pos
  Om_init := fun _ _ => rfl
  r_centre := fun u _ => by ring
  r_pos := fun u v _ h => by linarith
  eq_uv := fun _ _ _ => by norm_num
  eq_uu := fun _ _ _ => by norm_num
  eq_vv := fun _ _ _ => by norm_num
  eq_φ := fun _ _ _ => by norm_num

/-- The hypotheses of the main theorem hold for flat space. -/
theorem minkowski_hyp : minkowski.OutgoingComplete ∧ minkowski.IngoingComplete ∧
    ∀ ω : ℝ, minkowski.AsympFlat ω := by
  refine ⟨?_, ?_, ?_⟩
  · intro u v0 h C
    have hC := le_abs_self C
    have hC0 := abs_nonneg C
    refine ⟨v0 + (|C| + 1), by linarith, CauchyExamples.E_up h (by linarith), ?_⟩
    change C < ∫ _ in v0..(v0 + (|C| + 1)), (1 : ℝ)
    rw [intervalIntegral.integral_const, smul_eq_mul]
    linarith
  · intro v hv h
    exact absurd (CauchyExamples.E_diag hv) h
  · intro ω
    have hal : ∀ u v, minkowski.al u v = 0 := fun u v => by simp [al, minkowski]
    have hbe : ∀ u v, minkowski.be u v = 0 := fun u v => by simp [be, minkowski]
    have hφ : ∀ u v, minkowski.φ u v = 0 := fun _ _ => rfl
    have hl : ∀ u v, minkowski.lam u v = 1 / 2 := fun _ _ => rfl
    have hn : ∀ u v, minkowski.nu u v = -1 / 2 := fun _ _ => rfl
    refine ⟨2, 1, by norm_num, le_rfl, fun s _ => ?_⟩
    simp only [hal, hbe, hφ, hl, hn, deriv_const, abs_zero, mul_zero]
    norm_num

/-- An expanding universe with a massless scalar field; `η = 1 + (u+v)/2`, `ρ = (v-u)/2`. -/
def cosmology : CauchyDev where
  D := E
  D_sub := le_rfl
  D_init := CauchyExamples.E_init
  D_past := fun _ _ _ _ _ h _ _ => h
  D_open := fun _ _ => self_mem_nhdsWithin
  r := fun u v => (v - u) / 2 * √(1 + (u + v) / 2)
  φ := fun u v => √3 / 2 * Real.log (1 + (u + v) / 2)
  Om := fun u v => 1 + (u + v) / 2
  lam := fun u v => √(1 + (u + v) / 2) / 2 + (v - u) / 2 / (4 * √(1 + (u + v) / 2))
  nu := fun u v => -(√(1 + (u + v) / 2) / 2) + (v - u) / 2 / (4 * √(1 + (u + v) / 2))
  ruv := fun u v => -((v - u) / 2) / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2)))
  lamv := fun u v => 1 / (4 * √(1 + (u + v) / 2)) -
    (v - u) / 2 / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2)))
  nuu := fun u v => -(1 / (4 * √(1 + (u + v) / 2))) -
    (v - u) / 2 / (16 * ((1 + (u + v) / 2) * √(1 + (u + v) / 2)))
  φu := fun u v => √3 / (4 * (1 + (u + v) / 2))
  φv := fun u v => √3 / (4 * (1 + (u + v) / 2))
  φuu := fun u v => -(√3 / (8 * (1 + (u + v) / 2) ^ 2))
  φuv := fun u v => -(√3 / (8 * (1 + (u + v) / 2) ^ 2))
  φvv := fun u v => -(√3 / (8 * (1 + (u + v) / 2) ^ 2))
  Omu := fun _ _ => 1 / 2
  Omv := fun _ _ => 1 / 2
  r_C1 := CauchyExamples.cosm_r
  lam_C1 := CauchyExamples.cosm_lam
  nu_C1 := CauchyExamples.cosm_nu
  φ_C1 := CauchyExamples.cosm_φ
  φu_C1 := CauchyExamples.cosm_φ'
  φv_C1 := CauchyExamples.cosm_φ'
  Om_C1 := CauchyExamples.cosm_Om
  Om_pos := fun _ _ h => CauchyExamples.eta_pos h
  Om_init := fun s _ => by ring
  r_centre := fun u _ => by ring
  r_pos := fun u v h huv => mul_pos (by linarith) (CauchyExamples.rt_pos h)
  eq_uv := fun u v h => by
    have hx := (CauchyExamples.rt_pos h).ne'
    have e := CauchyExamples.eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    exact CauchyExamples.alg_uv hx
  eq_uu := fun u v h => by
    have hx := (CauchyExamples.rt_pos h).ne'
    have e := CauchyExamples.eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    exact CauchyExamples.alg_uu hx
  eq_vv := fun u v h => by
    have hx := (CauchyExamples.rt_pos h).ne'
    have e := CauchyExamples.eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    exact CauchyExamples.alg_vv hx
  eq_φ := fun u v h => by
    have hx := (CauchyExamples.rt_pos h).ne'
    have e := CauchyExamples.eta_eq h
    generalize √(1 + (u + v) / 2) = x at hx e ⊢
    rw [e]
    exact CauchyExamples.alg_φ hx

/-- The expanding universe is complete, its scalar field is not constant, and it is not
asymptotically flat. -/
theorem cosmology_facts : cosmology.OutgoingComplete ∧ cosmology.IngoingComplete ∧
    cosmology.φ 0 0 ≠ cosmology.φ 0 2 ∧ ∀ ω : ℝ, ¬ cosmology.AsympFlat ω := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro u v0 h C
    have h' : ((u, v0) : ℝ × ℝ) ∈ E := h
    have hC := le_abs_self C
    have hC0 := abs_nonneg C
    have hle : v0 ≤ v0 + (|C| + 1) := by linarith
    refine ⟨v0 + (|C| + 1), hle, CauchyExamples.E_up h' hle, ?_⟩
    change C < ∫ y in v0..(v0 + (|C| + 1)), (1 + (u + y) / 2)
    have h1 : ∫ _ in v0..(v0 + (|C| + 1)), (1 : ℝ) ≤
        ∫ y in v0..(v0 + (|C| + 1)), (1 + (u + y) / 2) :=
      intervalIntegral.integral_mono_on hle intervalIntegrable_const
        (Continuous.intervalIntegrable (by fun_prop) _ _)
        (fun y hy => CauchyExamples.eta_ge (CauchyExamples.E_up h' hy.1))
    rw [intervalIntegral.integral_const, smul_eq_mul] at h1
    linarith
  · intro v hv h
    exact absurd (CauchyExamples.E_diag hv) h
  · have h1 : cosmology.φ 0 0 = 0 := by
      change √3 / 2 * Real.log (1 + (0 + 0) / 2) = 0
      norm_num
    have h2 : cosmology.φ 0 2 = √3 / 2 * Real.log 2 := by
      change √3 / 2 * Real.log (1 + (0 + 2) / 2) = _
      norm_num
    rw [h1, h2]
    exact (mul_pos (by positivity) (Real.log_pos (by norm_num))).ne
  · rintro ω ⟨K, s0, hK, hs0, h⟩
    have hs : s0 ≤ max s0 (4 * K) := le_max_left _ _
    have hs' : 4 * K ≤ max s0 (4 * K) := le_max_right _ _
    have h1 := (h _ hs).2.1
    have h2 : ∀ s, cosmology.lam (-s) s = 1 / 2 + s / 4 := by
      intro s
      change √(1 + (-s + s) / 2) / 2 + (s - -s) / 2 / (4 * √(1 + (-s + s) / 2)) = _
      have h3 : √(1 + (-s + s) / 2) = 1 := by
        rw [neg_add_cancel, zero_div, add_zero, Real.sqrt_one]
      rw [h3]
      ring
    rw [h2] at h1
    linarith

/-- The derivative along `Σ` of a function that is `C¹` on the domain up to the boundary. -/
theorem along (S : CauchyDev) {F Fu Fv : ℝ → ℝ → ℝ} (hF : C1E S.D F Fu Fv) {s : ℝ} (hs : 0 < s) :
    HasDerivAt (fun t => F (-t) t) (Fv (-s) s - Fu (-s) s) s := by
  have hsD : ((-s, s) : ℝ × ℝ) ∈ S.D := S.D_init s hs.le
  rw [hasDerivAt_iff_isLittleO, Asymptotics.isLittleO_iff]
  intro ε hε
  -- a neighbourhood in `E` that is contained in `S.D`, and on which `Fu`, `Fv` are close to their
  -- values at `(-s, s)`
  obtain ⟨δ0, hδ0, h0⟩ := Metric.mem_nhdsWithin_iff.1 (S.D_open _ hsD)
  obtain ⟨δ1, hδ1, h1⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_u _ hsD) (ε / 2) (by linarith)
  obtain ⟨δ2, hδ2, h2⟩ := Metric.tendsto_nhdsWithin_nhds.1 (hF.cont_v _ hsD) (ε / 2) (by linarith)
  obtain ⟨δ, hδ⟩ : ∃ δ, δ = min (min δ1 δ2) (min δ0 s) := ⟨_, rfl⟩
  have hδp : 0 < δ := by rw [hδ]; exact lt_min (lt_min hδ1 hδ2) (lt_min hδ0 hs)
  have hd1 : δ ≤ δ1 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_left _ _)
  have hd2 : δ ≤ δ2 := by rw [hδ]; exact (min_le_left _ _).trans (min_le_right _ _)
  have hd0 : δ ≤ δ0 := by rw [hδ]; exact (min_le_right _ _).trans (min_le_left _ _)
  have hd3 : δ ≤ s := by rw [hδ]; exact (min_le_right _ _).trans (min_le_right _ _)
  have hdist : ∀ x y, |x - -s| < δ → |y - s| < δ → dist ((x, y) : ℝ × ℝ) (-s, s) < δ := by
    intro x y hx hy
    rw [Prod.dist_eq]
    exact max_lt (by rwa [Real.dist_eq]) (by rwa [Real.dist_eq])
  have hmem : ∀ x y, 0 ≤ x + y → x ≤ y → dist ((x, y) : ℝ × ℝ) (-s, s) < δ → (x, y) ∈ S.D :=
    fun x y hx hy hd => h0 ⟨Metric.mem_ball.2 (hd.trans_le hd0), hx, hy⟩
  -- a step in `v` at `u = -p`, and a step in `u` at `v = q`
  have key : ∀ p q, p ≤ q → |p - s| < δ → |q - s| < δ →
      |F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p)| ≤ ε * (q - p) := by
    intro p q hpq hpδ hqδ
    have hpp := abs_lt.1 hpδ
    have hqq := abs_lt.1 hqδ
    have hp : 0 < p := by linarith
    have d1 : ∀ y, p ≤ y → y ≤ q → dist ((-p, y) : ℝ × ℝ) (-s, s) < δ := fun y hy hy' =>
      hdist _ _ (by rw [abs_lt]; constructor <;> linarith) (by rw [abs_lt]; constructor <;> linarith)
    have d2 : ∀ x, -q ≤ x → x ≤ -p → dist ((x, q) : ℝ × ℝ) (-s, s) < δ := fun x hx hx' =>
      hdist _ _ (by rw [abs_lt]; constructor <;> linarith) (by rw [abs_lt]; constructor <;> linarith)
    have m1 : ∀ y, p ≤ y → y ≤ q → ((-p, y) : ℝ × ℝ) ∈ S.D := fun y hy hy' =>
      hmem _ _ (by linarith) (by linarith) (d1 y hy hy')
    have m2 : ∀ x, -q ≤ x → x ≤ -p → ((x, q) : ℝ × ℝ) ∈ S.D := fun x hx hx' =>
      hmem _ _ (by linarith) (by linarith) (d2 x hx hx')
    have c1 : ContinuousOn (fun y => F (-p) y) (Icc p q) :=
      hF.cont.comp (f := fun y : ℝ => ((-p, y) : ℝ × ℝ))
        (continuous_const.prodMk continuous_id).continuousOn (fun y hy => m1 y hy.1 hy.2)
    have c2 : ContinuousOn (fun x => F x q) (Icc (-q) (-p)) :=
      hF.cont.comp (f := fun x : ℝ => ((x, q) : ℝ × ℝ))
        (continuous_id.prodMk continuous_const).continuousOn (fun x hx => m2 x hx.1 hx.2)
    have e1 : |F (-p) q - F (-p) p - Fv (-s) s * (q - p)| ≤ ε / 2 * (q - p) := by
      refine step_bound hpq c1 (fun y hy => hF.deriv_v (-p) y (m1 y hy.1.le hy.2.le)
        (by linarith [hy.1]) (by linarith [hy.1])) (fun y hy => ?_)
      have h3 := h2 (x := (-p, y)) (m1 y hy.1.le hy.2.le) ((d1 y hy.1.le hy.2.le).trans_le hd2)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e2 : |F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)| ≤ ε / 2 * (-p - -q) := by
      refine step_bound (F := fun x => F x q) (F' := fun x => Fu x q) (by linarith) c2
        (fun x hx => hF.deriv_u x q (m2 x hx.1.le hx.2.le) (by linarith [hx.1])
        (by linarith [hx.2])) (fun x hx => ?_)
      have h3 := h1 (x := (x, q)) (m2 x hx.1.le hx.2.le) ((d2 x hx.1.le hx.2.le).trans_le hd1)
      rw [Real.dist_eq] at h3
      exact h3.le
    have e3 : F (-q) q - F (-p) p - (Fv (-s) s - Fu (-s) s) * (q - p) =
        (F (-p) q - F (-p) p - Fv (-s) s * (q - p)) -
        (F (-p) q - F (-q) q - Fu (-s) s * (-p - -q)) := by ring
    rw [e3]
    refine (abs_sub _ _).trans ?_
    linarith
  filter_upwards [Metric.ball_mem_nhds s hδp] with t ht
  rw [Metric.mem_ball, Real.dist_eq] at ht
  have hss : |s - s| < δ := by rw [sub_self, abs_zero]; exact hδp
  simp only [Real.norm_eq_abs, smul_eq_mul]
  rcases le_total s t with h | h
  · have := key s t h hss ht
    rw [abs_of_nonneg (by linarith : 0 ≤ t - s)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        F (-t) t - F (-s) s - (Fv (-s) s - Fu (-s) s) * (t - s) := by ring
    rw [e]
    exact this
  · have := key t s h ht hss
    rw [abs_of_nonpos (by linarith : t - s ≤ 0)]
    have e : F (-t) t - F (-s) s - (t - s) * (Fv (-s) s - Fu (-s) s) =
        -(F (-s) s - F (-t) t - (Fv (-s) s - Fu (-s) s) * (s - t)) := by ring
    rw [e, abs_neg]
    have e' : ε * -(t - s) = ε * (s - t) := by ring
    rw [e']
    exact this

/-- The derivative of `α` along `Σ`. -/
private lemma al_along (S : CauchyDev) {s : ℝ} (hs : 0 < s) (hl : S.lam (-s) s ≠ 0) :
    HasDerivAt (fun t => S.al (-t) t) (S.al_v (-s) s - S.al_u (-s) s) s := by
  refine ((S.along S.φ_C1 hs).add (((S.along S.r_C1 hs).mul (S.along S.φv_C1 hs)).div
    (S.along S.lam_C1 hs) hl)).congr_deriv ?_
  simp only [Pi.mul_apply]
  unfold al_v al_u
  field_simp
  ring

/-- Along `Σ` the area radius grows at most linearly. -/
private lemma r_le_linear (S : CauchyDev) {K s0 : ℝ} (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (h : ∀ s, s0 ≤ s → S.lam (-s) s ≤ K ∧ -S.nu (-s) s ≤ K) :
    ∃ C, 0 ≤ C ∧ ∀ s, s0 ≤ s → S.r (-s) s ≤ C * s := by
  refine ⟨|S.r (-s0) s0| + 2 * K, by positivity, fun s hs => ?_⟩
  have hd : ∀ t, s0 ≤ t → HasDerivAt (fun t => S.r (-t) t - 2 * K * t)
      (S.lam (-t) t - S.nu (-t) t - 2 * K) t := fun t ht =>
    ((S.along S.r_C1 (by linarith)).sub ((hasDerivAt_id t).const_mul (2 * K))).congr_deriv
      (by ring)
  have h1 := le_of_deriv_nonpos (F := fun t => S.r (-t) t - 2 * K * t)
    (F' := fun t => S.lam (-t) t - S.nu (-t) t - 2 * K) hs
    (fun t ht => (hd t ht.1).continuousAt.continuousWithinAt) (fun t ht => hd t ht.1.le)
    (fun t ht => by linarith [(h t ht.1.le).1, (h t ht.1.le).2])
  have h2 : S.r (-s0) s0 ≤ |S.r (-s0) s0| := le_abs_self _
  have h3 : |S.r (-s0) s0| * 1 ≤ |S.r (-s0) s0| * s :=
    mul_le_mul_of_nonneg_left (by linarith) (abs_nonneg _)
  have h4 : 0 ≤ K * s0 := by positivity
  have h1' : S.r (-s) s - 2 * K * s ≤ S.r (-s0) s0 - 2 * K * s0 := h1
  linarith

/-- The usual fall-off conditions at the points of `Σ` with proper distance `s ≥ s₀` from the
centre imply condition (C): `φ = O(s^{-ω})`, `∂_u φ, ∂_v φ = O(s^{-1-ω})`, `∂_v² φ = O(s^{-2-ω})`,
`∂_v² r = O(1/s)`, and `∂_v r`, `-∂_u r` bounded above and below by positive constants. -/
theorem asympFlat_of_decay (S : CauchyDev) {ω K s0 : ℝ} (hω : 0 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (h : ∀ s, s0 ≤ s → (1 / K ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ K) ∧
      (1 / K ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ K) ∧ s * |S.lamv (-s) s| ≤ K ∧
      s ^ ω * |S.φ (-s) s| ≤ K ∧ s ^ (1 + ω) * |S.φu (-s) s| ≤ K ∧
      s ^ (1 + ω) * |S.φv (-s) s| ≤ K ∧ s ^ (2 + ω) * |S.φvv (-s) s| ≤ K) :
    S.AsympFlat ω := by
  have _ := hω -- not needed: the estimates hold for every real `ω`
  obtain ⟨C, hC, hr⟩ := S.r_le_linear hK hs0 (fun s hs => ⟨(h s hs).1.2, (h s hs).2.1.2⟩)
  have hK0 : 0 < K := by linarith
  have hKK' : K ≤ 2 * K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5 := by
    have : 0 ≤ K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5 := by positivity
    linarith
  have hKC : K + C * K ^ 2 ≤ 2 * K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5 := by
    have : 0 ≤ K + C * K ^ 4 + 2 * K ^ 5 := by positivity
    linarith
  refine ⟨2 * K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5, s0, by linarith, hs0, fun s hs => ?_⟩
  obtain ⟨⟨hl1, hl2⟩, ⟨hn1, hn2⟩, hlv, hφ, hφu, hφv, hφvv⟩ := h s hs
  have hs1 : 0 < s := by linarith
  have hD : ((-s, s) : ℝ × ℝ) ∈ S.D := S.D_init s hs1.le
  have hr0 : 0 ≤ S.r (-s) s := (S.r_pos (-s) s hD (by linarith)).le
  have hinv : 0 < 1 / K := by positivity
  have hl0 : 0 < S.lam (-s) s := hinv.trans_le hl1
  have hp : 0 ≤ s ^ ω := Real.rpow_nonneg hs1.le ω
  -- the weights
  have e1 : s ^ (1 + ω) = s * s ^ ω := by rw [Real.rpow_add hs1, Real.rpow_one]
  have e2 : s ^ (2 + ω) = s ^ 2 * s ^ ω := by rw [Real.rpow_add hs1, Real.rpow_two]
  have e3 : s ^ (ω + 1) = s ^ ω * s := Real.rpow_add_one hs1.ne' ω
  rw [e1] at hφu hφv
  rw [e2] at hφvv
  have hl3 : |1 / S.lam (-s) s| ≤ K := CauchyExamples.abs_inv_le hK0 hl1
  have hn3 : |1 / S.nu (-s) s| ≤ K := by
    have := CauchyExamples.abs_inv_le hK0 hn1
    rwa [one_div_neg_eq_neg_one_div, abs_neg] at this
  have hl4 : |S.lam (-s) s| ≤ K := by rwa [abs_of_pos hl0]
  have hn4 : |S.nu (-s) s| ≤ K := by rwa [abs_of_neg (by linarith)]
  have hinv' : 1 / (2 * K + C * K ^ 2 + C * K ^ 4 + 2 * K ^ 5) ≤ 1 / K :=
    one_div_le_one_div_of_le hK0 hKK'
  refine ⟨hinv'.trans hl1, hl2.trans hKK', hinv'.trans hn1, hn2.trans hKK', hφ.trans hKK',
    (CauchyExamples.bound_al hK0 hp hs1.le hr0 (hr s hs) hl3 hφ hφv hC).trans hKC,
    (CauchyExamples.bound_al hK0 hp hs1.le hr0 (hr s hs) hn3 hφ hφu hC).trans hKC, ?_⟩
  rw [(S.al_along hs1 hl0.ne').deriv, e3, S.al_u_eq hD hl0.ne', S.Om_init s hs1.le]
  exact CauchyExamples.bound_deriv hK hp hs1.le hr0 (hr s hs) hC hl3 hl4 hn4 hlv hφv hφvv

end CauchyDev

end ScalarCollapse
