import ScalarCollapse.Complete

/-!
# Cauchy data on `ℝ³`: definitions

The future development of smooth, spherically symmetric Cauchy data on `Σ ≅ ℝ³` with a regular
centre, written on the quotient by the rotations, in double null coordinates:
the metric is `-Ω² du dv + r² dS²`, the centre is `{u = v}`, and `u = -s`, `v = s` on `Σ`, where
`s` is the proper distance from the centre on `Σ`. So `Σ = {u + v = 0}`, and `Ω = 1` on `Σ`.
(See `solution.md`, section 8; for the existence of the development and of the coordinates see
there, too.)

The field equations `R_{μν} = 2 ∂_μ φ ∂_ν φ`, `□φ = 0` are, for this metric,
* `r ∂_u∂_v r + ∂_u r ∂_v r = -Ω²/4`,
* `∂_u (Ω⁻² ∂_u r) = - r Ω⁻² (∂_u φ)²`, `∂_v (Ω⁻² ∂_v r) = - r Ω⁻² (∂_v φ)²`,
* `r ∂_u∂_v φ + ∂_u r ∂_v φ + ∂_v r ∂_u φ = 0`.

The remaining equation, `r ∂_u∂_v log Ω + ∂_u∂_v r + r ∂_u φ ∂_v φ = 0` (the `uv` component), is not
assumed; for smooth solutions it follows from the others.

No sign is assumed for `∂_v r` and `∂_u r`: trapped and antitrapped spheres are allowed.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

/-- The region between `Σ = {u + v = 0}` and the centre `{u = v}`. -/
def E : Set (ℝ × ℝ) := {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2}

/-- `F` is `C¹` on `D ⊆ E`, up to `Σ` and up to the centre, with the partial derivatives `Fu`,
`Fv`. -/
structure C1E (D : Set (ℝ × ℝ)) (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) D
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) D
  deriv_u : ∀ u v, (u, v) ∈ D → 0 < u + v → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, (u, v) ∈ D → 0 < u + v → u < v → HasDerivAt (fun y => F u y) (Fv u v) v

/-- A future development of spherically symmetric Cauchy data on `ℝ³` with a regular centre.
`D` is its domain: relatively open in `E`, containing `Σ`, and with a point all points of `E` in
its causal past. `Om` is `Ω²`. The other fields are names of partial derivatives:
`lam = ∂_v r`, `nu = ∂_u r`, `ruv = ∂_u∂_v r`, and so on. -/
structure CauchyDev where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ E
  D_init : ∀ s, 0 ≤ s → (-s, s) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D
  r : ℝ → ℝ → ℝ
  φ : ℝ → ℝ → ℝ
  Om : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  ruv : ℝ → ℝ → ℝ
  lamv : ℝ → ℝ → ℝ
  nuu : ℝ → ℝ → ℝ
  φu : ℝ → ℝ → ℝ
  φv : ℝ → ℝ → ℝ
  φuu : ℝ → ℝ → ℝ
  φuv : ℝ → ℝ → ℝ
  φvv : ℝ → ℝ → ℝ
  Omu : ℝ → ℝ → ℝ
  Omv : ℝ → ℝ → ℝ
  -- regularity: `r` and `φ` are `C²`, `Ω²` is `C¹`
  r_C1 : C1E D r nu lam
  lam_C1 : C1E D lam ruv lamv
  nu_C1 : C1E D nu nuu ruv
  φ_C1 : C1E D φ φu φv
  φu_C1 : C1E D φu φuu φuv
  φv_C1 : C1E D φv φuv φvv
  Om_C1 : C1E D Om Omu Omv
  Om_pos : ∀ u v, (u, v) ∈ D → 0 < Om u v
  Om_init : ∀ s, 0 ≤ s → Om (-s) s = 1
  r_centre : ∀ u, (u, u) ∈ D → r u u = 0
  r_pos : ∀ u v, (u, v) ∈ D → u < v → 0 < r u v
  -- the field equations
  eq_uv : ∀ u v, (u, v) ∈ D → r u v * ruv u v + lam u v * nu u v = -Om u v / 4
  eq_uu : ∀ u v, (u, v) ∈ D →
    nuu u v * Om u v - nu u v * Omu u v = -(r u v * φu u v ^ 2 * Om u v)
  eq_vv : ∀ u v, (u, v) ∈ D →
    lamv u v * Om u v - lam u v * Omv u v = -(r u v * φv u v ^ 2 * Om u v)
  eq_φ : ∀ u v, (u, v) ∈ D → r u v * φuv u v + lam u v * φu u v + nu u v * φv u v = 0

namespace CauchyDev

variable (S : CauchyDev)

/-- The Hawking mass: `1 - 2m/r = -4 ∂_u r ∂_v r / Ω²`. -/
def m (u v : ℝ) : ℝ := S.r u v / 2 * (1 + 4 * S.lam u v * S.nu u v / S.Om u v)

/-- `α = ∂_v(rφ)/∂_v r` -/
def al (u v : ℝ) : ℝ := S.φ u v + S.r u v * S.φv u v / S.lam u v

/-- `β = ∂_u(rφ)/∂_u r` -/
def be (u v : ℝ) : ℝ := S.φ u v + S.r u v * S.φu u v / S.nu u v

/-- `∂_v α` -/
def al_v (u v : ℝ) : ℝ := 2 * S.φv u v + S.r u v * S.φvv u v / S.lam u v -
  S.r u v * S.φv u v * S.lamv u v / S.lam u v ^ 2

/-- `∂_u α` -/
def al_u (u v : ℝ) : ℝ := S.φu u v + (S.nu u v * S.φv u v + S.r u v * S.φuv u v) / S.lam u v -
  S.r u v * S.φv u v * S.ruv u v / S.lam u v ^ 2

/-- Asymptotic flatness of the data on `Σ`, condition (C) of `solution.md`, section 8: at the
points of `Σ` with proper distance `s ≥ s₀` from the centre
`1/K ≤ ∂_v r ≤ K`, `1/K ≤ -∂_u r ≤ K`, `s^ω |φ|, s^ω |α|, s^ω |β| ≤ K`, `s^{ω+1} |∂_s α| ≤ K`,
where `∂_s` is the derivative along `Σ`. (The usual fall-off conditions on `r`, `φ` and their first
and second derivatives imply this, see `asympFlat_of_decay`, and `CauchyDev.FallOff.asympFlatWith`
for conditions on the Cauchy data only.) -/
def AsympFlat (ω : ℝ) : Prop := ∃ K s0 : ℝ, 1 ≤ K ∧ 1 ≤ s0 ∧ ∀ s, s0 ≤ s →
  1 / K ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ K ∧ 1 / K ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ K ∧
  s ^ ω * |S.φ (-s) s| ≤ K ∧ s ^ ω * |S.al (-s) s| ≤ K ∧ s ^ ω * |S.be (-s) s| ≤ K ∧
  s ^ (ω + 1) * |deriv (fun t => S.al (-t) t) s| ≤ K

/-- The outgoing radial null geodesics `{u = const}` have infinite affine length to the future
(`∫ Ω² dv` is an affine parameter). -/
def OutgoingComplete : Prop :=
  ∀ u v0, (u, v0) ∈ S.D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ S.D ∧ C < ∫ y in v0..v, S.Om u y

/-- An ingoing radial null geodesic `{v = const}` that does not reach the centre has infinite
affine length to the future (`∫ Ω² du` is an affine parameter). -/
def IngoingComplete : Prop :=
  ∀ v, 0 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (-v)..u, S.Om x v

/-- `T` is the part `{u ≥ 0}` of the development, that is, the future of the outgoing cone from
the centre of `Σ`, in the coordinates `(h u, h v)` with `h v = 1 + 2 r(0,v)`. In these coordinates
`∂_v r = 1/2` on the cone `{u = 0}`, which has the label `1`. -/
structure IsPart (T : C1Solution) (h : ℝ → ℝ) : Prop where
  h_eq : ∀ v, 0 ≤ v → h v = 1 + 2 * S.r 0 v
  mono : StrictMonoOn h (Ici 0)
  surj : h '' (Ici 0) = Ici 1
  r_eq : ∀ u v, 0 ≤ u → u ≤ v → T.r (h u) (h v) = S.r u v
  φ_eq : ∀ u v, 0 ≤ u → u ≤ v → T.φ (h u) (h v) = S.φ u v
  m_eq : ∀ u v, 0 ≤ u → u ≤ v → T.m (h u) (h v) = S.m u v

end CauchyDev

end ScalarCollapse
