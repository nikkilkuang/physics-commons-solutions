import ScalarCollapse.Defs
import ScalarCollapse.Calc

/-!
# Solutions on a domain `D ⊆ Q`

`DSol` is the counterpart of `Sol` for a development that need not cover all of `Q`: the domain
`D` is relatively open in `Q`, contains the initial cone, and contains with a point all points of
`Q` in its past. The names and the equations are those of `Sol` (fewer of them are needed).
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

structure DSol where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ Q
  D_init : ∀ v, 1 ≤ v → (1, v) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D
  r : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  m : ℝ → ℝ → ℝ
  phi : ℝ → ℝ → ℝ
  th : ℝ → ℝ → ℝ
  ze : ℝ → ℝ → ℝ
  da : ℝ → ℝ → ℝ
  cont_r : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2) D
  cont_lam : ContinuousOn (fun p : ℝ × ℝ => lam p.1 p.2) D
  cont_nu : ContinuousOn (fun p : ℝ × ℝ => nu p.1 p.2) D
  cont_m : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) D
  cont_phi : ContinuousOn (fun p : ℝ × ℝ => phi p.1 p.2) (D ∩ {p | p.1 < p.2})
  cont_th : ContinuousOn (fun p : ℝ × ℝ => th p.1 p.2) D
  cont_ze : ContinuousOn (fun p : ℝ × ℝ => ze p.1 p.2) D
  cont_da : ContinuousOn (fun p : ℝ × ℝ => da p.1 p.2) D
  r_diag : ∀ u, (u, u) ∈ D → r u u = 0
  m_diag : ∀ u, (u, u) ∈ D → m u u = 0
  th_diag : ∀ u, (u, u) ∈ D → th u u = 0
  ze_diag : ∀ u, (u, u) ∈ D → ze u u = 0
  lam_diag : ∀ u, (u, u) ∈ D → lam u u = -nu u u
  lam_pos : ∀ u v, (u, v) ∈ D → 0 < lam u v
  nu_neg : ∀ u v, (u, v) ∈ D → nu u v < 0
  f_pos : ∀ u v, (u, v) ∈ D → u < v → 0 < fOf (r u v) (m u v)
  -- along the outgoing cones
  r_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => r u y) (lam u v) v
  nu_v : ∀ u v, (u, v) ∈ D → u < v →
    HasDerivAt (fun y => nu u y) (qOf (r u v) (m u v) * lam u v * nu u v) v
  m_v : ∀ u v, (u, v) ∈ D → u < v →
    HasDerivAt (fun y => m u y) (1 / 2 * fOf (r u v) (m u v) * lam u v * th u v ^ 2) v
  phi_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => phi u y) (lam u v * th u v / r u v) v
  th_v : ∀ u v, (u, v) ∈ D → u < v →
    HasDerivAt (fun y => th u y) (lam u v * (da u v - th u v / r u v)) v
  ze_v : ∀ u v, (u, v) ∈ D → u < v →
    HasDerivAt (fun y => ze u y)
      (-lam u v * (qOf (r u v) (m u v) * ze u v + th u v / r u v)) v
  -- along the ingoing rays
  r_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => r x v) (nu u v) u
  lam_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v →
    HasDerivAt (fun x => lam x v) (qOf (r u v) (m u v) * lam u v * nu u v) u
  m_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v →
    HasDerivAt (fun x => m x v) (1 / 2 * fOf (r u v) (m u v) * nu u v * ze u v ^ 2) u
  phi_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v →
    HasDerivAt (fun x => phi x v) (nu u v * ze u v / r u v) u
  th_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v →
    HasDerivAt (fun x => th x v)
      (-nu u v * (qOf (r u v) (m u v) * th u v + ze u v / r u v)) u
  da_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v →
    HasDerivAt (fun x => da x v)
      (-nu u v * (2 * qOf (r u v) (m u v) * da u v +
        th u v * (th u v ^ 2 - 3 * (2 * m u v / r u v)) /
          (fOf (r u v) (m u v) * r u v ^ 2))) u

namespace DSol

/-- `f = 1 - 2m/r` -/
def f (S : DSol) (u v : ℝ) : ℝ := fOf (S.r u v) (S.m u v)
/-- `μ = 2m/r` -/
def mu (S : DSol) (u v : ℝ) : ℝ := 2 * S.m u v / S.r u v
/-- `μ/(f r)` -/
def q (S : DSol) (u v : ℝ) : ℝ := qOf (S.r u v) (S.m u v)
/-- `γ = -ν/f` -/
def ga (S : DSol) (u v : ℝ) : ℝ := -S.nu u v / S.f u v
/-- `α = φ + θ = ∂_v(rφ)/λ` -/
def al (S : DSol) (u v : ℝ) : ℝ := S.phi u v + S.th u v
/-- `Z = r |∂_r α|` -/
def Z (S : DSol) (u v : ℝ) : ℝ := S.r u v * |S.da u v|

/-- The continuation criterion (Proposition A (2) of `solution.md`): if the solution exists on
`{1 ≤ u < u₁, u ≤ v < v₁}` and `∂_r α` is bounded there, then it contains `(u₁, v₁)`. -/
def Maximal (S : DSol) : Prop := ∀ u1 v1, 1 < u1 → u1 ≤ v1 →
  (∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → (u, v) ∈ S.D) →
  (∃ C, ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → |S.da u v| ≤ C) → (u1, v1) ∈ S.D

/-- `f ≥ g` at all points of the domain with `u ≤ U`. -/
def GapTo (S : DSol) (g U : ℝ) : Prop := ∀ u v, (u, v) ∈ S.D → u ≤ U → u < v → g ≤ S.f u v

/-- The cones `C_u`, `1 ≤ u ≤ U`, are contained in the domain. -/
def ConesTo (S : DSol) (U : ℝ) : Prop := ∀ u v, 1 ≤ u → u ≤ U → u ≤ v → (u, v) ∈ S.D

/-- The mass is bounded by `M`. -/
def MassBdd (S : DSol) (M : ℝ) : Prop := ∀ u v, (u, v) ∈ S.D → S.m u v ≤ M

variable (S : DSol) {u v u' v' : ℝ}

/-! ### Points of the domain, continuity along lines -/

lemma one_le (h : (u, v) ∈ S.D) : 1 ≤ u := (S.D_sub h).1

lemma le_of_mem (h : (u, v) ∈ S.D) : u ≤ v := (S.D_sub h).2

lemma mem_v {y : ℝ} (h : (u, v) ∈ S.D) (h1 : u ≤ y) (h2 : y ≤ v) : (u, y) ∈ S.D :=
  S.D_past u v u y h (S.one_le h) le_rfl h1 h2

lemma mem_u {x : ℝ} (h : (u, v) ∈ S.D) (h1 : 1 ≤ x) (h2 : x ≤ u) : (x, v) ∈ S.D :=
  S.D_past u v x v h h1 h2 (h2.trans (S.le_of_mem h)) le_rfl

lemma mem_diag (h : (u, v) ∈ S.D) : (u, u) ∈ S.D := S.mem_v h le_rfl (S.le_of_mem h)

variable {S} in
lemma contOn_v {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Icc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn (fun _ hy => S.mem_v h hy.1 hy.2)

variable {S} in
lemma contOn_u {F : ℝ → ℝ → ℝ} (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) S.D)
    (h : (u, v) ∈ S.D) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn (fun _ hx => S.mem_u h hx.1 hx.2)

variable {S} in
lemma contOn_v' {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (S.D ∩ {p | p.1 < p.2}))
    (h : (u, v) ∈ S.D) : ContinuousOn (fun y => F u y) (Ioc u v) :=
  hF.comp (f := fun y : ℝ => ((u, y) : ℝ × ℝ))
    (continuous_const.prodMk continuous_id).continuousOn
    (fun _ hy => ⟨S.mem_v h hy.1.le hy.2, hy.1⟩)

variable {S} in
lemma contOn_u' {F : ℝ → ℝ → ℝ}
    (hF : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) (S.D ∩ {p | p.1 < p.2}))
    (h : (u, v) ∈ S.D) (huv : u < v) : ContinuousOn (fun x => F x v) (Icc 1 u) :=
  hF.comp (f := fun x : ℝ => ((x, v) : ℝ × ℝ))
    (continuous_id.prodMk continuous_const).continuousOn
    (fun _ hx => ⟨S.mem_u h hx.1 hx.2, hx.2.trans_lt huv⟩)

/-! ### Signs and monotonicity -/

lemma r_lt_v (h : (u, v') ∈ S.D) (huv : u ≤ v) (hvv : v < v') : S.r u v < S.r u v' :=
  lt_of_deriv_pos (F := fun y => S.r u y) (F' := fun y => S.lam u y) hvv
    ((contOn_v S.cont_r h).mono (Icc_subset_Icc_left huv))
    (fun y hy => S.r_v u y (S.mem_v h (huv.trans hy.1.le) hy.2.le) (huv.trans_lt hy.1))
    (fun y hy => S.lam_pos u y (S.mem_v h (huv.trans hy.1.le) hy.2.le))

lemma r_le_v (h : (u, v') ∈ S.D) (huv : u ≤ v) (hvv : v ≤ v') : S.r u v ≤ S.r u v' := by
  rcases hvv.eq_or_lt with h' | h'
  · rw [h']
  · exact (S.r_lt_v h huv h').le

lemma r_pos (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.r u v := by
  have := S.r_lt_v h le_rfl huv
  rwa [S.r_diag u (S.mem_diag h)] at this

lemma r_nonneg (h : (u, v) ∈ S.D) : 0 ≤ S.r u v := by
  have := S.r_le_v h le_rfl (S.le_of_mem h)
  rwa [S.r_diag u (S.mem_diag h)] at this

lemma lt_of_r_pos (h : (u, v) ∈ S.D) (hr : 0 < S.r u v) : u < v := by
  rcases (S.le_of_mem h).eq_or_lt with h' | h'
  · subst h'
    rw [S.r_diag u h] at hr
    exact absurd hr (lt_irrefl _)
  · exact h'

lemma f_pos' (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.f u v := S.f_pos u v h huv

lemma m_mono_v (h : (u, v') ∈ S.D) (huv : u ≤ v) (hvv : v ≤ v') : S.m u v ≤ S.m u v' :=
  le_of_deriv_nonneg (F := fun y => S.m u y) hvv
    ((contOn_v S.cont_m h).mono (Icc_subset_Icc_left huv))
    (fun y hy => S.m_v u y (S.mem_v h (huv.trans hy.1.le) hy.2.le) (huv.trans_lt hy.1))
    (fun y hy => by
      have h0 := S.mem_v h (huv.trans hy.1.le) hy.2.le
      have h1 := S.f_pos u y h0 (huv.trans_lt hy.1)
      have h2 := S.lam_pos u y h0
      positivity)

lemma m_nonneg (h : (u, v) ∈ S.D) : 0 ≤ S.m u v := by
  have := S.m_mono_v h le_rfl (S.le_of_mem h)
  rwa [S.m_diag u (S.mem_diag h)] at this

lemma f_le_one (h : (u, v) ∈ S.D) (huv : u < v) : S.f u v ≤ 1 := by
  have h1 := S.m_nonneg h
  have h2 := S.r_pos h huv
  have : 0 ≤ 2 * S.m u v / S.r u v := by positivity
  unfold f fOf
  linarith

lemma f_eq (u v : ℝ) : S.f u v = 1 - S.mu u v := rfl

lemma mu_nonneg (h : (u, v) ∈ S.D) : 0 ≤ S.mu u v := by
  have h1 := S.m_nonneg h
  have h2 := S.r_nonneg h
  unfold mu
  positivity

lemma mu_lt_one (h : (u, v) ∈ S.D) (huv : u < v) : S.mu u v < 1 := by
  have := S.f_pos' h huv
  rw [f_eq] at this
  linarith

lemma q_eq (u v : ℝ) : S.q u v = S.mu u v / (S.f u v * S.r u v) := rfl

lemma q_nonneg (h : (u, v) ∈ S.D) (huv : u < v) : 0 ≤ S.q u v := by
  have h1 := S.mu_nonneg h
  have h2 := S.r_pos h huv
  have h3 := S.f_pos' h huv
  rw [q_eq]
  positivity

/-- `q = 2m/(f r²)` -/
lemma q_eq' (h : (u, v) ∈ S.D) (huv : u < v) : S.q u v = 2 * S.m u v / (S.f u v * S.r u v ^ 2) := by
  have h2 := (S.r_pos h huv).ne'
  have h3 := (S.f_pos' h huv).ne'
  rw [q_eq]
  unfold mu
  field_simp

lemma two_m_lt_r (h : (u, v) ∈ S.D) (huv : u < v) : 2 * S.m u v < S.r u v := by
  have h1 := S.mu_lt_one h huv
  have h2 := S.r_pos h huv
  unfold mu at h1
  rwa [div_lt_one h2] at h1

lemma r_lt_u (h : (u', v) ∈ S.D) (hu : 1 ≤ u) (huu : u < u') : S.r u' v < S.r u v := by
  have hc : ContinuousOn (fun x => S.r x v) (Icc u u') :=
    (contOn_u S.cont_r h).mono (Icc_subset_Icc_left hu)
  have huv := S.le_of_mem h
  have := lt_of_deriv_pos (F := fun x => -S.r x v) (F' := fun x => -S.nu x v) huu hc.neg
    (fun x hx => (S.r_u x v (S.mem_u h (hu.trans hx.1.le) hx.2.le) (hu.trans_lt hx.1)
      (hx.2.trans_le huv)).neg)
    (fun x hx => by
      have := S.nu_neg x v (S.mem_u h (hu.trans hx.1.le) hx.2.le)
      linarith)
  linarith

lemma r_le_u (h : (u', v) ∈ S.D) (hu : 1 ≤ u) (huu : u ≤ u') : S.r u' v ≤ S.r u v := by
  rcases huu.eq_or_lt with h' | h'
  · rw [h']
  · exact (S.r_lt_u h hu h').le

lemma m_anti_u (h : (u', v) ∈ S.D) (hu : 1 ≤ u) (huu : u ≤ u') : S.m u' v ≤ S.m u v :=
  le_of_deriv_nonpos (F := fun x => S.m x v) huu
    ((contOn_u S.cont_m h).mono (Icc_subset_Icc_left hu))
    (fun x hx => S.m_u x v (S.mem_u h (hu.trans hx.1.le) hx.2.le) (hu.trans_lt hx.1)
      (hx.2.trans_le (S.le_of_mem h)))
    (fun x hx => by
      have h0 := S.mem_u h (hu.trans hx.1.le) hx.2.le
      have h1 := S.f_pos x v h0 (hx.2.trans_le (S.le_of_mem h))
      have h2 := S.nu_neg x v h0
      have h3 : 0 ≤ 1 / 2 * fOf (S.r x v) (S.m x v) * (-S.nu x v) * S.ze x v ^ 2 := by
        have : 0 < -S.nu x v := by linarith
        positivity
      nlinarith [h3])

lemma nu_anti_v (h : (u, v') ∈ S.D) (huv : u ≤ v) (hvv : v ≤ v') : S.nu u v' ≤ S.nu u v :=
  le_of_deriv_nonpos (F := fun y => S.nu u y) hvv
    ((contOn_v S.cont_nu h).mono (Icc_subset_Icc_left huv))
    (fun y hy => S.nu_v u y (S.mem_v h (huv.trans hy.1.le) hy.2.le) (huv.trans_lt hy.1))
    (fun y hy => by
      have h0 := S.mem_v h (huv.trans hy.1.le) hy.2.le
      have h1 := S.q_nonneg h0 (huv.trans_lt hy.1)
      have h2 := S.lam_pos u y h0
      have h3 := S.nu_neg u y h0
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma lam_anti_u (h : (u', v) ∈ S.D) (hu : 1 ≤ u) (huu : u ≤ u') : S.lam u' v ≤ S.lam u v :=
  le_of_deriv_nonpos (F := fun x => S.lam x v) huu
    ((contOn_u S.cont_lam h).mono (Icc_subset_Icc_left hu))
    (fun x hx => S.lam_u x v (S.mem_u h (hu.trans hx.1.le) hx.2.le) (hu.trans_lt hx.1)
      (hx.2.trans_le (S.le_of_mem h)))
    (fun x hx => by
      have h0 := S.mem_u h (hu.trans hx.1.le) hx.2.le
      have h1 := S.q_nonneg h0 (hx.2.trans_le (S.le_of_mem h))
      have h2 := S.lam_pos x v h0
      have h3 := S.nu_neg x v h0
      exact mul_nonpos_of_nonneg_of_nonpos (mul_nonneg h1 h2.le) h3.le)

lemma ga_pos (h : (u, v) ∈ S.D) (huv : u < v) : 0 < S.ga u v :=
  div_pos (by linarith [S.nu_neg u v h]) (S.f_pos' h huv)

lemma neg_nu_eq (h : (u, v) ∈ S.D) (huv : u < v) : -S.nu u v = S.f u v * S.ga u v := by
  have := (S.f_pos' h huv).ne'
  unfold ga
  field_simp

lemma neg_nu_le_ga (h : (u, v) ∈ S.D) (huv : u < v) : -S.nu u v ≤ S.ga u v := by
  rw [S.neg_nu_eq h huv]
  have h1 := S.f_le_one h huv
  have h2 := S.ga_pos h huv
  nlinarith

lemma Z_nonneg (h : (u, v) ∈ S.D) : 0 ≤ S.Z u v :=
  mul_nonneg (S.r_nonneg h) (abs_nonneg _)

lemma cont_Z : ContinuousOn (fun p : ℝ × ℝ => S.Z p.1 p.2) S.D := S.cont_r.mul S.cont_da.abs

/-- `f` is continuous off the centre. -/
lemma cont_f : ContinuousOn (fun p : ℝ × ℝ => S.f p.1 p.2) (S.D ∩ {p | p.1 < p.2}) :=
  continuousOn_const.sub ((continuousOn_const.mul (S.cont_m.mono inter_subset_left)).div
    (S.cont_r.mono inter_subset_left) (fun p hp => (S.r_pos hp.1 hp.2).ne'))

/-- `γ` is continuous off the centre. -/
lemma cont_ga : ContinuousOn (fun p : ℝ × ℝ => S.ga p.1 p.2) (S.D ∩ {p | p.1 < p.2}) :=
  (S.cont_nu.mono inter_subset_left).neg.div S.cont_f (fun p hp => (S.f_pos' hp.1 hp.2).ne')

/-! ### Derivatives along the cones -/

lemma al_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.al u y) (S.lam u v * S.da u v) v := by
  refine ((S.phi_v u v h huv).add (S.th_v u v h huv)).congr_deriv ?_
  ring

lemma f_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.f u y)
      (S.lam u v / S.r u v * (S.mu u v - S.f u v * S.th u v ^ 2)) v := by
  have hr := (S.r_pos h huv).ne'
  refine ((((S.m_v u v h huv).const_mul 2).div (S.r_v u v h huv) hr).const_sub 1).congr_deriv ?_
  unfold mu f
  field_simp
  ring

lemma ga_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.ga u y) (S.ga u v * (S.lam u v * S.th u v ^ 2 / S.r u v)) v := by
  have hr := (S.r_pos h huv).ne'
  have hf := (S.f_pos' h huv).ne'
  refine ((S.nu_v u v h huv).neg.div (S.f_v h huv) hf).congr_deriv ?_
  change (-(S.q u v * S.lam u v * S.nu u v) * S.f u v - -S.nu u v * _) / S.f u v ^ 2 = _
  rw [q_eq]
  unfold ga
  field_simp
  ring

lemma log_ga_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => Real.log (S.ga u y)) (S.lam u v * S.th u v ^ 2 / S.r u v) v := by
  have h' := (S.ga_pos h huv).ne'
  refine ((S.ga_v h huv).log h').congr_deriv ?_
  field_simp

lemma log_r_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => Real.log (S.r u y)) (S.lam u v / S.r u v) v :=
  (S.r_v u v h huv).log (S.r_pos h huv).ne'

/-- `log (-ν)` has the `v`-derivative `q λ`. -/
lemma log_nu_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => Real.log (-S.nu u y)) (S.q u v * S.lam u v) v := by
  have h' := (S.nu_neg u v h).ne
  refine ((S.nu_v u v h huv).neg.log (neg_ne_zero.2 h')).congr_deriv ?_
  change -(S.q u v * S.lam u v * S.nu u v) / -S.nu u v = _
  field_simp

/-- `r θ` has the derivative `λ (r α')`. -/
lemma rth_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * S.th u y) (S.lam u v * (S.r u v * S.da u v)) v := by
  have hr := (S.r_pos h huv).ne'
  refine ((S.r_v u v h huv).mul (S.th_v u v h huv)).congr_deriv ?_
  field_simp
  ring

/-- `r (φ - c)` has the derivative `λ (α - c)`. -/
lemma rphi_v (c : ℝ) (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * (S.phi u y - c)) (S.lam u v * (S.al u v - c)) v := by
  have hr := (S.r_pos h huv).ne'
  refine ((S.r_v u v h huv).mul ((S.phi_v u v h huv).sub_const c)).congr_deriv ?_
  unfold al
  field_simp
  ring

/-- `r (-ν)` has the derivative `λ γ`. -/
lemma rnu_v (h : (u, v) ∈ S.D) (huv : u < v) :
    HasDerivAt (fun y => S.r u y * (-S.nu u y)) (S.lam u v * S.ga u v) v := by
  have hr := (S.r_pos h huv).ne'
  have hf := (S.f_pos' h huv).ne'
  refine ((S.r_v u v h huv).mul (S.nu_v u v h huv).neg).congr_deriv ?_
  change S.lam u v * -S.nu u v + S.r u v * -(S.q u v * S.lam u v * S.nu u v) = _
  rw [q_eq]
  unfold ga
  have hmu : S.mu u v = 1 - S.f u v := by rw [f_eq]; ring
  rw [hmu]
  field_simp
  ring

lemma ga_mono_v (h : (u, v') ∈ S.D) (huv : u < v) (hvv : v ≤ v') : S.ga u v ≤ S.ga u v' := by
  have hd : ∀ y ∈ Icc v v', HasDerivAt (fun y => S.ga u y)
      (S.ga u y * (S.lam u y * S.th u y ^ 2 / S.r u y)) y := fun y hy =>
    S.ga_v (S.mem_v h (huv.le.trans hy.1) hy.2) (huv.trans_le hy.1)
  refine le_of_deriv_nonneg (F := fun y => S.ga u y) hvv
    (fun y hy => (hd y hy).continuousAt.continuousWithinAt)
    (fun y hy => hd y ⟨hy.1.le, hy.2.le⟩) (fun y hy => ?_)
  have h0 := S.mem_v h (huv.le.trans hy.1.le) hy.2.le
  have h1 := S.ga_pos h0 (huv.trans hy.1)
  have h2 := S.lam_pos u y h0
  have h3 := S.r_pos h0 (huv.trans hy.1)
  positivity

/-! ### Derivatives along the ingoing rays -/

lemma al_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.al x v) (-S.nu u v * S.q u v * S.th u v) u := by
  refine ((S.phi_u u v h hu huv).add (S.th_u u v h hu huv)).congr_deriv ?_
  unfold q
  ring

/-- (E5): `∂_u (r α') = (-ν/r) (-(1 - 2μ/f) r α' + S)`, `S = f⁻¹ θ (θ² - 3μ)`. -/
lemma rda_u (h : (u, v) ∈ S.D) (hu : 1 < u) (huv : u < v) :
    HasDerivAt (fun x => S.r x v * S.da x v)
      ((-S.nu u v / S.r u v) *
        (-(1 - 2 * S.mu u v / S.f u v) * (S.r u v * S.da u v) +
          S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / S.f u v)) u := by
  have hr := (S.r_pos h huv).ne'
  have hf := (S.f_pos' h huv).ne'
  refine ((S.r_u u v h hu huv).mul (S.da_u u v h hu huv)).congr_deriv ?_
  change S.nu u v * S.da u v + S.r u v * (-S.nu u v * (2 * S.q u v * S.da u v +
    S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / (S.f u v * S.r u v ^ 2))) = _
  rw [q_eq]
  field_simp
  ring

end DSol

end ScalarCollapse
