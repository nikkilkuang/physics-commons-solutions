# The problem as posed, in Lean: two theorems with all definitions that they need

The problem is about smooth, spherically symmetric, asymptotically flat data on R³. For such data two of the final theorems are enough:

- **Theorem 1** (`CauchyDev.alternative_b_excluded`, section 4 below). A future causally geodesically complete solution with asymptotically flat data scatters and does not blow up at infinity in the sense of Luk and Oh. So alternative (b) of the problem cannot occur, for any family and in any topology.
- **Theorem 2** (`CauchyDev.critical_solution_alternative_a`, section 5 below). Take a family that leads from a future causally geodesically complete solution to a solution with a black hole, with one fall-off bound for all members. Assume two properties of the developments: two extension principles, and continuous dependence on the data. (For the maximal developments of a continuous family of data they are proved on paper, not in Lean.) Then the critical solution is a naked singularity.

This file contains the two theorems, without their proofs, and the 23 definitions on which they depend, in an order in which they can be read. These are 319 lines of Lean. A script copied them from the Lean files (`code/lean_statements.py` in the main directory of the run, not part of these materials), and Lean computed the list of definitions. After each block its meaning is said in the usual notation. Lean has checked the blocks, not these explanations; where they differ, the block counts. Fresh-context reviews by subagents of the same model as the author compared the explanations with the blocks (reviews 55, 56 and 58; reviews 60 and 61 only for the paragraphs "In other Lean files"). All 56 final theorems are in `STATEMENTS.md`.

What has to be added on paper in order to answer the question of the problem is listed in the `README.md` of this folder, section "What is not proved in Lean": items 1 to 4 for Theorem 1 (of item 1 only what concerns the radial null geodesics, if one uses `CauchyDev.no_blow_up_at_infinity` in the place of Theorem 1, see section 2), and items 1 to 5, 7 and 8 for Theorem 2. The lines "On paper" below name these items at the place where they matter.

**The words of the problem, and where they are in Lean.**

- *Einstein's equations; data on R³ with a regular centre, and their development:* `CauchyDev` (section 1).
- *Future causally geodesically complete:* `CauchyDev.CausallyComplete` (section 2).
- *Asymptotically flat:* `CauchyDev.FallOff` (section 3).
- *Scatters in BV; blows up at infinity in Luk and Oh's sense:* `C1Solution.GloballyBVScattering` and `C1Solution.BlowsUpAtInfinity` (section 4).
- *Continuous one-parameter family; maximal development:* `S : ℝ → CauchyDev` in Theorem 2. In the place of the continuity of the data stands `CauchyDev.ContDepAt`; what is used of maximality is `CauchyDev.Maximal` (section 5).
- *Forms a black hole:* `CauchyDev.HasBlackHole` (section 5).
- *The critical parameter, and the critical solution:* `ts` and `S ts` in Theorem 2.
- *Naked singularity:* `CauchyDev.NakedSingularity`, together with the negations of `CauchyDev.HasBlackHole` and `CauchyDev.NullInfinityComplete` (section 5).

**Lean's signs.**

- `ℝ → ℝ → ℝ` is the type of real functions of two real variables, and `F u v` is F(u,v). `fun x => F x v` is the function x↦F(x,v). `p.1` and `p.2` are the components of a pair p.
- `∀`, `∃`, `∧`, `∨`, `¬`, `→` mean: for all, there is, and, or, not, implies. `:=` means: is defined as.
- `Prop` is the type of statements. A `structure` is a list of objects and conditions. If `S` is such a structure, then `S.r` is its entry `r`, and `S.m`, `S.FallOff`, … are the notions `CauchyDev.m`, `CauchyDev.FallOff`, … that are defined below, for this `S`.
- In a theorem, the brackets after its name contain the objects and the hypotheses (for instance `(hω : 1 / 2 < ω)`: the hypothesis ω>1/2 with the name `hω`); after the colon that follows them comes the conclusion.
- Text between `/--` and `-/` is a comment. `(0 : ℝ)` is the real number 0. `s ^ x` is the power sˣ, also for real x.
- `Icc a b`, `Ioo a b`, `Ici a`, `Ioi a` are the intervals [a,b], (a,b), [a,∞), (a,∞). `h '' A` is the image of the set A under h, and `StrictMonoOn h A` says that h is strictly increasing on A. `ContinuousOn F A`: F is continuous on A.
- `HasDerivAt f a x`: f has the derivative a at x. `deriv f x` is the derivative of f at x, and `deriv (deriv f) x` the second derivative.
- `𝓝[A] p`: the neighbourhoods of p within A. `∀ᶠ q in 𝓝[A] p, …`: the statement … holds for all q∈A that are close enough to p.
- `Tendsto f atTop atTop`: f(x)→∞ as x→∞. `Tendsto f atTop (𝓝 0)`: f(x)→0 as x→∞. `Tendsto f (𝓝[<] a) (𝓝 P)`: f(s)→P as s→a from below.
- `∫ x in a..b, f x` is the integral of f from a to b. `∫⁻ x in A, ENNReal.ofReal |g x|` is the integral of |g| over A as an element of [0,∞], and `= ⊤` says that it is infinite.
- `IsLUB A t`: t is the least upper bound of the set A.
- Lean gives a value to every expression: x/0 is 0, and an integral `∫ x in a..b` or a derivative `deriv` that does not exist is 0. (The integral `∫⁻` always has a value in [0,∞]; if it diverges, the value is ⊤.) In the two theorems this does no harm: where the values matter, the integrals `∫ x in a..b` are taken of functions that are continuous on the interval, the derivatives `deriv` exist, and the denominators s, r, Ω², ∂\_v r, ∂\_u r and 1−2m/r are not zero. (One exception: the terms with r³ in `CausalGeodesic`, on the centre. Lean reads them as 0 there, and this is right; see section 2.)

## 1. The spacetime

The metric is −Ω²du dv+r²dS², where dS² is the metric of the round unit sphere, and the scalar field is φ(u,v). The initial surface Σ is the line u+v=0: the point (−s,s) is the sphere with proper distance s from the centre. The centre is the line u=v. The functions are defined for all real u, v; their values outside the domain D of the solution are arbitrary and play no role.

**`E`** (`ScalarCollapse/Cauchy.lean`, lines 30–31)

```lean
/-- The region between `Σ = {u + v = 0}` and the centre `{u = v}`. -/
def E : Set (ℝ × ℝ) := {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2}
```

E={u+v≥0, u≤v} is the region to the future of Σ.

**`C1E`** (`ScalarCollapse/Cauchy.lean`, lines 33–40)

```lean
/-- `F` is `C¹` on `D ⊆ E`, up to `Σ` and up to the centre, with the partial derivatives `Fu`,
`Fv`. -/
structure C1E (D : Set (ℝ × ℝ)) (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) D
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) D
  deriv_u : ∀ u v, (u, v) ∈ D → 0 < u + v → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, (u, v) ∈ D → 0 < u + v → u < v → HasDerivAt (fun y => F u y) (Fv u v) v
```

F is C¹ on D, up to Σ and up to the centre, and Fu, Fv are its partial derivatives.

**`CauchyDev`** (`ScalarCollapse/Cauchy.lean`, lines 42–85)

```lean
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
```

This is a future development of spherically symmetric data on R³ with a regular centre.

- *Its domain D* lies in E and contains Σ. With a point (u,v) it contains all points of E in the causal past of (u,v), that is, with u'≤u and v'≤v. It is relatively open in E.
- *Regularity:* r and φ are C², and Ω² is C¹ (up to Σ and up to the centre). So smooth solutions are included.
- *Normalisation and centre:* Ω²>0, and Ω=1 on Σ; r=0 on the centre, and r>0 elsewhere.
- *The equations* are r∂\_u∂\_v r+∂\_v r∂\_u r=−Ω²/4, ∂\_u(Ω⁻²∂\_u r)=−r(∂\_uφ)²/Ω², ∂\_v(Ω⁻²∂\_v r)=−r(∂\_vφ)²/Ω², and the wave equation r∂\_u∂\_vφ+∂\_v r∂\_uφ+∂\_u r∂\_vφ=0.
- *Nothing is assumed* about the signs of ∂\_v r and ∂\_u r: there may be trapped spheres (∂\_v r≤0) and antitrapped spheres (∂\_u r≥0). Nothing is assumed about maximality either: Theorem 1 holds for every such development.

*In other Lean files* (`STATEMENTS.md`, section 9): for functions that have the other properties in `CauchyDev` and are C² on an open set that contains D, these four equations are equivalent to Einstein's equations with a massless scalar field, R\_{ab}−½Rg\_{ab}=2T\_{ab} and □φ=0 (that is, R\_{ab}=2∂\_aφ∂\_bφ and □φ=0), for the metric above, at the points of D off Σ, off the centre and off the axis of the polar coordinates on the spheres (`CauchyDev.of_einstein`, `CauchyDev.einsteinScalar`; the Ricci tensor is defined in `Einstein.lean` by its usual formula). The equation for ∂\_u∂\_v log Ω is not assumed above; it follows from the others (`log_eq_of_reduced` in `EinsteinLog.lean`). `CauchyDev.alternative_b_excluded_of_einstein` is Theorem 1 for functions that satisfy Einstein's equations.

*On paper:* the maximal development of smooth data on R³ has this form (item 4; the proof is in `LOCAL_FACTS.md`, the existence of the development is quoted). For Theorem 2 one also needs that a smooth solution of the four equations with a regular centre satisfies Einstein's equations on Σ, on the centre and on the axis (item 3).

**`CauchyDev.m`** (`ScalarCollapse/Cauchy.lean`, lines 91–92)

```lean
/-- The Hawking mass: `1 - 2m/r = -4 ∂_u r ∂_v r / Ω²`. -/
def m (u v : ℝ) : ℝ := S.r u v / 2 * (1 + 4 * S.lam u v * S.nu u v / S.Om u v)
```

The Hawking mass, that is 1−2m/r=−4∂\_u r∂\_v r/Ω².

## 2. Future causal geodesic completeness

The next two blocks describe a causal geodesic of the spacetime by its path in the (u,v)-plane and by its angular momentum J. (The motion on the unit sphere follows from them: along a great circle, with the angular velocity J/r².) The third block defines completeness.

**`glue`** (`ScalarCollapse/CauchyGeodesic.lean`, lines 18–22)

```lean
/-- A function on a plane through the centre. Its points have coordinates `(p, q)`. If `p ≤ q`, this
is the point `(u, v) = (p, q)` on one side of the centre; if `q < p`, it is the point
`(u, v) = (q, p)` on the opposite side. `glue F G` is `F u v` on the first side and `G u v` on the
other side. -/
def glue (F G : ℝ → ℝ → ℝ) (p q : ℝ) : ℝ := if p ≤ q then F p q else G q p
```

A geodesic without angular momentum can run through the centre, and then it continues on the opposite side. To describe this, take the surface that consists of one radius and the opposite radius at all times. It has smooth null coordinates (p,q), and its metric is −Ω²dp dq. If p≤q, then (u,v)=(p,q), on the first side; if q<p, then (u,v)=(q,p), on the opposite side. `glue F G` is the function F(u,v) on the first side, and G(u,v) on the opposite side. For instance, `glue S.Omu S.Omv` is the derivative of Ω² with respect to p on both sides.

**`CauchyDev.CausalGeodesic`** (`ScalarCollapse/CauchyGeodesic.lean`, lines 26–55)

```lean
/-- A future directed causal geodesic with affine parameter `s ∈ (b, a)`, in the coordinates
`(p, q)` of `glue`; `p', q'` are the derivatives of `p, q`, and `J2` is the square of the angular
momentum.

If `J2 = 0`, the geodesic is radial. It stays in the plane through the centre that is fixed by the
rotations about its direction, and there it is a geodesic of the metric `-Ω² dp dq`, also where it
runs through the centre `{p = q}`. If `J2 > 0`, the geodesic does not lie in such a plane. Then
`(p, q)` or `(q, p)` is only its point `(u, v)` in the quotient by the rotations, and the angle
follows from `|ω'| = √J2/r²`. Such a geodesic does not meet the centre (this is contained in
`causal`, because `r = 0` there), so `p < q` at all times, or `q < p` at all times.

The functions in the two equations are, in this order, `∂_p Ω²`, `∂_q r`, `r`, `Ω²` and `∂_q Ω²`,
`∂_p r`, `r`, `Ω²`. On the centre `∂_u Ω² = ∂_v Ω²` (`CauchyGeodesicFacts.lean`), so it does not
matter that `glue` takes the first side for `p = q`. -/
structure CausalGeodesic (S : CauchyDev) (b a : ℝ) (p q p' q' : ℝ → ℝ) (J2 : ℝ) : Prop where
  J2_nonneg : 0 ≤ J2
  mem : ∀ s ∈ Ioo b a, (min (p s) (q s), max (p s) (q s)) ∈ S.D
  deriv_p : ∀ s ∈ Ioo b a, HasDerivAt p (p' s) s
  deriv_q : ∀ s ∈ Ioo b a, HasDerivAt q (q' s) s
  /-- the tangent vector is not zero and points to the future -/
  future : ∀ s ∈ Ioo b a, 0 ≤ p' s ∧ 0 ≤ q' s ∧ 0 < p' s + q' s
  /-- the tangent vector is causal: `-Ω² p' q' + J²/r² ≤ 0` -/
  causal : ∀ s ∈ Ioo b a,
    J2 ≤ glue S.r S.r (p s) (q s) ^ 2 * glue S.Om S.Om (p s) (q s) * (p' s * q' s)
  geod_p : ∀ s ∈ Ioo b a, HasDerivAt p' (-(glue S.Omu S.Omv (p s) (q s) * p' s ^ 2 +
    2 * J2 * glue S.lam S.nu (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) /
      glue S.Om S.Om (p s) (q s)) s
  geod_q : ∀ s ∈ Ioo b a, HasDerivAt q' (-(glue S.Omv S.Omu (p s) (q s) * q' s ^ 2 +
    2 * J2 * glue S.nu S.lam (p s) (q s) / glue S.r S.r (p s) (q s) ^ 3) /
      glue S.Om S.Om (p s) (q s)) s
```

This is a future directed causal geodesic with the affine parameter s∈(b,a); `J2` is J². On the first side of the centre (p=u, q=v) the conditions are, in this order:

- J²≥0, and the path stays in D;
- p′ and q′ are the derivatives of p and q; both are ≥0, and they are not both zero: the tangent vector is not zero and points to the future;
- J²≤r²Ω²u′v′: the tangent vector is timelike or null;
- the geodesic equations Ω²u″=−∂\_u(Ω²)u′²−2J²∂\_v r/r³ and Ω²v″=−∂\_v(Ω²)v′²−2J²∂\_u r/r³.

On the opposite side u and v are exchanged. On the centre r=0, so the third condition says that J=0: only radial geodesics reach the centre. (Lean reads the terms with J²/r³ there as 0·x/0=0.) If J≠0, the path stays on one side, and one can take p=u, q=v.

**`CauchyDev.CausallyComplete`** (`ScalarCollapse/CauchyGeodesic.lean`, lines 57–68)

```lean
/-- Future causal geodesic completeness: every future directed causal geodesic that is defined on a
bounded interval `(b, a)` of its affine parameter has an end point in the spacetime as `s → a`.

A geodesic can be continued beyond `a` if and only if it has such an end point. So this says that the
geodesics that cannot be continued are defined for all large `s`. (That a geodesic with an end point
can be continued is an argument on paper, not in Lean: one solves the geodesic equation, whose
coefficients are continuous, with the end point and the limit of the tangent vector as initial values.
That in a causally complete development this limit exists and is not zero, and that the end point is
not on the centre if `J2 > 0`, is proved in `CauchyGeodesicFacts.lean`, theorem `end_data`.) -/
def CausallyComplete (S : CauchyDev) : Prop :=
  ∀ (b a : ℝ) (p q p' q' : ℝ → ℝ) (J2 : ℝ), b < a → S.CausalGeodesic b a p q p' q' J2 →
    ∃ P Q : ℝ, (min P Q, max P Q) ∈ S.D ∧ Tendsto p (𝓝[<] a) (𝓝 P) ∧ Tendsto q (𝓝[<] a) (𝓝 Q)
```

Every future directed causal geodesic that is defined on a bounded interval (b,a) of its affine parameter has an end point in the spacetime as s→a. A geodesic can be continued beyond a exactly if it has such an end point. So the definition says: if a future directed causal geodesic cannot be continued, then it is defined for all large s.

For data with the fall-off of the next section, of an order ω>1/2, this is the same as completeness of the radial null geodesics (`CauchyDev.causallyComplete_iff` in `STATEMENTS.md`). The conclusion of Theorem 1 holds already if the radial null geodesics are complete (`CauchyDev.no_blow_up_at_infinity`, also there). So the exclusion of (b) does not depend on the description of the other ones.

*In other Lean files* (`STATEMENTS.md`, section 9): every future directed causal geodesic of the four-dimensional metric in D that meets neither the centre nor the axis of the polar coordinates gives a curve as described here (`CauchyDev.causalGeodesic_of_geodesic`), and every curve described here that does not meet the centre is the path of such a geodesic in the plane θ=π/2 (`CauchyDev.geodesic_of_causalGeodesic`). `CauchyGeodesicFacts.lean` and `CauchyGeodesicCheck.lean` contain tests of the definition.

*On paper* (item 1; the argument is in `LOCAL_FACTS.md`, last section): a rotation takes every geodesic off the centre to this plane; the geodesics that meet the centre are the curves described here that meet it; a geodesic can be continued if its path has an end point; and it is enough to consider the future of Σ.

## 3. Asymptotic flatness

**`CauchyDev.FallOff`** (`ScalarCollapse/CauchyFallOff.lean`, lines 28–50)

```lean
/-- **Asymptotic flatness of order `ω` in the usual form**, with the constants `K` and `s0`. The point `(-s, s)` of `Σ` is the
sphere with proper distance `s` from the centre, and `n = ∂_u + ∂_v` is the future unit normal of `Σ`. For `s ≥ s0`:

* `r/s - 1`, `dr/ds - 1`, `n(r)` and `φ` are bounded by `K s^{-ω}`;
* `d²r/ds²`, `d n(r)/ds`, `dφ/ds` and `n(φ)` are bounded by `K s^{-ω-1}`;
* `d²φ/ds²` and `d n(φ)/ds` are bounded by `K s^{-ω-2}`.

In other words: the metric `ds² + r² dS²` of `Σ` differs from the flat metric `ds² + s² dS²` by `O(s^{-ω})`, and `φ = O(s^{-ω})`;
the second fundamental form, whose angular part is `r n(r) dS²`, and `n(φ)` are `O(s^{-ω-1})`; and each derivative along `Σ` gains a
factor `1/s`. (Nothing is asked of the radial part of the second fundamental form; by the momentum constraint it is
`O(s^{-ω-1})`, too. If the mass `M` is positive, then `r/s - 1` is about `-M log s / s`, so the condition can hold only for
`ω < 1`; for a smaller `ω` it is weaker.) -/
def FallOff (S : CauchyDev) (ω K s0 : ℝ) : Prop := ∀ s, s0 ≤ s →
  |S.r (-s) s / s - 1| ≤ K * s ^ (-ω) ∧
  |deriv (fun t => S.r (-t) t) s - 1| ≤ K * s ^ (-ω) ∧
  |S.nu (-s) s + S.lam (-s) s| ≤ K * s ^ (-ω) ∧
  |S.φ (-s) s| ≤ K * s ^ (-ω) ∧
  |deriv (deriv fun t => S.r (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (fun t => S.nu (-t) t + S.lam (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (fun t => S.φ (-t) t) s| ≤ K * s ^ (-ω - 1) ∧
  |S.φu (-s) s + S.φv (-s) s| ≤ K * s ^ (-ω - 1) ∧
  |deriv (deriv fun t => S.φ (-t) t) s| ≤ K * s ^ (-ω - 2) ∧
  |deriv (fun t => S.φu (-t) t + S.φv (-t) t) s| ≤ K * s ^ (-ω - 2)
```

This is fall-off of the order ω in the usual form, in terms of the proper distance s on Σ, with given constants K and s₀. The metric of Σ is ds²+r²dS², and n=∂\_u+∂\_v is its future unit normal (because Ω=1 on Σ). For all s≥s₀:

- r/s−1, dr/ds−1, n(r) and φ are at most K s^{−ω} in modulus;
- d²r/ds², d n(r)/ds, dφ/ds and n(φ) are at most K s^{−ω−1};
- d²φ/ds² and d n(φ)/ds are at most K s^{−ω−2}.

In other words: φ and the deviation of the metric of Σ from the flat metric ds²+s²dS² are O₂(s^{−ω}), and the normal derivative of φ and the second fundamental form, whose angular part is r n(r)dS², are O₁(s^{−ω−1}). Here O₁ and O₂ mean that the bound holds with one or two derivatives along Σ, too, each of which gains a factor 1/s. Nothing is asked of the radial part of the second fundamental form. It is O(s^{−ω−1}), too: this follows from the other bounds by the momentum constraint (`radial_part` in `CauchyFallOffCheck.lean`). (Take s₀>0. With s₀≤0 no solution satisfies the condition, because Lean reads the first bound at s=0 as 1≤0.)

The theorems ask for some ω>1/2. If the mass M is positive, then r/s−1 is about −(M log s)/s, so the condition can hold only for ω<1. This is no loss: for a smaller ω the condition is weaker, and the theorems need only one ω>1/2. Data that are of order 1 in another asymptotically flat coordinate, such as the Schwarzschild metric outside a ball, satisfy it for every ω<1.

*On paper:* data that are asymptotically flat of an order between ½ and 1 in the usual sense, in any asymptotically flat coordinates, satisfy these bounds (`LOCAL_FACTS.md`). The problem does not say what "asymptotically flat" means; this is the reading used here (item 2).

## 4. Theorem 1: a complete solution does not blow up at infinity

Luk and Oh define blow-up at infinity for solutions on {1≤u≤v} that are given by data on the outgoing cone {u=1} from the centre, with ∂\_v r=1/2 on this cone. In Theorem 1 this definition is applied to the future of the outgoing cone that starts at the centre of Σ, that is, to the part {u≥0} of the development, after a change of coordinates. The next blocks describe such solutions.

*On paper:* that Luk and Oh's notions, which they define only for data on a cone, are applied to this part of a development of data on R³ is a convention (item 4). It does not matter which outgoing cone from the centre, in the future of Σ, one takes: on every later cone the data are again asymptotically flat of an order >½, and the same result holds there (section 8 of `../solution.md`, after Corollary D).

**`Q`** (`ScalarCollapse/Defs.lean`, lines 21–22)

```lean
/-- The region `{(u,v) : 1 ≤ u ≤ v}`. -/
def Q : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 ≤ p.2}
```

The domain {1≤u≤v} of a complete solution in Luk–Oh's coordinates; {u=1} is the initial cone, and {u=v} is the centre.

**`C1`** (`ScalarCollapse/LukOh.lean`, lines 20–28)

```lean
/-- `F` is `C¹` on `Q` up to the boundary, with the partial derivatives `Fu`, `Fv`:
all three functions are continuous on `Q`, and `Fu`, `Fv` are the partial derivatives off the
centre (`∂_v` also on the initial cone `u = 1`). -/
structure C1 (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) Q
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) Q
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) Q
  deriv_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => F u y) (Fv u v) v
```

F is C¹ on {1≤u≤v}, up to the boundary, and Fu, Fv are its partial derivatives.

**`C1Solution`** (`ScalarCollapse/LukOh.lean`, lines 30–84)

```lean
/-- A `C¹` solution `(φ, r, m)` of the spherically symmetric Einstein–scalar field system on all
of `Q` (Luk–Oh, Definition 2.2, on the domain of Definition 2.4 (1)). The other fields are names for
derivatives: `lam = ∂_v r`, `nu = ∂_u r`, `P = ∂_v(rφ)`, `W = ∂_u(rφ)`, and `X_u`, `X_v` are the
partial derivatives of `X`. -/
structure C1Solution where
  φ : ℝ → ℝ → ℝ
  r : ℝ → ℝ → ℝ
  m : ℝ → ℝ → ℝ
  lam : ℝ → ℝ → ℝ
  nu : ℝ → ℝ → ℝ
  P : ℝ → ℝ → ℝ
  W : ℝ → ℝ → ℝ
  lam_u : ℝ → ℝ → ℝ
  lam_v : ℝ → ℝ → ℝ
  nu_u : ℝ → ℝ → ℝ
  nu_v : ℝ → ℝ → ℝ
  P_u : ℝ → ℝ → ℝ
  P_v : ℝ → ℝ → ℝ
  W_u : ℝ → ℝ → ℝ
  W_v : ℝ → ℝ → ℝ
  φ_u : ℝ → ℝ → ℝ
  φ_v : ℝ → ℝ → ℝ
  -- regularity
  r_C1 : C1 r nu lam
  lam_C1 : C1 lam lam_u lam_v
  nu_C1 : C1 nu nu_u nu_v
  rφ_C1 : C1 (fun u v => r u v * φ u v) W P
  P_C1 : C1 P P_u P_v
  W_C1 : C1 W W_u W_v
  m_cont : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) Q
  hφ_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  -- boundary conditions on the centre
  r_centre : ∀ u, 1 ≤ u → r u u = 0
  m_centre : ∀ u, 1 ≤ u → m u u = 0
  -- signs (no trapped spheres)
  lam_pos : ∀ u v, 1 ≤ u → u ≤ v → 0 < lam u v
  nu_neg : ∀ u v, 1 ≤ u → u ≤ v → nu u v < 0
  mu_lt : ∀ u v, 1 ≤ u → u < v → 2 * m u v / r u v < 1
  -- the equations, with `μ = 2m/r`
  /-- `∂_u λ = μ λ ν / ((1-μ) r)` -/
  eq_lam : ∀ u v, 1 < u → u < v → lam_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  /-- `∂_v ν = μ λ ν / ((1-μ) r)` -/
  eq_nu : ∀ u v, 1 ≤ u → u < v → nu_v u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  /-- `2 ν ∂_u m = (1-μ) r² (∂_u φ)²` -/
  eq_m_u : ∀ u v, 1 < u → u < v → HasDerivAt (fun x => m x v)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_u u v ^ 2 / (2 * nu u v)) u
  /-- `2 λ ∂_v m = (1-μ) r² (∂_v φ)²` -/
  eq_m_v : ∀ u v, 1 ≤ u → u < v → HasDerivAt (fun y => m u y)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_v u v ^ 2 / (2 * lam u v)) v
  /-- `∂_u ∂_v (rφ) = μ λ ν φ / ((1-μ) r)` -/
  eq_φ : ∀ u v, 1 < u → u < v → P_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v * φ u v
```

This is Luk–Oh's Definition 2.2 on the whole region {1≤u≤v}: a C¹ solution (φ,r,m) with regular centre, with ∂\_v r>0, ∂\_u r<0 and 2m/r<1. With λ=∂\_v r, ν=∂\_u r and μ=2m/r the equations are ∂\_uλ=∂\_vν=μλν/((1−μ)r), 2ν∂\_u m=(1−μ)r²(∂\_uφ)², 2λ∂\_v m=(1−μ)r²(∂\_vφ)², and ∂\_u∂\_v(rφ)=μλνφ/((1−μ)r). (Luk and Oh do not list the three signs in the definition; they follow from it, see their Lemmas 4.1 and 4.2. `CheckConverse.lean` proves that the block is equivalent to a literal form of their definition.) That the solution exists on the whole region, so that every ingoing ray ends on the centre, is a part of condition (1) of their Definition 2.4, "future completeness of radial null geodesics". Condition (1) also asks that the outgoing rays have infinite affine length. This is not in the block; it holds for the T of Theorem 1 (`CheckOutgoing.lean`, with `CauchyDev.complete_scatters`).

**`CauchyDev.IsPart`** (`ScalarCollapse/Cauchy.lean`, lines 129–138)

```lean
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
```

T is the part {u≥0} of the development S, written with the labels h(u), h(v), where h(v)=1+2r(0,v) is strictly increasing and maps [0,∞) onto [1,∞): r, φ and m are the same functions. With these labels ∂\_v r=1/2 on the first cone, as Luk and Oh ask.

**`C1Solution.BlowsUpAtInfinity`** (`ScalarCollapse/LukOh.lean`, lines 97–107)

```lean
/-- Blow-up at infinity (Luk–Oh, Definition 3.12): at least one of the following holds.
(1) `sup 1/λ_Γ = ∞`;
(2) `∫∫ |∂_v λ ∂_u φ - ∂_u λ ∂_v φ| dv du = ∞`;
(3) `∫∫ |∂_u φ ∂_v(ν⁻¹ ∂_u(rφ)) - ∂_v φ ∂_u(ν⁻¹ ∂_u(rφ))| dv du = ∞`. -/
def BlowsUpAtInfinity : Prop :=
  (¬ ∃ Λ : ℝ, ∀ u, 1 ≤ u → (S.lam u u)⁻¹ ≤ Λ) ∨
  (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
    ENNReal.ofReal |S.lam_v u v * S.φ_u u v - S.lam_u u v * S.φ_v u v| = ⊤) ∨
  (∫⁻ u in Ioi (1 : ℝ), ∫⁻ v in Ioi u,
    ENNReal.ofReal |S.φ_u u v * deriv (fun y => (S.nu u y)⁻¹ * S.W u y) v -
      S.φ_v u v * deriv (fun x => (S.nu x v)⁻¹ * S.W x v) u| = ⊤)
```

**This is Luk–Oh's Definition 3.12, blow-up at infinity:** at least one of the three following holds; the integrals are over {1<u<v}. (1) The supremum of 1/∂\_v r along the centre is infinite. (2) ∬|∂\_vλ∂\_uφ−∂\_uλ∂\_vφ|du dv=∞. (3) ∬|∂\_uφ∂\_v(ν⁻¹∂\_u(rφ))−∂\_vφ∂\_u(ν⁻¹∂\_u(rφ))|du dv=∞.

**`C1Solution.GloballyBVScattering`** (`ScalarCollapse/LukOh.lean`, lines 109–115)

```lean
/-- Global scattering in BV: (2) and (3) of Luk–Oh, Definition 2.4, with `R = ∞`.
The mass at infinity on `C_u` tends to `0`, and
`∫ |∂_v²(rφ)| dv → 0`, `∫ |∂_v log λ| dv → 0` as `u → ∞`. -/
def GloballyBVScattering : Prop :=
  (∀ ε > 0, ∃ U : ℝ, ∀ u v, U ≤ u → u < v → 1 ≤ u ∧ S.m u v ≤ ε) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |S.P_v u v|) atTop (𝓝 0) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |S.lam_v u v / S.lam u v|) atTop (𝓝 0)
```

This is scattering in BV on whole cones (Luk–Oh, Definition 2.4 (2) and (3), with R=∞). As u→∞, the mass m tends to 0 uniformly on the cones, and the integrals of |∂\_v²(rφ)| and of |∂\_v log λ| over the cones tend to 0.

**`gStar`** (`ScalarCollapse/Gap.lean`, lines 13–14)

```lean
/-- `g_* = ½ e^{-4/d} (1 - d/2) log (1/(1 - d/2))` with `d = 0.18`. -/
def gStar : ℝ := 1 / 2 * Real.exp (-(4 / (9 / 50))) * (1 - 9 / 50 / 2) * Real.log (1 / (1 - 9 / 50 / 2))
```

An explicit positive constant g\_∗, about 10⁻¹¹.

**Theorem `CauchyDev.alternative_b_excluded`** (`ScalarCollapse/CauchyGeodesicComplete.lean`, lines 338–349)

```lean
/-- **The problem as posed, first part: alternative (b) cannot occur.** Let `S` be a future development of spherically
symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order `ω > 1/2` in the usual sense
(`FallOff`), and suppose that `S` is future causally geodesically complete. Then the development is the whole region between
`Σ` and the centre, without trapped spheres. Its part `{u ≥ 0}`, the future of the outgoing cone from the centre of `Σ`, is a
`C¹` solution `T` in the coordinates of Luk–Oh. `T` does not blow up at infinity (Luk–Oh, Definition 3.12), and it scatters
globally in BV (their Definition 2.4 (2), (3) with `R = ∞`). Moreover `1 - 2m/r ≥ gStar > 0` there. -/
theorem alternative_b_excluded (S : CauchyDev) (hc : S.CausallyComplete) {ω K s0 : ℝ} (hω : 1 / 2 < ω)
    (hA : S.FallOff ω K s0) :
    (∀ u v, (u, v) ∈ E → (u, v) ∈ S.D ∧ 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v
```

**In words.** Let S be a future development of spherically symmetric data on R³ with a regular centre, asymptotically flat of some order ω>1/2, and let S be future causally geodesically complete. Then:

- the development is all of E, so every ingoing radial null geodesic reaches the centre, and ∂\_v r>0, so there are no trapped spheres;
- the part {u≥0} can be written as a solution T on {1≤u≤v} in Luk–Oh's coordinates;
- every such T **does not blow up at infinity, and scatters in BV**, and 1−2m/r≥g\_∗ holds off the centre. (The data of T on its first cone are asymptotically flat, too, of order min(ω,3/4): `CauchyDev.complete_scatters` in `STATEMENTS.md`. Luk and Oh's Definition 2.9 asks for an order larger than 1, but their Definition 3.12 asks for no asymptotic flatness.)

A solution as in alternative (b) would satisfy the hypotheses, and its T would blow up at infinity. So there is none.

## 5. Theorem 2: the critical solution is a naked singularity

**`CauchyDev.al_v`** (`ScalarCollapse/Cauchy.lean`, lines 100–102)

```lean
/-- `∂_v α` -/
def al_v (u v : ℝ) : ℝ := 2 * S.φv u v + S.r u v * S.φvv u v / S.lam u v -
  S.r u v * S.φv u v * S.lamv u v / S.lam u v ^ 2
```

The derivative ∂\_vα of α=∂\_v(rφ)/∂\_v r=φ+r∂\_vφ/∂\_v r, written out.

**`CauchyDev.da`** (`ScalarCollapse/CauchyFarEqs.lean`, lines 23–24)

```lean
/-- `∂_r α = ∂_v α/∂_v r` -/
def da (u v : ℝ) : ℝ := S.al_v u v / S.lam u v
```

∂\_rα=∂\_r²(rφ), where ∂\_r=(∂\_v r)⁻¹∂\_v is the derivative along the outgoing cone.

**`CauchyDev.Maximal`** (`ScalarCollapse/CauchyCrit.lean`, lines 36–51)

```lean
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
```

**First hypothesis of Theorem 2.** These are two extension principles. Let (u₁,v₁) be a point of E whose past in E, without the point itself, lies in D.

- *Off the centre* (u₁<v₁): if ∂\_v r≥0 on this past, then the point belongs to D.
- *On the centre* (u₁=v₁>0): if ∂\_v r>0 on this past, and ∂\_rα is bounded on its part {u≥0}, then the point belongs to D.

*On paper:* the maximal globally hyperbolic development has these properties (item 5; Appendices A and B of `../solution.md`, and `LOCAL_FACTS.md`).

**`CauchyDev.ContDepAt`** (`ScalarCollapse/CauchyCrit.lean`, lines 53–70)

```lean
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
```

**Second hypothesis of Theorem 2.** This is continuous dependence on the data, at the parameter t₀.

- *Before the cone {u=0}:* let (u₀,v₀), u₀≤0, be a point of the development for t₀. For t∈[0,1] near t₀ it also belongs to the development for t, and r, ∂\_v r, ∂\_u r, Ω², φ, ∂\_uφ and ∂\_vφ of the two solutions are close to each other on its whole past.
- *After it:* let u₀≥0, and ∂\_v r>0 on the past of the point. For t near t₀ the point also belongs to the development for t, with ∂\_v r>0 on its past, and r, m and ∂\_rα are close to each other on the part {u≥0} of this past.

*On paper:* this holds for maximal developments if on compact sets the metric of Σ and φ depend continuously on t in C², and the second fundamental form and the normal derivative of φ in C¹ (item 5; Propositions A and B of `../solution.md`, and `LOCAL_FACTS.md`).

**`CauchyDev.ReachesInfinity`** (`ScalarCollapse/NullInfinity.lean`, lines 282–285)

```lean
/-- The outgoing cone `C_u` (its part in `E`) belongs to the development and reaches infinity, `r → ∞`. Null
infinity `𝓘⁺` consists of the endpoints `(u, ∞)` of these cones. -/
def ReachesInfinity (S : CauchyDev) (u : ℝ) : Prop :=
  (∀ v, (u, v) ∈ E → (u, v) ∈ S.D) ∧ Tendsto (fun v => S.r u v) atTop atTop
```

The outgoing cone with the label u lies completely in the development, and r→∞ along it. Future null infinity 𝓘⁺ consists of the ends of these cones.

**`CauchyDev.HasBlackHole`** (`ScalarCollapse/NullInfinity.lean`, lines 287–290)

```lean
/-- The development contains a black hole region, `𝓜 ∖ J⁻(𝓘⁺) ≠ ∅`: it contains a point `(u0, v0)` such that
no cone `C_u` with `u ≥ u0` reaches infinity. This is the usual notion only for a maximal development; a part of
Minkowski space can have this property (`NullInfinityCheck.cut_flat_black_hole`). -/
def HasBlackHole (S : CauchyDev) : Prop := ∃ u0 v0, (u0, v0) ∈ S.D ∧ ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u
```

There is a point of the development such that no outgoing cone with the same or a larger label u reaches infinity. So the point does not lie in the causal past of 𝓘⁺: it belongs to the black hole region 𝓜∖J⁻(𝓘⁺).

**`CauchyDev.NullInfinityComplete`** (`ScalarCollapse/NullInfinity.lean`, lines 292–299)

```lean
/-- Null infinity is complete to the future: for every cone `C_{u1}` that reaches infinity and every `B` there is
a later cone `C_u` that reaches infinity, such that `∫ γ du > B` along the ingoing rays `v = const`, `v` large,
between `C_{u1}` and `C_u`. Here `γ = -∂_u r/(1 - 2m/r)`; `2 γ du` is the differential of the Bondi time at
infinity. There is no first cone: `u1` can be negative. This is the usual notion only for a maximal development
of asymptotically flat data. In such a development the cones `C_u` with `-u` large reach infinity, so the
condition is not empty (`NullInfinityCauchy.far_cones`); if no cone reaches infinity, it holds trivially. -/
def NullInfinityComplete (S : CauchyDev) : Prop := ∀ u1, S.ReachesInfinity u1 → ∀ B : ℝ, ∃ u v0, u1 ≤ u ∧ u < v0 ∧
  S.ReachesInfinity u ∧ ∀ v, v0 ≤ v → B < ∫ x in u1..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v)
```

**𝓘⁺ is complete.** Put γ=−∂\_u r/(1−2m/r). For every outgoing cone that reaches infinity, with the label u₁, and for every bound B there is a later one, with the label u, such that the integral of γ from u₁ to u is larger than B on all rays v=const with v large. For v→∞, 2γdu is the differential of the retarded time of an observer at infinity. So the condition says that this time tends to infinity.

*On paper:* that these are the usual notions (item 8).

**`CauchyDev.NakedSingularity`** (`ScalarCollapse/CauchyCrit.lean`, lines 72–85)

```lean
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
```

The end of the centre is the point (u\_s,u\_s) with 0<u\_s<∞ (`us` in Lean). The conditions are, in this order:

- the solution exists exactly for u<u\_s;
- there are no trapped spheres;
- 1−2m/r≥g\_∗ on the part {u≥0}, off the centre;
- r→∞ along every outgoing cone;
- there is one bound for the integrals of γ du from the cone {u=0} on, along all ingoing rays; so the total retarded time at infinity after this cone is finite;
- 2m/r³ is unbounded in every neighbourhood of (u\_s,u\_s).

*In other Lean files* (`STATEMENTS.md`): the Kretschmann scalar of the four-dimensional metric is at least 4(2m/r³)² off Σ, off the centre and off the axis of the polar coordinates, if Ω² is C² off Σ and off the centre (`CauchyDev.kretschmann_ge`), so the curvature of the spacetime is unbounded near (u\_s,u\_s) (`CauchyDev.NakedSingularity.kretschmann_unbounded`); and the centre has finite proper length (`CauchyDev.NakedSingularity.centre_time_const`).

**Theorem `CauchyDev.critical_solution_alternative_a`** (`ScalarCollapse/CauchyGeodesicComplete.lean`, lines 352–367)

```lean
/-- **Second part of the problem: critical solutions of uniformly asymptotically flat families are naked singularities.** Let
`S t`, `t ∈ [0,1]`, be a family of developments of spherically symmetric Cauchy data on `ℝ³` with a regular centre. The data
are asymptotically flat of an order `ω > 1/2` in the usual sense, with constants that do not depend on `t` (`FallOff`). The
developments have two properties of the maximal developments of a continuous family of data, which are proved on paper only:
two extension principles (`Maximal`) and continuous dependence on compact sets (`ContDepAt`). Suppose that `S 0` is future
causally geodesically complete and that `S 1` contains a black hole region. Let `ts` be the critical parameter, the supremum
of all `t` for which `S t` is future causally geodesically complete. Then `0 < ts < 1`, and the critical solution `S ts` is
not future causally geodesically complete, contains no black hole region, has an incomplete null infinity, and is a naked
singularity in the sense of `CauchyDev.NakedSingularity`. -/
theorem critical_solution_alternative_a (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal) (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).FallOff ω K s0)
    (h0 : (S 0).CausallyComplete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).CausallyComplete} ts ∧
      ¬ (S ts).CausallyComplete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧
      ∃ us, (S ts).NakedSingularity us
```

**In words.** Let S\_t, t∈[0,1], be a family of developments with the two properties of maximal developments above, whose data are asymptotically flat of the same order ω>1/2 with the same constants K and s₀ for all t. Let S\_0 be future causally geodesically complete, and let S\_1 contain a black hole region. Let t\_∗ be the supremum of all t for which S\_t is future causally geodesically complete (`ts` in Lean). Then 0<t\_∗<1, and **the critical solution S\_{t\_∗} is not future causally geodesically complete, has no black hole region, has an incomplete null infinity, and is a naked singularity** in the sense of the definition above.

The bound with the same constants for all t (`hA`) is an additional hypothesis; the problem does not name it. Without it the critical solution can be Minkowski space (item 7; section 0 of `../solution.md`, "On the topology"; the example there is for characteristic data, and for Cauchy data one can rescale the data (8.1) of section 8 in the same way, with a=a₁ and ∫ψds=0). Theorem 1 does not need it.

*On paper:* that a given family satisfies the hypotheses (item 7).
