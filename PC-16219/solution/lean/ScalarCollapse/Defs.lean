import ScalarCollapse.Prelude

/-!
# Internal form of a `C¹` solution of the spherically symmetric Einstein–scalar system

Notation as in `solution.md`, section 1: `lam = ∂_v r`, `nu = ∂_u r`, `f = 1 - 2m/r`, `mu = 2m/r`,
`ga = -nu/f`, `al = ∂_v(rφ)/lam`, `be = ∂_u(rφ)/nu`, `th = al - φ`, `ze = be - φ`,
`da = lam⁻¹ ∂_v al` (this is `∂_r α` along the cones), `db = nu⁻¹ ∂_u be`, `dl = ∂_v log lam`.

The domain is all of `Q = {(u,v) : 1 ≤ u ≤ v}`; this is hypothesis (i).
The structure `Sol` lists the equations (E1)-(E6), (E8) of the text and the regularity up to the
centre `u = v`. In `LukOh.lean` it is constructed from a `C¹` solution in the sense of Luk–Oh.
-/

open Set Filter Topology

noncomputable section

namespace ScalarCollapse

/-- The region `{(u,v) : 1 ≤ u ≤ v}`. -/
def Q : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 ≤ p.2}

/-- The region without the centre. -/
def Qo : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 < p.2}

/-- `1 - 2m/r`. -/
def fOf (r m : ℝ) : ℝ := 1 - 2 * m / r

/-- `μ/(f r)` with `μ = 2m/r`. -/
def qOf (r m : ℝ) : ℝ := (2 * m / r) / (fOf r m * r)

/-- Internal form of a `C¹` solution on `Q`. -/
structure Sol where
  r : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  m : ℝ → ℝ → ℝ
  phi : ℝ → ℝ → ℝ
  th : ℝ → ℝ → ℝ
  ze : ℝ → ℝ → ℝ
  da : ℝ → ℝ → ℝ
  db : ℝ → ℝ → ℝ
  dl : ℝ → ℝ → ℝ
  -- continuity up to the centre
  cont_r : ContinuousOn (fun p : ℝ × ℝ => r p.1 p.2) Q
  cont_lam : ContinuousOn (fun p : ℝ × ℝ => lam p.1 p.2) Q
  cont_nu : ContinuousOn (fun p : ℝ × ℝ => nu p.1 p.2) Q
  cont_m : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) Q
  cont_phi : ContinuousOn (fun p : ℝ × ℝ => phi p.1 p.2) Qo
  cont_th : ContinuousOn (fun p : ℝ × ℝ => th p.1 p.2) Q
  cont_ze : ContinuousOn (fun p : ℝ × ℝ => ze p.1 p.2) Q
  cont_da : ContinuousOn (fun p : ℝ × ℝ => da p.1 p.2) Q
  cont_db : ContinuousOn (fun p : ℝ × ℝ => db p.1 p.2) Q
  cont_dl : ContinuousOn (fun p : ℝ × ℝ => dl p.1 p.2) Q
  -- the centre
  r_diag : ∀ u, 1 ≤ u → r u u = 0
  m_diag : ∀ u, 1 ≤ u → m u u = 0
  th_diag : ∀ u, 1 ≤ u → th u u = 0
  ze_diag : ∀ u, 1 ≤ u → ze u u = 0
  lam_diag : ∀ u, 1 ≤ u → lam u u = - nu u u
  db_diag : ∀ u, 1 ≤ u → db u u = - da u u
  -- signs
  lam_pos : ∀ u v, 1 ≤ u → u ≤ v → 0 < lam u v
  nu_neg : ∀ u v, 1 ≤ u → u ≤ v → nu u v < 0
  f_pos : ∀ u v, 1 ≤ u → u < v → 0 < fOf (r u v) (m u v)
  -- equations along the outgoing cones (`u` fixed)
  r_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => r u y) (lam u v) v
  lam_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => lam u y) (lam u v * dl u v) v
  nu_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => nu u y) (qOf (r u v) (m u v) * lam u v * nu u v) v
  m_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => m u y) (1 / 2 * fOf (r u v) (m u v) * lam u v * th u v ^ 2) v
  phi_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => phi u y) (lam u v * th u v / r u v) v
  th_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => th u y) (lam u v * (da u v - th u v / r u v)) v
  ze_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => ze u y)
      (-lam u v * (qOf (r u v) (m u v) * ze u v + th u v / r u v)) v
  db_v : ∀ u v, 1 ≤ u → u < v →
    HasDerivAt (fun y => db u y)
      (-lam u v * (2 * qOf (r u v) (m u v) * db u v +
        ze u v * (ze u v ^ 2 - 3 * (2 * m u v / r u v)) /
          (fOf (r u v) (m u v) * r u v ^ 2))) v
  -- equations along the ingoing rays (`v` fixed)
  r_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => r x v) (nu u v) u
  lam_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => lam x v) (qOf (r u v) (m u v) * lam u v * nu u v) u
  m_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => m x v) (1 / 2 * fOf (r u v) (m u v) * nu u v * ze u v ^ 2) u
  phi_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => phi x v) (nu u v * ze u v / r u v) u
  th_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => th x v)
      (-nu u v * (qOf (r u v) (m u v) * th u v + ze u v / r u v)) u
  ze_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => ze x v) (nu u v * (db u v - ze u v / r u v)) u
  da_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => da x v)
      (-nu u v * (2 * qOf (r u v) (m u v) * da u v +
        th u v * (th u v ^ 2 - 3 * (2 * m u v / r u v)) /
          (fOf (r u v) (m u v) * r u v ^ 2))) u
  dl_u : ∀ u v, 1 < u → u < v →
    HasDerivAt (fun x => dl x v)
      (lam u v * nu u v / (r u v ^ 2 * fOf (r u v) (m u v)) *
        (th u v ^ 2 - 2 * (2 * m u v / r u v))) u

namespace Sol

variable (S : Sol)

/-- `f = 1 - 2m/r` -/
def f (u v : ℝ) : ℝ := fOf (S.r u v) (S.m u v)
/-- `μ = 2m/r` -/
def mu (u v : ℝ) : ℝ := 2 * S.m u v / S.r u v
/-- `μ/(f r)` -/
def q (u v : ℝ) : ℝ := qOf (S.r u v) (S.m u v)
/-- `γ = -ν/f` -/
def ga (u v : ℝ) : ℝ := -S.nu u v / S.f u v
/-- `α = φ + θ = ∂_v(rφ)/λ` -/
def al (u v : ℝ) : ℝ := S.phi u v + S.th u v
/-- `β = φ + ζ = ∂_u(rφ)/ν` -/
def be (u v : ℝ) : ℝ := S.phi u v + S.ze u v
/-- `Z = r |∂_r α|` -/
def Z (u v : ℝ) : ℝ := S.r u v * |S.da u v|
/-- the source `S = f⁻¹ θ (θ² - 3μ)` of (E5) -/
def Src (u v : ℝ) : ℝ := S.th u v * (S.th u v ^ 2 - 3 * S.mu u v) / S.f u v

/-- Hypothesis `(G_g)`: `f ≥ g` off the centre. -/
def Gap (g : ℝ) : Prop := ∀ u v, 1 ≤ u → u < v → g ≤ S.f u v
/-- The mass is bounded by `M`. -/
def MassBdd (M : ℝ) : Prop := ∀ u v, 1 ≤ u → u ≤ v → S.m u v ≤ M
/-- `r → ∞` along every outgoing cone. -/
def RInf : Prop := ∀ u, 1 ≤ u → Tendsto (fun v => S.r u v) atTop atTop

/-- The label `v` of the point with area radius `ρ` on the cone `C_u`. -/
def V (u ρ : ℝ) : ℝ := sInf {v | u ≤ v ∧ ρ ≤ S.r u v}

/-- Exterior time: `∫ γ(x, r = R) dx` from `1` to `u`. -/
def tau (R u : ℝ) : ℝ := ∫ x in (1:ℝ)..u, S.ga x (S.V x R)

end Sol

end ScalarCollapse
