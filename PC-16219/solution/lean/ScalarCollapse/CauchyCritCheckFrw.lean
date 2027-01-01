import ScalarCollapse.CauchyCritMain

/-!
# Check: a family of collapsing universes (Cauchy data)

`frwC e`, `e ≥ 0`: the collapsing flat Robertson–Walker solution with a massless scalar field,
`g = A (-dη² + dx² + x² dS²)`, `A = 1 - e η`, `φ = (√3/2) log A`, `u = η - x`, `v = η + x`,
`Σ = {η = 0}`, up to the singularity `A = 0`. For `e = 0` this is Minkowski space. For `e > 0` the
development contains trapped spheres, also on `Σ`. `fam_facts`: this family of maximal developments
satisfies the hypotheses `Maximal`, `ContDepAt`, `S 0` complete, `S 1` not complete, and its
critical solution is Minkowski space. So these hypotheses do not contradict each other, and
asymptotic flatness cannot be dropped: the members of the family with `e > 0` are not asymptotically
flat (`frwC_not_af`).

Written by the referee of `reviews/review48_lean_critical_statement.md`.
-/

open Set Filter Topology MeasureTheory

set_option linter.unusedVariables false
set_option maxHeartbeats 2000000
noncomputable section

namespace ScalarCollapse.CauchyCritCheckFrw

def A (e u v : ℝ) : ℝ := 1 - e * (u + v) / 2
def xx (u v : ℝ) : ℝ := (v - u) / 2
def s (e u v : ℝ) : ℝ := (√(A e u v))⁻¹

variable {e u v : ℝ}

lemma s_pos (hA : 0 < A e u v) : 0 < s e u v := inv_pos.2 (Real.sqrt_pos.2 hA)

lemma As (hA : 0 < A e u v) : A e u v * s e u v ^ 2 = 1 := by
  unfold s
  rw [inv_pow, Real.sq_sqrt hA.le]
  exact mul_inv_cancel₀ hA.ne'

lemma A_v (e u v : ℝ) : HasDerivAt (fun y => A e u y) (-(e / 2)) v := by
  refine ((((hasDerivAt_id v).const_add u).const_mul e).div_const 2 |>.const_sub 1).congr_deriv ?_
  ring

lemma A_u (e u v : ℝ) : HasDerivAt (fun x => A e x v) (-(e / 2)) u := by
  refine ((((hasDerivAt_id u).add_const v).const_mul e).div_const 2 |>.const_sub 1).congr_deriv ?_
  ring

lemma xx_v (u v : ℝ) : HasDerivAt (fun y => xx u y) (1 / 2) v :=
  ((hasDerivAt_id v).sub_const u).div_const 2

lemma xx_u (u v : ℝ) : HasDerivAt (fun x => xx x v) (-(1 / 2)) u := by
  refine (((hasDerivAt_id u).const_sub v).div_const 2).congr_deriv ?_
  ring

lemma s_aux {f : ℝ → ℝ} {f' z : ℝ} (hf : HasDerivAt f f' z) (h0 : 0 < f z) :
    HasDerivAt (fun y => (√(f y))⁻¹) (-(f' / 2) * (√(f z))⁻¹ ^ 3) z := by
  have h1 := Real.sqrt_pos.2 h0
  refine ((hf.sqrt h0.ne').fun_inv h1.ne').congr_deriv ?_
  field_simp

lemma s_v (hA : 0 < A e u v) : HasDerivAt (fun y => s e u y) (e / 4 * s e u v ^ 3) v := by
  refine (s_aux (A_v e u v) hA).congr_deriv ?_
  unfold s
  ring

lemma s_u (hA : 0 < A e u v) : HasDerivAt (fun x => s e x v) (e / 4 * s e u v ^ 3) u := by
  refine (s_aux (A_u e u v) hA).congr_deriv ?_
  unfold s
  ring

lemma inv_A (hA : 0 < A e u v) : (A e u v)⁻¹ = s e u v ^ 2 := by
  have := As hA
  field_simp
  linarith

/-! ### the fields -/

def fr (e u v : ℝ) : ℝ := A e u v * s e u v * xx u v
def fph (e u v : ℝ) : ℝ := √3 / 2 * Real.log (A e u v)
def fl (e u v : ℝ) : ℝ := (2 * A e u v - e * xx u v) * s e u v / 4
def fn (e u v : ℝ) : ℝ := -((2 * A e u v + e * xx u v) * s e u v / 4)
def fruv (e u v : ℝ) : ℝ := -(e ^ 2 * xx u v * s e u v ^ 3 / 16)
def flv (e u v : ℝ) : ℝ := -(3 / 8 * e * s e u v) +
  e / 16 * (2 * A e u v - e * xx u v) * s e u v ^ 3
def fnu (e u v : ℝ) : ℝ := 3 / 8 * e * s e u v - e / 16 * (2 * A e u v + e * xx u v) * s e u v ^ 3
def fp1 (e u v : ℝ) : ℝ := -(√3 * e / 4 * s e u v ^ 2)
def fp2 (e u v : ℝ) : ℝ := -(√3 * e ^ 2 / 8 * s e u v ^ 4)

lemma sqrt3 : √3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)

def dom (e : ℝ) : Set (ℝ × ℝ) := {p | p ∈ E ∧ 0 < A e p.1 p.2}

/-! ### joint continuity -/

lemma s_cont (hA : 0 < A e u v) :
    ContinuousAt (fun z : ℝ × ℝ × ℝ => s z.1 z.2.1 z.2.2) (e, u, v) := by
  have h : ContinuousAt (fun z : ℝ × ℝ × ℝ => A z.1 z.2.1 z.2.2) (e, u, v) := by
    unfold A; fun_prop
  exact (Real.continuous_sqrt.continuousAt.comp h).inv₀ (Real.sqrt_pos.2 hA).ne'

structure ContF (z0 : ℝ × ℝ × ℝ) : Prop where
  A : ContinuousAt (fun z : ℝ × ℝ × ℝ => A z.1 z.2.1 z.2.2) z0
  fr : ContinuousAt (fun z : ℝ × ℝ × ℝ => fr z.1 z.2.1 z.2.2) z0
  fph : ContinuousAt (fun z : ℝ × ℝ × ℝ => fph z.1 z.2.1 z.2.2) z0
  fl : ContinuousAt (fun z : ℝ × ℝ × ℝ => fl z.1 z.2.1 z.2.2) z0
  fn : ContinuousAt (fun z : ℝ × ℝ × ℝ => fn z.1 z.2.1 z.2.2) z0
  fruv : ContinuousAt (fun z : ℝ × ℝ × ℝ => fruv z.1 z.2.1 z.2.2) z0
  flv : ContinuousAt (fun z : ℝ × ℝ × ℝ => flv z.1 z.2.1 z.2.2) z0
  fnu : ContinuousAt (fun z : ℝ × ℝ × ℝ => fnu z.1 z.2.1 z.2.2) z0
  fp1 : ContinuousAt (fun z : ℝ × ℝ × ℝ => fp1 z.1 z.2.1 z.2.2) z0
  fp2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => fp2 z.1 z.2.1 z.2.2) z0

lemma contF (hA : 0 < A e u v) : ContF (e, u, v) := by
  have cs := s_cont hA
  have ca : ContinuousAt (fun z : ℝ × ℝ × ℝ => A z.1 z.2.1 z.2.2) (e, u, v) := by
    unfold A; fun_prop
  have cx : ContinuousAt (fun z : ℝ × ℝ × ℝ => xx z.2.1 z.2.2) (e, u, v) := by
    unfold xx; fun_prop
  have c0 : ContinuousAt (fun z : ℝ × ℝ × ℝ => z.1) (e, u, v) := by fun_prop
  refine ⟨ca, ?_, continuousAt_const.mul (ca.log hA.ne'), ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold fr; fun_prop
  · unfold fl; fun_prop
  · unfold fn; fun_prop
  · unfold fruv; fun_prop
  · unfold flv; fun_prop
  · unfold fnu; fun_prop
  · unfold fp1; fun_prop
  · unfold fp2; fun_prop

lemma cont_dom {F : ℝ → ℝ → ℝ → ℝ}
    (hF : ∀ u v, 0 < A e u v → ContinuousAt (fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) (e, u, v)) :
    ContinuousOn (fun p : ℝ × ℝ => F e p.1 p.2) (dom e) := by
  intro p hp
  have h1 := hF p.1 p.2 hp.2
  have h2 : ContinuousAt (fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) p := by fun_prop
  exact (ContinuousAt.comp (f := fun p : ℝ × ℝ => ((e, p.1, p.2) : ℝ × ℝ × ℝ)) h1 h2).continuousWithinAt

/-! ### derivatives -/

lemma fr_v (hA : 0 < A e u v) : HasDerivAt (fun y => fr e u y) (fl e u v) v := by
  have h := As hA
  refine (((A_v e u v).fun_mul (s_v hA)).fun_mul (xx_v u v)).congr_deriv ?_
  unfold fl
  linear_combination (e / 4 * s e u v * xx u v) * h

lemma fr_u (hA : 0 < A e u v) : HasDerivAt (fun x => fr e x v) (fn e u v) u := by
  have h := As hA
  refine (((A_u e u v).fun_mul (s_u hA)).fun_mul (xx_u u v)).congr_deriv ?_
  unfold fn
  linear_combination (e / 4 * s e u v * xx u v) * h

lemma fl_u (hA : 0 < A e u v) : HasDerivAt (fun x => fl e x v) (fruv e u v) u := by
  have h := As hA
  refine ((((A_u e u v).const_mul 2).fun_sub ((xx_u u v).const_mul e)).fun_mul
    (s_u hA)).div_const 4 |>.congr_deriv ?_
  unfold fruv
  linear_combination (e / 8 * s e u v) * h

lemma fl_v (hA : 0 < A e u v) : HasDerivAt (fun y => fl e u y) (flv e u v) v := by
  refine ((((A_v e u v).const_mul 2).fun_sub ((xx_v u v).const_mul e)).fun_mul
    (s_v hA)).div_const 4 |>.congr_deriv ?_
  unfold flv
  ring

lemma fn_u (hA : 0 < A e u v) : HasDerivAt (fun x => fn e x v) (fnu e u v) u := by
  refine ((((A_u e u v).const_mul 2).fun_add ((xx_u u v).const_mul e)).fun_mul
    (s_u hA)).div_const 4 |>.fun_neg.congr_deriv ?_
  unfold fnu
  ring

lemma fn_v (hA : 0 < A e u v) : HasDerivAt (fun y => fn e u y) (fruv e u v) v := by
  have h := As hA
  refine ((((A_v e u v).const_mul 2).fun_add ((xx_v u v).const_mul e)).fun_mul
    (s_v hA)).div_const 4 |>.fun_neg.congr_deriv ?_
  unfold fruv
  linear_combination (-(e / 8 * s e u v)) * h

lemma fph_v (hA : 0 < A e u v) : HasDerivAt (fun y => fph e u y) (fp1 e u v) v := by
  refine (((A_v e u v).log hA.ne').const_mul (√3 / 2)).congr_deriv ?_
  unfold fp1
  rw [div_eq_mul_inv (-(e / 2)), inv_A hA]
  ring

lemma fph_u (hA : 0 < A e u v) : HasDerivAt (fun x => fph e x v) (fp1 e u v) u := by
  refine (((A_u e u v).log hA.ne').const_mul (√3 / 2)).congr_deriv ?_
  unfold fp1
  rw [div_eq_mul_inv (-(e / 2)), inv_A hA]
  ring

lemma fp1_v (hA : 0 < A e u v) : HasDerivAt (fun y => fp1 e u y) (fp2 e u v) v := by
  refine (((s_v hA).fun_pow 2).const_mul (√3 * e / 4)).fun_neg.congr_deriv ?_
  unfold fp2
  push_cast
  ring

lemma fp1_u (hA : 0 < A e u v) : HasDerivAt (fun x => fp1 e x v) (fp2 e u v) u := by
  refine (((s_u hA).fun_pow 2).const_mul (√3 * e / 4)).fun_neg.congr_deriv ?_
  unfold fp2
  push_cast
  ring

/-- The solution as a `CauchyDev`. -/
def frwC (e : ℝ) (he : 0 ≤ e) : CauchyDev where
  D := dom e
  D_sub := fun p hp => hp.1
  D_init := fun s hs => ⟨⟨by show 0 ≤ -s + s; simp, by show -s ≤ s; linarith⟩, by
    show 0 < A e (-s) s
    norm_num [A]⟩
  D_past := fun u v u' v' h h1 h2 h3 => ⟨h1, by
    have h4 : 0 < A e u v := h.2
    show 0 < A e u' v'
    have h5 : 0 ≤ e * ((u - u') + (v - v')) := mul_nonneg he (by linarith)
    unfold A at h4 ⊢
    linarith⟩
  D_open := fun p hp => by
    have h3 : ContinuousAt (fun p : ℝ × ℝ => A e p.1 p.2) p := by unfold A; fun_prop
    filter_upwards [self_mem_nhdsWithin, nhdsWithin_le_nhds (h3.eventually (lt_mem_nhds hp.2))]
      with q hq hq2
    exact ⟨hq, hq2⟩
  r := fr e
  φ := fph e
  Om := A e
  lam := fl e
  nu := fn e
  ruv := fruv e
  lamv := flv e
  nuu := fnu e
  φu := fp1 e
  φv := fp1 e
  φuu := fp2 e
  φuv := fp2 e
  φvv := fp2 e
  Omu := fun _ _ => -(e / 2)
  Omv := fun _ _ => -(e / 2)
  r_C1 := ⟨cont_dom fun u v h => (contF h).fr, cont_dom fun u v h => (contF h).fn,
    cont_dom fun u v h => (contF h).fl, fun u v h _ _ => fr_u h.2, fun u v h _ _ => fr_v h.2⟩
  lam_C1 := ⟨cont_dom fun u v h => (contF h).fl, cont_dom fun u v h => (contF h).fruv,
    cont_dom fun u v h => (contF h).flv, fun u v h _ _ => fl_u h.2, fun u v h _ _ => fl_v h.2⟩
  nu_C1 := ⟨cont_dom fun u v h => (contF h).fn, cont_dom fun u v h => (contF h).fnu,
    cont_dom fun u v h => (contF h).fruv, fun u v h _ _ => fn_u h.2, fun u v h _ _ => fn_v h.2⟩
  φ_C1 := ⟨cont_dom fun u v h => (contF h).fph, cont_dom fun u v h => (contF h).fp1,
    cont_dom fun u v h => (contF h).fp1, fun u v h _ _ => fph_u h.2, fun u v h _ _ => fph_v h.2⟩
  φu_C1 := ⟨cont_dom fun u v h => (contF h).fp1, cont_dom fun u v h => (contF h).fp2,
    cont_dom fun u v h => (contF h).fp2, fun u v h _ _ => fp1_u h.2, fun u v h _ _ => fp1_v h.2⟩
  φv_C1 := ⟨cont_dom fun u v h => (contF h).fp1, cont_dom fun u v h => (contF h).fp2,
    cont_dom fun u v h => (contF h).fp2, fun u v h _ _ => fp1_u h.2, fun u v h _ _ => fp1_v h.2⟩
  Om_C1 := ⟨cont_dom fun u v h => (contF h).A, continuousOn_const, continuousOn_const,
    fun u v h _ _ => A_u e u v, fun u v h _ _ => A_v e u v⟩
  Om_pos := fun u v h => h.2
  Om_init := fun s _ => by norm_num [A]
  r_centre := fun u _ => by simp [fr, xx]
  r_pos := fun u v h huv => by
    have h1 := s_pos h.2
    have h2 : 0 < A e u v := h.2
    have h3 : 0 < xx u v := by unfold xx; linarith
    unfold fr
    positivity
  eq_uv := fun u v h => by
    have h1 := As h.2
    unfold fr fruv fl fn
    linear_combination (-(e ^ 2 * xx u v ^ 2 * s e u v ^ 2 / 16) - A e u v / 4) * h1
  eq_uu := fun u v h => by
    have h1 := As h.2
    have h3 := sqrt3
    unfold fnu fn fr fp1
    linear_combination (-(e / 16 * (2 * A e u v + e * xx u v) * s e u v) + 3 * e ^ 2 / 16 *
      xx u v * s e u v * (A e u v * s e u v ^ 2 + 1)) * h1 + (e ^ 2 / 16 * A e u v ^ 2 *
      s e u v ^ 5 * xx u v) * h3
  eq_vv := fun u v h => by
    have h1 := As h.2
    have h3 := sqrt3
    unfold flv fl fr fp1
    linear_combination (e / 16 * (2 * A e u v - e * xx u v) * s e u v + 3 * e ^ 2 / 16 *
      xx u v * s e u v * (A e u v * s e u v ^ 2 + 1)) * h1 + (e ^ 2 / 16 * A e u v ^ 2 *
      s e u v ^ 5 * xx u v) * h3
  eq_φ := fun u v h => by
    have h1 := As h.2
    unfold fr fp2 fl fn fp1
    linear_combination (-(√3 * e ^ 2 / 8 * xx u v * s e u v ^ 3)) * h1

/-! ### the properties -/

lemma dom_zero : dom 0 = E := by
  refine Subset.antisymm (fun p hp => hp.1) (fun p hp => ⟨hp, ?_⟩)
  norm_num [A]

/-- On the centre `|∂_r α| = √3 e/A^{3/2} ≥ √3 e/A`. -/
lemma da_centre (he : 0 ≤ e) (hu : 0 ≤ u) (hA : 0 < A e u u) :
    √3 * e / A e u u ≤ |(frwC e he).da u u| := by
  have h := As hA
  have hs := s_pos hA
  have h1 : (frwC e he).da u u = -(√3 * e * s e u u / A e u u) := by
    show (2 * fp1 e u u + fr e u u * fp2 e u u / fl e u u - fr e u u * fp1 e u u * flv e u u /
      fl e u u ^ 2) / fl e u u = _
    have h2 : fr e u u = 0 := by simp [fr, xx]
    have h3 : fl e u u = A e u u * s e u u / 2 := by unfold fl xx; ring
    rw [h2, h3]
    unfold fp1
    field_simp
    ring
  have hs1 : 1 ≤ s e u u := by
    by_contra hn
    have a1 : A e u u ≤ 1 := by
      have : 0 ≤ e * (u + u) := mul_nonneg he (by linarith)
      unfold A
      linarith
    have a2 : s e u u ^ 2 < 1 := by nlinarith [not_le.1 hn]
    have a3 : A e u u * s e u u ^ 2 < 1 := by nlinarith
    linarith
  rw [h1, abs_neg, abs_of_nonneg (by positivity)]
  exact div_le_div_of_nonneg_right (le_mul_of_one_le_right (by positivity) hs1) hA.le

/-- The development up to the singularity satisfies both conditions of `CauchyDev.Maximal`. -/
theorem frwC_maximal (he : 0 ≤ e) : (frwC e he).Maximal := by
  constructor
  · intro u1 v1 hE h1 h2
    refine ⟨hE, ?_⟩
    by_contra hn
    have hn : A e u1 v1 ≤ 0 := not_lt.1 hn
    have hsum : 0 < u1 + v1 := by
      by_contra h3
      have h4 : u1 + v1 = 0 := le_antisymm (not_lt.1 h3) hE.1
      have : A e u1 v1 = 1 := by unfold A; rw [h4]; ring
      linarith
    have he0 : 0 < e := by
      rcases he.eq_or_lt with h | h
      · rw [← h] at hn; norm_num [A] at hn
      · exact h
    -- `2 A - e x ≥ 0` at the points `(u1, v1 - δ)`
    have h3 : ∀ᶠ δ in 𝓝[>] (0 : ℝ), 0 ≤ 2 * A e u1 (v1 - δ) - e * xx u1 (v1 - δ) := by
      filter_upwards [Ioo_mem_nhdsGT (lt_min hsum (sub_pos.2 h1))] with δ hδ
      have a1 := min_le_left (u1 + v1) (v1 - u1)
      have a2 := min_le_right (u1 + v1) (v1 - u1)
      have a3 := hδ.1
      have a4 := hδ.2
      have h4 := h2 u1 (v1 - δ) ⟨by show 0 ≤ u1 + (v1 - δ); linarith,
        by show u1 ≤ v1 - δ; linarith⟩ le_rfl (by linarith)
        (fun h => by rw [Prod.mk.injEq] at h; linarith [h.2])
      have h5 : 0 < A e u1 (v1 - δ) := h4.1.2
      have h6 : 0 ≤ (2 * A e u1 (v1 - δ) - e * xx u1 (v1 - δ)) * s e u1 (v1 - δ) / 4 := h4.2
      have h7 := s_pos h5
      by_contra h8
      have := mul_neg_of_neg_of_pos (not_le.1 h8) h7
      linarith
    have h4 : Tendsto (fun δ : ℝ => 2 * A e u1 (v1 - δ) - e * xx u1 (v1 - δ)) (𝓝[>] 0)
        (𝓝 (2 * A e u1 v1 - e * xx u1 v1)) := by
      have : ContinuousAt (fun δ : ℝ => 2 * A e u1 (v1 - δ) - e * xx u1 (v1 - δ)) 0 := by
        unfold A xx; fun_prop
      have h5 := this.tendsto
      simp only [sub_zero] at h5
      exact h5.mono_left nhdsWithin_le_nhds
    have h5 := ge_of_tendsto h4 h3
    have h6 : 0 < e * xx u1 v1 := mul_pos he0 (by unfold xx; linarith)
    linarith
  · rintro u1 hu1 h2 ⟨C, h3⟩
    refine ⟨⟨by show 0 ≤ u1 + u1; linarith, le_rfl⟩, ?_⟩
    by_contra hn
    have hn : A e u1 u1 ≤ 0 := not_lt.1 hn
    have he0 : 0 < e := by
      rcases he.eq_or_lt with h | h
      · rw [← h] at hn; norm_num [A] at hn
      · exact h
    have h4 : ∀ᶠ u in 𝓝[<] u1, √3 * e ≤ C * A e u u ∧ 0 ≤ C := by
      filter_upwards [Ioo_mem_nhdsLT hu1] with u hu
      have a1 := h2 u u ⟨by show 0 ≤ u + u; linarith [hu.1], le_rfl⟩ hu.2.le hu.2.le
        (fun h => by rw [Prod.mk.injEq] at h; linarith [h.1, hu.2])
      have a2 : 0 < A e u u := a1.1.2
      have a3 := (da_centre he hu.1.le a2).trans (h3 u u hu.1.le le_rfl hu.2.le
        (fun h => by rw [Prod.mk.injEq] at h; linarith [h.1, hu.2]))
      refine ⟨by rwa [div_le_iff₀ a2] at a3, le_trans (by positivity) a3⟩
    have h5 : Tendsto (fun u : ℝ => C * A e u u) (𝓝[<] u1) (𝓝 (C * A e u1 u1)) := by
      have : ContinuousAt (fun u : ℝ => C * A e u u) u1 := by unfold A; fun_prop
      exact this.tendsto.mono_left nhdsWithin_le_nhds
    have h6 := ge_of_tendsto h5 (h4.mono (fun u hu => hu.1))
    obtain ⟨u, hu⟩ := h4.exists
    have h7 : C * A e u1 u1 ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hu.2 hn
    have h8 : 0 < √3 * e := by positivity
    linarith

/-- It is complete only for `e = 0`. -/
theorem frwC_complete_iff (he : 0 ≤ e) : (frwC e he).Complete ↔ e = 0 := by
  constructor
  · intro hc
    by_contra hne
    have h0 : 0 < e := lt_of_le_of_ne he (Ne.symm hne)
    have hv : (0 : ℝ) ≤ 1 / e := by positivity
    have hn : ((1 / e, 1 / e) : ℝ × ℝ) ∉ (frwC e he).D := by
      intro h
      have h1 : 0 < A e (1 / e) (1 / e) := h.2
      have h2 : A e (1 / e) (1 / e) = 0 := by unfold A; field_simp; ring
      linarith
    obtain ⟨u, h1, h2⟩ := hc.2 (1 / e) hv hn (1 / e + 1 / e)
    have h3 : 0 ≤ u + 1 / e := h1.1.1
    have h4 : u ≤ 1 / e := h1.1.2
    have hi : ContinuousOn (fun x => A e x (1 / e)) (Icc (-(1 / e)) u) := by unfold A; fun_prop
    have h5 : ∫ x in (-(1 / e))..u, (frwC e he).Om x (1 / e) ≤ ∫ x in (-(1 / e))..u, (1 : ℝ) := by
      refine intervalIntegral.integral_mono_on (by linarith)
        (hi.intervalIntegrable_of_Icc (by linarith)) intervalIntegrable_const (fun x hx => ?_)
      show A e x (1 / e) ≤ 1
      have : 0 ≤ e * (x + 1 / e) := mul_nonneg he (by linarith [hx.1])
      unfold A
      linarith
    rw [intervalIntegral.integral_const, smul_eq_mul, mul_one] at h5
    linarith
  · intro h
    subst h
    have hD : (frwC 0 he).D = E := dom_zero
    refine ⟨fun u v0 h C => ⟨v0 + |C| + 1, ?_, ?_, ?_⟩, fun v hv hn => ?_⟩
    · have := abs_nonneg C
      linarith
    · rw [hD] at h ⊢
      have h1 : 0 ≤ u + v0 := h.1
      have h2 : u ≤ v0 := h.2
      have := abs_nonneg C
      exact ⟨by show 0 ≤ u + (v0 + |C| + 1); linarith, by show u ≤ v0 + |C| + 1; linarith⟩
    · have h2 : ∀ y, (frwC 0 he).Om u y = 1 := fun y => by
        show A 0 u y = 1
        norm_num [A]
      simp only [h2, intervalIntegral.integral_const, smul_eq_mul, mul_one]
      have := le_abs_self C
      linarith
    · rw [hD] at hn
      exact absurd (show (v, v) ∈ E from ⟨by show 0 ≤ v + v; linarith, le_rfl⟩) hn

/-- The family: Minkowski space for `t ≤ 1/2`, a collapsing solution for `t > 1/2`. -/
def fam (t : ℝ) : CauchyDev := frwC (max 0 (t - 1 / 2)) (le_max_left _ _)

lemma compact_past (u0 v0 : ℝ) : IsCompact {p : ℝ × ℝ | p ∈ E ∧ p.1 ≤ u0 ∧ p.2 ≤ v0} := by
  refine (isCompact_Icc.prod isCompact_Icc : IsCompact (Icc (-v0) u0 ×ˢ Icc 0 v0)).of_isClosed_subset
    ?_ (fun p hp => ?_)
  · exact ((isClosed_le continuous_const (continuous_fst.add continuous_snd)).inter
      (isClosed_le continuous_fst continuous_snd)).inter
      ((isClosed_le continuous_fst continuous_const).inter
      (isClosed_le continuous_snd continuous_const))
  · have h1 : 0 ≤ p.1 + p.2 := hp.1.1
    have h2 : p.1 ≤ p.2 := hp.1.2
    exact ⟨⟨by linarith [hp.2.2], hp.2.1⟩, ⟨by linarith, hp.2.2⟩⟩

lemma lift_cont {F : ℝ → ℝ → ℝ → ℝ} {t0 : ℝ} {p : ℝ × ℝ}
    (h1 : ContinuousAt (fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) (max 0 (t0 - 1 / 2), p.1, p.2)) :
    ContinuousAt (fun z : ℝ × ℝ × ℝ => F (max 0 (z.1 - 1 / 2)) z.2.1 z.2.2) (t0, p) := by
  have h2 : ContinuousAt (fun z : ℝ × ℝ × ℝ => ((max 0 (z.1 - 1 / 2), z.2.1, z.2.2) : ℝ × ℝ × ℝ))
      (t0, p) := by fun_prop
  exact ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ =>
    ((max 0 (z.1 - 1 / 2), z.2.1, z.2.2) : ℝ × ℝ × ℝ)) (x := (t0, p))
    (g := fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) h1 h2

/-- Uniform convergence on the past of a point of the domain. -/
lemma key {t0 u0 v0 δ : ℝ} (hδ : 0 < δ) {F : ℝ → ℝ → ℝ → ℝ}
    (hF : ∀ p : ℝ × ℝ, p ∈ E → p.1 ≤ u0 → p.2 ≤ v0 → ContinuousAt
      (fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) (max 0 (t0 - 1 / 2), p.1, p.2)) :
    ∀ᶠ t in 𝓝 t0, ∀ p ∈ {p : ℝ × ℝ | p ∈ E ∧ p.1 ≤ u0 ∧ p.2 ≤ v0},
      |F (max 0 (t - 1 / 2)) p.1 p.2 - F (max 0 (t0 - 1 / 2)) p.1 p.2| ≤ δ := by
  refine (compact_past u0 v0).eventually_forall_of_forall_eventually (P := fun t p =>
    |F (max 0 (t - 1 / 2)) p.1 p.2 - F (max 0 (t0 - 1 / 2)) p.1 p.2| ≤ δ) (fun p hp => ?_)
  have h1 := hF p hp.1 hp.2.1 hp.2.2
  have h3 := lift_cont h1
  have h4 : ContinuousAt (fun z : ℝ × ℝ × ℝ => F (max 0 (t0 - 1 / 2)) z.2.1 z.2.2) (t0, p) :=
    ContinuousAt.comp (f := fun z : ℝ × ℝ × ℝ => ((max 0 (t0 - 1 / 2), z.2.1, z.2.2) : ℝ × ℝ × ℝ))
      (x := (t0, p)) (g := fun z : ℝ × ℝ × ℝ => F z.1 z.2.1 z.2.2) h1 (by fun_prop)
  have h6 : ∀ᶠ z in 𝓝 (t0, p), |F (max 0 (z.1 - 1 / 2)) z.2.1 z.2.2 -
      F (max 0 (t0 - 1 / 2)) z.2.1 z.2.2| < δ := by
    refine (h3.sub h4).abs.eventually (gt_mem_nhds ?_)
    show |F (max 0 (t0 - 1 / 2)) p.1 p.2 - F (max 0 (t0 - 1 / 2)) p.1 p.2| < δ
    rw [sub_self, abs_zero]
    exact hδ
  exact h6.mono (fun z hz => hz.le)

lemma mem_near {t0 u0 v0 : ℝ} (h : (u0, v0) ∈ (fam t0).D) :
    ∀ᶠ t in 𝓝 t0, (u0, v0) ∈ (fam t).D := by
  have h2 : ContinuousAt (fun t : ℝ => A (max 0 (t - 1 / 2)) u0 v0) t0 := by
    unfold A; fun_prop
  filter_upwards [h2.eventually (lt_mem_nhds h.2)] with t ht
  exact ⟨h.1, ht⟩

/-- Continuous dependence on the parameter at every `t0`. -/
theorem fam_contDep (t0 : ℝ) : CauchyDev.ContDepAt fam t0 := by
  constructor
  · intro u0 v0 h0 h δ hδ
    have hA : ∀ p : ℝ × ℝ, p ∈ E → p.1 ≤ u0 → p.2 ≤ v0 → 0 < A (max 0 (t0 - 1 / 2)) p.1 p.2 :=
      fun p a b c => ((fam t0).D_past u0 v0 p.1 p.2 h a b c).2
    refine nhdsWithin_le_nhds ?_
    filter_upwards [mem_near h,
      key hδ (F := fr) (fun p a b c => (contF (hA p a b c)).fr),
      key hδ (F := fl) (fun p a b c => (contF (hA p a b c)).fl),
      key hδ (F := fn) (fun p a b c => (contF (hA p a b c)).fn),
      key hδ (F := A) (fun p a b c => (contF (hA p a b c)).A),
      key hδ (F := fph) (fun p a b c => (contF (hA p a b c)).fph),
      key hδ (F := fp1) (fun p a b c => (contF (hA p a b c)).fp1)] with t a1 a2 a3 a4 a5 a6 a7
    refine ⟨a1, fun u v b1 b2 b3 => ⟨a2 (u, v) ⟨b1, b2, b3⟩, a3 (u, v) ⟨b1, b2, b3⟩,
      a4 (u, v) ⟨b1, b2, b3⟩, a5 (u, v) ⟨b1, b2, b3⟩, a6 (u, v) ⟨b1, b2, b3⟩,
      a7 (u, v) ⟨b1, b2, b3⟩, a7 (u, v) ⟨b1, b2, b3⟩⟩⟩
  · intro u0 v0 h0 h hl δ hδ
    have hA : ∀ p : ℝ × ℝ, p ∈ E → p.1 ≤ u0 → p.2 ≤ v0 → 0 < A (max 0 (t0 - 1 / 2)) p.1 p.2 :=
      fun p a b c => ((fam t0).D_past u0 v0 p.1 p.2 h a b c).2
    have hl' : ∀ p : ℝ × ℝ, p ∈ E → p.1 ≤ u0 → p.2 ≤ v0 → 0 < fl (max 0 (t0 - 1 / 2)) p.1 p.2 :=
      fun p a b c => hl p.1 p.2 a b c
    refine nhdsWithin_le_nhds ?_
    -- the sign of `∂_v r`
    have hlam : ∀ᶠ t in 𝓝 t0, ∀ p ∈ {p : ℝ × ℝ | p ∈ E ∧ p.1 ≤ u0 ∧ p.2 ≤ v0},
        0 < fl (max 0 (t - 1 / 2)) p.1 p.2 := by
      refine (compact_past u0 v0).eventually_forall_of_forall_eventually (P := fun t p =>
        0 < fl (max 0 (t - 1 / 2)) p.1 p.2) (fun p hp => ?_)
      exact (lift_cont (contF (hA p hp.1 hp.2.1 hp.2.2)).fl).eventually
        (lt_mem_nhds (hl' p hp.1 hp.2.1 hp.2.2))
    filter_upwards [mem_near h, hlam,
      key hδ (F := fr) (fun p a b c => (contF (hA p a b c)).fr),
      key hδ (F := fun e u v => fr e u v / 2 * (1 + 4 * fl e u v * fn e u v / A e u v))
        (fun p a b c => by
          have hc := contF (hA p a b c)
          exact (hc.fr.div_const 2).mul (continuousAt_const.add
            (((continuousAt_const.mul hc.fl).mul hc.fn).div hc.A (hA p a b c).ne'))),
      key hδ (F := fun e u v => (2 * fp1 e u v + fr e u v * fp2 e u v / fl e u v -
          fr e u v * fp1 e u v * flv e u v / fl e u v ^ 2) / fl e u v)
        (fun p a b c => by
          have hc := contF (hA p a b c)
          have h1 := (hl' p a b c).ne'
          exact (((continuousAt_const.mul hc.fp1).add ((hc.fr.mul hc.fp2).div hc.fl h1)).sub
            (((hc.fr.mul hc.fp1).mul hc.flv).div (hc.fl.pow 2) (pow_ne_zero 2 h1))).div hc.fl h1)]
      with t a1 a2 a3 a4 a5
    refine ⟨a1, fun u v b1 b2 b3 => a2 (u, v) ⟨b1, b2, b3⟩, fun u v b1 b2 b3 b4 => ?_⟩
    have hE : (u, v) ∈ E := ⟨by show 0 ≤ u + v; linarith, b3⟩
    exact ⟨a3 (u, v) ⟨hE, b2, b4⟩, a4 (u, v) ⟨hE, b2, b4⟩, a5 (u, v) ⟨hE, b2, b4⟩⟩

/-- **The hypotheses `Maximal`, `ContDepAt`, `h0`, `h1` do not contradict each other**, and the
theorem is false without uniform asymptotic flatness: all other hypotheses hold for `fam`, the
critical parameter is `1/2`, and the critical solution is Minkowski space. -/
theorem fam_facts : (∀ t, (fam t).Maximal) ∧ (∀ t0, CauchyDev.ContDepAt fam t0) ∧
    (fam 0).Complete ∧ ¬ (fam 1).Complete ∧
    sSup {t ∈ Icc (0 : ℝ) 1 | (fam t).Complete} = 1 / 2 ∧
    (fam (1 / 2)).Complete ∧ ∀ us, ¬ (fam (1 / 2)).NakedSingularity us := by
  have hiff : ∀ t, (fam t).Complete ↔ t ≤ 1 / 2 := fun t => by
    unfold fam
    rw [frwC_complete_iff]
    constructor
    · intro h
      have := le_max_right 0 (t - 1 / 2)
      rw [h] at this
      linarith
    · intro h
      exact max_eq_left (by linarith)
  refine ⟨fun t => frwC_maximal _, fam_contDep, (hiff 0).2 (by norm_num), ?_, ?_,
    (hiff _).2 le_rfl, ?_⟩
  · rw [hiff]; norm_num
  · refine IsGreatest.csSup_eq ⟨⟨⟨by norm_num, by norm_num⟩, (hiff _).2 le_rfl⟩, ?_⟩
    rintro t ⟨_, ht⟩
    exact (hiff t).1 ht
  · intro us h
    have h0 : max (0 : ℝ) (1 / 2 - 1 / 2) = 0 := by norm_num
    have h1 : (us, us) ∈ (fam (1 / 2)).D := by
      show (us, us) ∈ dom (max 0 (1 / 2 - 1 / 2))
      rw [h0, dom_zero]
      have := h.pos
      exact ⟨by show 0 ≤ us + us; linarith, le_rfl⟩
    rw [h.domain] at h1
    exact lt_irrefl _ h1.2

/-- The members with `e > 0` are not asymptotically flat, because `∂_v r ≤ 0` on `Σ` for `s ≥ 2/e`.
So `AsympFlatWith` is the only hypothesis of the theorem that `fam` violates. -/
theorem frwC_not_af {e : ℝ} (he : 0 < e) {ω K s0 : ℝ} (hK : 1 ≤ K) :
    ¬ (frwC e he.le).AsympFlatWith ω K s0 := by
  intro h
  obtain ⟨y, hy1, hy2⟩ : ∃ y, s0 ≤ y ∧ 2 / e ≤ y :=
    ⟨max s0 (2 / e), le_max_left _ _, le_max_right _ _⟩
  have h1 := (h y hy1).1
  have h2 : (frwC e he.le).lam (-y) y = (2 - e * y) * s e (-y) y / 4 := by
    show (2 * A e (-y) y - e * xx (-y) y) * s e (-y) y / 4 = _
    unfold A xx
    ring
  have h3 : 0 < 1 / K := by positivity
  have h4 : 2 ≤ e * y := by
    have := (div_le_iff₀ he).1 hy2
    linarith
  have h5 : 0 ≤ s e (-y) y := by unfold s; positivity
  have h6 := mul_nonneg (sub_nonneg.2 h4) h5
  rw [h2] at h1
  linarith

/-- For `e > 0` the domain contains trapped spheres (`∂_v r < 0`, `∂_u r < 0` off the centre). -/
theorem frwC_trapped {e : ℝ} (he : 0 < e) : ∃ u v, (u, v) ∈ (frwC e he.le).D ∧ u < v ∧
    (frwC e he.le).lam u v < 0 ∧ (frwC e he.le).nu u v < 0 := by
  have h0 : 0 < 3 / e := by positivity
  have hA : A e (-(3 / e)) (3 / e) = 1 := by unfold A; ring
  have hs := s_pos (e := e) (u := -(3 / e)) (v := 3 / e) (by rw [hA]; norm_num)
  have hx : e * xx (-(3 / e)) (3 / e) = 3 := by unfold xx; field_simp; ring
  refine ⟨-(3 / e), 3 / e, ⟨⟨by show 0 ≤ -(3 / e) + 3 / e; linarith,
    by show -(3 / e) ≤ 3 / e; linarith⟩, by show 0 < A e (-(3 / e)) (3 / e); rw [hA]; norm_num⟩,
    by linarith, ?_, ?_⟩
  · show (2 * A e (-(3 / e)) (3 / e) - e * xx (-(3 / e)) (3 / e)) * s e (-(3 / e)) (3 / e) / 4 < 0
    rw [hA, hx]
    linarith
  · show -((2 * A e (-(3 / e)) (3 / e) + e * xx (-(3 / e)) (3 / e)) *
      s e (-(3 / e)) (3 / e) / 4) < 0
    rw [hA, hx]
    linarith

end ScalarCollapse.CauchyCritCheckFrw
