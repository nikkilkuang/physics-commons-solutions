import ScalarCollapse.LocLip

/-!
# Stability of the truncated system, and uniqueness
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Loc

variable {N U V : ℝ} {dψ : ℝ → ℝ} {l a l' a' : ℝ → ℝ → ℝ}

/-! ### Auxiliary lemmas: regions, slices, integrability -/

/-- The regions `QQ U V` are monotone in the corner. -/
private lemma QQ_sub {U' V' : ℝ} (h : (U', V') ∈ QQ U V) : QQ U' V' ⊆ QQ U V := by
  rintro ⟨u, v⟩ ⟨h1, h2, h3, h4⟩
  obtain ⟨_, k2, _, k4⟩ := h
  exact ⟨h1, h2.trans k2, h3, h4.trans k4⟩

private lemma CQ_mono {F : ℝ → ℝ → ℝ} {U' V' : ℝ} (hF : CQ F U V) (h : (U', V') ∈ QQ U V) :
    CQ F U' V' :=
  ContinuousOn.mono hF (QQ_sub h)

/-- The point `(s, v)` of the ingoing ray through `(u, v)`. -/
private lemma QQ_ray {u v s : ℝ} (h : (u, v) ∈ QQ U V) (hs : s ∈ Icc 1 u) : (s, v) ∈ QQ U V := by
  obtain ⟨_, h2, h3, h4⟩ := h
  exact ⟨hs.1, hs.2.trans h2, hs.2.trans h3, h4⟩

/-- The point `(u, y)` of the cone through `(u, v)`. -/
private lemma QQ_cone {u v y : ℝ} (h : (u, v) ∈ QQ U V) (hy : y ∈ Icc u v) : (u, y) ∈ QQ U V := by
  obtain ⟨h1, h2, _, h4⟩ := h
  exact ⟨h1, h2, hy.1, hy.2.trans h4⟩

/-- A continuous function on `QQ U V` is continuous along the cones. -/
private lemma CQ_slice {F : ℝ → ℝ → ℝ} (hF : CQ F U V) {u v : ℝ} (h : (u, v) ∈ QQ U V) :
    ContinuousOn (F u) (Icc u v) := by
  have hc : ContinuousOn (fun y : ℝ => ((u, y) : ℝ × ℝ)) (Icc u v) := by fun_prop
  exact ContinuousOn.comp (g := fun p : ℝ × ℝ => F p.1 p.2) hF hc (fun y hy => QQ_cone h hy)

/-- Integrals along the ingoing ray through `(u, v)`. -/
private lemma int_ray_congr {F G : ℝ → ℝ → ℝ} {u v : ℝ} (h : (u, v) ∈ QQ U V)
    (he : ∀ s, (s, v) ∈ QQ U V → F s v = G s v) :
    ∫ s in (1 : ℝ)..u, F s v = ∫ s in (1 : ℝ)..u, G s v := by
  refine intervalIntegral.integral_congr (fun s hs => ?_)
  rw [uIcc_of_le h.1] at hs
  exact he s (QQ_ray h hs)

private lemma int_FlT (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (hl : CQ l U V) (ha : CQ a U V)
    {u v : ℝ} (h : (u, v) ∈ QQ U V) :
    IntervalIntegrable (fun s => FlT N (l s) (a s) s v) volume 1 u := by
  have hc := cont_FlT hN h1 h2 hl ha
  exact intervalIntegrable_u hc.co hc.oo h.1 h.2.1 h.2.2.1 h.2.2.2

private lemma int_FaT (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (hl : CQ l U V) (ha : CQ a U V)
    {u v : ℝ} (h : (u, v) ∈ QQ U V) :
    IntervalIntegrable (fun s => FaT N (l s) (a s) s v) volume 1 u := by
  have hc := cont_FaT hN h1 h2 hl ha
  exact intervalIntegrable_u hc.co hc.oo h.1 h.2.1 h.2.2.1 h.2.2.2

/-! ### Auxiliary lemmas: the functionals only use the values on the cone -/

section congr
variable {f b f' b' : ℝ → ℝ} {u v : ℝ}

private lemma sR_congr (hf : ∀ y ∈ Icc u v, f' y = f y) {y : ℝ} (hy : y ∈ Icc u v) :
    sR f' u y = sR f u y := by
  unfold sR
  refine intervalIntegral.integral_congr (fun x hx => ?_)
  rw [uIcc_of_le hy.1] at hx
  exact hf x ⟨hx.1, hx.2.trans hy.2⟩

private lemma sT_congr (hf : ∀ y ∈ Icc u v, f' y = f y) (hb : ∀ y ∈ Icc u v, b' y = b y) {y : ℝ}
    (hy : y ∈ Icc u v) : sT f' b' u y = sT f b u y := by
  have hI : ∫ x in u..y, sR f' u x * b' x * f' x = ∫ x in u..y, sR f u x * b x * f x := by
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le hy.1] at hx
    have hx' : x ∈ Icc u v := ⟨hx.1, hx.2.trans hy.2⟩
    show sR f' u x * b' x * f' x = sR f u x * b x * f x
    rw [sR_congr hf hx', hf x hx', hb x hx']
  unfold sT
  rw [sR_congr hf hy, hI]

private lemma sG_congr (hf : ∀ y ∈ Icc u v, f' y = f y) (hb : ∀ y ∈ Icc u v, b' y = b y) {y : ℝ}
    (hy : y ∈ Icc u v) : sG f' b' u y = sG f b u y := by
  have hI : ∫ x in u..y, sT f' b' u x ^ 2 * f' x / sR f' u x =
      ∫ x in u..y, sT f b u x ^ 2 * f x / sR f u x := by
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le hy.1] at hx
    have hx' : x ∈ Icc u v := ⟨hx.1, hx.2.trans hy.2⟩
    show sT f' b' u x ^ 2 * f' x / sR f' u x = sT f b u x ^ 2 * f x / sR f u x
    rw [sT_congr hf hb hx', sR_congr hf hx', hf x hx']
  unfold sG
  rw [hI]

private lemma sH_congr (hf : ∀ y ∈ Icc u v, f' y = f y) (hb : ∀ y ∈ Icc u v, b' y = b y) {y : ℝ}
    (hy : y ∈ Icc u v) : sH f' b' u y = sH f b u y := by
  have hI : ∫ x in u..y, sG f' b' u x * sT f' b' u x ^ 2 * f' x =
      ∫ x in u..y, sG f b u x * sT f b u x ^ 2 * f x := by
    refine intervalIntegral.integral_congr (fun x hx => ?_)
    rw [uIcc_of_le hy.1] at hx
    have hx' : x ∈ Icc u v := ⟨hx.1, hx.2.trans hy.2⟩
    show sG f' b' u x * sT f' b' u x ^ 2 * f' x = sG f b u x * sT f b u x ^ 2 * f x
    rw [sG_congr hf hb hx', sT_congr hf hb hx', hf x hx']
  unfold sH
  rw [sR_congr hf hy, hI]

private lemma Fl_congr (huv : u ≤ v) (hf : ∀ y ∈ Icc u v, f' y = f y)
    (hb : ∀ y ∈ Icc u v, b' y = b y) : Fl f' b' u v = Fl f b u v := by
  have hv : v ∈ Icc u v := ⟨huv, le_rfl⟩
  have hu : u ∈ Icc u v := ⟨le_rfl, huv⟩
  unfold Fl
  rw [sH_congr hf hb hv, hf v hv, hf u hu]

private lemma Fa_congr (huv : u ≤ v) (hf : ∀ y ∈ Icc u v, f' y = f y)
    (hb : ∀ y ∈ Icc u v, b' y = b y) : Fa f' b' u v = Fa f b u v := by
  have hv : v ∈ Icc u v := ⟨huv, le_rfl⟩
  have hu : u ∈ Icc u v := ⟨le_rfl, huv⟩
  unfold Fa
  rw [sH_congr hf hb hv, sG_congr hf hb hv, sT_congr hf hb hv, sR_congr hf hv, hf u hu, hb v hv]

end congr

/-! ### Stability -/

/-- The integral inequality with the weight `e^{2k(s-1)}`, `k = K + 1`. -/
private lemma weighted_int {K M u : ℝ} (hM : 0 ≤ M) (hu : 1 ≤ u) {f : ℝ → ℝ}
    (hf : ∀ s ∈ Icc 1 u, |f s| ≤ K * (M * Real.exp (2 * (K + 1) * (s - 1)))) :
    |∫ s in (1 : ℝ)..u, f s| ≤ M / 2 * Real.exp (2 * (K + 1) * (u - 1)) := by
  have hd : ∀ s ∈ uIcc 1 u, HasDerivAt (fun s => M / 2 * Real.exp (2 * (K + 1) * (s - 1)))
      ((K + 1) * (M * Real.exp (2 * (K + 1) * (s - 1)))) s := by
    intro s _
    have h1 : HasDerivAt (fun s : ℝ => 2 * (K + 1) * (s - 1)) (2 * (K + 1)) s := by
      simpa using ((hasDerivAt_id s).sub_const 1).const_mul (2 * (K + 1))
    refine (h1.exp.const_mul (M / 2)).congr_deriv ?_
    ring
  have hi : IntervalIntegrable (fun s => (K + 1) * (M * Real.exp (2 * (K + 1) * (s - 1))))
      volume 1 u := by
    apply Continuous.intervalIntegrable
    fun_prop
  have hle : ‖∫ s in (1 : ℝ)..u, f s‖ ≤
      ∫ s in (1 : ℝ)..u, (K + 1) * (M * Real.exp (2 * (K + 1) * (s - 1))) := by
    refine intervalIntegral.norm_integral_le_of_norm_le hu (Eventually.of_forall fun s hs => ?_) hi
    have h0 : 0 ≤ M * Real.exp (2 * (K + 1) * (s - 1)) := by positivity
    have h1 := hf s ⟨hs.1.le, hs.2⟩
    rw [Real.norm_eq_abs]
    linarith
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd hi, Real.norm_eq_abs] at hle
  have h0 : 0 ≤ M / 2 * Real.exp (2 * (K + 1) * (1 - 1)) := by positivity
  linarith

/-- Solutions of the truncated system depend on the data in a Lipschitz way. -/
theorem stab (hN : 1 ≤ N) (V : ℝ) : ∃ K, 0 ≤ K ∧
    ∀ (U δ : ℝ) (dψ dψ' : ℝ → ℝ) (l a l' a' : ℝ → ℝ → ℝ), 1 ≤ U → U ≤ V →
      TSol N dψ U V l a → TSol N dψ' U V l' a' →
      (∀ v ∈ Icc 1 V, |4 * dψ v - 4 * dψ' v| ≤ δ) →
      ∀ u v, (u, v) ∈ QQ U V → |l u v - l' u v| ≤ K * δ ∧ |a u v - a' u v| ≤ K * δ := by
  obtain ⟨K, hK, hlip⟩ := lip_trunc hN (V - 1)
  refine ⟨2 * Real.exp (2 * (K + 1) * (V - 1)), by positivity, ?_⟩
  intro U δ dψ dψ' l a l' a' h1 h2 H H' hδ
  have hV : 1 ≤ V := h1.trans h2
  have hδ0 : 0 ≤ δ := (abs_nonneg _).trans (hδ 1 ⟨le_rfl, hV⟩)
  -- the maximum of the weighted difference
  have hcl : ContinuousOn (fun p : ℝ × ℝ => l p.1 p.2 - l' p.1 p.2) (QQ U V) :=
    ContinuousOn.sub H.cont_l H'.cont_l
  have hca : ContinuousOn (fun p : ℝ × ℝ => a p.1 p.2 - a' p.1 p.2) (QQ U V) :=
    ContinuousOn.sub H.cont_a H'.cont_a
  have hcE : ContinuousOn (fun p : ℝ × ℝ => Real.exp (2 * (K + 1) * (p.1 - 1))) (QQ U V) := by
    fun_prop
  have hw : ContinuousOn (fun p : ℝ × ℝ =>
      max |l p.1 p.2 - l' p.1 p.2| |a p.1 p.2 - a' p.1 p.2| /
        Real.exp (2 * (K + 1) * (p.1 - 1))) (QQ U V) :=
    (hcl.abs.sup hca.abs).div hcE (fun p _ => (Real.exp_pos _).ne')
  obtain ⟨⟨u₀, v₀⟩, hp, hmax⟩ := (isCompact_QQ U V).exists_isMaxOn
    ⟨((1 : ℝ), (1 : ℝ)), ⟨le_rfl, h1, le_rfl, hV⟩⟩ hw
  obtain ⟨M, hMdef⟩ : ∃ M, M = max |l u₀ v₀ - l' u₀ v₀| |a u₀ v₀ - a' u₀ v₀| /
      Real.exp (2 * (K + 1) * (u₀ - 1)) := ⟨_, rfl⟩
  have hM0 : 0 ≤ M := by
    rw [hMdef]
    exact div_nonneg ((abs_nonneg _).trans (le_max_left _ _)) (Real.exp_pos _).le
  have hbd : ∀ x y, (x, y) ∈ QQ U V →
      max |l x y - l' x y| |a x y - a' x y| ≤ M * Real.exp (2 * (K + 1) * (x - 1)) := by
    intro x y hxy
    have h : max |l x y - l' x y| |a x y - a' x y| / Real.exp (2 * (K + 1) * (x - 1)) ≤ M := by
      rw [hMdef]
      exact isMaxOn_iff.1 hmax (x, y) hxy
    exact (div_le_iff₀ (Real.exp_pos _)).1 h
  -- the right sides of the equations
  have hrhs : ∀ x y, (x, y) ∈ QQ U V → ∀ s ∈ Icc 1 x,
      |FlT N (l s) (a s) s y - FlT N (l' s) (a' s) s y| ≤
        K * (M * Real.exp (2 * (K + 1) * (s - 1))) ∧
      |FaT N (l s) (a s) s y - FaT N (l' s) (a' s) s y| ≤
        K * (M * Real.exp (2 * (K + 1) * (s - 1))) := by
    intro x y hxy s hs
    have hsy : (s, y) ∈ QQ U V := QQ_ray hxy hs
    have h := hlip s y (M * Real.exp (2 * (K + 1) * (s - 1))) (l s) (a s) (l' s) (a' s)
      hsy.2.2.1 (sub_le_sub hsy.2.2.2 hsy.1) (CQ_slice H.cont_l hsy) (CQ_slice H.cont_a hsy)
      (CQ_slice H'.cont_l hsy) (CQ_slice H'.cont_a hsy)
      (fun z hz => max_le_iff.1 (hbd s z (QQ_cone hsy hz)))
    exact ⟨h.1, h.2.1⟩
  -- the integrated equations
  have hest : ∀ x y, (x, y) ∈ QQ U V →
      max |l x y - l' x y| |a x y - a' x y| ≤
        δ + M / 2 * Real.exp (2 * (K + 1) * (x - 1)) := by
    intro x y hxy
    have hx : 1 ≤ x := hxy.1
    have hy : y ∈ Icc 1 V := ⟨hx.trans hxy.2.2.1, hxy.2.2.2⟩
    refine max_le ?_ ?_
    · have h := weighted_int hM0 hx (fun s hs => (hrhs x y hxy s hs).1)
      rw [intervalIntegral.integral_sub (int_FlT hN h1 h2 H.cont_l H.cont_a hxy)
        (int_FlT hN h1 h2 H'.cont_l H'.cont_a hxy)] at h
      rw [H.int_l x y hxy, H'.int_l x y hxy, add_sub_add_left_eq_sub]
      linarith
    · have h := weighted_int hM0 hx (fun s hs => (hrhs x y hxy s hs).2)
      rw [intervalIntegral.integral_sub (int_FaT hN h1 h2 H.cont_l H.cont_a hxy)
        (int_FaT hN h1 h2 H'.cont_l H'.cont_a hxy)] at h
      rw [H.int_a x y hxy, H'.int_a x y hxy, add_sub_add_comm]
      exact (abs_add_le _ _).trans (add_le_add (hδ y hy) h)
  -- the value of the maximum
  have hM : M ≤ 2 * δ := by
    have hE1 : 1 ≤ Real.exp (2 * (K + 1) * (u₀ - 1)) := by
      apply Real.one_le_exp
      have : 0 ≤ u₀ - 1 := sub_nonneg.2 hp.1
      positivity
    have h := hest u₀ v₀ hp
    have h' : M * Real.exp (2 * (K + 1) * (u₀ - 1)) =
        max |l u₀ v₀ - l' u₀ v₀| |a u₀ v₀ - a' u₀ v₀| := by
      rw [hMdef, div_mul_cancel₀ _ (Real.exp_pos _).ne']
    rw [← h'] at h
    have h3 : M / 2 * Real.exp (2 * (K + 1) * (u₀ - 1)) ≤ δ := by linarith
    have h4 : M / 2 * 1 ≤ M / 2 * Real.exp (2 * (K + 1) * (u₀ - 1)) :=
      mul_le_mul_of_nonneg_left hE1 (by positivity)
    linarith
  intro u v huv
  have hEV : Real.exp (2 * (K + 1) * (u - 1)) ≤ Real.exp (2 * (K + 1) * (V - 1)) := by
    apply Real.exp_le_exp.2
    have h3 : u - 1 ≤ V - 1 := sub_le_sub_right (huv.2.1.trans h2) 1
    exact mul_le_mul_of_nonneg_left h3 (by positivity)
  have hfin : max |l u v - l' u v| |a u v - a' u v| ≤
      2 * Real.exp (2 * (K + 1) * (V - 1)) * δ := by
    calc max |l u v - l' u v| |a u v - a' u v|
        ≤ M * Real.exp (2 * (K + 1) * (u - 1)) := hbd u v huv
      _ ≤ 2 * δ * Real.exp (2 * (K + 1) * (V - 1)) :=
          mul_le_mul hM hEV (Real.exp_pos _).le (by positivity)
      _ = 2 * Real.exp (2 * (K + 1) * (V - 1)) * δ := by ring
  exact max_le_iff.1 hfin

lemma TSol.mono {U' V' : ℝ} (H : TSol N dψ U V l a) (h : (U', V') ∈ QQ U V) :
    TSol N dψ U' V' l a where
  cont_l := CQ_mono H.cont_l h
  cont_a := CQ_mono H.cont_a h
  int_l u v huv := H.int_l u v (QQ_sub h huv)
  int_a u v huv := H.int_a u v (QQ_sub h huv)

lemma TSol.unique (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (H : TSol N dψ U V l a)
    (H' : TSol N dψ U V l' a') {u v : ℝ} (h : (u, v) ∈ QQ U V) :
    l u v = l' u v ∧ a u v = a' u v := by
  obtain ⟨K, _, hK⟩ := stab hN V
  have h3 := hK U 0 dψ dψ l a l' a' h1 h2 H H' (fun v _ => by simp) u v h
  rw [mul_zero] at h3
  exact ⟨sub_eq_zero.1 (abs_nonpos_iff.1 h3.1), sub_eq_zero.1 (abs_nonpos_iff.1 h3.2)⟩

/-- `l` only decreases. -/
lemma TSol.le_half (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (H : TSol N dψ U V l a) {u v : ℝ}
    (h : (u, v) ∈ QQ U V) : l u v ≤ 1 / 2 := by
  have hA := adm_trunc hN h1 h2 H.cont_l H.cont_a
  have h3 : 0 ≤ ∫ s in (1 : ℝ)..u, -FlT N (l s) (a s) s v := by
    refine intervalIntegral.integral_nonneg h.1 (fun s hs => ?_)
    have h4 := hA.hh_nonneg (QQ_ray h hs)
    have h5 := (tl_pos hN (l s v)).2.1
    have h6 := (tl_pos hN (l s s)).2.1
    show 0 ≤ -(-(tl N (l s v) * tl N (l s s) *
      hh (fun u y => tl N (l u y)) (fun u y => ta N (a u y)) s v))
    rw [neg_neg]
    positivity
  rw [intervalIntegral.integral_neg] at h3
  rw [H.int_l u v h]
  linarith

lemma RSol.mono {U' V' : ℝ} (H : RSol dψ U V l a) (h : (U', V') ∈ QQ U V) :
    RSol dψ U' V' l a where
  toAdm := H.toAdm.mono h
  int_l u v huv := H.int_l u v (QQ_sub h huv)
  int_a u v huv := H.int_a u v (QQ_sub h huv)

lemma RSol.congr (H : RSol dψ U V l a)
    (h : ∀ u v, (u, v) ∈ QQ U V → l' u v = l u v ∧ a' u v = a u v) : RSol dψ U V l' a' where
  one_le := H.one_le
  le := H.le
  cont_l := H.cont_l.congr (fun u v huv => (h u v huv).1)
  cont_a := H.cont_a.congr (fun u v huv => (h u v huv).2)
  pos u v huv := by
    rw [(h u v huv).1]
    exact H.pos u v huv
  int_l u v huv := by
    have hI : ∫ s in (1 : ℝ)..u, Fl (l' s) (a' s) s v = ∫ s in (1 : ℝ)..u, Fl (l s) (a s) s v :=
      int_ray_congr huv (fun s hs => Fl_congr hs.2.2.1 (fun y hy => (h s y (QQ_cone hs hy)).1)
        (fun y hy => (h s y (QQ_cone hs hy)).2))
    rw [(h u v huv).1, H.int_l u v huv, hI]
  int_a u v huv := by
    have hI : ∫ s in (1 : ℝ)..u, Fa (l' s) (a' s) s v = ∫ s in (1 : ℝ)..u, Fa (l s) (a s) s v :=
      int_ray_congr huv (fun s hs => Fa_congr hs.2.2.1 (fun y hy => (h s y (QQ_cone hs hy)).1)
        (fun y hy => (h s y (QQ_cone hs hy)).2))
    rw [(h u v huv).2, H.int_a u v huv, hI]

lemma RSol.le_half (H : RSol dψ U V l a) {u v : ℝ} (h : (u, v) ∈ QQ U V) : l u v ≤ 1 / 2 := by
  have h3 : 0 ≤ ∫ s in (1 : ℝ)..u, -Fl (l s) (a s) s v := by
    refine intervalIntegral.integral_nonneg h.1 (fun s hs => ?_)
    have hsv := QQ_ray h hs
    have h4 := H.toAdm.hh_nonneg hsv
    have h5 := H.pos s v hsv
    have h6 := H.pos s s (QQ_cone hsv ⟨le_rfl, hsv.2.2.1⟩)
    show 0 ≤ -(-(l s v * l s s * hh l a s v))
    rw [neg_neg]
    positivity
  rw [intervalIntegral.integral_neg] at h3
  rw [H.int_l u v h]
  linarith

/-- If the bounds hold, the truncated right sides are the right sides. -/
private lemma trunc_eq (hb : ∀ u v, (u, v) ∈ QQ U V → 1 / N ≤ l u v ∧ |a u v| ≤ N)
    (hl : ∀ u v, (u, v) ∈ QQ U V → l u v ≤ 1 / 2) {u v : ℝ} (h : (u, v) ∈ QQ U V) :
    FlT N (l u) (a u) u v = Fl (l u) (a u) u v ∧ FaT N (l u) (a u) u v = Fa (l u) (a u) u v := by
  have h1 : ∀ y ∈ Icc u v, tl N (l u y) = l u y := by
    intro y hy
    have hy' := QQ_cone h hy
    exact tl_eq (hb u y hy').1 ((hl u y hy').trans (by norm_num))
  have h2 : ∀ y ∈ Icc u v, ta N (a u y) = a u y := fun y hy => ta_eq (hb u y (QQ_cone h hy)).2
  exact ⟨Fl_congr h.2.2.1 h1 h2, Fa_congr h.2.2.1 h1 h2⟩

/-- A solution satisfies the truncated system if the bounds hold. -/
lemma RSol.toTSol (hN : 1 ≤ N) (H : RSol dψ U V l a)
    (hb : ∀ u v, (u, v) ∈ QQ U V → 1 / N ≤ l u v ∧ |a u v| ≤ N) : TSol N dψ U V l a := by
  have _ := hN -- not needed
  refine ⟨H.cont_l, H.cont_a, fun u v huv => ?_, fun u v huv => ?_⟩
  · rw [int_ray_congr (F := fun s v => FlT N (l s) (a s) s v)
      (G := fun s v => Fl (l s) (a s) s v) huv
      (fun s hs => (trunc_eq hb (fun _ _ h => H.le_half h) hs).1)]
    exact H.int_l u v huv
  · rw [int_ray_congr (F := fun s v => FaT N (l s) (a s) s v)
      (G := fun s v => Fa (l s) (a s) s v) huv
      (fun s hs => (trunc_eq hb (fun _ _ h => H.le_half h) hs).2)]
    exact H.int_a u v huv

/-- A solution of the truncated system is a solution if the bounds hold. -/
lemma TSol.toRSol (hN : 1 ≤ N) (h1 : 1 ≤ U) (h2 : U ≤ V) (H : TSol N dψ U V l a)
    (hb : ∀ u v, (u, v) ∈ QQ U V → 1 / N ≤ l u v ∧ |a u v| ≤ N) : RSol dψ U V l a where
  one_le := h1
  le := h2
  cont_l := H.cont_l
  cont_a := H.cont_a
  pos u v huv := lt_of_lt_of_le (by positivity) (hb u v huv).1
  int_l u v huv := by
    rw [← int_ray_congr (F := fun s v => FlT N (l s) (a s) s v)
      (G := fun s v => Fl (l s) (a s) s v) huv
      (fun s hs => (trunc_eq hb (fun _ _ h => H.le_half hN h1 h2 h) hs).1)]
    exact H.int_l u v huv
  int_a u v huv := by
    rw [← int_ray_congr (F := fun s v => FaT N (l s) (a s) s v)
      (G := fun s v => Fa (l s) (a s) s v) huv
      (fun s hs => (trunc_eq hb (fun _ _ h => H.le_half hN h1 h2 h) hs).2)]
    exact H.int_a u v huv

lemma RSol.exists_bound (H : RSol dψ U V l a) : ∃ N0, 1 ≤ N0 ∧ ∀ N, N0 ≤ N →
    ∀ u v, (u, v) ∈ QQ U V → 1 / N < l u v ∧ |a u v| < N := by
  obtain ⟨c, C, hc, hb⟩ := H.toAdm.bounds
  refine ⟨max 1 (max (2 / c) (C + 1)), le_max_left _ _, ?_⟩
  intro N hN u v huv
  have hN1 : 1 ≤ N := (le_max_left _ _).trans hN
  have hN2 : 2 / c ≤ N := (le_max_left _ _).trans ((le_max_right _ _).trans hN)
  have hN3 : C + 1 ≤ N := (le_max_right _ _).trans ((le_max_right _ _).trans hN)
  have hN0 : 0 < N := lt_of_lt_of_le one_pos hN1
  obtain ⟨h1, _, h3⟩ := hb u v huv
  refine ⟨?_, by linarith⟩
  refine lt_of_lt_of_le ?_ h1
  rw [div_le_iff₀ hc] at hN2
  rw [div_lt_iff₀ hN0]
  linarith

/-- Uniqueness -/
theorem RSol.unique {U' V' : ℝ} (H : RSol dψ U V l a) (H' : RSol dψ U' V' l' a') {u v : ℝ}
    (h : (u, v) ∈ QQ U V) (h' : (u, v) ∈ QQ U' V') : l u v = l' u v ∧ a u v = a' u v := by
  have G := H.mono h
  have G' := H'.mono h'
  obtain ⟨N0, hN0, hb⟩ := G.exists_bound
  obtain ⟨N0', _, hb'⟩ := G'.exists_bound
  have hN : 1 ≤ max N0 N0' := hN0.trans (le_max_left _ _)
  have T : TSol (max N0 N0') dψ u v l a := G.toTSol hN (fun x y hxy =>
    ⟨(hb _ (le_max_left _ _) x y hxy).1.le, (hb _ (le_max_left _ _) x y hxy).2.le⟩)
  have T' : TSol (max N0 N0') dψ u v l' a' := G'.toTSol hN (fun x y hxy =>
    ⟨(hb' _ (le_max_right _ _) x y hxy).1.le, (hb' _ (le_max_right _ _) x y hxy).2.le⟩)
  exact TSol.unique hN h.1 h.2.2.1 T T' ⟨h.1, le_rfl, h.2.2.1, le_rfl⟩

end Loc
end ScalarCollapse
