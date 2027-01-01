import ScalarCollapse.Complete

/-!
# Critical solutions of families: definitions

`Development` is a `C¹` solution on a domain `D ⊆ Q` (see `Complete.lean`). Here are the
definitions for the statement about critical solutions of families of characteristic data
(Theorem B of `solution.md`).

The two facts about the initial value problem that are used are stated as properties:
* `Development.Maximal`: the continuation criterion, Proposition A (2) of `solution.md`;
* `ContDepAt`: continuous dependence on the parameter on compact sets, the part of Proposition A (3)
  that concerns `r`, `m` and `∂_r α`.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse
namespace Development

variable (S : Development)

/-- `∂_r α = λ⁻¹ ∂_v(λ⁻¹ ∂_v(rφ))` -/
def a (u v : ℝ) : ℝ := (S.P_v u v * S.lam u v - S.P u v * S.lam_v u v) / S.lam u v ^ 3

/-- `γ = -ν/(1-μ)`. At infinity `2 γ du` is the differential of the Bondi time. -/
def gamma (u v : ℝ) : ℝ := -S.nu u v / (1 - 2 * S.m u v / S.r u v)

/-- The continuation criterion (Proposition A (2)): if the solution exists on
`{1 ≤ u < u₁, u ≤ v < v₁}` and `∂_r α` is bounded there, then it exists at `(u₁, v₁)`. The maximal
development of `C¹` data has this property. -/
def Maximal : Prop := ∀ u1 v1, 1 < u1 → u1 ≤ v1 →
  (∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → (u, v) ∈ S.D) →
  (∃ C, ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → |S.a u v| ≤ C) → (u1, v1) ∈ S.D

/-- The normalisation `∂_v r = 1/2` on the initial cone. -/
def Normalised : Prop := ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2

/-- Asymptotic flatness of order `ω` with the constant `I`. -/
def AsympFlatWith (ω I : ℝ) : Prop := ∀ v, 1 ≤ v →
  (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I

/-- The solution is a naked singularity with the last cone `u = us`: it exists exactly for
`1 ≤ u < us` (in particular the centre ends at `(us, us)`); there are no trapped spheres (this is
already part of `Development`), even `1 - μ ≥ g_*`; every cone reaches infinity; null infinity is
incomplete (the Bondi time is bounded; twice the integrals bound the affine lengths of the ingoing
null geodesics, normalised on the initial cone); the curvature `2m/r³` is unbounded near `(us, us)`.
Consequences, proved in `Naked.lean`, `NakedBondi.lean`, `NakedMax.lean`: the solution is not complete,
the centre has finite proper time, every outgoing cone is complete, the last cone reaches infinity, and
the solution cannot be extended to `(us, us)`. -/
structure NakedSingularity (us : ℝ) : Prop where
  one_lt : 1 < us
  domain : S.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2}
  gap : ∀ u v, (u, v) ∈ S.D → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v
  r_infty : ∀ u, 1 ≤ u → u < us → Tendsto (fun v => S.r u v) atTop atTop
  bondi : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, S.gamma x v ≤ T
  curvature : ∀ C ε : ℝ, 0 < ε →
    ∃ u v, (u, v) ∈ S.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧ C < 2 * S.m u v / S.r u v ^ 3

end Development

/-- Continuous dependence on the parameter at `t0` (a part of Proposition A (3)): if `(u0, v0)` is in the
domain of `S t0`, then it is in the domain of `S t` for `t` near `t0`, and `r`, `m` and `∂_r α`
converge uniformly on the past of `(u0, v0)`. -/
def ContDepAt (S : ℝ → Development) (t0 : ℝ) : Prop := ∀ u0 v0, (u0, v0) ∈ (S t0).D → ∀ ε > 0,
  ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (u0, v0) ∈ (S t).D ∧
    ∀ u v, 1 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 →
      |(S t).r u v - (S t0).r u v| ≤ ε ∧ |(S t).m u v - (S t0).m u v| ≤ ε ∧
        |(S t).a u v - (S t0).a u v| ≤ ε

end ScalarCollapse
