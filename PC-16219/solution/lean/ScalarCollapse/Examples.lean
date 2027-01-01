import ScalarCollapse.Main

/-!
# Tests of the definitions

1. Flat space is a `C1Solution`, normalised and asymptotically flat (of order `2`). So the
   hypotheses of the theorem are not contradictory. All equations read `0 = 0` there.
2. A nontrivial solution that tests the coefficients of all equations: the spatially flat
   cosmological solution with a massless scalar field. With `η = (u+v)/2` and `ρ = (v-u)/2` it is
   `r = ρ √η`, `φ = (√3/2) log η`, `m = ρ³/(8 η^{3/2})`. It is neither asymptotically flat nor
   normalised (`∂_v r` is not `1/2` on the initial cone), and it does blow up at infinity in the
   sense of Luk–Oh, Definition 3.12 (proved in `CheckTests.lean`).
-/

open Set

noncomputable section

namespace ScalarCollapse

namespace Examples

/-- A constant function is `C¹` with derivatives `0`. -/
lemma C1_const (c : ℝ) : C1 (fun _ _ => c) (fun _ _ => 0) (fun _ _ => 0) where
  cont := continuousOn_const
  cont_u := continuousOn_const
  cont_v := continuousOn_const
  deriv_u := fun u _ _ _ => hasDerivAt_const u c
  deriv_v := fun _ v _ _ => hasDerivAt_const v c

/-- Minkowski space. -/
def minkowski : C1Solution where
  φ := fun _ _ => 0
  r := fun u v => (v - u) / 2
  m := fun _ _ => 0
  lam := fun _ _ => 1 / 2
  nu := fun _ _ => -1 / 2
  P := fun _ _ => 0
  W := fun _ _ => 0
  lam_u := fun _ _ => 0
  lam_v := fun _ _ => 0
  nu_u := fun _ _ => 0
  nu_v := fun _ _ => 0
  P_u := fun _ _ => 0
  P_v := fun _ _ => 0
  W_u := fun _ _ => 0
  W_v := fun _ _ => 0
  φ_u := fun _ _ => 0
  φ_v := fun _ _ => 0
  r_C1 :=
    { cont := by fun_prop
      cont_u := continuousOn_const
      cont_v := continuousOn_const
      deriv_u := fun u v _ _ => ((hasDerivAt_id u).const_sub v).div_const 2
      deriv_v := fun u v _ _ => ((hasDerivAt_id v).sub_const u).div_const 2 }
  lam_C1 := C1_const _
  nu_C1 := C1_const _
  rφ_C1 := by simpa only [mul_zero] using C1_const 0
  P_C1 := C1_const _
  W_C1 := C1_const _
  m_cont := continuousOn_const
  hφ_u := fun u _ _ _ => hasDerivAt_const u 0
  hφ_v := fun _ v _ _ => hasDerivAt_const v 0
  r_centre := fun u _ => by ring
  m_centre := fun _ _ => rfl
  lam_pos := fun _ _ _ _ => by norm_num
  nu_neg := fun _ _ _ _ => by norm_num
  mu_lt := fun _ _ _ _ => by norm_num
  eq_lam := fun _ _ _ _ => by simp
  eq_nu := fun _ _ _ _ => by simp
  eq_m_u := fun u _ _ _ => (hasDerivAt_const u 0).congr_deriv (by simp)
  eq_m_v := fun _ v _ _ => (hasDerivAt_const v 0).congr_deriv (by simp)
  eq_φ := fun _ _ _ _ => by simp

lemma minkowski_normalised : minkowski.Normalised := fun _ _ => rfl

lemma minkowski_asympFlat : minkowski.AsympFlat 2 :=
  ⟨0, fun _ _ => by simp [minkowski]⟩

/-! ### The cosmological solution -/

/-- `√η` -/
def s (u v : ℝ) : ℝ := √((u + v) / 2)
/-- `log η` -/
def L (u v : ℝ) : ℝ := Real.log ((u + v) / 2)
/-- `√3/2` -/
def c : ℝ := √3 / 2

lemma c_sq : c ^ 2 = 3 / 4 := by
  unfold c
  rw [div_pow, Real.sq_sqrt (by norm_num)]
  norm_num

lemma eta_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : 0 < (u + v) / 2 := by linarith

lemma s_pos {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : 0 < s u v := Real.sqrt_pos.2 (eta_pos hu huv)

lemma s_sq {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : s u v ^ 2 = (u + v) / 2 :=
  Real.sq_sqrt (eta_pos hu huv).le

lemma s_u {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun x => s x v) (1 / (4 * s u v)) u := by
  have h := (((hasDerivAt_id u).add_const v).div_const 2).sqrt (eta_pos hu huv).ne'
  refine h.congr_deriv ?_
  change 1 / 2 / (2 * s u v) = _
  have := (s_pos hu huv).ne'
  field_simp
  norm_num

lemma s_v {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun y => s u y) (1 / (4 * s u v)) v := by
  have h := (((hasDerivAt_id v).const_add u).div_const 2).sqrt (eta_pos hu huv).ne'
  refine h.congr_deriv ?_
  change 1 / 2 / (2 * s u v) = _
  have := (s_pos hu huv).ne'
  field_simp
  norm_num

lemma L_u {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun x => L x v) (1 / (2 * s u v ^ 2)) u := by
  have h := (((hasDerivAt_id u).add_const v).div_const 2).log (eta_pos hu huv).ne'
  refine h.congr_deriv ?_
  rw [s_sq hu huv]
  have := (eta_pos hu huv).ne'
  simp only [id]
  field_simp

lemma L_v {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun y => L u y) (1 / (2 * s u v ^ 2)) v := by
  have h := (((hasDerivAt_id v).const_add u).div_const 2).log (eta_pos hu huv).ne'
  refine h.congr_deriv ?_
  rw [s_sq hu huv]
  have := (eta_pos hu huv).ne'
  simp only [id]
  field_simp

lemma s_cont : ContinuousOn (fun p : ℝ × ℝ => s p.1 p.2) Q := by
  unfold s; fun_prop

lemma L_cont : ContinuousOn (fun p : ℝ × ℝ => L p.1 p.2) Q := by
  unfold L
  exact ContinuousOn.log (by fun_prop) (fun p hp => (eta_pos hp.1 hp.2).ne')

/-- Functions of `s`, `L`, `v - u` that are continuous for `s ≠ 0` are continuous on `Q`. -/
lemma cont_of {F : ℝ × ℝ → ℝ} (G : ℝ × ℝ × ℝ → ℝ)
    (hG : ∀ q : ℝ × ℝ × ℝ, q.1 ≠ 0 → ContinuousAt G q)
    (h : ∀ p ∈ Q, F p = G (s p.1 p.2, L p.1 p.2, p.2 - p.1)) : ContinuousOn F Q := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => (s p.1 p.2, L p.1 p.2, p.2 - p.1)) Q :=
    s_cont.prodMk (L_cont.prodMk (by fun_prop))
  have h2 : ContinuousOn (fun p : ℝ × ℝ => G (s p.1 p.2, L p.1 p.2, p.2 - p.1)) Q :=
    fun p hp => (hG _ (s_pos hp.1 hp.2).ne').comp_continuousWithinAt (h1 p hp)
  exact h2.congr h

/-- The derivative of `v - u` in `u`. -/
lemma w_u (u v : ℝ) : HasDerivAt (fun x => v - x) (-1) u := (hasDerivAt_id u).const_sub v

/-- The derivative of `v - u` in `v`. -/
lemma w_v (u v : ℝ) : HasDerivAt (fun y => y - u) 1 v := (hasDerivAt_id v).sub_const u

/-- The function `a s + b (v-u)/s`, with its derivatives. -/
lemma basic_u (a b : ℝ) {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun x => a * s x v + b * (v - x) / s x v)
      (a / (4 * s u v) - b / s u v - b * (v - u) / (4 * s u v ^ 3)) u := by
  have hs := (s_pos hu huv).ne'
  refine (((s_u hu huv).const_mul a).add
    (((w_u u v).const_mul b).div (s_u hu huv) hs)).congr_deriv ?_
  field_simp
  ring

lemma basic_v (a b : ℝ) {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun y => a * s u y + b * (y - u) / s u y)
      (a / (4 * s u v) + b / s u v - b * (v - u) / (4 * s u v ^ 3)) v := by
  have hs := (s_pos hu huv).ne'
  refine (((s_v hu huv).const_mul a).add
    (((w_v u v).const_mul b).div (s_v hu huv) hs)).congr_deriv ?_
  field_simp
  ring

/-- `λ` and `ν`: `a s + (v-u)/(8 s)` with `a = ± 1/2`. -/
def lam' (a u v : ℝ) : ℝ := a * s u v + 1 / 8 * (v - u) / s u v
def lam'_u (a u v : ℝ) : ℝ := a / (4 * s u v) - 1 / 8 / s u v - 1 / 8 * (v - u) / (4 * s u v ^ 3)
def lam'_v (a u v : ℝ) : ℝ := a / (4 * s u v) + 1 / 8 / s u v - 1 / 8 * (v - u) / (4 * s u v ^ 3)

lemma lam'_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => lam' a p.1 p.2) Q :=
  cont_of (fun q => a * q.1 + 1 / 8 * q.2.2 / q.1)
    (fun q hq => by fun_prop (disch := exact hq)) (fun p _ => rfl)

lemma lam'_u_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => lam'_u a p.1 p.2) Q :=
  cont_of (fun q => a / (4 * q.1) - 1 / 8 / q.1 - 1 / 8 * q.2.2 / (4 * q.1 ^ 3))
    (fun q hq => by
      have h1 : 4 * q.1 ≠ 0 := by simpa using hq
      have h2 : 4 * q.1 ^ 3 ≠ 0 := by simpa using hq
      fun_prop (disch := assumption)) (fun p _ => rfl)

lemma lam'_v_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => lam'_v a p.1 p.2) Q :=
  cont_of (fun q => a / (4 * q.1) + 1 / 8 / q.1 - 1 / 8 * q.2.2 / (4 * q.1 ^ 3))
    (fun q hq => by
      have h1 : 4 * q.1 ≠ 0 := by simpa using hq
      have h2 : 4 * q.1 ^ 3 ≠ 0 := by simpa using hq
      fun_prop (disch := assumption)) (fun p _ => rfl)

lemma lam'_C1 (a : ℝ) : C1 (lam' a) (lam'_u a) (lam'_v a) where
  cont := lam'_cont a
  cont_u := lam'_u_cont a
  cont_v := lam'_v_cont a
  deriv_u := fun _ _ hu huv => basic_u a (1 / 8) hu.le huv.le
  deriv_v := fun _ _ hu huv => basic_v a (1 / 8) hu huv.le

/-- `∂_v(rφ)` and `∂_u(rφ)`: `c (λ L + (v-u)/(4 s))`, and the same with `ν`. -/
def P' (a u v : ℝ) : ℝ := c * (lam' a u v * L u v + (v - u) / (4 * s u v))
def P'_u (a u v : ℝ) : ℝ := c * (lam'_u a u v * L u v + lam' a u v / (2 * s u v ^ 2)
  - 1 / (4 * s u v) - (v - u) / (16 * s u v ^ 3))
def P'_v (a u v : ℝ) : ℝ := c * (lam'_v a u v * L u v + lam' a u v / (2 * s u v ^ 2)
  + 1 / (4 * s u v) - (v - u) / (16 * s u v ^ 3))

lemma w_cont : ContinuousOn (fun p : ℝ × ℝ => p.2 - p.1) Q := by fun_prop

/-- Division by `k s^n`. -/
lemma div_s_cont {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F Q) {k : ℝ} (hk : k ≠ 0) (n : ℕ) :
    ContinuousOn (fun p : ℝ × ℝ => F p / (k * s p.1 p.2 ^ n)) Q :=
  hF.div (continuousOn_const.mul (s_cont.pow n))
    (fun _ hp => mul_ne_zero hk (pow_ne_zero n (s_pos hp.1 hp.2).ne'))

lemma div_s_cont' {F : ℝ × ℝ → ℝ} (hF : ContinuousOn F Q) {k : ℝ} (hk : k ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => F p / (k * s p.1 p.2)) Q :=
  hF.div (continuousOn_const.mul s_cont)
    (fun _ hp => mul_ne_zero hk (s_pos hp.1 hp.2).ne')

lemma P'_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => P' a p.1 p.2) Q :=
  continuousOn_const.mul (((lam'_cont a).mul L_cont).add (div_s_cont' w_cont four_ne_zero))

lemma P'_u_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => P'_u a p.1 p.2) Q :=
  continuousOn_const.mul (((((lam'_u_cont a).mul L_cont).add
    (div_s_cont (lam'_cont a) two_ne_zero 2)).sub
    (div_s_cont' (F := fun _ => (1 : ℝ)) continuousOn_const four_ne_zero)).sub
    (div_s_cont w_cont (k := 16) (OfNat.ofNat_ne_zero 16) 3))

lemma P'_v_cont (a : ℝ) : ContinuousOn (fun p : ℝ × ℝ => P'_v a p.1 p.2) Q :=
  continuousOn_const.mul (((((lam'_v_cont a).mul L_cont).add
    (div_s_cont (lam'_cont a) two_ne_zero 2)).add
    (div_s_cont' (F := fun _ => (1 : ℝ)) continuousOn_const four_ne_zero)).sub
    (div_s_cont w_cont (k := 16) (OfNat.ofNat_ne_zero 16) 3))

lemma P'_C1 (a : ℝ) : C1 (P' a) (P'_u a) (P'_v a) where
  cont := P'_cont a
  cont_u := P'_u_cont a
  cont_v := P'_v_cont a
  deriv_u := fun u v hu huv => by
    have hs := (s_pos hu.le huv.le).ne'
    refine ((((lam'_C1 a).deriv_u u v hu huv).mul (L_u hu.le huv.le)).add
      ((w_u u v).div ((s_u hu.le huv.le).const_mul 4) (by simpa using hs))
      |>.const_mul c).congr_deriv ?_
    unfold P'_u
    field_simp
    ring
  deriv_v := fun u v hu huv => by
    have hs := (s_pos hu huv.le).ne'
    refine ((((lam'_C1 a).deriv_v u v hu huv).mul (L_v hu huv.le)).add
      ((w_v u v).div ((s_v hu huv.le).const_mul 4) (by simpa using hs))
      |>.const_mul c).congr_deriv ?_
    unfold P'_v
    field_simp
    ring

/-- `r = (v-u)/2 · √η` -/
def rr (u v : ℝ) : ℝ := (v - u) / 2 * s u v
/-- `m = (v-u)³/(64 η^{3/2})` -/
def mm (u v : ℝ) : ℝ := (v - u) ^ 3 / (64 * s u v ^ 3)

lemma rr_u {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun x => rr x v) (lam' (-1 / 2) u v) u := by
  have hs := (s_pos hu huv).ne'
  refine (((w_u u v).div_const 2).mul (s_u hu huv)).congr_deriv ?_
  unfold lam'
  field_simp
  ring

lemma rr_v {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) :
    HasDerivAt (fun y => rr u y) (lam' (1 / 2) u v) v := by
  have hs := (s_pos hu huv).ne'
  refine (((w_v u v).div_const 2).mul (s_v hu huv)).congr_deriv ?_
  unfold lam'
  field_simp
  ring

lemma rr_cont : ContinuousOn (fun p : ℝ × ℝ => rr p.1 p.2) Q :=
  (w_cont.div_const 2).mul s_cont

/-- `μ = (v-u)²/(16 η²)` -/
lemma mu_eq {u v : ℝ} (hu : 1 ≤ u) (huv : u < v) :
    2 * mm u v / rr u v = (v - u) ^ 2 / (16 * s u v ^ 4) := by
  have hs := (s_pos hu huv.le).ne'
  have hw : v - u ≠ 0 := by linarith
  unfold mm rr
  field_simp
  ring

lemma w_lt {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : v - u < 4 * s u v ^ 2 := by
  rw [s_sq hu huv]; linarith

lemma mu_lt' {u v : ℝ} (hu : 1 ≤ u) (huv : u ≤ v) : (v - u) ^ 2 < 16 * s u v ^ 4 := by
  have h1 := w_lt hu huv
  have h2 : 0 ≤ v - u := by linarith
  nlinarith

/-- The spatially flat cosmological solution with a massless scalar field. -/
def cosmology : C1Solution where
  φ := fun u v => c * L u v
  r := rr
  m := mm
  lam := lam' (1 / 2)
  nu := lam' (-1 / 2)
  P := P' (1 / 2)
  W := P' (-1 / 2)
  lam_u := lam'_u (1 / 2)
  lam_v := lam'_v (1 / 2)
  nu_u := lam'_u (-1 / 2)
  nu_v := lam'_v (-1 / 2)
  P_u := P'_u (1 / 2)
  P_v := P'_v (1 / 2)
  W_u := P'_u (-1 / 2)
  W_v := P'_v (-1 / 2)
  φ_u := fun u v => c * (1 / (2 * s u v ^ 2))
  φ_v := fun u v => c * (1 / (2 * s u v ^ 2))
  r_C1 :=
    { cont := rr_cont
      cont_u := lam'_cont _
      cont_v := lam'_cont _
      deriv_u := fun _ _ hu huv => rr_u hu.le huv.le
      deriv_v := fun _ _ hu huv => rr_v hu huv.le }
  lam_C1 := lam'_C1 _
  nu_C1 := lam'_C1 _
  rφ_C1 :=
    { cont := rr_cont.mul (continuousOn_const.mul L_cont)
      cont_u := (P'_C1 _).cont
      cont_v := (P'_C1 _).cont
      deriv_u := fun u v hu huv => by
        have hs := (s_pos hu.le huv.le).ne'
        refine ((rr_u hu.le huv.le).mul ((L_u hu.le huv.le).const_mul c)).congr_deriv ?_
        unfold P' rr
        field_simp
        ring
      deriv_v := fun u v hu huv => by
        have hs := (s_pos hu huv.le).ne'
        refine ((rr_v hu huv.le).mul ((L_v hu huv.le).const_mul c)).congr_deriv ?_
        unfold P' rr
        field_simp
        ring }
  P_C1 := P'_C1 _
  W_C1 := P'_C1 _
  m_cont := div_s_cont (w_cont.pow 3) (by norm_num) 3
  hφ_u := fun _ _ hu huv => (L_u hu.le huv.le).const_mul c
  hφ_v := fun _ _ hu huv => (L_v hu huv.le).const_mul c
  r_centre := fun u _ => by unfold rr; ring
  m_centre := fun u _ => by unfold mm; simp
  lam_pos := fun u v hu huv => by
    have := s_pos hu huv
    have h2 : 0 ≤ v - u := by linarith
    unfold lam'
    positivity
  nu_neg := fun u v hu huv => by
    have h1 := s_pos hu huv
    have h2 := w_lt hu huv
    unfold lam'
    have h3 : 1 / 8 * (v - u) / s u v < 1 / 2 * s u v := by
      rw [div_lt_iff₀ h1]
      nlinarith
    linarith
  mu_lt := fun u v hu huv => by
    have h1 := s_pos hu huv.le
    rw [mu_eq hu huv, div_lt_one (by positivity)]
    exact mu_lt' hu huv.le
  eq_lam := fun u v hu huv => by
    have hs := (s_pos hu.le huv.le).ne'
    have hw : v - u ≠ 0 := by linarith
    have h1 : 16 * s u v ^ 4 - (v - u) ^ 2 ≠ 0 := by
      have := mu_lt' hu.le huv.le
      linarith
    have h2 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) ≠ 0 := by
      have h3 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) =
          (16 * s u v ^ 4 - (v - u) ^ 2) / (16 * s u v ^ 4) := by field_simp
      rw [h3]
      exact div_ne_zero h1 (by positivity)
    rw [mu_eq hu.le huv]
    unfold lam'_u lam' rr
    generalize v - u = w at hw h1 h2 ⊢
    generalize s u v = x at hs h1 h2 ⊢
    rw [eq_comm, div_mul_eq_mul_div, div_mul_eq_mul_div, div_eq_iff (by positivity)]
    field_simp
    ring
  eq_nu := fun u v hu huv => by
    have hs := (s_pos hu huv.le).ne'
    have hw : v - u ≠ 0 := by linarith
    have h1 : 16 * s u v ^ 4 - (v - u) ^ 2 ≠ 0 := by
      have := mu_lt' hu huv.le
      linarith
    have h2 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) ≠ 0 := by
      have h3 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) =
          (16 * s u v ^ 4 - (v - u) ^ 2) / (16 * s u v ^ 4) := by field_simp
      rw [h3]
      exact div_ne_zero h1 (by positivity)
    rw [mu_eq hu huv]
    unfold lam'_v lam' rr
    generalize v - u = w at hw h1 h2 ⊢
    generalize s u v = x at hs h1 h2 ⊢
    rw [eq_comm, div_mul_eq_mul_div, div_mul_eq_mul_div, div_eq_iff (by positivity)]
    field_simp
    ring
  eq_m_u := fun u v hu huv => by
    have hs := (s_pos hu.le huv.le).ne'
    have hn : lam' (-1 / 2) u v ≠ 0 := by
      have h1 := s_pos hu.le huv.le
      have h2 := w_lt hu.le huv.le
      unfold lam'
      have h3 : 1 / 8 * (v - u) / s u v < 1 / 2 * s u v := by
        rw [div_lt_iff₀ h1]
        nlinarith
      linarith
    refine (((w_u u v).pow 3).div (((s_u hu.le huv.le).pow 3).const_mul 64)
      (by simpa using hs)).congr_deriv ?_
    rw [mu_eq hu.le huv, eq_div_iff (by simpa using hn), mul_pow c, c_sq]
    unfold lam' rr
    simp only [Pi.pow_apply]
    generalize v - u = w
    generalize s u v = x at hs ⊢
    push_cast
    field_simp
    ring
  eq_m_v := fun u v hu huv => by
    have hs := (s_pos hu huv.le).ne'
    have hn : lam' (1 / 2) u v ≠ 0 := by
      have h1 := s_pos hu huv.le
      have h2 : 0 ≤ v - u := by linarith
      unfold lam'
      positivity
    refine (((w_v u v).pow 3).div (((s_v hu huv.le).pow 3).const_mul 64)
      (by simpa using hs)).congr_deriv ?_
    rw [mu_eq hu huv, eq_div_iff (by simpa using hn), mul_pow c, c_sq]
    unfold lam' rr
    simp only [Pi.pow_apply]
    generalize v - u = w
    generalize s u v = x at hs ⊢
    push_cast
    field_simp
    ring
  eq_φ := fun u v hu huv => by
    have hs := (s_pos hu.le huv.le).ne'
    have hw : v - u ≠ 0 := by linarith
    have h1 : 16 * s u v ^ 4 - (v - u) ^ 2 ≠ 0 := by
      have := mu_lt' hu.le huv.le
      linarith
    have h2 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) ≠ 0 := by
      have h3 : 1 - (v - u) ^ 2 / (16 * s u v ^ 4) =
          (16 * s u v ^ 4 - (v - u) ^ 2) / (16 * s u v ^ 4) := by field_simp
      rw [h3]
      exact div_ne_zero h1 (by positivity)
    rw [mu_eq hu.le huv]
    unfold P'_u lam'_u lam' rr
    generalize v - u = w at hw h1 h2 ⊢
    generalize s u v = x at hs h1 h2 ⊢
    generalize L u v = y
    rw [eq_comm, div_mul_eq_mul_div, div_mul_eq_mul_div, div_mul_eq_mul_div,
      div_eq_iff (by positivity)]
    field_simp
    ring

/-- The scalar field of the second example is not constant. -/
lemma cosmology_nontrivial : cosmology.φ 1 1 ≠ cosmology.φ 1 3 := by
  have h1 : cosmology.φ 1 1 = 0 := by
    change c * Real.log ((1 + 1) / 2) = 0
    norm_num
  have h2 : cosmology.φ 1 3 = c * Real.log 2 := by
    change c * Real.log ((1 + 3) / 2) = _
    norm_num
  rw [h1, h2]
  have hc : 0 < c := by unfold c; positivity
  exact (mul_pos hc (Real.log_pos (by norm_num))).ne

end Examples

end ScalarCollapse
