import ScalarCollapse.Complete
import ScalarCollapse.CheckFrw1

/-! Written in review 46 (`reviews/review46_lean_statement.md`). , part 2: the open FRW solution in the normalised coordinates is a `C1Solution` that is
`Normalised` and `AsympFlat 2`, with a scalar field that is nowhere stationary. -/

open Set Filter Topology MeasureTheory

noncomputable section
namespace ScalarCollapse.Check.FRW
open ScalarCollapse

variable {x y : ℝ}

/-! ### continuity on `O = {1 < x, 1 < y}` -/
lemma S_cont : Continuous (fun p : ℝ × ℝ => S p.1 p.2) := by unfold S; fun_prop
lemma ne1 : ∀ p ∈ O, p.1 ≠ 0 := fun p hp => by have := hp.1; intro h; linarith
lemma ne2 : ∀ p ∈ O, p.2 ≠ 0 := fun p hp => by have := hp.2; intro h; linarith
lemma neS : ∀ p ∈ O, S p.1 p.2 ≠ 0 := fun p hp => (S_pos hp.1 hp.2).ne'

lemma ell_cont : ContinuousOn (fun p : ℝ × ℝ => ell p.1 p.2) O := by
  unfold ell
  refine ContinuousOn.sub (ContinuousOn.log (by fun_prop) (fun p hp => ?_)) (ContinuousOn.log (by fun_prop) (fun p hp => ?_)) <;>
  · have := one_lt_xy hp.1 hp.2
    intro h; linarith
lemma ph_cont : ContinuousOn (fun p : ℝ × ℝ => ph p.1 p.2) O := continuousOn_const.mul ell_cont

lemma cS : ContinuousOn (fun p : ℝ × ℝ => S p.1 p.2) O := S_cont.continuousOn

/-- polynomials are continuous -/
lemma pc {F : ℝ × ℝ → ℝ} (h : Continuous F) : ContinuousOn F O := h.continuousOn

lemma r0_cont : ContinuousOn (fun p : ℝ × ℝ => r0 p.1 p.2) O := by
  unfold r0
  exact ((pc (F := fun p => p.2 - p.1) (by fun_prop)).mul cS).div (pc (F := fun p => p.1 * p.2) (by fun_prop))
    (fun p hp => mul_ne_zero (ne1 p hp) (ne2 p hp))
lemma la_cont : ContinuousOn (fun p : ℝ × ℝ => la p.1 p.2) O := by
  unfold la
  exact (pc (F := fun p => p.1 * p.2 ^ 3 - 1) (by fun_prop)).div ((pc (F := fun p => p.2 ^ 2) (by fun_prop)).mul cS)
    (fun p hp => mul_ne_zero (pow_ne_zero 2 (ne2 p hp)) (neS p hp))
lemma n0_cont : ContinuousOn (fun p : ℝ × ℝ => n0 p.1 p.2) O := by
  unfold n0
  exact (pc (F := fun p => -(p.1 ^ 3 * p.2 - 1)) (by fun_prop)).div ((pc (F := fun p => p.1 ^ 2) (by fun_prop)).mul cS)
    (fun p hp => mul_ne_zero (pow_ne_zero 2 (ne1 p hp)) (neS p hp))
lemma m0_cont : ContinuousOn (fun p : ℝ × ℝ => m0 p.1 p.2) O := by
  unfold m0
  exact (pc (F := fun p => (p.2 - p.1) ^ 3) (by fun_prop)).div (continuousOn_const.mul (cS.pow 3))
    (fun p hp => mul_ne_zero two_ne_zero (pow_ne_zero 3 (neS p hp)))
lemma la_x_cont : ContinuousOn (fun p : ℝ × ℝ => la_x p.1 p.2) O := by
  unfold la_x
  exact (pc (F := fun p => p.1 - p.2) (by fun_prop)).div (cS.pow 3) (fun p hp => pow_ne_zero 3 (neS p hp))
lemma la_y_cont : ContinuousOn (fun p : ℝ × ℝ => la_y p.1 p.2) O := by
  unfold la_y
  exact (pc (F := fun p => 3 * p.1 ^ 2 * p.2 ^ 2 - p.1 * p.2 ^ 3 - 2) (by fun_prop)).div
    ((pc (F := fun p => p.2 ^ 3) (by fun_prop)).mul (cS.pow 3))
    (fun p hp => mul_ne_zero (pow_ne_zero 3 (ne2 p hp)) (pow_ne_zero 3 (neS p hp)))
lemma n0_x_cont : ContinuousOn (fun p : ℝ × ℝ => n0_x p.1 p.2) O := by
  unfold n0_x
  exact (pc (F := fun p => -(3 * p.1 ^ 2 * p.2 ^ 2 - p.1 ^ 3 * p.2 - 2)) (by fun_prop)).div
    ((pc (F := fun p => p.1 ^ 3) (by fun_prop)).mul (cS.pow 3))
    (fun p hp => mul_ne_zero (pow_ne_zero 3 (ne1 p hp)) (pow_ne_zero 3 (neS p hp)))
lemma P0_cont : ContinuousOn (fun p : ℝ × ℝ => P0 p.1 p.2) O := by
  unfold P0
  exact (la_cont.mul ph_cont).add (continuousOn_const.mul ((pc (F := fun p => 2 * (p.2 - p.1)) (by fun_prop)).div
    ((pc (F := fun p => p.2) (by fun_prop)).mul cS) (fun p hp => mul_ne_zero (ne2 p hp) (neS p hp))))
lemma W0_cont : ContinuousOn (fun p : ℝ × ℝ => W0 p.1 p.2) O := by
  unfold W0
  exact (n0_cont.mul ph_cont).add (continuousOn_const.mul ((pc (F := fun p => 2 * (p.2 - p.1)) (by fun_prop)).div
    ((pc (F := fun p => p.1) (by fun_prop)).mul cS) (fun p hp => mul_ne_zero (ne1 p hp) (neS p hp))))
lemma P0_x_cont : ContinuousOn (fun p : ℝ × ℝ => P0_x p.1 p.2) O := la_x_cont.mul ph_cont
lemma P0_y_cont : ContinuousOn (fun p : ℝ × ℝ => P0_y p.1 p.2) O := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => 4 * p.1 / (p.2 ^ 2 * S p.1 p.2)) O :=
    (pc (F := fun p => 4 * p.1) (by fun_prop)).div ((pc (F := fun p => p.2 ^ 2) (by fun_prop)).mul cS)
      (fun p hp => mul_ne_zero (pow_ne_zero 2 (ne2 p hp)) (neS p hp))
  have h2 : ContinuousOn (fun p : ℝ × ℝ => la_y p.1 p.2 * ph p.1 p.2) O := la_y_cont.mul ph_cont
  have h3 : ContinuousOn (fun p : ℝ × ℝ => c * (4 * p.1 / (p.2 ^ 2 * S p.1 p.2))) O := continuousOn_const.mul h1
  exact h2.add h3
lemma W0_x_cont : ContinuousOn (fun p : ℝ × ℝ => W0_x p.1 p.2) O := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => 4 * p.2 / (p.1 ^ 2 * S p.1 p.2)) O :=
    (pc (F := fun p => 4 * p.2) (by fun_prop)).div ((pc (F := fun p => p.1 ^ 2) (by fun_prop)).mul cS)
      (fun p hp => mul_ne_zero (pow_ne_zero 2 (ne1 p hp)) (neS p hp))
  have h2 : ContinuousOn (fun p : ℝ × ℝ => n0_x p.1 p.2 * ph p.1 p.2) O := n0_x_cont.mul ph_cont
  have h3 : ContinuousOn (fun p : ℝ × ℝ => c * (4 * p.2 / (p.1 ^ 2 * S p.1 p.2))) O := continuousOn_const.mul h1
  exact h2.sub h3

/-- `C¹` on `O` -/
structure C1P (F Fx Fy : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) O
  cont_x : ContinuousOn (fun p : ℝ × ℝ => Fx p.1 p.2) O
  cont_y : ContinuousOn (fun p : ℝ × ℝ => Fy p.1 p.2) O
  dx : ∀ x y, 1 < x → 1 < y → HasDerivAt (fun x => F x y) (Fx x y) x
  dy : ∀ x y, 1 < x → 1 < y → HasDerivAt (fun y => F x y) (Fy x y) y

lemma r0_C1 : C1P r0 n0 la := ⟨r0_cont, n0_cont, la_cont, fun _ _ h k => r0_dx h k, fun _ _ h k => r0_dy h k⟩
lemma la_C1 : C1P la la_x la_y := ⟨la_cont, la_x_cont, la_y_cont, fun _ _ h k => la_dx h k, fun _ _ h k => la_dy h k⟩
lemma n0_C1 : C1P n0 n0_x la_x := ⟨n0_cont, n0_x_cont, la_x_cont, fun _ _ h k => n0_dx h k, fun _ _ h k => n0_dy h k⟩
lemma rph_C1 : C1P (fun x y => r0 x y * ph x y) W0 P0 :=
  ⟨r0_cont.mul ph_cont, W0_cont, P0_cont, fun _ _ h k => rph_dx h k, fun _ _ h k => rph_dy h k⟩
lemma P0_C1 : C1P P0 P0_x P0_y := ⟨P0_cont, P0_x_cont, P0_y_cont, fun _ _ h k => P0_dx h k, fun _ _ h k => P0_dy h k⟩
lemma W0_C1 : C1P W0 W0_x P0_x := ⟨W0_cont, W0_x_cont, P0_x_cont, fun _ _ h k => W0_dx h k, fun _ _ h k => W0_dy h k⟩

/-! ### change of coordinates `x = g(u)`, `y = g(v)` -/
structure Par (g g1 g2 : ℝ → ℝ) : Prop where
  c0 : ContinuousOn g (Ici 1)
  c1 : ContinuousOn g1 (Ici 1)
  c2 : ContinuousOn g2 (Ici 1)
  d0 : ∀ t, 1 < t → HasDerivAt g (g1 t) t
  d1 : ∀ t, 1 < t → HasDerivAt g1 (g2 t) t
  one_lt : ∀ t, 1 ≤ t → 1 < g t
  pos : ∀ t, 1 ≤ t → 0 < g1 t
  mono : ∀ s t, 1 ≤ s → s < t → g s < g t

section
variable {g g1 g2 : ℝ → ℝ} (hg : Par g g1 g2)
include hg

lemma g_fst : ContinuousOn (fun p : ℝ × ℝ => g p.1) Q := hg.c0.comp continuousOn_fst (fun _ hp => hp.1)
lemma g_snd : ContinuousOn (fun p : ℝ × ℝ => g p.2) Q := hg.c0.comp continuousOn_snd (fun _ hp => hp.1.trans hp.2)

lemma comp_contOn {F : ℝ → ℝ → ℝ} (h : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) O) :
    ContinuousOn (fun p : ℝ × ℝ => F (g p.1) (g p.2)) Q := by
  have h1 : ContinuousOn (fun p : ℝ × ℝ => (g p.1, g p.2)) Q :=
    (g_fst hg).prodMk (g_snd hg)
  exact h.comp (f := fun p : ℝ × ℝ => (g p.1, g p.2)) h1 (fun p hp => ⟨hg.one_lt _ hp.1, hg.one_lt _ (hp.1.trans hp.2)⟩)
omit hg in
lemma fst_contOn {k : ℝ → ℝ} (h : ContinuousOn k (Ici 1)) : ContinuousOn (fun p : ℝ × ℝ => k p.1) Q :=
  h.comp continuousOn_fst (fun _ hp => hp.1)
omit hg in
lemma snd_contOn {k : ℝ → ℝ} (h : ContinuousOn k (Ici 1)) : ContinuousOn (fun p : ℝ × ℝ => k p.2) Q :=
  h.comp continuousOn_snd (fun _ hp => hp.1.trans hp.2)

lemma C1P.comp {F Fx Fy : ℝ → ℝ → ℝ} (h : C1P F Fx Fy) :
    C1 (fun u v => F (g u) (g v)) (fun u v => Fx (g u) (g v) * g1 u) (fun u v => Fy (g u) (g v) * g1 v) where
  cont := comp_contOn hg h.cont
  cont_u := (comp_contOn hg h.cont_x).mul (fst_contOn hg.c1)
  cont_v := (comp_contOn hg h.cont_y).mul (snd_contOn hg.c1)
  deriv_u := fun u v hu huv =>
    (h.dx (g u) (g v) (hg.one_lt u hu.le) (hg.one_lt v (hu.trans huv).le)).comp u (hg.d0 u hu)
  deriv_v := fun u v hu huv =>
    (h.dy (g u) (g v) (hg.one_lt u hu) (hg.one_lt v (hu.trans huv.le))).comp v (hg.d0 v (hu.trans_lt huv))

lemma C1_mul_v {F Fu Fv : ℝ → ℝ → ℝ} (h : C1 F Fu Fv) :
    C1 (fun u v => F u v * g1 v) (fun u v => Fu u v * g1 v) (fun u v => Fv u v * g1 v + F u v * g2 v) where
  cont := h.cont.mul (snd_contOn hg.c1)
  cont_u := h.cont_u.mul (snd_contOn hg.c1)
  cont_v := (h.cont_v.mul (snd_contOn hg.c1)).add (h.cont.mul (snd_contOn hg.c2))
  deriv_u := fun u v hu huv => (h.deriv_u u v hu huv).mul_const _
  deriv_v := fun u v hu huv => (h.deriv_v u v hu huv).mul (hg.d1 v (hu.trans_lt huv))
lemma C1_mul_u {F Fu Fv : ℝ → ℝ → ℝ} (h : C1 F Fu Fv) :
    C1 (fun u v => F u v * g1 u) (fun u v => Fu u v * g1 u + F u v * g2 u) (fun u v => Fv u v * g1 u) where
  cont := h.cont.mul (fst_contOn hg.c1)
  cont_u := (h.cont_u.mul (fst_contOn hg.c1)).add (h.cont.mul (fst_contOn hg.c2))
  cont_v := h.cont_v.mul (fst_contOn hg.c1)
  deriv_u := fun u v hu huv => (h.deriv_u u v hu huv).mul (hg.d1 u hu)
  deriv_v := fun u v hu huv => (h.deriv_v u v hu huv).mul_const _

/-- the open FRW solution in the coordinates `x = g(u)`, `y = g(v)` -/
def frw : C1Solution where
  φ := fun u v => ph (g u) (g v)
  r := fun u v => r0 (g u) (g v)
  m := fun u v => m0 (g u) (g v)
  lam := fun u v => la (g u) (g v) * g1 v
  nu := fun u v => n0 (g u) (g v) * g1 u
  P := fun u v => P0 (g u) (g v) * g1 v
  W := fun u v => W0 (g u) (g v) * g1 u
  lam_u := fun u v => la_x (g u) (g v) * g1 u * g1 v
  lam_v := fun u v => la_y (g u) (g v) * g1 v * g1 v + la (g u) (g v) * g2 v
  nu_u := fun u v => n0_x (g u) (g v) * g1 u * g1 u + n0 (g u) (g v) * g2 u
  nu_v := fun u v => la_x (g u) (g v) * g1 v * g1 u
  P_u := fun u v => P0_x (g u) (g v) * g1 u * g1 v
  P_v := fun u v => P0_y (g u) (g v) * g1 v * g1 v + P0 (g u) (g v) * g2 v
  W_u := fun u v => W0_x (g u) (g v) * g1 u * g1 u + W0 (g u) (g v) * g2 u
  W_v := fun u v => P0_x (g u) (g v) * g1 v * g1 u
  φ_u := fun u v => ph_x (g u) (g v) * g1 u
  φ_v := fun u v => ph_y (g u) (g v) * g1 v
  r_C1 := r0_C1.comp hg
  lam_C1 := C1_mul_v hg (la_C1.comp hg)
  nu_C1 := C1_mul_u hg (n0_C1.comp hg)
  rφ_C1 := rph_C1.comp hg
  P_C1 := C1_mul_v hg (P0_C1.comp hg)
  W_C1 := C1_mul_u hg (W0_C1.comp hg)
  m_cont := comp_contOn hg m0_cont
  hφ_u := fun u v hu huv => (ph_dx (hg.one_lt u hu.le) (hg.one_lt v (hu.trans huv).le)).comp u (hg.d0 u hu)
  hφ_v := fun u v hu huv => (ph_dy (hg.one_lt u hu) (hg.one_lt v (hu.trans huv.le))).comp v (hg.d0 v (hu.trans_lt huv))
  r_centre := fun u _ => by simp [r0]
  m_centre := fun u _ => by simp [m0]
  lam_pos := fun u v hu huv => mul_pos (la_pos (hg.one_lt u hu) (hg.one_lt v (hu.trans huv))) (hg.pos v (hu.trans huv))
  nu_neg := fun u v hu huv => mul_neg_of_neg_of_pos (n0_neg (hg.one_lt u hu) (hg.one_lt v (hu.trans huv))) (hg.pos u hu)
  mu_lt := fun u v hu huv => by
    have hx := hg.one_lt u hu; have hy := hg.one_lt v (hu.trans huv.le)
    have h1 := f_eq hx hy (hg.mono u v hu huv).ne
    have h2 : 0 < (g u * g v ^ 3 - 1) * (g u ^ 3 * g v - 1) / S (g u) (g v) ^ 4 := by
      have := num1 hx hy; have := num2 hx hy; have := S_pos hx hy; positivity
    linarith
  eq_lam := fun u v hu huv => by
    have h1 := eq1 (hg.one_lt u hu.le) (hg.one_lt v (hu.trans huv).le) (hg.mono u v hu.le huv).ne
    rw [h1]; ring
  eq_nu := fun u v hu huv => by
    have h1 := eq1 (hg.one_lt u hu) (hg.one_lt v (hu.trans huv.le)) (hg.mono u v hu huv).ne
    rw [h1]; ring
  eq_m_u := fun u v hu huv => by
    have hx := hg.one_lt u hu.le; have hy := hg.one_lt v (hu.trans huv).le
    refine ((m0_dx hx hy (hg.mono u v hu.le huv).ne).comp u (hg.d0 u hu)).congr_deriv ?_
    have h1 := (n0_neg hx hy).ne; have h2 := (hg.pos u hu.le).ne'
    field_simp
  eq_m_v := fun u v hu huv => by
    have hx := hg.one_lt u hu; have hy := hg.one_lt v (hu.trans huv.le)
    refine ((m0_dy hx hy (hg.mono u v hu huv).ne).comp v (hg.d0 v (hu.trans_lt huv))).congr_deriv ?_
    have h1 := (la_pos hx hy).ne'; have h2 := (hg.pos v (hu.trans huv.le)).ne'
    field_simp
  eq_φ := fun u v hu huv => by
    have h1 := eq1 (hg.one_lt u hu.le) (hg.one_lt v (hu.trans huv).le) (hg.mono u v hu.le huv).ne
    unfold P0_x
    rw [h1]; ring
end

end ScalarCollapse.Check.FRW
