import ScalarCollapse.CauchyFarEqs
import ScalarCollapse.Gap

/-!
# Families of Cauchy data on `ℝ³`: definitions for the statement about critical solutions

The two facts about the initial value problem that are used, `CauchyDev.Maximal` and
`CauchyDev.ContDepAt`, are hypotheses of the theorem in `CauchyCritMain.lean`. They are proved on
paper, not in Lean: `Maximal.off_centre` is (F2) of `solution.md`, section 8 (proof in Appendix B.2),
`ContDepAt.before` is Proposition B (Appendix B); `Maximal.centre` and `ContDepAt.after` are derived
in the file `LOCAL_FACTS.md` from Proposition A (Appendix A) and Proposition B.
-/

open Set Filter Topology MeasureTheory

noncomputable section

namespace ScalarCollapse

namespace CauchyDev

/-- All radial null geodesics are complete to the future. (Future causal geodesic completeness of
the spacetime implies this. For asymptotically flat data of an order `> 1/2` the two are equivalent:
`CauchyGeodesicComplete.lean`.) -/
def Complete (S : CauchyDev) : Prop := S.OutgoingComplete ∧ S.IngoingComplete

/-- Asymptotic flatness of the data on `Σ`, condition (C) of `solution.md`, section 8, with given
constants: `S.AsympFlat ω` says that this holds for some `K, s0 ≥ 1`. (In the text the exponent for
`φ` is `min ω' 1` and the other two are `ω'` and `ω' + 1`. This implies the condition here with
`ω = min ω' 1` and the same constants, so nothing is lost.) -/
def AsympFlatWith (S : CauchyDev) (ω K s0 : ℝ) : Prop := ∀ s, s0 ≤ s →
  1 / K ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ K ∧ 1 / K ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ K ∧
  s ^ ω * |S.φ (-s) s| ≤ K ∧ s ^ ω * |S.al (-s) s| ≤ K ∧ s ^ ω * |S.be (-s) s| ≤ K ∧
  s ^ (ω + 1) * |deriv (fun t => S.al (-t) t) s| ≤ K

/-- What is used about the maximality of a development: two extension principles for a point
`(u1, v1)` whose past in `E`, without the point itself, is contained in the domain.
* `off_centre`: if `∂_v r ≥ 0` on this past and `u1 < v1`, then the point belongs to the domain
  ((F2) of `solution.md`, section 8, proved in Appendix B.2; a special case of the extension
  principle of Kommemi, Theorem 1.8).
* `centre`: if `∂_v r > 0` on this past, `u1 = v1 > 0`, and `∂_r α` is bounded on its part
  `{u ≥ 0}`, then the point belongs to the domain (from Proposition A (2) of `solution.md`, see
  `LOCAL_FACTS.md`). -/
structure Maximal (S : CauchyDev) : Prop where
  off_centre : ∀ u1 v1, (u1, v1) ∈ E → u1 < v1 →
    (∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ v1 → (u, v) ≠ (u1, v1) → (u, v) ∈ S.D ∧ 0 ≤ S.lam u v) →
    (u1, v1) ∈ S.D
  centre : ∀ u1, 0 < u1 →
    (∀ u v, (u, v) ∈ E → u ≤ u1 → v ≤ u1 → (u, v) ≠ (u1, u1) → (u, v) ∈ S.D ∧ 0 < S.lam u v) →
    (∃ C, ∀ u v, 0 ≤ u → u ≤ v → v ≤ u1 → (u, v) ≠ (u1, u1) → |S.da u v| ≤ C) →
    (u1, u1) ∈ S.D

/-- Continuous dependence on the data at the parameter `t0` (Cauchy stability): for the part
`{u ≤ 0}` this is Proposition B of `solution.md`, for the part `{u ≥ 0}` it follows from
Propositions B and A (3), see `LOCAL_FACTS.md`. In both cases `(u0, v0)` is a point of the domain of `S t0`, and the convergence is
uniform on its past. -/
structure ContDepAt (S : ℝ → CauchyDev) (t0 : ℝ) : Prop where
  before : ∀ u0 v0, u0 ≤ 0 → (u0, v0) ∈ (S t0).D → ∀ ε > 0, ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
    (u0, v0) ∈ (S t).D ∧ ∀ u v, (u, v) ∈ E → u ≤ u0 → v ≤ v0 →
      |(S t).r u v - (S t0).r u v| ≤ ε ∧ |(S t).lam u v - (S t0).lam u v| ≤ ε ∧
      |(S t).nu u v - (S t0).nu u v| ≤ ε ∧ |(S t).Om u v - (S t0).Om u v| ≤ ε ∧
      |(S t).φ u v - (S t0).φ u v| ≤ ε ∧ |(S t).φu u v - (S t0).φu u v| ≤ ε ∧
      |(S t).φv u v - (S t0).φv u v| ≤ ε
  after : ∀ u0 v0, 0 ≤ u0 → (u0, v0) ∈ (S t0).D →
    (∀ u v, (u, v) ∈ E → u ≤ u0 → v ≤ v0 → 0 < (S t0).lam u v) →
    ∀ ε > 0, ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
    (u0, v0) ∈ (S t).D ∧ (∀ u v, (u, v) ∈ E → u ≤ u0 → v ≤ v0 → 0 < (S t).lam u v) ∧
      ∀ u v, 0 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 →
        |(S t).r u v - (S t0).r u v| ≤ ε ∧ |(S t).m u v - (S t0).m u v| ≤ ε ∧
        |(S t).da u v - (S t0).da u v| ≤ ε

/-- The conclusion about a critical solution: its development is `{u < us}` with `0 < us < ∞`.
There are no trapped or marginally trapped spheres; `r → ∞` on every outgoing cone, so there is no
black hole region; the total Bondi time after the cone `{u = 0}` is finite; and the curvature
(`2m/r³`) is unbounded near the point `(us, us)`, at which the centre ends. -/
structure NakedSingularity (S : CauchyDev) (us : ℝ) : Prop where
  pos : 0 < us
  domain : S.D = {p | p ∈ E ∧ p.1 < us}
  lam_pos : ∀ u v, (u, v) ∈ S.D → 0 < S.lam u v
  gap : ∀ u v, (u, v) ∈ S.D → 0 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v
  r_infty : ∀ u, u < us → Tendsto (fun v => S.r u v) atTop atTop
  bondi : ∃ B : ℝ, ∀ u v, 0 ≤ u → u < us → u < v →
    ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) ≤ B
  curvature : ∀ C ε : ℝ, 0 < ε → ∃ u v, (u, v) ∈ S.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧
    C < 2 * S.m u v / S.r u v ^ 3

end CauchyDev

end ScalarCollapse
