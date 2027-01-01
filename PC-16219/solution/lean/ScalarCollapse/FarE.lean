import ScalarCollapse.Far

/-!
# The far region between `Σ` and the outgoing cone from its centre: definitions

`FarE a` is the counterpart of `Far a` for the smaller region `{v ≥ a, -v ≤ u ≤ 0}`, on which
`1 - 2m/r ≥ 9/10` is assumed. Nothing is assumed about the part `{u > 0}`; in particular the
ingoing rays need not reach the centre. The names and the equations are those of `Far`.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- `{v ≥ a, -v ≤ u ≤ 0}` -/
def Fe (a : ℝ) : Set (ℝ × ℝ) := {p | a ≤ p.2 ∧ -p.2 ≤ p.1 ∧ p.1 ≤ 0}

structure FarE (a : ℝ) where
  ha : 1 ≤ a
  r : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  m : ℝ → ℝ → ℝ
  phi : ℝ → ℝ → ℝ
  th : ℝ → ℝ → ℝ
  ze : ℝ → ℝ → ℝ
  da : ℝ → ℝ → ℝ
  cont_r : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2) (Fe a)
  cont_lam : ContinuousOn (fun p : ℝ × ℝ => lam p.1 p.2) (Fe a)
  cont_nu : ContinuousOn (fun p : ℝ × ℝ => nu p.1 p.2) (Fe a)
  cont_m : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) (Fe a)
  cont_phi : ContinuousOn (fun p : ℝ × ℝ => phi p.1 p.2) (Fe a)
  cont_th : ContinuousOn (fun p : ℝ × ℝ => th p.1 p.2) (Fe a)
  cont_ze : ContinuousOn (fun p : ℝ × ℝ => ze p.1 p.2) (Fe a)
  cont_da : ContinuousOn (fun p : ℝ × ℝ => da p.1 p.2) (Fe a)
  r_pos : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 0 < r u v
  m_nonneg : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 0 ≤ m u v
  lam_pos : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 0 < lam u v
  nu_neg : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → nu u v < 0
  f_ge : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 9 / 10 ≤ fOf (r u v) (m u v)
  r_v : ∀ u v, a ≤ v → -v < u → u ≤ 0 → HasDerivAt (fun y => r u y) (lam u v) v
  nu_v : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun y => nu u y) (qOf (r u v) (m u v) * lam u v * nu u v) v
  m_v : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun y => m u y) (1 / 2 * fOf (r u v) (m u v) * lam u v * th u v ^ 2) v
  phi_v : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun y => phi u y) (lam u v * th u v / r u v) v
  ze_v : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun y => ze u y)
      (-lam u v * (qOf (r u v) (m u v) * ze u v + th u v / r u v)) v
  r_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 → HasDerivAt (fun x => r x v) (nu u v) u
  lam_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun x => lam x v) (qOf (r u v) (m u v) * lam u v * nu u v) u
  m_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun x => m x v) (1 / 2 * fOf (r u v) (m u v) * nu u v * ze u v ^ 2) u
  phi_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun x => phi x v) (nu u v * ze u v / r u v) u
  th_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun x => th x v)
      (-nu u v * (qOf (r u v) (m u v) * th u v + ze u v / r u v)) u
  da_u : ∀ u v, a ≤ v → -v < u → u ≤ 0 →
    HasDerivAt (fun x => da x v)
      (-nu u v * (2 * qOf (r u v) (m u v) * da u v +
        th u v * (th u v ^ 2 - 3 * (2 * m u v / r u v)) /
          (fOf (r u v) (m u v) * r u v ^ 2))) u

namespace FarE

variable {a : ℝ} (T : FarE a)

/-- `f = 1 - 2m/r` -/
def f (u v : ℝ) : ℝ := fOf (T.r u v) (T.m u v)
/-- `μ = 2m/r` -/
def mu (u v : ℝ) : ℝ := 2 * T.m u v / T.r u v
/-- `μ/(f r)` -/
def q (u v : ℝ) : ℝ := qOf (T.r u v) (T.m u v)
/-- `α = φ + θ = ∂_v(rφ)/λ` -/
def al (u v : ℝ) : ℝ := T.phi u v + T.th u v
/-- `β = φ + ζ = ∂_u(rφ)/ν` -/
def be (u v : ℝ) : ℝ := T.phi u v + T.ze u v

/-- What is known on `Σ = {u = -v}`. -/
structure OnSigma (ω K : ℝ) : Prop where
  hK : 1 ≤ K
  lam_ge : ∀ s, a ≤ s → 1 / K ≤ T.lam (-s) s
  lam_le : ∀ s, a ≤ s → T.lam (-s) s ≤ K
  nu_ge : ∀ s, a ≤ s → 1 / K ≤ -T.nu (-s) s
  nu_le : ∀ s, a ≤ s → -T.nu (-s) s ≤ K
  /-- the derivative of `r` along `Σ` -/
  r_deriv : ∀ s, a < s → HasDerivAt (fun t => T.r (-t) t) (T.lam (-s) s - T.nu (-s) s) s
  m_le : ∀ s, a ≤ s → T.m (-s) s ≤ K
  phi_le : ∀ s, a ≤ s → |T.phi (-s) s| ≤ K * s ^ (-ω)
  al_le : ∀ s, a ≤ s → |T.al (-s) s| ≤ K * s ^ (-ω)
  be_le : ∀ s, a ≤ s → |T.be (-s) s| ≤ K * s ^ (-ω)
  da_le : ∀ s, a ≤ s → |T.da (-s) s| ≤ K * s ^ (-(1 + ω))

/-- What is assumed about the size of `r`, and on the past boundary `{v = a, -a ≤ u ≤ 0}`. -/
structure Start (K N : ℝ) : Prop where
  r_ge : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 20 * K ^ 3 ≤ T.r u v
  rS_le : T.r (-a) a ≤ N
  nu_le : ∀ x, -a ≤ x → x ≤ 0 → -T.nu x a ≤ N
  be_le : ∀ x, -a ≤ x → x ≤ 0 → |T.be x a| ≤ N

/-- Bounds on the whole region (Steps 1-3 of Lemma 10). -/
structure Bounds (C : ℝ) : Prop where
  hC : 1 ≤ C
  r_ge : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → v ≤ C * T.r u v
  r_le : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → T.r u v ≤ C * v
  lam_ge : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → 1 ≤ C * T.lam u v
  lam_le : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → T.lam u v ≤ C
  nu_le : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → -T.nu u v ≤ C
  m_le : ∀ u v, a ≤ v → -v ≤ u → u ≤ 0 → T.m u v ≤ C

end FarE

end ScalarCollapse
