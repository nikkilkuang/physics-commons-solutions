import Mathlib

/-! The coupled radial comparison for rigid slow rotation, in inward logarithmic radius.
The physical reduction of the Einstein--Euler equations is given in section 4 of the manuscript. -/

open Set Filter
open scoped Topology

noncomputable section
namespace HartleQuadrupole

private def bern (a b c d x : ℝ) : ℝ :=
  a*(1-x)^3 + 3*b*x*(1-x)^2 + 3*c*x^2*(1-x) + d*x^3

private lemma bern_nonneg {a b c d x : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (hx : 0 ≤ x) (hx' : x ≤ 1) : 0 ≤ bern a b c d x := by
  have : 0 ≤ 1-x := sub_nonneg.mpr hx'
  unfold bern
  positivity

private def quadA (c z rat : ℝ) : ℝ :=
  (1-2*c)/(24*c^2*(c+z))*(c^2+2*c+z+(1+2*c)*(c-z)*rat)

private def quadB (c z : ℝ) : ℝ :=
  (1+1/c-(1-2*c)/(2*(c+z)))/3

private def quadC (c z : ℝ) : ℝ :=
  (c+z)/(1-2*c) + 1/(2*(c+z)) + (1-2*c)/(2*(c+z))*(1+(c+z)/(1-2*c))

set_option maxHeartbeats 1500000 in
private lemma table_lo (c z : ℝ) (hc : 0 < c) (hcc : c < 4/9)
    (hz : 0 ≤ z) (hzc : z ≤ c) :
    0 < 4*quadA c z 0*quadC c z - (quadB c z)^2 := by
  let u := 9*c/4
  let v := z/c
  have hu : 0 ≤ u := by dsimp [u]; positivity
  have hu' : u ≤ 1 := by dsimp [u]; linarith
  have hv : 0 ≤ v := div_nonneg hz hc.le
  have hv' : v ≤ 1 := (div_le_one hc).mpr hzc
  let cert := bern (bern 24636 29010 33384 37758 v) (bern 16536 19506 22368 25122 v)
                   (bern 8580 10482 12648 15942 v) (bern 0 530 2304 7914 v) u
  have hcert : 0 ≤ cert := by
    dsimp only [cert]
    apply bern_nonneg (hx := hu) (hx' := hu')
    all_goals apply bern_nonneg (hx := hv) (hx' := hv') <;> norm_num
  have hc0 := ne_of_gt hc
  have hb : 1-2*c ≠ 0 := by linarith
  have hd : c+z ≠ 0 := by linarith
  have ident : 2187*(36*c*(c+z)^2)*(4*quadA c z 0*quadC c z-(quadB c z)^2)
      = 1608+cert := by
    dsimp [cert, bern, u, v, quadA, quadB, quadC]
    field_simp [hc0, hb, hd]
    ring_nf
    field_simp [show 1-c*2 ≠ 0 by linarith]
    ring
  exact pos_of_mul_pos_right (by linarith [ident] :
    0 < 2187*(36*c*(c+z)^2)*(4*quadA c z 0*quadC c z-(quadB c z)^2)) (by positivity)

set_option maxHeartbeats 1500000 in
private lemma table_hi (c z : ℝ) (hc : 0 < c) (hcc : c < 4/9)
    (hzc : c ≤ z) (hz3 : z ≤ 3*c) :
    0 < 4*quadA c z (1/2)*quadC c z - (quadB c z)^2 := by
  let u := 9*c/4
  let v := (z-c)/(2*c)
  have hu : 0 ≤ u := by dsimp [u]; positivity
  have hu' : u ≤ 1 := by dsimp [u]; linarith
  have hv : 0 ≤ v := div_nonneg (sub_nonneg.mpr hzc) (by positivity)
  have hv' : v ≤ 1 := (div_le_one (by positivity : 0 < 2*c)).mpr (by linarith)
  let cert := bern (bern 29844 34218 38592 42966 v) (bern 17208 18342 18396 17370 v)
                   (bern 8028 10242 13368 20862 v) (bern 0 3774 9428 18114 v) u
  have hcert : 0 ≤ cert := by
    dsimp only [cert]
    apply bern_nonneg (hx := hu) (hx' := hu')
    all_goals apply bern_nonneg (hx := hv) (hx' := hv') <;> norm_num
  have hc0 := ne_of_gt hc
  have hb : 1-2*c ≠ 0 := by linarith
  have hd : c+z ≠ 0 := by linarith
  have ident : 2187*(36*c*(c+z)^2)*(4*quadA c z (1/2)*quadC c z-(quadB c z)^2)
      = 9522+cert := by
    dsimp [cert, bern, u, v, quadA, quadB, quadC]
    field_simp [hc0, hb, hd]
    ring_nf
    field_simp [show 1-c*2 ≠ 0 by linarith]
    ring
  exact pos_of_mul_pos_right (by linarith [ident] :
    0 < 2187*(36*c*(c+z)^2)*(4*quadA c z (1/2)*quadC c z-(quadB c z)^2)) (by positivity)


/-- The strict inward source of the transformed lapse equation, (28). -/
private theorem lapseForcing_pos {c z t e : ℝ} (hc : 0 < c) (hcc : c < 4/9)
    (hz : 0 ≤ z) (htz : z ≤ t) (ht : t ≤ 3*c) (hy : 0 < t+z) :
    0 < quadA c z (z/(t+z))*e^2 - quadB c z*e + quadC c z := by
  have hb : 0 < 1-2*c := by linarith
  have hd : 0 < c+z := by linarith
  have hz3 : z ≤ 3*c := htz.trans ht
  have hr : 0 ≤ z/(t+z) := div_nonneg hz hy.le
  have hr' : z/(t+z) ≤ 1/2 := (div_le_iff₀ hy).mpr (by linarith)
  have hC : 0 < quadC c z := by unfold quadC; positivity
  have hQ : 0 < 4*quadA c z (z/(t+z))*quadC c z - (quadB c z)^2 := by
    rcases le_total z c with h | h
    · have hA : quadA c z 0 ≤ quadA c z (z/(t+z)) := by
        unfold quadA
        have : 0 ≤ c-z := sub_nonneg.mpr h
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        simpa only [mul_zero, add_zero, le_add_iff_nonneg_right] using
          (mul_nonneg (mul_nonneg (by positivity : 0 ≤ 1+2*c) this) hr)
      nlinarith [table_lo c z hc hcc hz h, mul_nonneg (sub_nonneg.mpr hA) hC.le]
    · have hA : quadA c z (1/2) ≤ quadA c z (z/(t+z)) := by
        unfold quadA
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        apply add_le_add_right
        exact mul_le_mul_of_nonpos_left hr' (mul_nonpos_of_nonneg_of_nonpos
          (by positivity) (sub_nonpos.mpr h))
      nlinarith [table_hi c z hc hcc h hz3, mul_nonneg (sub_nonneg.mpr hA) hC.le]
  have hAC : 0 < quadA c z (z/(t+z))*quadC c z := by nlinarith [sq_nonneg (quadB c z)]
  have hA := pos_of_mul_pos_left hAC hC.le
  have heq : 4*quadA c z (z/(t+z))*(quadA c z (z/(t+z))*e^2 - quadB c z*e + quadC c z)
      = (2*quadA c z (z/(t+z))*e - quadB c z)^2 +
        (4*quadA c z (z/(t+z))*quadC c z - (quadB c z)^2) := by ring
  apply pos_of_mul_pos_right (a := 4*quadA c z (z/(t+z)))
  · rw [heq]; positivity
  · positivity

private def coupling (c z t : ℝ) : ℝ :=
  (4*c^2-11*c*z-3*z^2+6*z+t*(2-3*c+z))/(2*(c+z)^2)

private lemma coupling_pos {c z t : ℝ} (hc : 0 < c) (hcc : c < 4/9)
    (hz : 0 ≤ z) (htz : z ≤ t) (ht : t ≤ 3*c) (hstrong : 2/5 ≤ c → z ≤ c) :
    0 < coupling c z t := by
  have hterm := mul_nonneg (sub_nonneg.mpr htz) (by linarith : 0 ≤ 2-3*c+z)
  have hc2 := sq_pos_of_pos hc
  apply div_pos _ (by positivity)
  by_cases h : c ≤ 2/5
  · nlinarith [mul_nonneg hz (show 0 ≤ 3*c-z by linarith),
               mul_nonneg hz (show 0 ≤ 8-20*c by linarith)]
  · have hzc := hstrong (le_of_not_ge h)
    nlinarith [mul_nonneg hz (sub_nonneg.mpr hzc),
               mul_nonneg hz (show 0 ≤ 8-16*c by linarith)]

private def sideSource (c z t e : ℝ) : ℝ :=
  1+(c+z)/(1-2*c)+e/3-2*(z/(t+z))*((1-2*c)*e^2/(24*c))

/-- The strictly inward forcing of the second comparison equation, in units of S₂. -/
private theorem sideForcing_pos {c z t e : ℝ} (hc : 0 < c) (hcc : c < 4/9)
    (hz : 0 ≤ z) (htz : z ≤ t) (ht : t ≤ 3*c) (hy : 0 < t+z)
    (he : 0 ≤ e) (he' : e ≤ (12/5)*(c+z)/(1-2*c)) :
    0 < sideSource c z t e := by
  have hb : 0 < 1-2*c := by linarith
  have hd : 0 < c+z := by linarith
  have hr' : 2*(z/(t+z)) ≤ 1 := by
    have := (div_le_iff₀ hy).mpr (show z ≤ (1/2)*(t+z) by linarith)
    linarith
  have h1 : (1-2*c)*e^2/(24*c) ≤ (24/25)*((c+z)/(1-2*c)) := by
    have hbe : e*(1-2*c) ≤ 12/5*(c+z) := (le_div_iff₀ hb).mp he'
    have hs := mul_self_le_mul_self (mul_nonneg he hb.le) hbe
    have hf := mul_nonneg (sub_nonneg.mpr (htz.trans ht)) hd.le
    rw [div_le_iff₀ (by positivity : 0 < 24*c)]
    field_simp [ne_of_gt hb]
    nlinarith
  have h2 := mul_le_mul_of_nonneg_right hr'
    (by positivity : 0 ≤ (1-2*c)*e^2/(24*c))
  have h3 : 0 < (c+z)/(1-2*c) := div_pos hd hb
  unfold sideSource
  linarith



private lemma deriv_nonpos_at_left_min {f : ℝ → ℝ} {a x b f' : ℝ}
    (ha : a < x) (hb : x ≤ b) (hmin : ∀ y ∈ Icc a b, f x ≤ f y)
    (hf : HasDerivAt f f' x) : f' ≤ 0 := by
  apply le_of_tendsto (hf.tendsto_slope.mono_left (nhdsLT_le_nhdsNE x))
  have hleft : ∀ᶠ y in 𝓝[<] x, y < x := self_mem_nhdsWithin
  have hright : ∀ᶠ y in 𝓝[<] x, a < y :=
    mem_nhdsWithin_of_mem_nhds (Ioi_mem_nhds ha)
  filter_upwards [hleft, hright] with y hy hya
  rw [slope_def_field]
  exact div_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (hmin y ⟨hya.le, hy.le.trans hb⟩))
    (sub_nonpos.mpr hy.le)

private lemma bad_min_deriv {x T K : ℝ} {f g a b F : ℝ → ℝ} (wx : 0 < x)
    (xt : x ≤ T) (hab : a x+b x < K) (hb : 0 ≤ b x) (hF : 0 ≤ F x)
    (hneg : Real.exp (-K*x)*f x < 0)
    (hfg : Real.exp (-K*x)*f x ≤ Real.exp (-K*x)*g x)
    (hmin : ∀ y ∈ Icc 0 T, Real.exp (-K*x)*f x ≤ Real.exp (-K*y)*f y)
    (hd : HasDerivAt f (a x*f x+b x*g x+F x) x) : False := by
  have hw := Real.exp_pos (-K*x)
  have hfn : f x < 0 := by
    by_contra! hn
    exact hneg.not_ge (mul_nonneg hw.le hn)
  have hcmp := (mul_le_mul_iff_right₀ hw).mp hfg
  have hpos : 0 < (-K)*(f x)+(a x*f x+b x*g x+F x) := by
    nlinarith [mul_pos_of_neg_of_neg (sub_neg.mpr hab) hfn, mul_nonneg hb (sub_nonneg.mpr hcmp)]
  have expd := (hasDerivAt_const_mul (-K) (x := x)).exp
  have hle := deriv_nonpos_at_left_min wx xt hmin (expd.mul hd)
  nlinarith [mul_pos hw hpos]

/-- On a finite interval a two-component cooperative system preserves the
closed positive quadrant, including a zero initial derivative at the surface. -/
private theorem quadrant {f g a b c d F G : ℝ → ℝ} {T K : ℝ} (hT : 0 ≤ T)
    (hfc : ContinuousOn f (Icc 0 T)) (hgc : ContinuousOn g (Icc 0 T))
    (hf0 : 0 ≤ f 0) (hg0 : 0 ≤ g 0)
    (hbounds : ∀ x ∈ Icc 0 T, a x+b x < K ∧ c x+d x < K)
    (hs : ∀ x ∈ Ioc 0 T, 0 ≤ b x ∧ 0 ≤ c x ∧ 0 ≤ F x ∧ 0 ≤ G x)
    (hd : ∀ x ∈ Ioc 0 T, HasDerivAt f (a x*f x+b x*g x+F x) x ∧
                             HasDerivAt g (d x*g x+c x*f x+G x) x) :
    0 ≤ f T ∧ 0 ≤ g T := by
  let w : ℝ → ℝ := fun x => Real.exp (-K*x)
  have hw (x : ℝ) : 0 < w x := Real.exp_pos _
  have hc : Continuous w := by fun_prop
  let h : ℝ → ℝ := fun x => min (w x*f x) (w x*g x)
  have hcont : ContinuousOn h (Icc 0 T) := (hc.continuousOn.mul hfc).inf (hc.continuousOn.mul hgc)
  obtain ⟨x,hx,hmin⟩ := isCompact_Icc.exists_isMinOn (nonempty_Icc.mpr hT) hcont
  have hlow : 0 ≤ h x := by
    by_contra! hneg
    have hz : x ≠ 0 := by
      rintro rfl
      exact hneg.not_ge (le_min (mul_nonneg (hw 0).le hf0) (mul_nonneg (hw 0).le hg0))
    have hxt : x ∈ Ioc 0 T := ⟨lt_of_le_of_ne hx.1 (Ne.symm hz),hx.2⟩
    obtain ⟨hb',hc',hF,hG⟩ := hs x hxt
    obtain ⟨hdf,hdg⟩ := hd x hxt
    have hm := isMinOn_iff.mp hmin
    rcases le_total (w x*f x) (w x*g x) with hfg | hgf
    · have heq : h x = w x*f x := min_eq_left hfg
      apply bad_min_deriv hxt.1 hx.2 (hbounds x hx).1 hb' hF (heq ▸ hneg) hfg _ hdf
      exact fun y hy => (heq ▸ hm y hy).trans (min_le_left _ _)
    · have heq : h x = w x*g x := min_eq_right hgf
      apply bad_min_deriv hxt.1 hx.2 (add_comm (d x) (c x) ▸ (hbounds x hx).2) hc' hG
        (heq ▸ hneg) hgf _ hdg
      exact fun y hy => (heq ▸ hm y hy).trans (min_le_right _ _)
  have hnon := hlow.trans (isMinOn_iff.mp hmin T ⟨hT,le_rfl⟩)
  have hpair : 0 ≤ w T*f T ∧ 0 ≤ w T*g T := le_min_iff.mp hnon
  exact ⟨nonneg_of_mul_nonneg_right hpair.1 (hw T),nonneg_of_mul_nonneg_right hpair.2 (hw T)⟩



/-- A scalar terminal-value comparison. The positive integrating factor is
chosen constant on each compact interval, so only a bound on q is needed. -/
private lemma positive_from_right {f q r : ℝ → ℝ} {a T K : ℝ} (hat : a ≤ T)
    (hc : ContinuousOn f (Icc a T)) (hT : 0 < f T)
    (bound : ∀ x ∈ Icc a T, q x < K)
    (rhs : ∀ x ∈ Ioc a T, 0 ≤ r x ∧ HasDerivAt f (q x*f x-r x) x) : 0 < f a := by
  let w : ℝ → ℝ := fun x => Real.exp (-K*x)
  have hw (x : ℝ) : 0 < w x := Real.exp_pos _
  have cw : Continuous w := by fun_prop
  obtain ⟨x,hx,hmax⟩ := isCompact_Icc.exists_isMaxOn (nonempty_Icc.mpr hat) (cw.continuousOn.mul hc)
  have hm (y : ℝ) (hy : y ∈ Icc a T) : w y*f y ≤ w x*f x := isMaxOn_iff.mp hmax y hy
  have good : 0 < w x*f x := (mul_pos (hw T) hT).trans_le (hm T ⟨hat,le_rfl⟩)
  have fx := pos_of_mul_pos_right good (hw x).le
  obtain rfl | hax := hx.1.eq_or_lt
  · exact fx
  obtain ⟨hr,hd⟩ := rhs x ⟨hax,hx.2⟩
  have ed := (hasDerivAt_const_mul (-K) (x := x)).exp
  have left (y : ℝ) (hy : y ∈ Icc a T) : -(w x*f x) ≤ -(w y*f y) := neg_le_neg (hm y hy)
  have impossible := deriv_nonpos_at_left_min hax hx.2 left (ed.mul hd).neg
  have high := mul_neg_of_neg_of_pos (sub_neg.mpr (bound x hx)) fx
  exfalso
  change -(Real.exp (-K*x)*(-K)*f x+Real.exp (-K*x)*(q x*f x-r x)) ≤ 0 at impossible
  nlinarith [mul_neg_of_pos_of_neg (Real.exp_pos (-K*x)) high, mul_nonneg (hw x).le hr]

private lemma propagate_center {f q r : ℝ → ℝ} (fcont : ContinuousOn f (Ici 0))
    (qcont : ContinuousOn q (Ici 0))
    (terminal : ∀ᶠ x in atTop, 0 < f x)
    (rhs : ∀ x > 0, 0 ≤ r x ∧ HasDerivAt f (q x*f x-r x) x) {a : ℝ} (ha : 0 ≤ a) :
    0 < f a := by
  obtain ⟨T,hT,hat⟩ := (terminal.and (eventually_ge_atTop a)).exists
  have sub : Icc a T ⊆ Ici 0 := fun _ hx => ha.trans hx.1
  obtain ⟨m,hm⟩ := isCompact_Icc.bddAbove_image (qcont.mono sub)
  exact positive_from_right (q := q) (r := r) (K := m+1) hat (fcont.mono sub) hT
    (fun x hx => (hm (mem_image_of_mem q hx)).trans_lt (lt_add_one m))
    (fun x hx => rhs x (ha.trans_lt hx.1))

/-- At inward radius τ = −log(r/R), c=m/r, z=4πr²p and t=4πr²ρ.
K is the square of the interior dragging integral divided by r⁴ and S₂ its
positive matter source. The central assumption is exactly (v−K)/r → 0. -/
structure RadialBranch where
  c : ℝ → ℝ
  z : ℝ → ℝ
  t : ℝ → ℝ
  e : ℝ → ℝ
  K : ℝ → ℝ
  S₂ : ℝ → ℝ
  h : ℝ → ℝ
  v : ℝ → ℝ
  continuous_c : ContinuousOn c (Ici 0)
  continuous_z : ContinuousOn z (Ici 0)
  continuous_t : ContinuousOn t (Ici 0)
  continuous_K : ContinuousOn K (Ici 0)
  continuous_h : ContinuousOn h (Ici 0)
  continuous_v : ContinuousOn v (Ici 0)
  compactness_pos : ∀ x ≥ 0, 0 < c x
  pressure_nonneg : ∀ x ≥ 0, 0 ≤ z x
  density_bounds : ∀ x ≥ 0, z x ≤ t x ∧ t x ≤ 3*c x
  b_pos : ∀ x ≥ 0, 0 < 1-2*c x
  matter_pos : ∀ x > 0, 0 < t x+z x ∧ 0 < S₂ x
  centralRatio : ℝ
  centralRatio_pos : 0 < centralRatio
  mass_limit : Tendsto c atTop (𝓝 0)
  centerRatio_limit : Tendsto (fun x => z x/c x) atTop (𝓝 centralRatio)
  centerDragging_limit : Tendsto (fun x => e x/c x) atTop (𝓝 ((4/5)*(3+centralRatio)))
  continuous_e : ContinuousOn e (Ici 0)
  slope_ode : ∀ x > 0, HasDerivAt e
    (e x*(e x+3)-(4+e x)*(t x+z x)/(1-2*c x)) x
  dragging_square : ∀ x > 0, K x = S₂ x*(1-2*c x)*(e x)^2/(24*(t x+z x))
  mass_ode : ∀ x > 0, HasDerivAt c (c x-t x) x
  pressure_ode : ∀ x > 0, HasDerivAt z ((t x+z x)*(c x+z x)/(1-2*c x)-2*z x) x
  drag_ode : ∀ x > 0, HasDerivAt K (4*K x-e x*S₂ x/3) x
  metric_ode : ∀ x > 0,
    let d := c x+z x
    let b := 1-2*c x
    let S := 6*K x + S₂ x
    let γ := -2*d/b+(t x+z x-2*c x)/d
    HasDerivAt h (-γ*h x-2*v x/d-d/b*S-(S-12*K x)/(2*d)) x ∧
    HasDerivAt v ((1+d/b)*S-2*(d/b)*h x) x
  regularCenter : Tendsto (fun x => Real.exp x*(v x-K x)) atTop (𝓝 0)

namespace RadialBranch


/-- The local Buchdahl bound follows directly from a scalar differential
identity for the gap. No monotonicity of the local compactness is required. -/
theorem localBuchdahl (s : RadialBranch) (x : ℝ) (hx : 0 ≤ x) :
    s.c x+s.z x < (1-2*s.c x)+Real.sqrt (1-2*s.c x) := by
  let b : ℝ → ℝ := fun y => 1-2*s.c y
  let w : ℝ → ℝ := fun y => b y+Real.sqrt (b y)
  let H : ℝ → ℝ := fun y => w y-(s.c y+s.z y)
  let q : ℝ → ℝ := fun y => (s.t y+s.z y+w y)/b y-2
  let r : ℝ → ℝ := fun y => 2*(3*s.c y-s.t y)
  have hc := s.continuous_c
  have hz := s.continuous_z
  have ht := s.continuous_t
  have bn (y : ℝ) (hy : y ∈ Ici 0) : b y ≠ 0 := (s.b_pos y hy).ne'
  have Hc : ContinuousOn H (Ici 0) := by dsimp [H,w,b]; fun_prop
  have qc : ContinuousOn q (Ici 0) := by dsimp [q,w]; dsimp [b] at bn ⊢; fun_prop (disch := aesop)
  have zlim : Tendsto s.z atTop (𝓝 0) := by
    have h := s.centerRatio_limit.mul s.mass_limit
    rw [mul_zero] at h
    apply h.congr'
    filter_upwards [eventually_ge_atTop (0:ℝ)] with y hy
    exact div_mul_cancel₀ (s.z y) (s.compactness_pos y hy).ne'
  have blim : Tendsto b atTop (𝓝 1) := by
    simpa [b] using (tendsto_const_nhds (x := (1:ℝ))).sub (s.mass_limit.const_mul 2)
  have Hlim : Tendsto H atTop (𝓝 2) := by
    convert (blim.add blim.sqrt).sub (s.mass_limit.add zlim) using 1
    norm_num [H,w]
  have endpos : ∀ᶠ y in atTop, 0 < H y := Hlim.eventually (Ioi_mem_nhds (by norm_num))
  have eqn (y : ℝ) (hy : 0 < y) : 0 ≤ r y ∧ HasDerivAt H (q y*H y-r y) y := by
    constructor
    · dsimp [r]; linarith [(s.density_bounds y hy.le).2]
    · have bp := s.b_pos y hy.le
      have br := Real.sqrt_pos.mpr bp
      have rr := Real.sq_sqrt bp.le
      have cb := s.mass_ode y hy
      have db := (hasDerivAt_const y (1:ℝ)).sub (cb.const_mul 2)
      have dw := db.add (db.sqrt bp.ne')
      convert dw.sub (cb.add (s.pressure_ode y hy)) using 1
      dsimp [q,H,w,b,r]
      field_simp [bp.ne',br.ne']
      generalize hroot : Real.sqrt (1-2*s.c y) = B at rr ⊢
      have cp : s.c y = (1-B^2)/2 := by linarith
      rw [cp]
      ring
  have := propagate_center Hc qc endpos eqn hx
  exact sub_pos.mp this

private lemma dragging_nonneg (s : RadialBranch) (x : ℝ) (hx : 0 < x) : 0 ≤ s.e x := by
  let q : ℝ → ℝ := fun y => s.e y+3-(s.t y+s.z y)/(1-2*s.c y)
  have den : ContinuousOn (fun y => 1-2*s.c y) (Ici 0) :=
    continuousOn_const.sub (continuousOn_const.mul s.continuous_c)
  have qc : ContinuousOn q (Ici 0) := (s.continuous_e.add continuousOn_const).sub
    ((s.continuous_t.add s.continuous_z).div den (fun y hy => (s.b_pos y hy).ne'))
  have endpos : ∀ᶠ y in atTop, 0 < s.e y := by
    have hm : 0 < (4/5:ℝ)*(3+s.centralRatio) := by linarith [s.centralRatio_pos]
    filter_upwards [s.centerDragging_limit.eventually (Ioi_mem_nhds hm),eventually_ge_atTop (0:ℝ)]
      with y h hy
    exact (div_pos_iff_of_pos_right (s.compactness_pos y hy)).mp h
  apply le_of_lt (propagate_center (q := q) (r := fun y => 4*(s.t y+s.z y)/(1-2*s.c y))
      s.continuous_e qc endpos _ hx.le)
  intro y hy
  have bp := s.b_pos y hy.le
  constructor
  · exact (div_pos (mul_pos (by norm_num) (s.matter_pos y hy).1) bp).le
  · convert s.slope_ode y hy using 1
    dsimp [q]
    ring

/-- The frame-dragging slope comparison is propagated from the regular
central expansion by its scalar Riccati equation. -/
theorem dragging_bound (s : RadialBranch) (x : ℝ) (hx : 0 < x) :
    s.e x ≤ (12/5)*(s.c x+s.z x)/(1-2*s.c x) := by
  let b : ℝ → ℝ := fun y => 1-2*s.c y
  let d : ℝ → ℝ := fun y => s.c y+s.z y
  let u : ℝ → ℝ := fun y => (12/5)*d y/b y
  let D : ℝ → ℝ := fun y => u y-s.e y
  let q : ℝ → ℝ := fun y => u y+s.e y+3-(s.t y+s.z y)/b y
  let r : ℝ → ℝ := fun y => (((12/5)-4)*(s.t y+s.z y)+2*(12/5)*(d y+s.z y))/b y+
    (12/5)*((12/5)-2)*(d y)^2/(b y)^2
  have hc := s.continuous_c
  have hz := s.continuous_z
  have ht := s.continuous_t
  have he := s.continuous_e
  have bn y (hy : y ∈ Ici 0) : 1-2*s.c y ≠ 0 := (s.b_pos y hy).ne'
  have Dc : ContinuousOn D (Ici 0) := by dsimp [D,u,d,b]; fun_prop (disch := aesop)
  have qc : ContinuousOn q (Ici 0) := by dsimp [q,u,d,b]; fun_prop (disch := aesop)
  have blim : Tendsto b atTop (𝓝 1) := by
    simpa [b] using (tendsto_const_nhds (x := (1:ℝ))).sub (s.mass_limit.const_mul 2)
  have ulim := (((tendsto_const_nhds (x := (1:ℝ))).add s.centerRatio_limit).const_mul
    (12/5:ℝ)).div blim (by norm_num)
  have hh := ulim.sub s.centerDragging_limit
  have hp : (0:ℝ) < (12/5)*(1+s.centralRatio)/1-(4/5)*(3+s.centralRatio) := by
    linarith [s.centralRatio_pos]
  have endpos : ∀ᶠ y in atTop, 0 < D y := by
    filter_upwards [hh.eventually (Ioi_mem_nhds hp),eventually_ge_atTop (0:ℝ)] with y hy hpos
    have cp := s.compactness_pos y hpos
    have bp := s.b_pos y hpos
    have hcalc : D y = s.c y*((12/5)*(1+s.z y/s.c y)/(1-2*s.c y)-s.e y/s.c y) := by
      dsimp [D,u,d,b]
      field_simp [cp.ne', bp.ne']
    rw [hcalc]
    exact mul_pos cp hy
  have eqn (y : ℝ) (hy : 0 < y) : 0 ≤ r y ∧ HasDerivAt D (q y*D y-r y) y := by
    have bp := s.b_pos y hy.le
    have hden := s.density_bounds y hy.le
    have hz' := s.pressure_nonneg y hy.le
    constructor
    · dsimp [r,d,b]
      apply add_nonneg
      · apply div_nonneg _ bp.le
        linarith [hden.2]
      · positivity
    · have db := (hasDerivAt_const y (1:ℝ)).sub ((s.mass_ode y hy).const_mul 2)
      have du := (((s.mass_ode y hy).add (s.pressure_ode y hy)).const_mul (12/5:ℝ)).div db bp.ne'
      convert du.sub (s.slope_ode y hy) using 1
      dsimp [q,D,u,r,d,b]
      generalize hB : 1-2*s.c y = B at bp ⊢
      field_simp [bp.ne']
      rw [← hB]
      ring
  exact (sub_pos.mp (propagate_center Dc qc endpos eqn hx.le)).le


private lemma physicalBounds (s : RadialBranch) (x : ℝ) (hx : 0 ≤ x) :
    s.c x < 4/9 ∧ (2/5 ≤ s.c x → s.z x ≤ s.c x) := by
  have hz := s.pressure_nonneg x hx
  have hh := s.localBuchdahl x hx
  have hb := s.b_pos x hx
  have hroot := Real.sq_sqrt hb.le
  have hroot0 := Real.sqrt_nonneg (1-2*s.c x)
  constructor
  · by_contra! h
    have hsmall : Real.sqrt (1-2*s.c x) ≤ 1/3 := by
      by_contra! hne
      nlinarith [mul_pos (sub_pos.mpr hne) (show 0 < Real.sqrt (1-2*s.c x)+1/3 by linarith)]
    linarith
  · intro h
    have hsmall : Real.sqrt (1-2*s.c x) ≤ 1/2 := by
      by_contra! hne
      nlinarith [mul_pos (sub_pos.mpr hne) (show 0 < Real.sqrt (1-2*s.c x)+1/2 by linarith)]
    linarith

private def gamma (s : RadialBranch) (x : ℝ) :=
  -2*(s.c x+s.z x)/(1-2*s.c x)+(s.t x+s.z x-2*s.c x)/(s.c x+s.z x)
private def dens (s : RadialBranch) (x : ℝ) := 2*(s.c x+s.z x)/(1-2*s.c x)
private def V (s : RadialBranch) (x : ℝ) := s.v x-s.K x
private def X (s : RadialBranch) (x : ℝ) :=
  (1+1/s.c x)*s.K x - s.h x + (1-2*s.c x)/(2*(s.c x+s.z x))*s.V x
private def L (s : RadialBranch) (x : ℝ) := coupling (s.c x) (s.z x) (s.t x)
private def G (s : RadialBranch) (x : ℝ) := s.S₂ x*
  (quadA (s.c x) (s.z x) (s.z x/(s.t x+s.z x))*(s.e x)^2-
    quadB (s.c x) (s.z x)*s.e x+quadC (s.c x) (s.z x))
private def F (s : RadialBranch) (x : ℝ) := s.S₂ x * sideSource (s.c x) (s.z x) (s.t x) (s.e x)

set_option maxHeartbeats 1600000 in
private lemma inward_equations (s : RadialBranch) (x : ℝ) (hx : 0 < x) :
    HasDerivAt s.X ((1-s.gamma x)*s.X x+s.L x*s.V x+s.G x) x ∧
    HasDerivAt s.V ((-1)*s.V x+s.dens x*s.X x+s.F x) x := by
  have hcn := ne_of_gt (s.compactness_pos x hx.le)
  have hbn := ne_of_gt (s.b_pos x hx.le)
  have hz := s.pressure_nonneg x hx.le
  have hdn : s.c x+s.z x ≠ 0 := ne_of_gt (add_pos_of_pos_of_nonneg (s.compactness_pos x hx.le) hz)
  have hyn := ne_of_gt (s.matter_pos x hx).1
  have dd := (s.mass_ode x hx).add (s.pressure_ode x hx)
  have db := (hasDerivAt_const x (1:ℝ)).sub ((s.mass_ode x hx).const_mul 2)
  have hv := (s.metric_ode x hx).2.sub (s.drag_ode x hx)
  have kap := db.div (dd.const_mul 2) (mul_ne_zero (by norm_num) hdn)
  have hstar := ((hasDerivAt_const x (1:ℝ)).add
    ((hasDerivAt_const x (1:ℝ)).div (s.mass_ode x hx) hcn)).mul (s.drag_ode x hx)
  constructor
  · convert (hstar.sub (s.metric_ode x hx).1).add (kap.mul hv) using 1
    · rfl
    · dsimp [X,V,L,G,gamma,coupling,quadA,quadB,quadC]
      rw [s.dragging_square x hx]
      field_simp [hcn,hbn,hdn,hyn]
      ring
  · convert hv using 1
    · rfl
    · dsimp [V,X,dens,F,sideSource]
      rw [s.dragging_square x hx]
      field_simp [hcn,hbn,hdn,hyn]
      ring


private lemma lc (s : RadialBranch) :
    ContinuousOn s.X (Ici 0) ∧ ContinuousOn s.V (Ici 0) ∧
    ContinuousOn (fun x => 1-s.gamma x+s.L x) (Ici 0) ∧
    ContinuousOn (fun x => s.dens x-1) (Ici 0) := by
  have hc := s.continuous_c
  have hz := s.continuous_z
  have ht := s.continuous_t
  have hk := s.continuous_K
  have hh := s.continuous_h
  have hv := s.continuous_v
  have cn (x : ℝ) (hx : x ∈ Ici 0) : s.c x ≠ 0 := (s.compactness_pos x hx).ne'
  have bn (x : ℝ) (hx : x ∈ Ici 0) : 1-2*s.c x ≠ 0 := (s.b_pos x hx).ne'
  have dn (x : ℝ) (hx : x ∈ Ici 0) : s.c x+s.z x ≠ 0 :=
    (add_pos_of_pos_of_nonneg (s.compactness_pos x hx) (s.pressure_nonneg x hx)).ne'
  have vCont : ContinuousOn s.V (Ici 0) := hv.sub hk
  have kCont : ContinuousOn (fun x => (1-2*s.c x)/(2*(s.c x+s.z x))) (Ici 0) :=
    (continuousOn_const.sub (continuousOn_const.mul hc)).div (continuousOn_const.mul (hc.add hz))
      (fun x hx => mul_ne_zero (by norm_num) (dn x hx))
  have xCont : ContinuousOn s.X (Ici 0) :=
    (((continuousOn_const.add (continuousOn_const.div hc cn)).mul hk).sub hh).add (kCont.mul vCont)
  have bCont : ContinuousOn (fun x => 1-2*s.c x) (Ici 0) :=
    continuousOn_const.sub (continuousOn_const.mul hc)
  have ddCont := hc.add hz
  have gCont : ContinuousOn s.gamma (Ici 0) :=
    ((continuousOn_const.mul ddCont).div bCont bn).add
      (((ht.add hz).sub (continuousOn_const.mul hc)).div ddCont dn)
  have lCont : ContinuousOn s.L (Ici 0) := by
    show ContinuousOn (fun x => (4*(s.c x)^2-11*s.c x*s.z x-3*(s.z x)^2+6*s.z x+
      s.t x*(2-3*s.c x+s.z x))/(2*(s.c x+s.z x)^2)) _
    apply ContinuousOn.div
    · fun_prop
    · fun_prop
    · exact fun x hx => mul_ne_zero (by norm_num) (pow_ne_zero 2 (dn x hx))
  have densCont : ContinuousOn s.dens (Ici 0) := (continuousOn_const.mul ddCont).div bCont bn
  exact ⟨xCont,vCont,(continuousOn_const.sub gCont).add lCont,densCont.sub continuousOn_const⟩

private lemma positive_quadrant (s : RadialBranch) (hx0 : 0 ≤ s.X 0) (hv0 : 0 ≤ s.V 0)
    {T : ℝ} (hT : 0 ≤ T) : 0 ≤ s.X T ∧ 0 ≤ s.V T := by
  obtain ⟨hxc,hvc,hac,hbc⟩ := s.lc
  have sub : Icc 0 T ⊆ Ici 0 := Icc_subset_Ici_self
  obtain ⟨m,hm⟩ := isCompact_Icc.bddAbove_image (hac.mono sub)
  obtain ⟨n,hn⟩ := isCompact_Icc.bddAbove_image (hbc.mono sub)
  apply quadrant (a := fun x => 1-s.gamma x) (b := s.L) (c := s.dens) (d := fun _ => -1)
    (F := s.G) (G := s.F) (K := max m n+1) hT (hxc.mono sub) (hvc.mono sub) hx0 hv0
  · intro x hx
    have hm' : 1-s.gamma x+s.L x ≤ m := hm (mem_image_of_mem _ hx)
    have hn' : s.dens x-1 ≤ n := hn (mem_image_of_mem _ hx)
    constructor <;> linarith [le_max_left m n,le_max_right m n]
  · intro x hx
    obtain ⟨hcc,hstrong⟩ := s.physicalBounds x hx.1.le
    have hc := s.compactness_pos x hx.1.le
    have hz := s.pressure_nonneg x hx.1.le
    obtain ⟨htz,ht⟩ := s.density_bounds x hx.1.le
    obtain ⟨hy,hsrc⟩ := s.matter_pos x hx.1
    have hd := add_pos_of_pos_of_nonneg hc hz
    have hb := s.b_pos x hx.1.le
    refine ⟨(coupling_pos hc hcc hz htz ht hstrong).le, ?_, ?_, ?_⟩
    · unfold dens; positivity
    · exact (mul_pos hsrc (lapseForcing_pos hc hcc hz htz ht hy)).le
    · exact (mul_pos hsrc (sideForcing_pos hc hcc hz htz ht hy
        (s.dragging_nonneg x hx.1) (s.dragging_bound x hx.1))).le
  · exact fun x hx => s.inward_equations x hx.1

/-- If the decaying exterior mode has the indicated signs, the matched
quadrupole excess is strictly positive. This theorem starts from the radial
equations and ordinary center and surface data. -/
theorem excess_pos (s : RadialBranch) {δ hD vD : ℝ} (hhD : 0 < hD) (hvD : vD < 0)
    (bh : s.h 0 = (1+1/s.c 0)*s.K 0+δ*hD)
    (bv : s.v 0 = s.K 0+δ*vD) : 0 < δ := by
  by_contra! he
  have hV : 0 ≤ s.V 0 := by
    unfold V; rw [bv]; linarith [mul_nonneg_of_nonpos_of_nonpos he hvD.le]
  have hX : 0 ≤ s.X 0 := by
    have hκ : 0 ≤ (1-2*s.c 0)/(2*(s.c 0+s.z 0)) := div_nonneg (s.b_pos 0 le_rfl).le
      (mul_nonneg (by norm_num) (add_nonneg (s.compactness_pos 0 le_rfl).le (s.pressure_nonneg 0 le_rfl)))
    unfold X; rw [bh]; linarith [mul_nonneg hκ hV, mul_nonpos_of_nonpos_of_nonneg he hhD.le]
  let w : ℝ → ℝ := fun x => Real.exp x*s.V x
  have inc : StrictMonoOn w (Ioi 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ioi 0)
    · exact Real.continuous_exp.continuousOn.mul (s.lc.2.1.mono Ioi_subset_Ici_self)
    · intro x hx
      have hxp : 0 < x := interior_subset hx
      have hw := (Real.hasDerivAt_exp x).mul (s.inward_equations x hxp).2
      change 0 < deriv (fun x => Real.exp x*s.V x) x
      rw [show deriv (fun x => Real.exp x*s.V x) x = _ from hw.deriv]
      have hxnn := (s.positive_quadrant hX hV hxp.le).1
      have hc := s.compactness_pos x hxp.le
      have hz := s.pressure_nonneg x hxp.le
      have hb := s.b_pos x hxp.le
      have dh : 0 < s.dens x := by dsimp [dens]; positivity
      obtain ⟨hz',ht⟩ := s.density_bounds x hxp.le
      obtain ⟨hy,hS⟩ := s.matter_pos x hxp
      have hp : 0 < s.F x := mul_pos hS (sideForcing_pos hc (s.physicalBounds x hxp.le).1 hz
        hz' ht hy (s.dragging_nonneg x hxp) (s.dragging_bound x hxp))
      nlinarith [mul_pos (Real.exp_pos x) hp, mul_nonneg (Real.exp_pos x).le (mul_nonneg dh.le hxnn)]
  have h1 : 0 ≤ w 1 := mul_nonneg (Real.exp_pos _).le (s.positive_quadrant hX hV (by norm_num : (0:ℝ) ≤ 1)).2
  have h2 : 0 < w 2 := lt_of_le_of_lt h1 (inc (by norm_num : (1:ℝ) ∈ Ioi 0)
    (by norm_num : (2:ℝ) ∈ Ioi 0) (by norm_num))
  have hlim : Tendsto w atTop (𝓝 0) := s.regularCenter
  have hev : ∀ᶠ x in atTop, w 2 ≤ w x := by
    filter_upwards [eventually_ge_atTop (2:ℝ)] with x hx
    exact inc.monotoneOn (by norm_num) (by exact lt_of_lt_of_le (by norm_num) hx) hx
  exact h2.not_ge (ge_of_tendsto hlim hev)

/-- In the Geroch–Hansen normalization of the decaying Hartle mode,
Kerr's equality is excluded at quadratic order. -/
theorem rigid_quadrupole_gap (s : RadialBranch) {M J₁ Q₂ hD vD : ℝ} (hM : 0 < M)
    (hhD : 0 < hD) (hvD : vD < 0)
    (bh : s.h 0 = (1+1/s.c 0)*s.K 0+(-Q₂-J₁^2/M)*hD)
    (bv : s.v 0 = s.K 0+(-Q₂-J₁^2/M)*vD) : J₁^2 < -M*Q₂ := by
  have hδ := s.excess_pos hhD hvD bh bv
  have hlt : J₁^2/M < -Q₂ := by linarith
  linarith [(div_lt_iff₀ hM).mp hlt]


/-- Schwarzschild radial integrals for the decaying exterior quadrupole. -/
def vacuumIntegral (n : ℕ) (c : ℝ) : ℝ :=
  30*∫ t in (0:ℝ)..1, t^2*(1-t)^2/(1-2*c*t)^n

private lemma vacuumIntegral_pos {n : ℕ} {c : ℝ} (hc : 0 < c) (hcb : c < 1/2) :
    0 < vacuumIntegral n c := by
  have hb (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) : 0 < 1-2*c*x := by
    nlinarith [mul_nonneg hc.le (sub_nonneg.mpr hx.2)]
  apply mul_pos (by norm_num)
  apply intervalIntegral.integral_pos (by norm_num)
  · apply ContinuousOn.div
    · fun_prop
    · fun_prop
    · exact fun x hx => pow_ne_zero n (hb x hx).ne'
  · intro x hx
    exact div_nonneg (mul_nonneg (sq_nonneg _) (sq_nonneg _))
      (pow_nonneg (hb x ⟨hx.1.le,hx.2⟩).le n)
  · refine ⟨1/2, by constructor <;> norm_num, ?_⟩
    apply div_pos _ (pow_pos (hb _ (by constructor <;> norm_num)) n)
    norm_num

/-- Fixed physical mass, surface radius and spin coefficient, with both
vacuum mode values specified by their Schwarzschild integrals. -/
theorem matched_quadrupole (s : RadialBranch) {R M J₁ Q₂ : ℝ} (hR : 0 < R) (hM : 0 < M)
    (hc : s.c 0 = M/R) (hK : s.K 0 = J₁^2/R^4)
    (bh : s.h 0 = (1+R/M)*(J₁^2/R^4) +
       (-Q₂-J₁^2/M)*(vacuumIntegral 1 (M/R)/(R^3*(1-2*M/R))))
    (bv : s.v 0 = J₁^2/R^4 +
       (-Q₂-J₁^2/M)*(-((M/R)*vacuumIntegral 2 (M/R))/(2*R^3*(1-2*M/R)))) :
    J₁^2 < -M*Q₂ := by
  have hcpos : 0 < M/R := div_pos hM hR
  have bb : 0 < 1-2*(M/R) := hc ▸ s.b_pos 0 le_rfl
  have ub : M/R < 1/2 := by linarith
  have bp : 0 < 1-2*M/R := by rwa [mul_div_assoc]
  apply s.rigid_quadrupole_gap hM
    (div_pos (vacuumIntegral_pos (n := 1) hcpos ub) (mul_pos (pow_pos hR 3) bp))
    (div_neg_of_neg_of_pos (neg_lt_zero.mpr (mul_pos hcpos (vacuumIntegral_pos (n := 2) hcpos ub)))
                           (mul_pos (mul_pos (by norm_num : (0:ℝ) < 2) (pow_pos hR 3)) bp))
  · rw [hc,hK,one_div_div]; exact bh
  · simpa only [hK] using bv

/-- The canonical angular-momentum coefficient of a rigid leading rotation
    increases strictly in outward areal radius, including at the surface. -/
theorem canonicalMomentum_rising (s : RadialBranch) (x : ℝ) (hx : 0 ≤ x) :
    0 < 2+s.e x-2*(s.c x+s.z x)/(1-2*s.c x) := by
  let H : ℝ → ℝ := fun y => 2+s.e y-2*(s.c y+s.z y)/(1-2*s.c y)
  let q : ℝ → ℝ := fun y => H y-(1+s.t y-3*s.z y-6*s.c y)/(1-2*s.c y)
  have hc := s.continuous_c
  have hz := s.continuous_z
  have ht := s.continuous_t
  have he := s.continuous_e
  have bn y (hy : y ∈ Ici 0) : 1-2*s.c y ≠ 0 := (s.b_pos y hy).ne'
  have Hc : ContinuousOn H (Ici 0) := by dsimp [H]; fun_prop (disch := aesop)
  have qc : ContinuousOn q (Ici 0) := by dsimp [q]; fun_prop (disch := aesop)
  have vanish (v : ℝ → ℝ) (l : ℝ) (h : Tendsto (fun y => v y/s.c y) atTop (𝓝 l)) :
      Tendsto v atTop (𝓝 0) := by
    have hlim := h.mul s.mass_limit
    rw [mul_zero] at hlim
    apply hlim.congr'
    filter_upwards [eventually_ge_atTop (0:ℝ)] with y hy
    exact div_mul_cancel₀ _ (s.compactness_pos y hy).ne'
  have el := vanish _ _ s.centerDragging_limit
  have zl := vanish _ _ s.centerRatio_limit
  have numerator := (s.mass_limit.add zl).const_mul (2:ℝ)
  have denom := (tendsto_const_nhds (x := (1:ℝ))).sub (s.mass_limit.const_mul 2)
  have hlim : Tendsto H atTop (𝓝 2) := by
    simpa [H] using ((tendsto_const_nhds (x := (2:ℝ))).add el).sub
      (numerator.div denom (by norm_num))
  apply propagate_center (q := q) (r := fun y => 2/(1-2*s.c y))
    Hc qc (hlim.eventually (Ioi_mem_nhds (by norm_num : (0:ℝ)<2))) _ hx
  intro y hy
  have bp := s.b_pos y hy.le
  refine ⟨(div_pos (by norm_num) bp).le,?_⟩
  have db := (hasDerivAt_const y (1:ℝ)).sub ((s.mass_ode y hy).const_mul 2)
  have dterm := (((s.mass_ode y hy).add (s.pressure_ode y hy)).const_mul (2:ℝ)).div db bp.ne'
  convert ((hasDerivAt_const y (2:ℝ)).add (s.slope_ode y hy)).sub dterm using 1
  dsimp [q,H]
  generalize hB : 1-2*s.c y = B at bp ⊢
  field_simp [bp.ne']
  rw [← hB]
  ring

#print axioms canonicalMomentum_rising

#print axioms localBuchdahl
#print axioms dragging_bound
#print axioms matched_quadrupole

end RadialBranch

end HartleQuadrupole
