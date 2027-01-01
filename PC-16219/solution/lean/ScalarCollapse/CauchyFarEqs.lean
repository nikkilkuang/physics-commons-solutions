import ScalarCollapse.CauchyBasic
import ScalarCollapse.Far
import ScalarCollapse.LukOh

/-!
# The equations (E1)-(E5) in the far region of a complete development
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

variable (S : CauchyDev)

/-- `θ = r ∂_v φ/∂_v r` -/
def th (u v : ℝ) : ℝ := S.r u v * S.φv u v / S.lam u v
/-- `ζ = r ∂_u φ/∂_u r` -/
def ze (u v : ℝ) : ℝ := S.r u v * S.φu u v / S.nu u v
/-- `∂_r α = ∂_v α/∂_v r` -/
def da (u v : ℝ) : ℝ := S.al_v u v / S.lam u v

namespace CauchyFarEqs

variable {u v : ℝ}

/-! ### Algebra at one point -/

/-- `μ = 1 - f` -/
lemma mu_eq (r m : ℝ) : 2 * m / r = 1 - fOf r m := by unfold fOf; ring

/-- `q = (1 - f)/(f r)` -/
lemma qOf_eq (r m : ℝ) : qOf r m = (1 - fOf r m) / (fOf r m * r) := by
  unfold qOf
  rw [mu_eq]

/-- `f Ω² = -4 λ ν` -/
lemma f_Om (h : (u, v) ∈ S.D) (hr : S.r u v ≠ 0) :
    fOf (S.r u v) (S.m u v) * S.Om u v = -(4 * S.lam u v * S.nu u v) := by
  have hO := (S.Om_pos u v h).ne'
  have h1 : fOf (S.r u v) (S.m u v) = -(4 * S.lam u v * S.nu u v / S.Om u v) := S.f_eq hr
  rw [h1]
  field_simp

/-- `Ω² = -4 λ ν/f` -/
lemma Om_eq (h : (u, v) ∈ S.D) (hr : S.r u v ≠ 0) (hf : fOf (S.r u v) (S.m u v) ≠ 0) :
    S.Om u v = -(4 * S.lam u v * S.nu u v) / fOf (S.r u v) (S.m u v) := by
  rw [eq_div_iff hf, mul_comm]
  exact f_Om S h hr

/-- `f > 0` where `λ > 0` and `ν < 0` -/
lemma f_pos (h : (u, v) ∈ S.D) (huv : u < v) (hl : 0 < S.lam u v) (hn : S.nu u v < 0) :
    0 < fOf (S.r u v) (S.m u v) := by
  have hO := S.Om_pos u v h
  have h1 := f_Om S h (S.r_pos u v h huv).ne'
  have h2 : 0 < S.lam u v * -S.nu u v := mul_pos hl (neg_pos.2 hn)
  have h3 : 0 < fOf (S.r u v) (S.m u v) * S.Om u v := by rw [h1]; linarith
  exact (pos_iff_pos_of_mul_pos h3).2 hO

/-- `∂_u ∂_v r = q λ ν` -/
lemma ruv_eq (h : (u, v) ∈ S.D) (hr : S.r u v ≠ 0) (hf : fOf (S.r u v) (S.m u v) ≠ 0) :
    S.ruv u v = qOf (S.r u v) (S.m u v) * S.lam u v * S.nu u v := by
  have h1 := f_Om S h hr
  have h2 := S.eq_uv u v h
  rw [qOf_eq]
  field_simp
  linear_combination fOf (S.r u v) (S.m u v) * h2 - (1 / 4) * h1

/-- The algebra of the equation for `∂_u da`. -/
lemma alg_da {r l n p pvv lv f O Ov R : ℝ} (hr : r ≠ 0) (hl : l ≠ 0) (hf : f ≠ 0)
    (hO : O = -(4 * l * n) / f) (hOv : Ov = (lv + r * p ^ 2) * O / l)
    (hR : R = (1 - f) / (f * r) * l * n) :
    (((pvv * (O / 4 + l * n) + p * (Ov / 4 + (lv * n + l * R))) / l ^ 2 -
        p * (O / 4 + l * n) * (2 * lv) / l ^ 3) * l -
        (2 * p + r * pvv / l - r * p * lv / l ^ 2) * R) / l ^ 2 =
      -n * (2 * ((1 - f) / (f * r)) * ((2 * p + r * pvv / l - r * p * lv / l ^ 2) / l) +
        r * p / l * ((r * p / l) ^ 2 - 3 * (1 - f)) / (f * r ^ 2)) := by
  subst hO
  subst hOv
  subst hR
  field_simp
  ring

/-! ### First derivatives, at a point off `Σ` and off the centre with `λ > 0`, `ν < 0` -/

lemma nu_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v)
    (hn : S.nu u v < 0) :
    HasDerivAt (fun y => S.nu u y) (qOf (S.r u v) (S.m u v) * S.lam u v * S.nu u v) v :=
  (S.nu_C1.deriv_v u v h h0 huv).congr_deriv
    (ruv_eq S h (S.r_pos u v h huv).ne' (f_pos S h huv hl hn).ne')

lemma lam_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v)
    (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.lam x v) (qOf (S.r u v) (S.m u v) * S.lam u v * S.nu u v) u :=
  (S.lam_C1.deriv_u u v h h0 huv).congr_deriv
    (ruv_eq S h (S.r_pos u v h huv).ne' (f_pos S h huv hl hn).ne')

lemma m_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v) :
    HasDerivAt (fun y => S.m u y)
      (1 / 2 * fOf (S.r u v) (S.m u v) * S.lam u v * S.th u v ^ 2) v := by
  have hO := (S.Om_pos u v h).ne'
  have hl' := hl.ne'
  have h1 : fOf (S.r u v) (S.m u v) = -(4 * S.lam u v * S.nu u v / S.Om u v) :=
    S.f_eq (S.r_pos u v h huv).ne'
  refine (S.m_v h h0 huv).congr_deriv ?_
  rw [h1]
  unfold th
  field_simp
  ring

lemma m_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.m x v)
      (1 / 2 * fOf (S.r u v) (S.m u v) * S.nu u v * S.ze u v ^ 2) u := by
  have hO := (S.Om_pos u v h).ne'
  have hn' := hn.ne
  have h1 : fOf (S.r u v) (S.m u v) = -(4 * S.lam u v * S.nu u v / S.Om u v) :=
    S.f_eq (S.r_pos u v h huv).ne'
  refine (S.m_u h h0 huv).congr_deriv ?_
  rw [h1]
  unfold ze
  field_simp
  ring

lemma phi_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v) :
    HasDerivAt (fun y => S.φ u y) (S.lam u v * S.th u v / S.r u v) v := by
  have hr := (S.r_pos u v h huv).ne'
  have hl' := hl.ne'
  refine (S.φ_C1.deriv_v u v h h0 huv).congr_deriv ?_
  unfold th
  field_simp

lemma phi_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.φ x v) (S.nu u v * S.ze u v / S.r u v) u := by
  have hr := (S.r_pos u v h huv).ne'
  have hn' := hn.ne
  refine (S.φ_C1.deriv_u u v h h0 huv).congr_deriv ?_
  unfold ze
  field_simp

lemma ze_v (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v)
    (hn : S.nu u v < 0) :
    HasDerivAt (fun y => S.ze u y)
      (-S.lam u v * (qOf (S.r u v) (S.m u v) * S.ze u v + S.th u v / S.r u v)) v := by
  have hr := (S.r_pos u v h huv).ne'
  have hl' := hl.ne'
  have hn' := hn.ne
  have h1 : S.r u v * S.φuv u v = -(S.lam u v * S.φu u v) - S.nu u v * S.φv u v := by
    linarith [S.eq_φ u v h]
  have h2 := ruv_eq S h hr (f_pos S h huv hl hn).ne'
  refine (((S.r_C1.deriv_v u v h h0 huv).mul (S.φu_C1.deriv_v u v h h0 huv)).div
    (S.nu_C1.deriv_v u v h h0 huv) hn').congr_deriv ?_
  simp only [Pi.mul_apply]
  rw [h1, h2]
  unfold th ze
  generalize qOf (S.r u v) (S.m u v) = q
  field_simp
  ring

lemma th_u (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : 0 < S.lam u v)
    (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.th x v)
      (-S.nu u v * (qOf (S.r u v) (S.m u v) * S.th u v + S.ze u v / S.r u v)) u := by
  have hr := (S.r_pos u v h huv).ne'
  have hl' := hl.ne'
  have hn' := hn.ne
  have h1 : S.r u v * S.φuv u v = -(S.lam u v * S.φu u v) - S.nu u v * S.φv u v := by
    linarith [S.eq_φ u v h]
  have h2 := ruv_eq S h hr (f_pos S h huv hl hn).ne'
  refine (((S.r_C1.deriv_u u v h h0 huv).mul (S.φv_C1.deriv_u u v h h0 huv)).div
    (S.lam_C1.deriv_u u v h h0 huv) hl').congr_deriv ?_
  simp only [Pi.mul_apply]
  rw [h1, h2]
  unfold th ze
  generalize qOf (S.r u v) (S.m u v) = q
  field_simp
  ring

/-! ### The equation for `∂_u da` -/

/-- The open region between `Σ` and the centre. -/
def Ui : Set (ℝ × ℝ) := {p | 0 < p.1 + p.2 ∧ p.1 < p.2}

lemma isOpen_Ui : IsOpen Ui := by
  have h1 : IsOpen {p : ℝ × ℝ | 0 < p.1 + p.2} :=
    isOpen_lt continuous_const (continuous_fst.add continuous_snd)
  have h2 : IsOpen {p : ℝ × ℝ | p.1 < p.2} := isOpen_lt continuous_fst continuous_snd
  exact h1.inter h2

/-- `∂_v ∂_u α`, that is, the `v`-derivative of `∂_v φ (Ω²/4 + λ ν)/λ²`. No sign of `ν` is used. -/
def Kal (u v : ℝ) : ℝ :=
  (S.φvv u v * (S.Om u v / 4 + S.lam u v * S.nu u v) +
      S.φv u v * (S.Omv u v / 4 + (S.lamv u v * S.nu u v + S.lam u v * S.ruv u v))) /
      S.lam u v ^ 2 -
    S.φv u v * (S.Om u v / 4 + S.lam u v * S.nu u v) * (2 * S.lamv u v) / S.lam u v ^ 3

lemma cont_Kal (hl : ∀ p ∈ S.D, S.lam p.1 p.2 ≠ 0) :
    ContinuousOn (fun p : ℝ × ℝ => Kal S p.1 p.2) S.D := by
  have cB : ContinuousOn (fun p : ℝ × ℝ => S.Om p.1 p.2 / 4 + S.lam p.1 p.2 * S.nu p.1 p.2) S.D :=
    (S.Om_C1.cont.div_const 4).add (S.lam_C1.cont.mul S.nu_C1.cont)
  exact (((S.φv_C1.cont_v.mul cB).add (S.φv_C1.cont.mul ((S.Om_C1.cont_v.div_const 4).add
    ((S.lam_C1.cont_v.mul S.nu_C1.cont).add (S.lam_C1.cont.mul S.nu_C1.cont_v))))).div
    (S.lam_C1.cont.pow 2) (fun p hp => pow_ne_zero 2 (hl p hp))).sub
    (((S.φv_C1.cont.mul cB).mul (continuousOn_const.mul S.lam_C1.cont_v)).div
    (S.lam_C1.cont.pow 3) (fun p hp => pow_ne_zero 3 (hl p hp)))

lemma hasDerivAt_Kal (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hl : S.lam u v ≠ 0) :
    HasDerivAt (fun y => S.φv u y * (S.Om u y / 4 + S.lam u y * S.nu u y) / S.lam u y ^ 2)
      (Kal S u v) v := by
  refine (((S.φv_C1.deriv_v u v h h0 huv).mul (((S.Om_C1.deriv_v u v h h0 huv).div_const 4).add
    ((S.lam_C1.deriv_v u v h h0 huv).mul (S.nu_C1.deriv_v u v h h0 huv)))).div
    ((S.lam_C1.deriv_v u v h h0 huv).pow 2) (pow_ne_zero 2 hl)).congr_deriv ?_
  simp only [Pi.mul_apply, Pi.add_apply, Pi.pow_apply]
  unfold Kal
  field_simp
  ring

/-- `∂_u ∂_v α = ∂_v ∂_u α` on the open region between `Σ` and the centre. -/
lemma al_v_u (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (h0 : 0 < u + v)
    (huv : u < v) : HasDerivAt (fun x => S.al_v x v) (Kal S u v) u := by
  have hU : ∀ p ∈ Ui, p ∈ S.D := fun p hp => by
    rw [hD]
    exact ⟨le_of_lt hp.1, le_of_lt hp.2⟩
  have hl' : ∀ p ∈ S.D, S.lam p.1 p.2 ≠ 0 := fun p hp => (hl p.1 p.2 (by rw [← hD]; exact hp)).ne'
  refine LukOh.mixed_deriv (F := S.al)
    (G := fun u v => S.φv u v * (S.Om u v / 4 + S.lam u v * S.nu u v) / S.lam u v ^ 2)
    (H := S.al_v) (K := Kal S) isOpen_Ui ?_ ?_ ?_ ((cont_Kal S hl').mono hU)
    (show ((u, v) : ℝ × ℝ) ∈ Ui from ⟨h0, huv⟩)
  · intro x y hp
    exact (S.hasDerivAt_al_u (hU _ hp) hp.1 hp.2 (hl' _ (hU _ hp))).congr_deriv
      (S.al_u_eq (hU _ hp) (hl' _ (hU _ hp)))
  · intro x y hp
    exact S.hasDerivAt_al_v (hU _ hp) hp.1 hp.2 (hl' _ (hU _ hp))
  · intro x y hp
    exact hasDerivAt_Kal S (hU _ hp) hp.1 hp.2 (hl' _ (hU _ hp))

lemma da_u (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) (h0 : 0 < u + v)
    (huv : u < v) (hn : S.nu u v < 0) :
    HasDerivAt (fun x => S.da x v)
      (-S.nu u v * (2 * qOf (S.r u v) (S.m u v) * S.da u v +
        S.th u v * (S.th u v ^ 2 - 3 * (2 * S.m u v / S.r u v)) /
          (fOf (S.r u v) (S.m u v) * S.r u v ^ 2))) u := by
  have hE : (u, v) ∈ E := ⟨h0.le, huv.le⟩
  have h : (u, v) ∈ S.D := by rw [hD]; exact hE
  have hr := (S.r_pos u v h huv).ne'
  have hl' := (hl u v hE).ne'
  have hf := (f_pos S h huv (hl u v hE) hn).ne'
  have hR := ruv_eq S h hr hf
  rw [qOf_eq] at hR
  have hOv : S.Omv u v = (S.lamv u v + S.r u v * S.φv u v ^ 2) * S.Om u v / S.lam u v := by
    rw [eq_div_iff hl']
    linarith [S.eq_vv u v h]
  refine ((al_v_u S hD hl h0 huv).div (S.lam_C1.deriv_u u v h h0 huv) hl').congr_deriv ?_
  rw [qOf_eq, mu_eq]
  exact alg_da hr hl' hf (Om_eq S h hr hf) hOv hR

/-! ### The structure -/

lemma Fo_subset_Fa (a : ℝ) : Fo a ⊆ Fa a := fun _ hp => ⟨hp.1, hp.2.1, hp.2.2.le⟩

lemma Fa_subset_E (a : ℝ) : Fa a ⊆ E := fun p hp =>
  ⟨by show 0 ≤ p.1 + p.2; linarith [hp.2.1], hp.2.2⟩

/-- The equations (E1)-(E5) in the far region `{v ≥ a}`, if `∂_v r > 0` everywhere and
`∂_u r < 0` on the part `{v ≥ a}` of `Σ`. -/
def far (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) {a : ℝ} (ha : 1 ≤ a)
    (hn : ∀ s, a ≤ s → S.nu (-s) s < 0) : Far a :=
  -- the points of the region, and the signs there
  have hFE : ∀ u v, -v ≤ u → u ≤ v → (u, v) ∈ E := fun u v h1 h2 =>
    ⟨by show 0 ≤ u + v; linarith, h2⟩
  have hFD : ∀ u v, -v ≤ u → u ≤ v → (u, v) ∈ S.D := fun u v h1 h2 => by
    rw [hD]; exact hFE u v h1 h2
  have hsub : Fa a ⊆ S.D := by rw [hD]; exact Fa_subset_E a
  have hsub' : Fo a ⊆ S.D := (Fo_subset_Fa a).trans hsub
  have hlam : ∀ u v, -v ≤ u → u ≤ v → 0 < S.lam u v := fun u v h1 h2 => hl u v (hFE u v h1 h2)
  have hnu : ∀ u v, a ≤ v → -v ≤ u → u ≤ v → S.nu u v < 0 := fun u v h0 h1 h2 =>
    S.nu_neg_of_init (hFD u v h1 h2) (hn v h0)
  have hs : ∀ u v : ℝ, -v < u → 0 < u + v := fun u v h => by linarith
  have hlne : ∀ p ∈ S.D, S.lam p.1 p.2 ≠ 0 := fun p hp => (hl p.1 p.2 (by rw [← hD]; exact hp)).ne'
  { ha := ha
    r := S.r
    lam := S.lam
    nu := S.nu
    m := S.m
    phi := S.φ
    th := S.th
    ze := S.ze
    da := S.da
    cont_r := S.r_C1.cont.mono hsub
    cont_lam := S.lam_C1.cont.mono hsub
    cont_nu := S.nu_C1.cont.mono hsub
    cont_m := S.m_C1E.cont.mono hsub
    cont_phi := S.φ_C1.cont.mono hsub'
    cont_th := ((S.r_C1.cont.mul S.φv_C1.cont).div S.lam_C1.cont hlne).mono hsub'
    cont_ze := ((S.r_C1.cont.mul S.φu_C1.cont).mono hsub').div (S.nu_C1.cont.mono hsub')
      (fun p hp => (hnu p.1 p.2 hp.1 hp.2.1 hp.2.2.le).ne)
    cont_da := ((S.al_C1E (fun u v h => hl u v (by rw [← hD]; exact h))).cont_v.div
      S.lam_C1.cont hlne).mono hsub'
    r_diag := fun v h0 => S.r_centre v (hFD v v (by linarith) le_rfl)
    m_diag := fun v h0 => by
      show S.r v v / 2 * _ = 0
      rw [S.r_centre v (hFD v v (by linarith) le_rfl), zero_div, zero_mul]
    lam_pos := fun u v _ h1 h2 => hlam u v h1 h2
    nu_neg := hnu
    f_pos := fun u v h0 h1 h2 => f_pos S (hFD u v h1 h2.le) h2 (hlam u v h1 h2.le)
      (hnu u v h0 h1 h2.le)
    r_v := fun u v _ h1 h2 => S.r_C1.deriv_v u v (hFD u v h1.le h2.le) (hs u v h1) h2
    nu_v := fun u v h0 h1 h2 => nu_v S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hlam u v h1.le h2.le) (hnu u v h0 h1.le h2.le)
    m_v := fun u v _ h1 h2 => m_v S (hFD u v h1.le h2.le) (hs u v h1) h2 (hlam u v h1.le h2.le)
    phi_v := fun u v _ h1 h2 => phi_v S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hlam u v h1.le h2.le)
    ze_v := fun u v h0 h1 h2 => ze_v S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hlam u v h1.le h2.le) (hnu u v h0 h1.le h2.le)
    r_u := fun u v _ h1 h2 => S.r_C1.deriv_u u v (hFD u v h1.le h2.le) (hs u v h1) h2
    lam_u := fun u v h0 h1 h2 => lam_u S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hlam u v h1.le h2.le) (hnu u v h0 h1.le h2.le)
    m_u := fun u v h0 h1 h2 => m_u S (hFD u v h1.le h2.le) (hs u v h1) h2 (hnu u v h0 h1.le h2.le)
    phi_u := fun u v h0 h1 h2 => phi_u S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hnu u v h0 h1.le h2.le)
    th_u := fun u v h0 h1 h2 => th_u S (hFD u v h1.le h2.le) (hs u v h1) h2
      (hlam u v h1.le h2.le) (hnu u v h0 h1.le h2.le)
    da_u := fun u v h0 h1 h2 => da_u S hD hl (hs u v h1) h2 (hnu u v h0 h1.le h2.le) }

end CauchyFarEqs

theorem exists_far_eqs (hD : S.D = E) (hl : ∀ u v, (u, v) ∈ E → 0 < S.lam u v) {a : ℝ}
    (ha : 1 ≤ a) (hn : ∀ s, a ≤ s → S.nu (-s) s < 0) :
    ∃ T : Far a, T.r = S.r ∧ T.lam = S.lam ∧ T.nu = S.nu ∧ T.m = S.m ∧ T.phi = S.φ ∧
      T.th = S.th ∧ T.ze = S.ze ∧ T.da = S.da :=
  ⟨CauchyFarEqs.far S hD hl ha hn, rfl, rfl, rfl, rfl, rfl, rfl, rfl, rfl⟩

end CauchyDev

end ScalarCollapse
