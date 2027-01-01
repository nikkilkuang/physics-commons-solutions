# The final Lean statements, with all definitions on which they depend

This file is made by a script (`code/lean_statements.py` in the main directory); the blocks are copied verbatim from the Lean files, with the proofs of the theorems left out. The list of definitions is computed by Lean (`StatementDeps.lean`): it contains every definition of this project that occurs in a statement, or in a definition that occurs there, and so on. So nobody needs to read more than this file in order to judge what the theorems say. Everything else comes from Mathlib. Each definition is printed once, before the first theorem that needs it. For the problem as posed (Cauchy data) two of these theorems are enough: `PROBLEM.md` contains them with the definitions that they need, and explains them and Lean's signs in the usual notation.

In the last two theorems of section 8 and in `CauchyDev.alternative_b_excluded_of_einstein` (section 9) "complete" means future causal geodesic completeness (`CauchyDev.CausallyComplete`). In the other ones a solution is called complete if its radial null geodesics are complete (`IngoingComplete`, `CauchyDev.Complete`; for characteristic data only the ingoing ones are named, which is enough). Causal geodesic completeness implies this. The converse holds for data of an order ω>1/2. For Cauchy data it is in Lean: `CauchyDev.causallyComplete_iff` for the usual fall-off, and `CauchyDev.Complete.causallyComplete` (not printed here) for the condition on the data in sections 4, 5 and 7. For characteristic data it is proved only on paper (`LOCAL_FACTS.md`, last section). "Null infinity is complete" is another notion, defined in section 7. `README.md`, section "What is not proved in Lean", lists the steps between the problem and these theorems that are not in Lean. In the comments, "l. 491" and "l. 451" are line numbers in the LaTeX source of Luk–Oh's paper, arXiv:1402.2984 (sections 2.3 and 2.2).

## 1. Characteristic data: complete solutions

In the definitions `S` is the solution (declared by `variable` in the files). `r u v`, `m u v`, `φ u v` are the area radius, the Hawking mass and the scalar field; `P = ∂_v(rφ)`, `W = ∂_u(rφ)`, `lam = ∂_v r`, `nu = ∂_u r`; a suffix `_u` or `_v` is a derivative. `D` is the domain of a solution. In `GloballyBVScattering` the letter `U` is a number (a bound for `u` from below).

**`Q`** (`ScalarCollapse/Defs.lean`, lines 21–22)

```lean
/-- The region `{(u,v) : 1 ≤ u ≤ v}`. -/
def Q : Set (ℝ × ℝ) := {p | 1 ≤ p.1 ∧ p.1 ≤ p.2}
```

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

**`C1Solution.Normalised`** (`ScalarCollapse/LukOh.lean`, lines 90–91)

```lean
/-- The normalisation `∂_v r = 1/2` on the initial cone. -/
def Normalised : Prop := ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2
```

**`C1Solution.AsympFlat`** (`ScalarCollapse/LukOh.lean`, lines 93–95)

```lean
/-- Asymptotic flatness of order `ω` in `C¹` (Luk–Oh, Definition 2.9; they ask for `ω > 1`). -/
def AsympFlat (ω : ℝ) : Prop := ∃ I : ℝ, ∀ v, 1 ≤ v →
  (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I
```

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

**`gStar`** (`ScalarCollapse/Gap.lean`, lines 13–14)

```lean
/-- `g_* = ½ e^{-4/d} (1 - d/2) log (1/(1 - d/2))` with `d = 0.18`. -/
def gStar : ℝ := 1 / 2 * Real.exp (-(4 / (9 / 50))) * (1 - 9 / 50 / 2) * Real.log (1 / (1 - 9 / 50 / 2))
```

### Theorem `no_blow_up_at_infinity`

`ScalarCollapse/Main.lean`, lines 90–99

```lean
/-- **Complete solutions do not blow up at infinity** (characteristic data). A `C¹` solution on all
of `Q`, normalised by `∂_v r = 1/2` on the initial cone, with asymptotically flat data of some order
`ω > 1/2`, does not blow up at infinity (none of the three alternatives of Luk–Oh, Definition 3.12)
and scatters globally in BV (Definition 2.4). Moreover `1 - 2m/r ≥ gStar` everywhere off the centre,
where `gStar > 0` is an explicit universal constant (`gStar_pos` in `Gap.lean`; its value is about
`9.6e-12`). -/
theorem no_blow_up_at_infinity (S : C1Solution) (hn : S.Normalised) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : S.AsympFlat ω) :
    ¬ S.BlowsUpAtInfinity ∧ S.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v
```

**`C1On`** (`ScalarCollapse/Complete.lean`, lines 27–33)

```lean
/-- `C1` on a domain `D`. -/
structure C1On (D : Set (ℝ × ℝ)) (F Fu Fv : ℝ → ℝ → ℝ) : Prop where
  cont : ContinuousOn (fun p : ℝ × ℝ => F p.1 p.2) D
  cont_u : ContinuousOn (fun p : ℝ × ℝ => Fu p.1 p.2) D
  cont_v : ContinuousOn (fun p : ℝ × ℝ => Fv p.1 p.2) D
  deriv_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => F x v) (Fu u v) u
  deriv_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => F u y) (Fv u v) v
```

**`Development`** (`ScalarCollapse/Complete.lean`, lines 35–83)

```lean
/-- A `C¹` solution on a domain `D ⊆ Q` (relatively open, containing the initial cone, and
containing the past in `Q` of each of its points). For `D = Q` this is `C1Solution`. -/
structure Development where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ Q
  D_init : ∀ v, 1 ≤ v → (1, v) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D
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
  r_C1 : C1On D r nu lam
  lam_C1 : C1On D lam lam_u lam_v
  nu_C1 : C1On D nu nu_u nu_v
  rφ_C1 : C1On D (fun u v => r u v * φ u v) W P
  P_C1 : C1On D P P_u P_v
  W_C1 : C1On D W W_u W_v
  m_cont : ContinuousOn (fun p : ℝ × ℝ => m p.1 p.2) D
  hφ_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  r_centre : ∀ u, (u, u) ∈ D → r u u = 0
  m_centre : ∀ u, (u, u) ∈ D → m u u = 0
  lam_pos : ∀ u v, (u, v) ∈ D → 0 < lam u v
  nu_neg : ∀ u v, (u, v) ∈ D → nu u v < 0
  mu_lt : ∀ u v, (u, v) ∈ D → u < v → 2 * m u v / r u v < 1
  eq_lam : ∀ u v, (u, v) ∈ D → 1 < u → u < v → lam_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  eq_nu : ∀ u v, (u, v) ∈ D → u < v → nu_v u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v
  eq_m_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => m x v)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_u u v ^ 2 / (2 * nu u v)) u
  eq_m_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => m u y)
    ((1 - 2 * m u v / r u v) * r u v ^ 2 * φ_v u v ^ 2 / (2 * lam u v)) v
  eq_φ : ∀ u v, (u, v) ∈ D → 1 < u → u < v → P_u u v =
    (2 * m u v / r u v) / ((1 - 2 * m u v / r u v) * r u v) * lam u v * nu u v * φ u v
```

**`Development.Omega2`** (`ScalarCollapse/Complete.lean`, lines 89–90)

```lean
/-- `Ω² = -4 λ ν / (1-μ)`; the metric is `-Ω² du dv + r² dS²`. -/
def Omega2 (u v : ℝ) : ℝ := 4 * S.lam u v * (-S.nu u v) / (1 - 2 * S.m u v / S.r u v)
```

**`Development.IngoingComplete`** (`ScalarCollapse/Complete.lean`, lines 92–95)

```lean
/-- Every ingoing radial null geodesic `{v = const}` that does not reach the centre in `D` has
infinite affine length to the future. -/
def IngoingComplete : Prop :=
  ∀ v, 1 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (1 : ℝ)..u, S.Omega2 x v
```

**`Development.toC1Solution`** (`ScalarCollapse/Complete.lean`, lines 221–250)

```lean
/-- A development on all of `Q` is a `C1Solution`. -/
def toC1Solution (S : Development) (hD : S.D = Q) : C1Solution :=
  have hm : ∀ {u v : ℝ}, 1 ≤ u → u ≤ v → (u, v) ∈ S.D := fun hu huv => by
    rw [hD]; exact ⟨hu, huv⟩
  have hC : ∀ {F Fu Fv : ℝ → ℝ → ℝ}, C1On S.D F Fu Fv → C1 F Fu Fv := fun h =>
    ⟨hD ▸ h.cont, hD ▸ h.cont_u, hD ▸ h.cont_v,
      fun u v hu huv => h.deriv_u u v (hm hu.le huv.le) hu huv,
      fun u v hu huv => h.deriv_v u v (hm hu huv.le) huv⟩
  { φ := S.φ, r := S.r, m := S.m, lam := S.lam, nu := S.nu, P := S.P, W := S.W
    lam_u := S.lam_u, lam_v := S.lam_v, nu_u := S.nu_u, nu_v := S.nu_v
    P_u := S.P_u, P_v := S.P_v, W_u := S.W_u, W_v := S.W_v, φ_u := S.φ_u, φ_v := S.φ_v
    r_C1 := hC S.r_C1
    lam_C1 := hC S.lam_C1
    nu_C1 := hC S.nu_C1
    rφ_C1 := hC S.rφ_C1
    P_C1 := hC S.P_C1
    W_C1 := hC S.W_C1
    m_cont := hD ▸ S.m_cont
    hφ_u := fun u v hu huv => S.hφ_u u v (hm hu.le huv.le) hu huv
    hφ_v := fun u v hu huv => S.hφ_v u v (hm hu huv.le) huv
    r_centre := fun u hu => S.r_centre u (hm hu le_rfl)
    m_centre := fun u hu => S.m_centre u (hm hu le_rfl)
    lam_pos := fun u v hu huv => S.lam_pos u v (hm hu huv)
    nu_neg := fun u v hu huv => S.nu_neg u v (hm hu huv)
    mu_lt := fun u v hu huv => S.mu_lt u v (hm hu huv.le) huv
    eq_lam := fun u v hu huv => S.eq_lam u v (hm hu.le huv.le) hu huv
    eq_nu := fun u v hu huv => S.eq_nu u v (hm hu huv.le) huv
    eq_m_u := fun u v hu huv => S.eq_m_u u v (hm hu.le huv.le) hu huv
    eq_m_v := fun u v hu huv => S.eq_m_v u v (hm hu huv.le) huv
    eq_φ := fun u v hu huv => S.eq_φ u v (hm hu.le huv.le) hu huv }
```

### Theorem `complete_development_scatters`

`ScalarCollapse/Complete.lean`, lines 254–264

```lean
/-- Theorem A (a) for a development with `∂_v r > 0` whose ingoing radial null geodesics are
complete: it covers all of `Q`, it does not blow up at infinity, and it scatters globally in BV.
(For a version without the assumption on the sign of `∂_v r` see `DevOm.complete_scatters` in
`General.lean`.) -/
theorem complete_development_scatters (S : Development) (hc : S.IngoingComplete)
    (hn : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I) :
    ∃ hD : S.D = Q, ¬ (S.toC1Solution hD).BlowsUpAtInfinity ∧
      (S.toC1Solution hD).GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * S.m u v / S.r u v
```

Definitions printed above that this theorem also uses: `Q`, `C1`, `C1Solution`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`, `gStar`.

**`DevOm`** (`ScalarCollapse/General.lean`, lines 21–72)

```lean
/-- A `C¹` solution `(φ, r, Ω²)` of the field equations on a domain `D ⊆ Q` (relatively open, containing
the initial cone, and containing the past in `Q` of each of its points), with a regular centre. `Om2` is
`Ω²`; the other fields are names of derivatives as in `Development`. Nothing is assumed about the signs of
`∂_v r`, `∂_u r` and `1 - 2m/r`: trapped spheres are allowed. -/
structure DevOm where
  D : Set (ℝ × ℝ)
  D_sub : D ⊆ Q
  D_init : ∀ v, 1 ≤ v → (1, v) ∈ D
  D_past : ∀ u v u' v', (u, v) ∈ D → 1 ≤ u' → u' ≤ u → u' ≤ v' → v' ≤ v → (u', v') ∈ D
  D_open : ∀ p ∈ D, ∀ᶠ q in 𝓝[Q] p, q ∈ D
  φ : ℝ → ℝ → ℝ
  r : ℝ → ℝ → ℝ
  Om2 : ℝ → ℝ → ℝ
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
  Om2_u : ℝ → ℝ → ℝ
  Om2_v : ℝ → ℝ → ℝ
  r_C1 : C1On D r nu lam
  lam_C1 : C1On D lam lam_u lam_v
  nu_C1 : C1On D nu nu_u nu_v
  rφ_C1 : C1On D (fun u v => r u v * φ u v) W P
  P_C1 : C1On D P P_u P_v
  W_C1 : C1On D W W_u W_v
  hφ_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => φ x v) (φ_u u v) u
  hφ_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => φ u y) (φ_v u v) v
  Om2_cont : ContinuousOn (fun p : ℝ × ℝ => Om2 p.1 p.2) D
  Om2_pos : ∀ u v, (u, v) ∈ D → 0 < Om2 u v
  hOm_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → HasDerivAt (fun x => Om2 x v) (Om2_u u v) u
  hOm_v : ∀ u v, (u, v) ∈ D → u < v → HasDerivAt (fun y => Om2 u y) (Om2_v u v) v
  r_centre : ∀ u, (u, u) ∈ D → r u u = 0
  r_pos : ∀ u v, (u, v) ∈ D → u < v → 0 < r u v
  /-- `r ∂_u∂_v r = - ∂_u r ∂_v r - Ω²/4` -/
  e1_u : ∀ u v, (u, v) ∈ D → 1 < u → u < v → r u v * lam_u u v = -nu u v * lam u v - 1 / 4 * Om2 u v
  e1_v : ∀ u v, (u, v) ∈ D → u < v → r u v * nu_v u v = -nu u v * lam u v - 1 / 4 * Om2 u v
  /-- the wave equation in the form `∂_u∂_v(rφ) = (∂_u∂_v r) φ` (l. 491) -/
  e3 : ∀ u v, (u, v) ∈ D → 1 < u → u < v → P_u u v = lam_u u v * φ u v
  /-- `2 Ω⁻¹ ∂_u r ∂_u Ω = ∂_u² r + r (∂_u φ)²`, with `2 Ω⁻¹ ∂_u Ω = ∂_u(Ω²)/Ω²` -/
  e4 : ∀ u v, (u, v) ∈ D → 1 < u → u < v → nu u v * (Om2_u u v / Om2 u v) = nu_u u v + r u v * φ_u u v ^ 2
  /-- `2 Ω⁻¹ ∂_v r ∂_v Ω = ∂_v² r + r (∂_v φ)²` -/
  e5 : ∀ u v, (u, v) ∈ D → u < v → lam u v * (Om2_v u v / Om2 u v) = lam_v u v + r u v * φ_v u v ^ 2
```

**`DevOm.IngoingComplete`** (`ScalarCollapse/General.lean`, lines 77–79)

```lean
/-- every ingoing radial null geodesic that does not end on the centre has infinite affine length `∫ Ω² du` -/
def IngoingComplete : Prop :=
  ∀ v, 1 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (1 : ℝ)..u, S.Om2 x v
```

**`Check.Dv`** (`ScalarCollapse/CheckDefs.lean`, lines 19–19)

```lean
def Dv (F : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := deriv (fun y => F u y) v
```

**`Check.Om`** (`ScalarCollapse/CheckDefs.lean`, lines 22–23)

```lean
/-- the open region `1 < u < v` (it differs from `Q` by a null set) -/
def Om : Set (ℝ × ℝ) := {p | 1 < p.1 ∧ p.1 < p.2}
```

**`Check.Du`** (`ScalarCollapse/CheckDefs.lean`, lines 20–20)

```lean
def Du (F : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := deriv (fun x => F x v) u
```

**`Check.G2`** (`ScalarCollapse/CheckDefs.lean`, lines 25–27)

```lean
/-- integrand of (2) in Def. 3.12 -/
def G2 (φ r : ℝ → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  Dv (Dv r) p.1 p.2 * Du φ p.1 p.2 - Du (Dv r) p.1 p.2 * Dv φ p.1 p.2
```

**`Check.be`** (`ScalarCollapse/CheckDefs.lean`, lines 28–29)

```lean
/-- `ν⁻¹ ∂_u (rφ)` -/
def be (φ r : ℝ → ℝ → ℝ) (u v : ℝ) : ℝ := (Du r u v)⁻¹ * Du (fun u v => r u v * φ u v) u v
```

**`Check.G3`** (`ScalarCollapse/CheckDefs.lean`, lines 30–32)

```lean
/-- integrand of (3) in Def. 3.12 -/
def G3 (φ r : ℝ → ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  Du φ p.1 p.2 * Dv (be φ r) p.1 p.2 - Dv φ p.1 p.2 * Du (be φ r) p.1 p.2
```

**`Check.BlowUpLit`** (`ScalarCollapse/CheckDefs.lean`, lines 34–38)

```lean
/-- Luk-Oh, Def. 3.12, literally. -/
def BlowUpLit (φ r : ℝ → ℝ → ℝ) : Prop :=
  (∃ lamG : ℝ → ℝ, (∀ u, 1 ≤ u → Tendsto (fun v => Dv r u v) (𝓝[>] u) (𝓝 (lamG u))) ∧
    ¬ BddAbove ((fun u => (lamG u)⁻¹) '' Ici 1)) ∨
  (∫⁻ p in Om, ENNReal.ofReal |G2 φ r p| = ⊤) ∨ (∫⁻ p in Om, ENNReal.ofReal |G3 φ r p| = ⊤)
```

**`Check.BVScatLit`** (`ScalarCollapse/CheckDefs.lean`, lines 40–44)

```lean
/-- Luk-Oh, Def. 2.4, (2) and (3) with `R = ∞`, literally. -/
def BVScatLit (φ r m : ℝ → ℝ → ℝ) : Prop :=
  (∃ M : ℝ → ℝ, (∀ᶠ u in atTop, Tendsto (fun v => m u v) atTop (𝓝 (M u))) ∧ Tendsto M atTop (𝓝 0)) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |Dv (Dv (fun u v => r u v * φ u v)) u v|) atTop (𝓝 0) ∧
  Tendsto (fun u => ∫⁻ v in Ioi u, ENNReal.ofReal |Dv (fun u v => Real.log (Dv r u v)) u v|) atTop (𝓝 0)
```

**`DevOm.mass`** (`ScalarCollapse/General.lean`, lines 265–266)

```lean
/-- the Hawking mass `m = (r/2)(1 + 4 Ω⁻² ∂_u r ∂_v r)` (l. 451) -/
def mass (S : DevOm) (u v : ℝ) : ℝ := S.r u v / 2 * (1 + 4 * S.lam u v * S.nu u v / S.Om2 u v)
```

### Theorem `DevOm.complete_scatters`

`ScalarCollapse/General.lean`, lines 363–370

```lean
/-- Theorem A (a) for every development in the variables `(φ, r, Ω²)` whose ingoing radial null
geodesics are complete, without assumptions on trapped spheres. -/
theorem complete_scatters (S : DevOm) (hc : S.IngoingComplete) (hn : ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I) :
    S.D = Q ∧ (∀ u v, 1 ≤ u → u ≤ v → 0 < S.lam u v ∧ S.nu u v < 0) ∧
      ¬ BlowUpLit S.φ S.r ∧ BVScatLit S.φ S.r S.mass ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ -4 * S.lam u v * S.nu u v / S.Om2 u v
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `gStar`.

## 2. Characteristic data: the maximal development, and critical solutions

In this section all solutions are without trapped spheres (`Development`). `us` is the label of the last cone; the text calls it u_+.

**`Data`** (`ScalarCollapse/LocDefs.lean`, lines 180–186)

```lean
/-- `C¹` data on the initial cone: `ψ = ∂_v (r φ)` on `C_1`, as a function of `v = 2r + 1`. -/
structure Data where
  ψ : ℝ → ℝ
  dψ : ℝ → ℝ
  cont : ContinuousOn ψ (Ici 1)
  dcont : ContinuousOn dψ (Ici 1)
  deriv : ∀ v, 1 < v → HasDerivAt ψ (dψ v) v
```

**`Development.Normalised`** (`ScalarCollapse/Critical.lean`, lines 38–39)

```lean
/-- The normalisation `∂_v r = 1/2` on the initial cone. -/
def Normalised : Prop := ∀ v, 1 ≤ v → S.lam 1 v = 1 / 2
```

**`Development.IsMaximalOf`** (`ScalarCollapse/LocMain.lean`, lines 38–46)

```lean
/-- `S` is a maximal development of the data `∂_v (r φ) = ψ` on the initial cone, on which
`∂_v r = 1/2`: it contains every other `Development` of these data. So it is maximal among the
solutions without trapped or marginally trapped spheres. It is the region `∂_v r > 0` of the maximal
development with trapped spheres allowed (`DevOm.IsMaximalOf`), and all of it if `S` is complete or a
naked singularity (`TrappedMax.lean`). -/
structure Development.IsMaximalOf (S : Development) (ψ : ℝ → ℝ) : Prop where
  normalised : S.Normalised
  data : ∀ v, 1 ≤ v → S.P 1 v = ψ v
  maximal : ∀ S' : Development, S'.Normalised → (∀ v, 1 ≤ v → S'.P 1 v = ψ v) → S'.D ⊆ S.D
```

### Theorem `exists_maximal_development`

`ScalarCollapse/LocMain.lean`, lines 162–164

```lean
/-- **Existence of the maximal development** of `C¹` data on the initial cone, in the sense of
`Development.IsMaximalOf`: maximal among the solutions without trapped or marginally trapped spheres. -/
theorem exists_maximal_development (d : Data) : ∃ S : Development, S.IsMaximalOf d.ψ
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`.

### Theorem `unique_development`

`ScalarCollapse/LocMain.lean`, lines 167–174

```lean
/-- **Uniqueness**: two developments of the same data agree on the intersection of their domains.
(The structure `Development` does not say anything about the value of `φ` on the centre; `φ` has a
unique continuous extension to the centre, `DevCentre.lean`. The other fields agree too:
`DataUnique.lean`.) -/
theorem unique_development (d : Data) {S S' : Development} (hn : S.Normalised)
    (hP : ∀ v, 1 ≤ v → S.P 1 v = d.ψ v) (hn' : S'.Normalised)
    (hP' : ∀ v, 1 ≤ v → S'.P 1 v = d.ψ v) {u v : ℝ} (h : (u, v) ∈ S.D) (h' : (u, v) ∈ S'.D) :
    S.r u v = S'.r u v ∧ S.m u v = S'.m u v ∧ (u < v → S.φ u v = S'.φ u v)
```

Definitions printed above that this theorem also uses: `Data`, `Q`, `C1On`, `Development`, `Development.Normalised`.

**`Development.gamma`** (`ScalarCollapse/Critical.lean`, lines 28–29)

```lean
/-- `γ = -ν/(1-μ)`. At infinity `2 γ du` is the differential of the Bondi time. -/
def gamma (u v : ℝ) : ℝ := -S.nu u v / (1 - 2 * S.m u v / S.r u v)
```

**`Development.NakedSingularity`** (`ScalarCollapse/Critical.lean`, lines 45–60)

```lean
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
```

### Theorem `critical_naked_singularity_of_data`

`ScalarCollapse/LocMain.lean`, lines 226–242

```lean
/-- **Theorem B for characteristic data, without hypotheses about the initial value problem.**
Let `d t`, `t ∈ [0,1]`, be `C¹` data on the initial cone (`∂_v (r φ) = ψ_t` as a function of
`v = 2r + 1`), such that `ψ_t'` depends continuously on `t`, uniformly on compact sets, and such
that `ψ_t = O(r^{-ω})`, `ψ_t' = O(r^{-ω-1})` with one constant and with some `ω > 1/2`. (Together this
is the same as continuity in `C¹` on compact sets and the uniform fall-off, `DataFamily.lean`.) Let
`S t` be the maximal development. If `S 0` is complete and `S 1` is not, then the critical solution,
for the supremum of all complete parameters, is a naked singularity. For the meaning of "maximal",
"complete" and "naked singularity" see the header of `LocMain.lean`. -/
theorem critical_naked_singularity_of_data (d : ℝ → Data) (S : ℝ → Development)
    (hS : ∀ t ∈ Icc (0 : ℝ) 1, (S t).IsMaximalOf (d t).ψ)
    (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
      ∀ v ∈ Icc 1 V, |(d t).dψ v - (d t0).dψ v| ≤ ε)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})).NakedSingularity us
```

Definitions printed above that this theorem also uses: `Data`, `Q`, `C1On`, `Development`, `Development.Normalised`, `Development.IsMaximalOf`, `Development.Omega2`, `Development.IngoingComplete`, `gStar`.

### Theorem `exists_naked_singularity`

`ScalarCollapse/CorollaryC.lean`, lines 277–285

```lean
/-- **Corollary C for characteristic data.** For every profile `ψ ≢ 0` with fall-off of an order
`ω > 1/2` there is an amplitude `c > 0` such that the maximal development of the data `c ψ` is a
naked singularity. -/
theorem exists_naked_singularity (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    (hne : ∃ v, 1 ≤ v ∧ d.ψ v ≠ 0) :
    ∃ c : ℝ, 0 < c ∧ ∀ S : Development, S.IsMaximalOf (fun v => c * d.ψ v) →
      ∃ us, S.NakedSingularity us
```

Definitions printed above that this theorem also uses: `Data`, `Q`, `C1On`, `Development`, `Development.Normalised`, `Development.IsMaximalOf`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

### Theorem `naked_singularity_sample`

`ScalarCollapse/CorollaryC.lean`, lines 366–370

```lean
/-- There are `C¹` data on the initial cone with fall-off of order `1` whose maximal development is
a naked singularity. The profile is explicit, the amplitude `c` is not. -/
theorem naked_singularity_sample :
    ∃ c : ℝ, 0 < c ∧ ∃ S : Development, S.IsMaximalOf (fun v => c * (1 + v ^ 2)⁻¹) ∧
      ∃ us, S.NakedSingularity us
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `Development.Normalised`, `Development.IsMaximalOf`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

## 3. Characteristic data: critical solutions, with trapped spheres allowed in all developments

Here `M` is a solution in the variables (φ, r, Ω²), without any assumption on the signs of `∂_v r`, `∂_u r` and `1 - 2m/r`; `mass` is the Hawking mass.

**`ContC1At`** (`ScalarCollapse/DataFamily.lean`, lines 20–23)

```lean
/-- The family of data `d` is continuous at the parameter `t0` in `C¹` on compact subsets of the cone. -/
def ContC1At (d : ℝ → Data) (t0 : ℝ) : Prop :=
  ∀ V ε : ℝ, 0 < ε → ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0,
    ∀ v ∈ Icc 1 V, |(d t).ψ v - (d t0).ψ v| ≤ ε ∧ |(d t).dψ v - (d t0).dψ v| ≤ ε
```

**`DevOm.HasData`** (`ScalarCollapse/TrappedMax.lean`, lines 22–26)

```lean
/-- `M` is a development of the data `∂_v (r φ) = ψ` on the initial cone, on which `∂_v r = 1/2`.
Trapped spheres are allowed. -/
structure DevOm.HasData (M : DevOm) (ψ : ℝ → ℝ) : Prop where
  norm : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2
  data : ∀ v, 1 ≤ v → M.P 1 v = ψ v
```

**`HasCompleteDevelopment`** (`ScalarCollapse/TrappedMain.lean`, lines 26–28)

```lean
/-- The data `ψ` have a complete development: there is a development of these data, with trapped spheres
allowed, in which every ingoing radial null geodesic that does not end on the centre is complete. -/
def HasCompleteDevelopment (ψ : ℝ → ℝ) : Prop := ∃ M : DevOm, DevOm.HasData M ψ ∧ M.IngoingComplete
```

**`DevOm.IsMaximalOf`** (`ScalarCollapse/TrappedMax.lean`, lines 28–31)

```lean
/-- `M` is a maximal development of the data `ψ`, trapped spheres allowed: it contains every other
development of these data. -/
structure DevOm.IsMaximalOf (M : DevOm) (ψ : ℝ → ℝ) : Prop extends DevOm.HasData M ψ where
  maximal : ∀ M' : DevOm, DevOm.HasData M' ψ → M'.D ⊆ M.D
```

**`DevOm.NakedSingularity`** (`ScalarCollapse/TrappedMax.lean`, lines 33–46)

```lean
/-- The development is a naked singularity with the last cone `u = us`: it exists exactly for
`1 ≤ u < us`; it contains no trapped or marginally trapped spheres (this is not assumed in `DevOm`);
even `1 - 2m/r ≥ g_*`; every cone reaches infinity; null infinity is incomplete (the integrals
`∫ γ du`, `γ = Ω²/(4 ∂_v r)`, are bounded; `2 γ du` is the differential of the Bondi time at
infinity); the curvature `2m/r³` is unbounded near the end `(us, us)` of the centre. -/
structure DevOm.NakedSingularity (M : DevOm) (us : ℝ) : Prop where
  one_lt : 1 < us
  domain : M.D = {p | 1 ≤ p.1 ∧ p.1 < us ∧ p.1 ≤ p.2}
  no_trapped : ∀ u v, (u, v) ∈ M.D → 0 < M.lam u v ∧ M.nu u v < 0
  gap : ∀ u v, (u, v) ∈ M.D → u < v → gStar ≤ 1 - 2 * M.mass u v / M.r u v
  r_infty : ∀ u, 1 ≤ u → u < us → Tendsto (fun v => M.r u v) atTop atTop
  bondi : ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, M.Om2 x v / (4 * M.lam x v) ≤ T
  curvature : ∀ C ε : ℝ, 0 < ε →
    ∃ u v, (u, v) ∈ M.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧ C < 2 * M.mass u v / M.r u v ^ 3
```

### Theorem `critical_data_naked_singularity`

`ScalarCollapse/TrappedMain.lean`, lines 39–51

```lean
/-- **Theorem B for families of characteristic data.** Let `d t`, `t ∈ [0,1]`, be `C¹` data on the initial
cone that depend continuously on `t` in `C¹` on compact sets and have a uniform fall-off of an order
`ω > 1/2`. If the data for `t = 0` have a complete development and those for `t = 1` have none, then the
critical data, for the least upper bound `ts` of all parameters with a complete development, have no
complete development; they have a maximal development, and it is a naked singularity. Trapped spheres are
allowed in all developments. -/
theorem _root_.ScalarCollapse.critical_data_naked_singularity (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ) (h1 : ¬ HasCompleteDevelopment (d 1).ψ) :
    ∃ ts, IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧ ¬ HasCompleteDevelopment (d ts).ψ ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ) ∧ ∀ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ → ∃ us, DevOm.NakedSingularity M us
```

Definitions printed above that this theorem also uses: `Data`, `Q`, `C1On`, `DevOm`, `DevOm.IngoingComplete`, `gStar`, `DevOm.mass`.

### Theorem `smooth_profile_naked_singularity`

`ScalarCollapse/TrappedMain.lean`, lines 66–76

```lean
/-- **Corollary C, first part, of `solution.md`.** For every smooth function `Φ` with compact support in
`(1,∞)`, not identically zero, there is an amplitude `c > 0` such that the maximal development of the data
`∂_v (r φ) = c Φ` is a naked singularity; both for the maximal development without trapped spheres and for
the one with trapped spheres allowed, and both exist. -/
theorem _root_.ScalarCollapse.smooth_profile_naked_singularity (Φ : ℝ → ℝ) (hs : ContDiff ℝ ((⊤ : ℕ∞) : WithTop ℕ∞) Φ) (hc : HasCompactSupport Φ)
    (hsupp : tsupport Φ ⊆ Ioi 1) (hne : Φ ≠ 0) :
    ∃ c : ℝ, 0 < c ∧
      (∃ S : Development, S.IsMaximalOf (fun v => c * Φ v)) ∧
      (∀ S : Development, S.IsMaximalOf (fun v => c * Φ v) → ∃ us, S.NakedSingularity us) ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (fun v => c * Φ v)) ∧
      (∀ M : DevOm, DevOm.IsMaximalOf M (fun v => c * Φ v) → ∃ us, DevOm.NakedSingularity M us)
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `Development.Normalised`, `Development.IsMaximalOf`, `gStar`, `Development.gamma`, `Development.NakedSingularity`, `DevOm`, `DevOm.HasData`, `DevOm.IsMaximalOf`, `DevOm.mass`, `DevOm.NakedSingularity`.

## 4. Cauchy data on ℝ³: complete solutions

**`E`** (`ScalarCollapse/Cauchy.lean`, lines 30–31)

```lean
/-- The region between `Σ = {u + v = 0}` and the centre `{u = v}`. -/
def E : Set (ℝ × ℝ) := {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2}
```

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

**`CauchyDev.OutgoingComplete`** (`ScalarCollapse/Cauchy.lean`, lines 119–122)

```lean
/-- The outgoing radial null geodesics `{u = const}` have infinite affine length to the future
(`∫ Ω² dv` is an affine parameter). -/
def OutgoingComplete : Prop :=
  ∀ u v0, (u, v0) ∈ S.D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ S.D ∧ C < ∫ y in v0..v, S.Om u y
```

**`CauchyDev.IngoingComplete`** (`ScalarCollapse/Cauchy.lean`, lines 124–127)

```lean
/-- An ingoing radial null geodesic `{v = const}` that does not reach the centre has infinite
affine length to the future (`∫ Ω² du` is an affine parameter). -/
def IngoingComplete : Prop :=
  ∀ v, 0 ≤ v → (v, v) ∉ S.D → ∀ C : ℝ, ∃ u, (u, v) ∈ S.D ∧ C < ∫ x in (-v)..u, S.Om x v
```

**`CauchyDev.al`** (`ScalarCollapse/Cauchy.lean`, lines 94–95)

```lean
/-- `α = ∂_v(rφ)/∂_v r` -/
def al (u v : ℝ) : ℝ := S.φ u v + S.r u v * S.φv u v / S.lam u v
```

**`CauchyDev.be`** (`ScalarCollapse/Cauchy.lean`, lines 97–98)

```lean
/-- `β = ∂_u(rφ)/∂_u r` -/
def be (u v : ℝ) : ℝ := S.φ u v + S.r u v * S.φu u v / S.nu u v
```

**`CauchyDev.AsympFlat`** (`ScalarCollapse/Cauchy.lean`, lines 108–117)

```lean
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
```

**`CauchyDev.m`** (`ScalarCollapse/Cauchy.lean`, lines 91–92)

```lean
/-- The Hawking mass: `1 - 2m/r = -4 ∂_u r ∂_v r / Ω²`. -/
def m (u v : ℝ) : ℝ := S.r u v / 2 * (1 + 4 * S.lam u v * S.nu u v / S.Om u v)
```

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

### Theorem `CauchyDev.complete_scatters`

`ScalarCollapse/CauchyMain.lean`, lines 140–159

```lean
/-- **Alternative (b) is excluded for Cauchy data.** Let `S` be a future development of
spherically symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order
`ω > 1/2`, in which all radial null geodesics are complete to the future. Then `S` contains the
whole region between `Σ` and the centre `{u = v}`, there are no trapped or marginally trapped
spheres, and the future of the outgoing cone from the centre of `Σ`, written in the normalised
coordinates of Luk–Oh, is a `C¹` solution whose data on this cone satisfy the bounds of asymptotic
flatness of order `min ω (3/4)`; it does not blow up at infinity (Definition 3.12) and scatters
globally in BV (Definition 2.4 (2), (3)).

Only the radial null geodesics have to be complete. Not claimed here: rates of decay, the existence
of developments, and anything about families and critical solutions (for these see
`CauchyCritMain.lean`). `CauchyPlain.lean` contains the same statement with the definitions in the
hypotheses unfolded. -/
theorem complete_scatters (S : CauchyDev) (hout : S.OutgoingComplete) (hin : S.IngoingComplete)
    {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    S.D = E ∧ (∀ u v, (u, v) ∈ E → 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h →
      T.Normalised ∧ T.AsympFlat (min ω (3 / 4)) ∧ ¬ T.BlowsUpAtInfinity ∧
        T.GloballyBVScattering ∧ ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v
```

Definitions printed above that this theorem also uses: `Q`, `C1`, `C1Solution`, `C1Solution.Normalised`, `C1Solution.AsympFlat`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`, `gStar`.

**`CauchyCheck.pu`** (`ScalarCollapse/CauchySmooth.lean`, lines 23–24)

```lean
/-- `∂_u F`, `∂_v F` -/
def pu (F : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := deriv (fun x => F (x, p.2)) p.1
```

**`CauchyCheck.pv`** (`ScalarCollapse/CauchySmooth.lean`, lines 25–25)

```lean
def pv (F : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ := deriv (fun y => F (p.1, y)) p.2
```

### Theorem `CauchyCheck.plain_statement`

`ScalarCollapse/CauchyPlain.lean`, lines 26–58

```lean
/-- **Alternative (b) is excluded for Cauchy data, in plain terms.** Hypotheses: smooth functions near `D`, the shape of `D`, the
four equations, the boundary values, plain integrals for the affine lengths, and condition (C) with
`|X| ≤ K s^{-w}` and a genuine derivative. No structure of the project appears in the hypotheses
(only `pu` and `pv`, which are Mathlib's `deriv` in the variables `u` and `v`). -/
theorem plain_statement {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 1 O U)
    -- the domain: between `Σ` and the centre, contains `Σ`, contains causal pasts, relatively open
    (hDE : ∀ p ∈ D, 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → 0 ≤ u' + v' → u' ≤ v' → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∃ V : Set (ℝ × ℝ), IsOpen V ∧ D = V ∩ {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2})
    -- `Ω² > 0`, `Ω = 1` on `Σ`, regular centre
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- the field equations on `D`
    (e_uv : ∀ p ∈ D, R p * pu (pv R) p + pv R p * pu R p = -O p / 4)
    (e_uu : ∀ p ∈ D, pu (pu R) p * O p - pu R p * pu O p = -(R p * pu Φ p ^ 2 * O p))
    (e_vv : ∀ p ∈ D, pv (pv R) p * O p - pv R p * pv O p = -(R p * pv Φ p ^ 2 * O p))
    (e_Φ : ∀ p ∈ D, R p * pu (pv Φ) p + pv R p * pu Φ p + pu R p * pv Φ p = 0)
    -- the radial null geodesics have infinite affine length
    (hout : ∀ u v0, (u, v0) ∈ D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ D ∧ C < ∫ y in v0..v, O (u, y))
    (hin : ∀ v, 0 ≤ v → (v, v) ∉ D → ∀ C : ℝ, ∃ u, (u, v) ∈ D ∧ C < ∫ x in (-v)..u, O (x, v))
    -- condition (C)
    (hC : ∃ w : ℝ, 1 / 2 < w ∧ ∃ K s0 : ℝ, 0 < K ∧ 0 < s0 ∧ ∀ s, s0 ≤ s →
      pv R (-s, s) ∈ Icc (1 / K) K ∧ -pu R (-s, s) ∈ Icc (1 / K) K ∧ |Φ (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pv Φ (-s, s) / pv R (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pu Φ (-s, s) / pu R (-s, s)| ≤ K * s ^ (-w) ∧
      ∃ a' : ℝ, HasDerivAt (fun t => Φ (-t, t) + R (-t, t) * pv Φ (-t, t) / pv R (-t, t)) a' s ∧
        |a'| ≤ K * s ^ (-1 - w)) :
    (∀ p : ℝ × ℝ, 0 ≤ p.1 + p.2 → p.1 ≤ p.2 → p ∈ D ∧ 0 < pv R p) ∧
    ∃ (T : C1Solution) (h : ℝ → ℝ), (∀ v, 0 ≤ v → h v = 1 + 2 * R (0, v)) ∧ StrictMonoOn h (Ici 0) ∧
      h '' Ici 0 = Ici 1 ∧
      (∀ u v, 0 ≤ u → u ≤ v → T.r (h u) (h v) = R (u, v) ∧ T.φ (h u) (h v) = Φ (u, v)) ∧
      T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering
```

Definitions printed above that this theorem also uses: `Q`, `C1`, `C1Solution`, `C1Solution.Normalised`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`.

## 5. Critical solutions, with two facts about the initial value problem as hypotheses

**`Development.a`** (`ScalarCollapse/Critical.lean`, lines 25–26)

```lean
/-- `∂_r α = λ⁻¹ ∂_v(λ⁻¹ ∂_v(rφ))` -/
def a (u v : ℝ) : ℝ := (S.P_v u v * S.lam u v - S.P u v * S.lam_v u v) / S.lam u v ^ 3
```

**`Development.Maximal`** (`ScalarCollapse/Critical.lean`, lines 31–36)

```lean
/-- The continuation criterion (Proposition A (2)): if the solution exists on
`{1 ≤ u < u₁, u ≤ v < v₁}` and `∂_r α` is bounded there, then it exists at `(u₁, v₁)`. The maximal
development of `C¹` data has this property. -/
def Maximal : Prop := ∀ u1 v1, 1 < u1 → u1 ≤ v1 →
  (∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → (u, v) ∈ S.D) →
  (∃ C, ∀ u v, 1 ≤ u → u < u1 → u ≤ v → v < v1 → |S.a u v| ≤ C) → (u1, v1) ∈ S.D
```

**`ContDepAt`** (`ScalarCollapse/Critical.lean`, lines 64–71)

```lean
/-- Continuous dependence on the parameter at `t0` (a part of Proposition A (3)): if `(u0, v0)` is in the
domain of `S t0`, then it is in the domain of `S t` for `t` near `t0`, and `r`, `m` and `∂_r α`
converge uniformly on the past of `(u0, v0)`. -/
def ContDepAt (S : ℝ → Development) (t0 : ℝ) : Prop := ∀ u0 v0, (u0, v0) ∈ (S t0).D → ∀ ε > 0,
  ∀ᶠ t in 𝓝[Icc (0 : ℝ) 1] t0, (u0, v0) ∈ (S t).D ∧
    ∀ u v, 1 ≤ u → u ≤ u0 → u ≤ v → v ≤ v0 →
      |(S t).r u v - (S t0).r u v| ≤ ε ∧ |(S t).m u v - (S t0).m u v| ≤ ε ∧
        |(S t).a u v - (S t0).a u v| ≤ ε
```

**`Development.AsympFlatWith`** (`ScalarCollapse/Critical.lean`, lines 41–43)

```lean
/-- Asymptotic flatness of order `ω` with the constant `I`. -/
def AsympFlatWith (ω I : ℝ) : Prop := ∀ v, 1 ≤ v →
  (1 + S.r 1 v) ^ ω * |S.P 1 v| ≤ I ∧ (1 + S.r 1 v) ^ (ω + 1) * |S.P_v 1 v| ≤ I
```

### Theorem `critical_naked_singularity`

`ScalarCollapse/CriticalMain.lean`, lines 238–246

```lean
/-- **Theorem B for characteristic data.** The critical solution of the family is a naked
singularity. -/
theorem critical_naked_singularity (S : ℝ → Development)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    (hn : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Normalised) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω I)
    (h0 : (S 0).IngoingComplete) (h1 : ¬ (S 1).IngoingComplete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).IngoingComplete})).NakedSingularity us
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `Development.Normalised`, `Development.Omega2`, `Development.IngoingComplete`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

**`CauchyDev.al_v`** (`ScalarCollapse/Cauchy.lean`, lines 100–102)

```lean
/-- `∂_v α` -/
def al_v (u v : ℝ) : ℝ := 2 * S.φv u v + S.r u v * S.φvv u v / S.lam u v -
  S.r u v * S.φv u v * S.lamv u v / S.lam u v ^ 2
```

**`CauchyDev.da`** (`ScalarCollapse/CauchyFarEqs.lean`, lines 23–24)

```lean
/-- `∂_r α = ∂_v α/∂_v r` -/
def da (u v : ℝ) : ℝ := S.al_v u v / S.lam u v
```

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

**`CauchyDev.AsympFlatWith`** (`ScalarCollapse/CauchyCrit.lean`, lines 27–34)

```lean
/-- Asymptotic flatness of the data on `Σ`, condition (C) of `solution.md`, section 8, with given
constants: `S.AsympFlat ω` says that this holds for some `K, s0 ≥ 1`. (In the text the exponent for
`φ` is `min ω' 1` and the other two are `ω'` and `ω' + 1`. This implies the condition here with
`ω = min ω' 1` and the same constants, so nothing is lost.) -/
def AsympFlatWith (S : CauchyDev) (ω K s0 : ℝ) : Prop := ∀ s, s0 ≤ s →
  1 / K ≤ S.lam (-s) s ∧ S.lam (-s) s ≤ K ∧ 1 / K ≤ -S.nu (-s) s ∧ -S.nu (-s) s ≤ K ∧
  s ^ ω * |S.φ (-s) s| ≤ K ∧ s ^ ω * |S.al (-s) s| ≤ K ∧ s ^ ω * |S.be (-s) s| ≤ K ∧
  s ^ (ω + 1) * |deriv (fun t => S.al (-t) t) s| ≤ K
```

**`CauchyDev.Complete`** (`ScalarCollapse/CauchyCrit.lean`, lines 22–25)

```lean
/-- All radial null geodesics are complete to the future. (Future causal geodesic completeness of
the spacetime implies this. For asymptotically flat data of an order `> 1/2` the two are equivalent:
`CauchyGeodesicComplete.lean`.) -/
def Complete (S : CauchyDev) : Prop := S.OutgoingComplete ∧ S.IngoingComplete
```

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

### Theorem `CauchyDev.critical_naked_singularity`

`ScalarCollapse/CauchyCritMain.lean`, lines 511–519

```lean
/-- **Theorem B for Cauchy data on `ℝ³`.** The critical solution of the family is a naked
singularity. -/
theorem critical_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (h0 : (S 0).Complete) (h1 : ¬ (S 1).Complete) :
    ∃ us, (S (sSup {t ∈ Icc (0 : ℝ) 1 | (S t).Complete})).NakedSingularity us
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.m`, `CauchyDev.al`, `CauchyDev.be`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `gStar`.

## 6. What a naked singularity in the sense of these definitions is

Consequences of the definitions `Development.NakedSingularity` and `CauchyDev.NakedSingularity`: the solution is not complete; it has no extension (as a solution of the same kind) that contains the end of the centre; the proper time along the centre is finite; all outgoing cones are complete; the last cone reaches infinity. The last theorem says the same for the critical solution in section 3, where trapped spheres are allowed (`DevOm.NakedSingularity`).

### Theorem `Development.NakedSingularity.not_complete`

`ScalarCollapse/Naked.lean`, lines 493–494

```lean
/-- A naked singularity is not complete. -/
theorem not_complete (h : S.NakedSingularity us) : ¬ S.IngoingComplete
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`, `Development.Omega2`, `Development.IngoingComplete`.

### Theorem `Development.NakedSingularity.inextendible`

`ScalarCollapse/Naked.lean`, lines 497–500

```lean
/-- A naked singularity has no extension: a development that contains `S` has the same domain. -/
theorem inextendible (h : S.NakedSingularity us) (S' : Development) (hsub : S.D ⊆ S'.D)
    (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

### Theorem `Development.NakedSingularity.centre_time`

`ScalarCollapse/Naked.lean`, lines 503–505

```lean
/-- The centre ends after finite proper time, which is `2 ∫ (-∂_u r)(x,x) dx`. -/
theorem centre_time (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, -S.nu x x ≤ T
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

### Theorem `Development.NakedSingularity.centre_time_const`

`ScalarCollapse/TrappedNaked.lean`, lines 110–114

```lean
/-- The proper time of the centre after the initial cone, `∫ Ω(x,x) dx`, is at most `2T` for every bound
`T` of the Bondi integrals `∫ γ du`. -/
theorem Development.NakedSingularity.centre_time_const {S : Development} (hN : S.NakedSingularity us) {T : ℝ}
    (hT : ∀ u v, 1 ≤ u → u < us → u < v → ∫ x in (1 : ℝ)..u, S.gamma x v ≤ T) {u : ℝ} (hu : 1 ≤ u) (hus : u < us) :
    ∫ x in (1 : ℝ)..u, Real.sqrt (S.Omega2 x x) ≤ 2 * T
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`, `Development.Omega2`.

### Theorem `Development.NakedSingularity.last_cone`

`ScalarCollapse/Naked.lean`, lines 508–510

```lean
/-- The last cone `u = us` reaches infinity: `r(u,v) ≥ r(1,v) - T` for all `u < us`. -/
theorem last_cone (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → S.r 1 v - T ≤ S.r u v
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`.

### Theorem `Development.NakedSingularity.cones_complete`

`ScalarCollapse/Naked.lean`, lines 513–515

```lean
/-- The outgoing radial null geodesics are complete. -/
theorem cones_complete (h : S.NakedSingularity us) {u v0 : ℝ} (h1 : 1 ≤ u) (h2 : u < us)
    (h3 : u < v0) (C : ℝ) : ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, S.Omega2 u y
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `Development`, `gStar`, `Development.gamma`, `Development.NakedSingularity`, `Development.Omega2`.

### Theorem `CauchyDev.NakedSingularity.not_complete`

`ScalarCollapse/CauchyNaked.lean`, lines 842–843

```lean
/-- A naked singularity is not complete. -/
theorem not_complete (h : S.NakedSingularity us) : ¬ S.Complete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`.

### Theorem `CauchyDev.NakedSingularity.inextendible`

`ScalarCollapse/CauchyNaked.lean`, lines 845–848

```lean
/-- A naked singularity has no extension: a development that contains `S` has the same domain. -/
theorem inextendible (h : S.NakedSingularity us) (S' : CauchyDev) (hsub : S.D ⊆ S'.D)
    (hr : ∀ u v, (u, v) ∈ S.D → S'.r u v = S.r u v)
    (hm : ∀ u v, (u, v) ∈ S.D → S'.m u v = S.m u v) : S'.D = S.D
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`.

### Theorem `CauchyDev.NakedSingularity.centre_time`

`ScalarCollapse/CauchyNaked.lean`, lines 851–853

```lean
/-- The centre ends after finite proper time, which is `2 ∫ (-∂_u r)(x,x) dx`. -/
theorem centre_time (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u, 0 ≤ u → u < us → ∫ x in (0 : ℝ)..u, -S.nu x x ≤ T
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`.

### Theorem `CauchyDev.NakedSingularity.centre_time_const`

`ScalarCollapse/CauchyNaked.lean`, lines 855–859

```lean
/-- The proper time of the centre after `Σ`, `∫ Ω(x,x) dx`, is at most `2B` for every bound `B` of the Bondi
integrals `∫ γ du`, `γ = -∂_u r/(1 - 2m/r)`. -/
theorem centre_time_const (h : S.NakedSingularity us) {B : ℝ}
    (hB : ∀ u v, 0 ≤ u → u < us → u < v → ∫ x in (0 : ℝ)..u, -S.nu x v / (1 - 2 * S.m x v / S.r x v) ≤ B)
    {u : ℝ} (hu : 0 ≤ u) (hus : u < us) : ∫ x in (0 : ℝ)..u, Real.sqrt (S.Om x x) ≤ 2 * B
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`.

### Theorem `CauchyDev.NakedSingularity.last_cone`

`ScalarCollapse/CauchyNaked.lean`, lines 862–864

```lean
/-- The last cone `u = us` reaches infinity: `r(u,v) ≥ r(0,v) - T` for all `0 ≤ u < us`. -/
theorem last_cone (h : S.NakedSingularity us) :
    ∃ T : ℝ, ∀ u v, 0 ≤ u → u < us → u < v → S.r 0 v - T ≤ S.r u v
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`.

### Theorem `CauchyDev.NakedSingularity.outgoing_complete`

`ScalarCollapse/CauchyNaked.lean`, lines 866–867

```lean
/-- The outgoing radial null geodesics are complete. -/
theorem outgoing_complete (h : S.NakedSingularity us) : S.OutgoingComplete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`, `CauchyDev.OutgoingComplete`.

### Theorem `DevOm.NakedSingularity.critical_data_consequences`

`ScalarCollapse/TrappedNaked.lean`, lines 85–99

```lean
/-- **What the critical solution looks like**, with trapped spheres allowed in all developments (the
hypotheses are those of `critical_data_naked_singularity`): the critical data have a maximal development
`M`, and it is a naked singularity; `M` is not complete; the centre ends after finite proper time, which is
`2 ∫ (-∂_u r)(x,x) dx`; the last cone `u = us` reaches infinity; all outgoing radial null geodesics are
complete. (That `M` cannot be extended to the end `(us, us)` of the centre is contained in `IsMaximalOf`
and in the domain of `DevOm.NakedSingularity`.) -/
theorem critical_data_consequences (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ) (h1 : ¬ HasCompleteDevelopment (d 1).ψ) :
    ∃ ts ∈ Icc (0 : ℝ) 1, IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧
      ∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ ∧ ∃ us, DevOm.NakedSingularity M us ∧ ¬ M.IngoingComplete ∧
        (∃ T : ℝ, ∀ u, 1 ≤ u → u < us → ∫ x in (1 : ℝ)..u, -M.nu x x ≤ T) ∧
        (∃ T : ℝ, ∀ u v, 1 ≤ u → u < us → u < v → M.r 1 v - T ≤ M.r u v) ∧
        (∀ u v0, 1 ≤ u → u < us → u < v0 → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ C < ∫ y in v0..v, M.Om2 u y)
```

Definitions printed above that this theorem also uses: `Data`, `ContC1At`, `Q`, `C1On`, `DevOm`, `DevOm.HasData`, `DevOm.IngoingComplete`, `HasCompleteDevelopment`, `DevOm.IsMaximalOf`, `gStar`, `DevOm.mass`, `DevOm.NakedSingularity`.

## 7. Null infinity and black holes; critical solutions with Kehle–Unger's assumption for `t = 1`

Here null infinity is the set of the ends of the outgoing cones along which `r → ∞` (`ReachesInfinity`). The first two theorems say again that critical solutions are naked singularities; now the assumption for `t = 1` is the one of Kehle–Unger, a black hole region (they do not assume a uniform fall-off), and the conclusion contains the words "no black hole region" and "null infinity is incomplete". The theorem for Cauchy data has the two hypotheses of section 5. The other theorems relate these notions to completeness, to trapped spheres and to naked singularities. The last two theorems, for characteristic data, say the same about null infinity in the words of Christodoulou; there `affLen` is the affine length of an ingoing radial null geodesic that starts with the tangent `∂_u`, which is parallel along the outgoing cones.

**`DevOm.ContainsRegular`** (`ScalarCollapse/NullInfinity.lean`, lines 165–170)

```lean
/-- `M` contains every solution without trapped spheres that has the data `ψ`, that is, the set `𝒫` of
`solution.md`. The usual maximal globally hyperbolic development of smooth data has this property
(`solution.md`, section 1), and so has every maximal development in the sense of `IsMaximalOf`
(`IsMaximalOf.containsRegular`). -/
def ContainsRegular (M : DevOm) (ψ : ℝ → ℝ) : Prop :=
  ∀ S : Development, S.Normalised → (∀ v, 1 ≤ v → S.P 1 v = ψ v) → S.D ⊆ M.D
```

**`DevOm.ReachesInfinity`** (`ScalarCollapse/NullInfinity.lean`, lines 93–96)

```lean
/-- The outgoing cone `C_u` belongs to the development and reaches infinity, `r → ∞`. Null infinity `𝓘⁺`
consists of the endpoints `(u, ∞)` of these cones. -/
def ReachesInfinity (M : DevOm) (u : ℝ) : Prop :=
  1 ≤ u ∧ (∀ v, u ≤ v → (u, v) ∈ M.D) ∧ Tendsto (fun v => M.r u v) atTop atTop
```

**`DevOm.HasBlackHole`** (`ScalarCollapse/NullInfinity.lean`, lines 98–102)

```lean
/-- The development contains a black hole region, `𝓜 ∖ J⁻(𝓘⁺) ≠ ∅`: it contains a point `(u0, v0)` such that
no cone `C_u` with `u ≥ u0` reaches infinity. This is the usual notion only for a maximal development; a part of
Minkowski space can have this property (`NullInfinityCheck.cut_flat_black_hole`). It is enough that `M` contains
all solutions without trapped spheres (`ContainsRegular`; see `DevOm.hasBlackHole_indep`). -/
def HasBlackHole (M : DevOm) : Prop := ∃ u0 v0, (u0, v0) ∈ M.D ∧ ∀ u, u0 ≤ u → ¬ M.ReachesInfinity u
```

**`DevOm.NullInfinityComplete`** (`ScalarCollapse/NullInfinity.lean`, lines 104–111)

```lean
/-- Null infinity is complete to the future: for every `T` there is a cone `C_u` that reaches infinity
such that `∫ γ du > T` along the ingoing rays `v = const`, `v` large, between the initial cone and `C_u`.
Here `γ = Ω²/(4 ∂_v r)`; `2 γ du` is the differential of the Bondi time at infinity. (If any cone reaches
infinity, then the initial cone does.) For complete solutions with normalised, asymptotically flat data and for
naked singularities this agrees with Christodoulou's condition, see `christodoulou_of_complete` and
`NakedSingularity.not_christodoulou`. -/
def NullInfinityComplete (M : DevOm) : Prop := ∀ T : ℝ, ∃ u v0, u < v0 ∧ M.ReachesInfinity u ∧
  ∀ v, v0 ≤ v → T < ∫ x in (1 : ℝ)..u, M.Om2 x v / (4 * M.lam x v)
```

### Theorem `interpolating_family_naked_singularity`

`ScalarCollapse/NullInfinity.lean`, lines 238–258

```lean
/-- **Theorem B with Kehle–Unger's assumptions for the two ends of the family, characteristic data.** Let `d t`, `t ∈ [0,1]`, be a
family of data as in `critical_data_naked_singularity`: they depend continuously on `t` in `C¹` on compact sets
and have a uniform fall-off of an order `ω > 1/2`. Suppose that the data for `t = 0` have a complete
development, and that the maximal development of the data for `t = 1` contains a black hole region. Let `ts` be
the critical parameter, the least upper bound of all parameters with a complete development. Then `0 < ts < 1`,
and the maximal development of the critical data is not complete, contains no black hole region, has an
incomplete null infinity, and is a naked singularity in the sense of `DevOm.NakedSingularity`.

Trapped spheres are allowed in all developments. "The maximal development of the data" may be any development
`M` of these data that contains all solutions without trapped spheres (`DevOm.ContainsRegular`). For the
critical data there is even a development that contains every other one (`DevOm.IsMaximalOf`). -/
theorem interpolating_family_naked_singularity (d : ℝ → Data) (hc : ∀ t0 ∈ Icc (0 : ℝ) 1, ContC1At d t0)
    {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |(d t).ψ v| ≤ I ∧
      (1 + (v - 1) / 2) ^ (ω + 1) * |(d t).dψ v| ≤ I)
    (h0 : HasCompleteDevelopment (d 0).ψ)
    (h1 : ∃ M : DevOm, DevOm.HasData M (d 1).ψ ∧ M.ContainsRegular (d 1).ψ ∧ M.HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ HasCompleteDevelopment (d t).ψ} ts ∧
      (∃ M : DevOm, DevOm.IsMaximalOf M (d ts).ψ) ∧
      ∀ M : DevOm, DevOm.HasData M (d ts).ψ → M.ContainsRegular (d ts).ψ →
        ¬ M.IngoingComplete ∧ ¬ M.HasBlackHole ∧ ¬ M.NullInfinityComplete ∧ ∃ us, DevOm.NakedSingularity M us
```

Definitions printed above that this theorem also uses: `Data`, `ContC1At`, `Q`, `C1On`, `DevOm`, `DevOm.HasData`, `DevOm.IngoingComplete`, `HasCompleteDevelopment`, `Development`, `Development.Normalised`, `DevOm.IsMaximalOf`, `gStar`, `DevOm.mass`, `DevOm.NakedSingularity`.

**`CauchyDev.ReachesInfinity`** (`ScalarCollapse/NullInfinity.lean`, lines 282–285)

```lean
/-- The outgoing cone `C_u` (its part in `E`) belongs to the development and reaches infinity, `r → ∞`. Null
infinity `𝓘⁺` consists of the endpoints `(u, ∞)` of these cones. -/
def ReachesInfinity (S : CauchyDev) (u : ℝ) : Prop :=
  (∀ v, (u, v) ∈ E → (u, v) ∈ S.D) ∧ Tendsto (fun v => S.r u v) atTop atTop
```

**`CauchyDev.HasBlackHole`** (`ScalarCollapse/NullInfinity.lean`, lines 287–290)

```lean
/-- The development contains a black hole region, `𝓜 ∖ J⁻(𝓘⁺) ≠ ∅`: it contains a point `(u0, v0)` such that
no cone `C_u` with `u ≥ u0` reaches infinity. This is the usual notion only for a maximal development; a part of
Minkowski space can have this property (`NullInfinityCheck.cut_flat_black_hole`). -/
def HasBlackHole (S : CauchyDev) : Prop := ∃ u0 v0, (u0, v0) ∈ S.D ∧ ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u
```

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

### Theorem `CauchyDev.interpolating_family_naked_singularity`

`ScalarCollapse/NullInfinity.lean`, lines 564–578

```lean
/-- **Theorem B with Kehle–Unger's assumptions for the two ends of the family, Cauchy data on `ℝ³`.** Let `S t`, `t ∈ [0,1]`, be a
family of developments as in `CauchyDev.critical_naked_singularity`: the data are asymptotically flat of an order
`ω > 1/2` with constants that do not depend on `t` (`AsympFlatWith`), and `Maximal` and `ContDepAt` hold (these two
are proved on paper only). Suppose that `S 0` is complete and that `S 1` contains a black hole region. Let `ts`
be the critical parameter, the supremum of all parameters with a complete development. Then `0 < ts < 1`, and
the critical solution `S ts` is not complete, contains no black hole region, has an incomplete null infinity,
and is a naked singularity in the sense of `CauchyDev.NakedSingularity`. -/
theorem interpolating_family_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal)
    (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hK : 1 ≤ K) (hs0 : 1 ≤ s0)
    (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).AsympFlatWith ω K s0)
    (h0 : (S 0).Complete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).Complete} ts ∧
      ¬ (S ts).Complete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧ ∃ us, (S ts).NakedSingularity us
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.al_v`, `CauchyDev.da`, `CauchyDev.Maximal`, `CauchyDev.m`, `CauchyDev.ContDepAt`, `CauchyDev.al`, `CauchyDev.be`, `CauchyDev.AsympFlatWith`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`, `gStar`, `CauchyDev.NakedSingularity`.

### Theorem `DevOm.complete_null_infinity`

`ScalarCollapse/NullInfinity.lean`, lines 115–122

```lean
/-- **Null infinity of a complete solution.** Let `M` be a development in which the ingoing radial null
geodesics are complete, with data that are normalised by `∂_v r = 1/2` on the initial cone and asymptotically
flat of some order `ω > 1/2` (trapped spheres are not excluded by assumption). Then every outgoing cone reaches
infinity, there is no black hole region, and null infinity is complete. -/
theorem complete_null_infinity (M : DevOm) (hc : M.IngoingComplete) (hn : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2) {ω : ℝ} (hω : 1 / 2 < ω)
    (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I) :
    (∀ u, 1 ≤ u → M.ReachesInfinity u) ∧ ¬ M.HasBlackHole ∧ M.NullInfinityComplete
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `DevOm.IngoingComplete`, `DevOm.ReachesInfinity`, `DevOm.HasBlackHole`, `DevOm.NullInfinityComplete`.

### Theorem `CauchyDev.complete_null_infinity`

`ScalarCollapse/NullInfinity.lean`, lines 358–362

```lean
/-- **Null infinity of a complete solution, for Cauchy data.** Under the hypotheses of
`CauchyDev.complete_scatters` every outgoing cone reaches infinity (also those with `u < 0`, which start on
`Σ`), there is no black hole region, and null infinity is complete. -/
theorem complete_null_infinity (S : CauchyDev) (hc : S.Complete) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω) :
    (∀ u, S.ReachesInfinity u) ∧ ¬ S.HasBlackHole ∧ S.NullInfinityComplete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`, `CauchyDev.al`, `CauchyDev.be`, `CauchyDev.AsympFlat`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`, `CauchyDev.m`, `CauchyDev.NullInfinityComplete`.

### Theorem `DevOm.black_hole_not_complete`

`ScalarCollapse/NullInfinity.lean`, lines 175–182

```lean
/-- **Data that form a black hole have no complete development.** Let `M` be the maximal development of
asymptotically flat data `d` (only `ContainsRegular` is used). If `M` contains a black hole region, then no
development of these data is complete, not even in the sense that the ingoing radial null geodesics are
complete. -/
theorem black_hole_not_complete (d : Data) {ω I : ℝ} (hω : 1 / 2 < ω)
    (hA : ∀ v, 1 ≤ v → (1 + (v - 1) / 2) ^ ω * |d.ψ v| ≤ I ∧ (1 + (v - 1) / 2) ^ (ω + 1) * |d.dψ v| ≤ I)
    {M : DevOm} (hM : DevOm.HasData M d.ψ) (hR : M.ContainsRegular d.ψ) (hB : M.HasBlackHole) :
    ¬ HasCompleteDevelopment d.ψ
```

Definitions printed above that this theorem also uses: `Data`, `Q`, `C1On`, `DevOm`, `DevOm.HasData`, `Development`, `Development.Normalised`, `DevOm.ContainsRegular`, `DevOm.ReachesInfinity`, `DevOm.HasBlackHole`, `DevOm.IngoingComplete`, `HasCompleteDevelopment`.

### Theorem `CauchyDev.black_hole_not_complete`

`ScalarCollapse/NullInfinity.lean`, lines 493–496

```lean
/-- **A development of asymptotically flat Cauchy data that contains a black hole region is not complete**,
not even in the sense that the radial null geodesics are complete. -/
theorem black_hole_not_complete (S : CauchyDev) {ω : ℝ} (hω : 1 / 2 < ω) (hA : S.AsympFlat ω)
    (hB : S.HasBlackHole) : ¬ S.Complete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.al`, `CauchyDev.be`, `CauchyDev.AsympFlat`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`.

### Theorem `DevOm.hasBlackHole_of_trapped`

`ScalarCollapse/NullInfinity.lean`, lines 192–196

```lean
/-- A trapped or marginally trapped sphere `(u0, v0)` belongs to the black hole region: no cone `C_u` with
`u ≥ u0` reaches infinity (Kehle–Unger, arXiv:2402.10190, "Fact 1" in the section on the location of the event
horizon). So the assumption of `black_hole_not_complete` holds if a trapped surface forms. -/
theorem hasBlackHole_of_trapped {u0 v0 : ℝ} (h : (u0, v0) ∈ M.D) (hl : M.lam u0 v0 ≤ 0) :
    M.HasBlackHole ∧ ∀ u, u0 ≤ u → ¬ M.ReachesInfinity u
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `DevOm.ReachesInfinity`, `DevOm.HasBlackHole`.

### Theorem `CauchyDev.hasBlackHole_of_trapped`

`ScalarCollapse/NullInfinity.lean`, lines 498–502

```lean
/-- A trapped or marginally trapped sphere `(u0, v0)` belongs to the black hole region: no cone `C_u` with
`u ≥ u0` reaches infinity (Kehle–Unger, arXiv:2402.10190, "Fact 1" in the section on the location of the event
horizon). -/
theorem hasBlackHole_of_trapped (S : CauchyDev) {u0 v0 : ℝ} (h : (u0, v0) ∈ S.D) (hl : S.lam u0 v0 ≤ 0) :
    S.HasBlackHole ∧ ∀ u, u0 ≤ u → ¬ S.ReachesInfinity u
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`.

### Theorem `DevOm.NakedSingularity.no_black_hole`

`ScalarCollapse/NullInfinity.lean`, lines 219–220

```lean
/-- A naked singularity has no black hole region. -/
theorem no_black_hole (h : DevOm.NakedSingularity M us) : ¬ M.HasBlackHole
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `gStar`, `DevOm.mass`, `DevOm.NakedSingularity`, `DevOm.ReachesInfinity`, `DevOm.HasBlackHole`.

### Theorem `DevOm.NakedSingularity.null_infinity_incomplete`

`ScalarCollapse/NullInfinity.lean`, lines 225–226

```lean
/-- Null infinity of a naked singularity is incomplete. -/
theorem null_infinity_incomplete (h : DevOm.NakedSingularity M us) : ¬ M.NullInfinityComplete
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `gStar`, `DevOm.mass`, `DevOm.NakedSingularity`, `DevOm.ReachesInfinity`, `DevOm.NullInfinityComplete`.

### Theorem `CauchyDev.NakedSingularity.no_black_hole`

`ScalarCollapse/NullInfinity.lean`, lines 547–548

```lean
/-- A naked singularity has no black hole region. -/
theorem no_black_hole (h : S.NakedSingularity us) : ¬ S.HasBlackHole
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`.

### Theorem `CauchyDev.NakedSingularity.null_infinity_incomplete`

`ScalarCollapse/NullInfinity.lean`, lines 553–554

```lean
/-- Null infinity of a naked singularity is incomplete. -/
theorem null_infinity_incomplete (h : S.NakedSingularity us) : ¬ S.NullInfinityComplete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`, `CauchyDev.ReachesInfinity`, `CauchyDev.NullInfinityComplete`.

**`DevOm.affLen`** (`ScalarCollapse/NullInfinityAgree.lean`, lines 197–199)

```lean
/-- The affine length, between the cones `C_{u1}` and `C_u`, of the ingoing radial null geodesic on the ray
`v = const` that starts with the tangent `∂_u` on `C_{u1}`. -/
def affLen (M : DevOm) (u1 u v : ℝ) : ℝ := ∫ x in u1..u, M.Om2 x v / M.Om2 u1 v
```

**`DevOm.ChristodoulouComplete`** (`ScalarCollapse/NullInfinityAgree.lean`, lines 201–205)

```lean
/-- Christodoulou's condition for a complete null infinity: for every cone `C_{u1}` that reaches infinity, the
affine length (`affLen`) of the part of the ray `v = const` that begins on `C_{u1}` and lies in the past of null
infinity tends to infinity as `v → ∞`. (If no cone reaches infinity, the condition holds trivially.) -/
def ChristodoulouComplete (M : DevOm) : Prop := ∀ u1, M.ReachesInfinity u1 → ∀ L : ℝ, ∃ v0, ∀ v, v0 ≤ v →
  ∃ u, u1 ≤ u ∧ u < v ∧ (u, v) ∈ M.D ∧ (∃ w, u ≤ w ∧ M.ReachesInfinity w) ∧ L < M.affLen u1 u v
```

### Theorem `DevOm.christodoulou_of_complete`

`ScalarCollapse/NullInfinityAgree.lean`, lines 408–413

```lean
/-- **Null infinity of a complete solution is complete in the sense of Christodoulou.** Hypotheses as in
`complete_null_infinity`. So `NullInfinityComplete` agrees with Christodoulou's condition for these solutions. -/
theorem christodoulou_of_complete (M : DevOm) (hc : M.IngoingComplete) (hn : ∀ v, 1 ≤ v → M.lam 1 v = 1 / 2) {ω : ℝ}
    (hω : 1 / 2 < ω) (hA : ∃ I : ℝ, ∀ v, 1 ≤ v →
      (1 + M.r 1 v) ^ ω * |M.P 1 v| ≤ I ∧ (1 + M.r 1 v) ^ (ω + 1) * |M.P_v 1 v| ≤ I) :
    M.NullInfinityComplete ∧ M.ChristodoulouComplete
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `DevOm.IngoingComplete`, `DevOm.ReachesInfinity`, `DevOm.NullInfinityComplete`.

### Theorem `DevOm.NakedSingularity.not_christodoulou`

`ScalarCollapse/NullInfinityAgree.lean`, lines 418–423

```lean
/-- **Null infinity of a naked singularity is incomplete in the sense of Christodoulou.** So `NullInfinityComplete`
agrees with that condition for these solutions. The condition fails for every cone `C_{u1}`: the affine lengths of
all ingoing radial null geodesics that start with the tangent `∂_u` on `C_{u1}`, at `v ≥ u1 + 1`, have a common bound. -/
theorem NakedSingularity.not_christodoulou {us : ℝ} (h : DevOm.NakedSingularity M us) :
    ¬ M.NullInfinityComplete ∧ ¬ M.ChristodoulouComplete ∧
      ∀ u1, 1 ≤ u1 → u1 < us → ∃ L : ℝ, ∀ u v, u1 ≤ u → u < v → u1 + 1 ≤ v → (u, v) ∈ M.D → M.affLen u1 u v ≤ L
```

Definitions printed above that this theorem also uses: `Q`, `C1On`, `DevOm`, `gStar`, `DevOm.mass`, `DevOm.NakedSingularity`, `DevOm.ReachesInfinity`, `DevOm.NullInfinityComplete`, `DevOm.affLen`, `DevOm.ChristodoulouComplete`.

## 8. The problem as posed: Cauchy data on ℝ³ with the usual fall-off

The first two are the theorems `CauchyDev.complete_scatters` (section 4) and `CauchyDev.interpolating_family_naked_singularity` (section 7) with the usual fall-off conditions in the place of the condition on the data there. (The first one leaves out that `T` is normalised and that its data are asymptotically flat.) The third one says that for such data completeness of the radial null geodesics is equivalent to completeness of all future directed causal geodesics. The last two are the first two with this notion of completeness, which is the one of the problem. `PROBLEM.md` explains the last two.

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

### Theorem `CauchyDev.no_blow_up_at_infinity`

`ScalarCollapse/CauchyFallOff.lean`, lines 278–291

```lean
/-- **Alternative (b) cannot occur, for solutions whose radial null geodesics are complete.** Let `S` be a future development of
spherically symmetric Cauchy data on `ℝ³` with a regular centre, asymptotically flat of some order `ω > 1/2` in the usual sense
(`FallOff`), in which all radial null geodesics are complete to the future. (This holds if the spacetime is future causally
geodesically complete; see `alternative_b_excluded` in `CauchyGeodesicComplete.lean`.) Then the development is the whole
region between `Σ` and the centre, without trapped spheres. Its part `{u ≥ 0}`, the future of the outgoing cone from the
centre of `Σ`, is a `C¹` solution `T` in the coordinates of Luk–Oh.
`T` does not blow up at infinity (Luk–Oh, Definition 3.12), and it scatters globally in BV (their Definition 2.4 (2), (3) with
`R = ∞`). Moreover `1 - 2m/r ≥ gStar > 0` there. -/
theorem no_blow_up_at_infinity (S : CauchyDev) (hc : S.Complete) {ω K s0 : ℝ} (hω : 1 / 2 < ω)
    (hA : S.FallOff ω K s0) :
    (∀ u v, (u, v) ∈ E → (u, v) ∈ S.D ∧ 0 < S.lam u v) ∧
    (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
    ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
      ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`, `Q`, `C1`, `C1Solution`, `CauchyDev.m`, `CauchyDev.IsPart`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`, `gStar`.

### Theorem `CauchyDev.critical_solution_naked_singularity`

`ScalarCollapse/CauchyFallOff.lean`, lines 298–313

```lean
/-- **Critical solutions are naked singularities; completeness of the radial null geodesics.** Let `S t`, `t ∈ [0,1]`, be a family of
developments of spherically symmetric Cauchy data on `ℝ³` with a regular centre. The data are asymptotically flat of an order
`ω > 1/2` in the usual sense, with constants that do not depend on `t` (`FallOff`). The developments have two properties of
the maximal developments of a continuous family of data, which are proved on paper only: two extension principles (`Maximal`)
and continuous dependence on compact sets (`ContDepAt`). Suppose that `S 0` is complete and that `S 1` contains a black hole
region. Let `ts` be the critical parameter, the supremum of all `t` for which `S t` is complete. Then `0 < ts < 1`, and the
critical solution `S ts` is not complete, contains no black hole region, has an incomplete null infinity, and is a naked
singularity in the sense of `CauchyDev.NakedSingularity`. ("Complete" means `Complete`. The same theorem with future causal
geodesic completeness is `critical_solution_alternative_a` in `CauchyGeodesicComplete.lean`.) -/
theorem critical_solution_naked_singularity (S : ℝ → CauchyDev)
    (hmax : ∀ t ∈ Icc (0 : ℝ) 1, (S t).Maximal) (hdep : ∀ t ∈ Icc (0 : ℝ) 1, ContDepAt S t)
    {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : ∀ t ∈ Icc (0 : ℝ) 1, (S t).FallOff ω K s0)
    (h0 : (S 0).Complete) (h1 : (S 1).HasBlackHole) :
    ∃ ts, 0 < ts ∧ ts < 1 ∧ IsLUB {t | t ∈ Icc (0 : ℝ) 1 ∧ (S t).Complete} ts ∧
      ¬ (S ts).Complete ∧ ¬ (S ts).HasBlackHole ∧ ¬ (S ts).NullInfinityComplete ∧
      ∃ us, (S ts).NakedSingularity us
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.al_v`, `CauchyDev.da`, `CauchyDev.Maximal`, `CauchyDev.m`, `CauchyDev.ContDepAt`, `CauchyDev.FallOff`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`, `CauchyDev.NullInfinityComplete`, `gStar`, `CauchyDev.NakedSingularity`.

**`glue`** (`ScalarCollapse/CauchyGeodesic.lean`, lines 18–22)

```lean
/-- A function on a plane through the centre. Its points have coordinates `(p, q)`. If `p ≤ q`, this
is the point `(u, v) = (p, q)` on one side of the centre; if `q < p`, it is the point
`(u, v) = (q, p)` on the opposite side. `glue F G` is `F u v` on the first side and `G u v` on the
other side. -/
def glue (F G : ℝ → ℝ → ℝ) (p q : ℝ) : ℝ := if p ≤ q then F p q else G q p
```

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

### Theorem `CauchyDev.causallyComplete_iff`

`ScalarCollapse/CauchyGeodesicComplete.lean`, lines 331–334

```lean
/-- For asymptotically flat data of an order `ω > 1/2`, future causal geodesic completeness is the same as completeness of the
radial null geodesics. (From left to right no asymptotic flatness is needed: `CausallyComplete.complete`.) -/
theorem causallyComplete_iff {S : CauchyDev} {ω K s0 : ℝ} (hω : 1 / 2 < ω) (hA : S.FallOff ω K s0) :
    S.CausallyComplete ↔ S.Complete
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.FallOff`, `CauchyDev.OutgoingComplete`, `CauchyDev.IngoingComplete`, `CauchyDev.Complete`.

### Theorem `CauchyDev.alternative_b_excluded`

`ScalarCollapse/CauchyGeodesicComplete.lean`, lines 338–349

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

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `glue`, `CauchyDev.CausalGeodesic`, `CauchyDev.CausallyComplete`, `CauchyDev.FallOff`, `Q`, `C1`, `C1Solution`, `CauchyDev.m`, `CauchyDev.IsPart`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`, `gStar`.

### Theorem `CauchyDev.critical_solution_alternative_a`

`ScalarCollapse/CauchyGeodesicComplete.lean`, lines 352–367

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

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.al_v`, `CauchyDev.da`, `CauchyDev.Maximal`, `CauchyDev.m`, `CauchyDev.ContDepAt`, `CauchyDev.FallOff`, `glue`, `CauchyDev.CausalGeodesic`, `CauchyDev.CausallyComplete`, `CauchyDev.ReachesInfinity`, `CauchyDev.HasBlackHole`, `CauchyDev.NullInfinityComplete`, `gStar`, `CauchyDev.NakedSingularity`.

## 9. Einstein's equations

The theorems above are about functions `r`, `Ω²`, `φ` of two null coordinates `u`, `v` that satisfy a reduced system of equations. This section connects them with Einstein's equations for the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` and a massless scalar field. A point is `x = (u, v, θ, χ)`, with the components `x 0`, `x 1`, `x 2`, `x 3`. The Christoffel symbols, the Ricci tensor, the energy-momentum tensor, the wave operator and the Riemann tensor are defined by their usual formulas in these coordinates, from the matrix of the metric and Mathlib's `deriv`. In the definitions `g` is the metric, a matrix that depends on the point, and `ψ` is the scalar field, a function of the point; in the theorems `R`, `O`, `Φ` stand for `r`, `Ω²`, `φ` as functions of `(u, v)`, `U` is an open set and `D` the domain of the development. (In the files these letters are declared once, by the command `variable`.) `![u, v, θ, χ]` is the point with these components, and `!![…]` is a matrix, given by its rows. The first theorem: at a point off the centre and off the axis `sin θ = 0` of the coordinates, Einstein's equations are equivalent to the reduced system together with the equation for `∂_u ∂_v log Ω`. The second and the third theorem are the two directions for the developments of Cauchy data; there the equation for `∂_u ∂_v log Ω` follows from the others. The fourth and the fifth: off the centre the curves of `CauchyDev.CausalGeodesic` are the future directed causal geodesics of this metric, up to rotations. The sixth is `CauchyDev.alternative_b_excluded` (section 8) for functions that satisfy Einstein's equations, and the seventh is `CauchyCheck.plain_statement` (section 4) with Einstein's equations in the place of the reduced system and with `Ω²` of class `C²`. The last three are about the curvature. The first of them is formula (6.3) of the text. If `Ω²` is `C²` off `Σ` and off the centre, the Kretschmann scalar is at least `4 (2m/r³)²` at the points off `Σ`, off the centre and off the axis, and so in type (N) it is unbounded near the end of the centre. The coordinates do not cover the centre and the axis; that the solution is a smooth spacetime there, too, is not in Lean.

**`Einstein.pd`** (`ScalarCollapse/Einstein.lean`, lines 19–21)

```lean
/-- The partial derivative `∂F/∂x_i` of a function of the coordinates `x = (x 0, x 1, x 2, x 3)`. -/
def pd (i : Fin 4) (F : (Fin 4 → ℝ) → ℝ) (x : Fin 4 → ℝ) : ℝ :=
  deriv (fun t => F (Function.update x i t)) (x i)
```

**`Einstein.christoffel`** (`ScalarCollapse/Einstein.lean`, lines 33–36)

```lean
/-- The Christoffel symbol `Γ^a_{bc} = ½ g^{ad} (∂_b g_{dc} + ∂_c g_{db} - ∂_d g_{bc})`. -/
def christoffel (a b c : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  1 / 2 * ∑ d, (g x)⁻¹ a d *
    (pd b (fun y => g y d c) x + pd c (fun y => g y d b) x - pd d (fun y => g y b c) x)
```

**`Einstein.ricci`** (`ScalarCollapse/Einstein.lean`, lines 38–41)

```lean
/-- The Ricci tensor `R_{bc} = ∂_a Γ^a_{bc} - ∂_c Γ^a_{ba} + Γ^a_{ad} Γ^d_{bc} - Γ^a_{cd} Γ^d_{ba}`. -/
def ricci (b c : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, (pd a (christoffel g a b c) x - pd c (christoffel g a b a) x +
    ∑ d, (christoffel g a a d x * christoffel g d b c x - christoffel g a c d x * christoffel g d b a x))
```

**`Einstein.scalarCurvature`** (`ScalarCollapse/Einstein.lean`, lines 43–44)

```lean
/-- The scalar curvature `g^{ab} R_{ab}`. -/
def scalarCurvature (x : Fin 4 → ℝ) : ℝ := ∑ a, ∑ b, (g x)⁻¹ a b * ricci g a b x
```

**`Einstein.stress`** (`ScalarCollapse/Einstein.lean`, lines 46–48)

```lean
/-- The energy-momentum tensor of a massless scalar field, `T_{ab} = ∂_a ψ ∂_b ψ - ½ g_{ab} g^{cd} ∂_c ψ ∂_d ψ`. -/
def stress (a b : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  pd a ψ x * pd b ψ x - 1 / 2 * g x a b * ∑ c, ∑ d, (g x)⁻¹ c d * pd c ψ x * pd d ψ x
```

**`Einstein.box`** (`ScalarCollapse/Einstein.lean`, lines 50–52)

```lean
/-- The wave operator `□ψ = g^{ab} (∂_a ∂_b ψ - Γ^c_{ab} ∂_c ψ)`. -/
def box (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, ∑ b, (g x)⁻¹ a b * (pd a (pd b ψ) x - ∑ c, christoffel g c a b x * pd c ψ x)
```

**`Einstein.EinsteinScalar`** (`ScalarCollapse/Einstein.lean`, lines 54–56)

```lean
/-- Einstein's equations with a massless scalar field at the point `x`: `R_{ab} - ½ R g_{ab} = 2 T_{ab}` and `□ψ = 0`. -/
def EinsteinScalar (x : Fin 4 → ℝ) : Prop :=
  (∀ a b, ricci g a b x - 1 / 2 * scalarCurvature g x * g x a b = 2 * stress g ψ a b x) ∧ box g ψ x = 0
```

**`Einstein.metric`** (`ScalarCollapse/Einstein.lean`, lines 23–29)

```lean
/-- The metric `-Ω² du dv + r² (dθ² + sin² θ dχ²)` in the coordinates `x = (u, v, θ, χ)`. Here `R` is `r` and `O` is
`Ω²`, as functions of `(u, v)`. -/
def metric (R O : ℝ × ℝ → ℝ) (x : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, -O (x 0, x 1) / 2, 0, 0;
     -O (x 0, x 1) / 2, 0, 0, 0;
     0, 0, R (x 0, x 1) ^ 2, 0;
     0, 0, 0, R (x 0, x 1) ^ 2 * Real.sin (x 2) ^ 2]
```

### Theorem `Einstein.einsteinScalar_iff`

`ScalarCollapse/EinsteinEq.lean`, lines 95–107

```lean
/-- **Einstein's equations with a massless scalar field for the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` are
equivalent to the reduced system.** `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field; off the centre (`r > 0`)
and off the axis of the coordinates (`sin θ ≠ 0`). The first four equations on the right are the equations in the
definition of `CauchyDev`. -/
theorem einsteinScalar_iff (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p) {u v θ χ : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ] ↔
      R (u, v) * pu (pv R) (u, v) + pv R (u, v) * pu R (u, v) = -O (u, v) / 4 ∧
      pu (pu R) (u, v) * O (u, v) - pu R (u, v) * pu O (u, v) = -(R (u, v) * pu Φ (u, v) ^ 2 * O (u, v)) ∧
      pv (pv R) (u, v) * O (u, v) - pv R (u, v) * pv O (u, v) = -(R (u, v) * pv Φ (u, v) ^ 2 * O (u, v)) ∧
      R (u, v) * pu (pv Φ) (u, v) + pv R (u, v) * pu Φ (u, v) + pu R (u, v) * pv Φ (u, v) = 0 ∧
      R (u, v) * pu (pv fun q => Real.log (O q) / 2) (u, v) + pu (pv R) (u, v) +
        R (u, v) * pu Φ (u, v) * pv Φ (u, v) = 0
```

Definitions printed above that this theorem also uses: `CauchyCheck.pu`, `CauchyCheck.pv`.

### Theorem `CauchyDev.of_einstein`

`ScalarCollapse/CauchyEinstein.lean`, lines 142–162

```lean
/-- **A smooth development of Einstein's equations with a massless scalar field is a term of `CauchyDev`.**
The metric is `-Ω² du dv + r² (dθ² + sin²θ dχ²)`; `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field. Einstein's
equations are assumed at the points of `D` off `Σ`, off the centre and off the axis of the coordinates. The last part of the
conclusion says that the first derivatives in `S` are the partial derivatives of `R`, `Φ`, `O`, on all of `D`; so the data of
`S` on `Σ` are those of the given functions. -/
theorem _root_.ScalarCollapse.CauchyDev.of_einstein (hU : IsOpen U) (hDU : D ⊆ U)
    -- the shape of the domain
    (hDE : D ⊆ E) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    -- the functions
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    ∃ S : CauchyDev, S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧
      (∀ u v, S.Om u v = O (u, v)) ∧
      ∀ p ∈ D, (S.nu p.1 p.2 = pu R p ∧ S.lam p.1 p.2 = pv R p) ∧ (S.φu p.1 p.2 = pu Φ p ∧ S.φv p.1 p.2 = pv Φ p) ∧
        (S.Omu p.1 p.2 = pu O p ∧ S.Omv p.1 p.2 = pv O p)
```

Definitions printed above that this theorem also uses: `E`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.ricci`, `Einstein.scalarCurvature`, `Einstein.stress`, `Einstein.box`, `Einstein.EinsteinScalar`, `Einstein.metric`, `C1E`, `CauchyDev`, `CauchyCheck.pu`, `CauchyCheck.pv`.

**`CauchyDev.innerD`** (`ScalarCollapse/CauchyEinsteinConv.lean`, lines 87–88)

```lean
/-- the points of the domain off `Σ` and off the centre -/
def _root_.ScalarCollapse.CauchyDev.innerD (S : CauchyDev) : Set (ℝ × ℝ) := {p | p ∈ S.D ∧ 0 < p.1 + p.2 ∧ p.1 < p.2}
```

**`CauchyDev.metric4`** (`ScalarCollapse/CauchyEinsteinConv.lean`, lines 146–148)

```lean
/-- The four-dimensional metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` of a development, in the coordinates `(u, v, θ, χ)`. -/
def _root_.ScalarCollapse.CauchyDev.metric4 (S : CauchyDev) : (Fin 4 → ℝ) → Matrix (Fin 4) (Fin 4) ℝ :=
  metric (fun p => S.r p.1 p.2) (fun p => S.Om p.1 p.2)
```

### Theorem `CauchyDev.einsteinScalar`

`ScalarCollapse/CauchyEinsteinConv.lean`, lines 150–155

```lean
/-- **The converse of `CauchyDev.of_einstein`.** A development whose function `Ω²` is `C²` (for `r` and `φ` this is part of the
definition) satisfies Einstein's equations with a massless scalar field for the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)`, at all points off `Σ`, off the centre and off the axis of the coordinates. -/
theorem _root_.ScalarCollapse.CauchyDev.einsteinScalar (S : CauchyDev) (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD)
    {u v θ χ : ℝ} (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    EinsteinScalar S.metric4 (fun y => S.φ (y 0) (y 1)) ![u, v, θ, χ]
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.ricci`, `Einstein.scalarCurvature`, `Einstein.stress`, `Einstein.box`, `Einstein.EinsteinScalar`, `Einstein.metric`.

**`Einstein.Geodesic`** (`ScalarCollapse/Einstein.lean`, lines 58–62)

```lean
/-- `x` is a geodesic of the metric `g` with the affine parameter `s ∈ (b, a)`, and `x'` is its tangent vector:
`x''^i + Γ^i_{jk} x'^j x'^k = 0`. -/
def Geodesic (b a : ℝ) (x x' : ℝ → Fin 4 → ℝ) : Prop := ∀ s ∈ Ioo b a, ∀ i,
  HasDerivAt (fun t => x t i) (x' s i) s ∧
    HasDerivAt (fun t => x' t i) (-∑ j, ∑ k, christoffel g i j k (x s) * x' s j * x' s k) s
```

### Theorem `CauchyDev.causalGeodesic_of_geodesic`

`ScalarCollapse/CauchyEinsteinGeo.lean`, lines 84–93

```lean
/-- **Geodesics of the four-dimensional metric are `CausalGeodesic`s**: a future directed causal geodesic of the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)` that runs in the domain, off the centre and off the axis of the coordinates. `J2` is the
square of its angular momentum. -/
theorem _root_.ScalarCollapse.CauchyDev.causalGeodesic_of_geodesic (S : CauchyDev) {b a : ℝ} (hba : b < a) {x x' : ℝ → Fin 4 → ℝ}
    (hx : Geodesic S.metric4 b a x x')
    (hD : ∀ s ∈ Ioo b a, (x s 0, x s 1) ∈ S.D ∧ x s 0 < x s 1 ∧ Real.sin (x s 2) ≠ 0)
    (hcau : ∀ s ∈ Ioo b a, ∑ i, ∑ j, S.metric4 (x s) i j * x' s i * x' s j ≤ 0)
    (hfut : ∀ s ∈ Ioo b a, 0 ≤ x' s 0 ∧ 0 ≤ x' s 1 ∧ 0 < x' s 0 + x' s 1) :
    ∃ J2 : ℝ, S.CausalGeodesic b a (fun s => x s 0) (fun s => x s 1) (fun s => x' s 0) (fun s => x' s 1) J2 ∧
      ∀ s ∈ Ioo b a, J2 = S.r (x s 0) (x s 1) ^ 4 * (x' s 2 ^ 2 + Real.sin (x s 2) ^ 2 * x' s 3 ^ 2)
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.metric`, `CauchyDev.metric4`, `glue`, `CauchyDev.CausalGeodesic`.

### Theorem `CauchyDev.geodesic_of_causalGeodesic`

`ScalarCollapse/CauchyEinsteinGeo.lean`, lines 267–276

```lean
/-- **`CausalGeodesic`s are geodesics of the four-dimensional metric**: a `CausalGeodesic` that does not meet the centre is the
`(u, v)`-path of a future directed causal geodesic of the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` in the plane `θ = π/2`, with
the same affine parameter and with the angular velocity `√J2 / r²`. (Here `(u, v)` is `(p, q)` or `(q, p)`, as in the definition
of `glue`. The hypothesis `hne` always holds if `J2 > 0`: `CauchyGeodesicFacts.J2_zero_of_centre`.) -/
theorem _root_.ScalarCollapse.CauchyDev.geodesic_of_causalGeodesic (S : CauchyDev) {b a : ℝ} (hba : b < a) {p q p' q' : ℝ → ℝ} {J2 : ℝ}
    (g : S.CausalGeodesic b a p q p' q' J2) (hne : ∀ s ∈ Ioo b a, p s ≠ q s) :
    ∃ x x' : ℝ → Fin 4 → ℝ, Geodesic S.metric4 b a x x' ∧ ∀ s ∈ Ioo b a,
      (x s 0 = min (p s) (q s) ∧ x s 1 = max (p s) (q s) ∧ x s 2 = Real.pi / 2) ∧
      (x' s 2 = 0 ∧ x' s 3 = √J2 / S.r (x s 0) (x s 1) ^ 2) ∧
      (∑ i, ∑ j, S.metric4 (x s) i j * x' s i * x' s j ≤ 0 ∧ 0 ≤ x' s 0 ∧ 0 ≤ x' s 1 ∧ 0 < x' s 0 + x' s 1)
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `glue`, `CauchyDev.CausalGeodesic`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.Geodesic`, `Einstein.metric`, `CauchyDev.metric4`.

### Theorem `CauchyDev.alternative_b_excluded_of_einstein`

`ScalarCollapse/CauchyEinsteinPlain.lean`, lines 24–54

```lean
/-- **The problem as posed, first part, from Einstein's equations.** Let `D` be a domain as in `CauchyDev` (between `Σ` and the
centre, with `Σ`, with all causal pasts, relatively open), and let `R`, `Φ`, `O` be `C²` on an open set that contains `D`, with
`O > 0` on `D`, `O = 1` on `Σ`, `R = 0` on the centre and `R > 0` elsewhere on `D`. Suppose that the metric
`-O du dv + R² (dθ² + sin²θ dχ²)` and the scalar field `Φ` satisfy Einstein's equations at the points of `D` off `Σ`, off the
centre and off the axis of the coordinates. Then `R`, `Φ`, `O` and their first partial derivatives are the functions of a term
`S` of `CauchyDev`. If `S` is future causally geodesically complete and asymptotically flat of an order `ω > 1/2` (`FallOff`),
then the development is the whole region between `Σ` and the centre, without trapped spheres, and its part `{u ≥ 0}`, in the
coordinates of Luk–Oh, does not blow up at infinity, scatters globally in BV and satisfies `1 - 2m/r ≥ gStar`. (Completeness and
fall-off do not depend on the choice of `S`: `EinsteinCheck.no_choice` in `EinsteinCheckSame.lean`.) -/
theorem _root_.ScalarCollapse.CauchyDev.alternative_b_excluded_of_einstein {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    -- the shape of the domain
    (hDE : D ⊆ E) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → (u', v') ∈ E → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∀ p ∈ D, ∀ᶠ q in 𝓝[E] p, q ∈ D)
    -- the functions
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    ∃ S : CauchyDev,
      -- `S` is the development with the functions `R`, `Φ`, `O` on the domain `D`
      (S.D = D ∧ (∀ u v, S.r u v = R (u, v)) ∧ (∀ u v, S.φ u v = Φ (u, v)) ∧ (∀ u v, S.Om u v = O (u, v)) ∧
        ∀ p ∈ D, (S.nu p.1 p.2 = pu R p ∧ S.lam p.1 p.2 = pv R p) ∧ (S.φu p.1 p.2 = pu Φ p ∧ S.φv p.1 p.2 = pv Φ p) ∧
          (S.Omu p.1 p.2 = pu O p ∧ S.Omv p.1 p.2 = pv O p)) ∧
      -- alternative (b) is excluded
      (S.CausallyComplete → ∀ ω K s0 : ℝ, 1 / 2 < ω → S.FallOff ω K s0 →
        (∀ p ∈ E, p ∈ D ∧ 0 < pv R p) ∧ (∃ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h) ∧
        ∀ (T : C1Solution) (h : ℝ → ℝ), S.IsPart T h → ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering ∧
          ∀ u v, 1 ≤ u → u < v → gStar ≤ 1 - 2 * T.m u v / T.r u v)
```

Definitions printed above that this theorem also uses: `E`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.ricci`, `Einstein.scalarCurvature`, `Einstein.stress`, `Einstein.box`, `Einstein.EinsteinScalar`, `Einstein.metric`, `C1E`, `CauchyDev`, `CauchyCheck.pu`, `CauchyCheck.pv`, `glue`, `CauchyDev.CausalGeodesic`, `CauchyDev.CausallyComplete`, `CauchyDev.FallOff`, `Q`, `C1`, `C1Solution`, `CauchyDev.m`, `CauchyDev.IsPart`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`, `gStar`.

### Theorem `CauchyCheck.plain_statement_einstein`

`ScalarCollapse/CauchyEinsteinPlain.lean`, lines 63–95

```lean
/-- **Alternative (b) is excluded for Cauchy data, in plain terms and with Einstein's equations.** The same as `plain_statement`,
with two changes. `Ω²` is assumed to be `C²`, not only `C¹`, because the Ricci tensor contains its second derivatives. And the
hypothesis on the equations is that the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` and the scalar field satisfy Einstein's
equations (the Ricci tensor minus half the scalar curvature times the metric is `2 T_{ab}`, and `□φ = 0`) at the points of `D`
off `Σ`, off the centre and off the axis of the coordinates (`EinsteinScalar`, defined in `Einstein.lean` from Mathlib's `deriv`
and the matrix of the metric). `R` is the function `r`. -/
theorem plain_statement_einstein {R Φ O : ℝ × ℝ → ℝ} (hU : IsOpen U) (hDU : D ⊆ U)
    (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    -- the domain: between `Σ` and the centre, contains `Σ`, contains causal pasts, relatively open
    (hDE : ∀ p ∈ D, 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2) (hinit : ∀ s, 0 ≤ s → (-s, s) ∈ D)
    (hpast : ∀ u v u' v', (u, v) ∈ D → 0 ≤ u' + v' → u' ≤ v' → u' ≤ u → v' ≤ v → (u', v') ∈ D)
    (hopen : ∃ V : Set (ℝ × ℝ), IsOpen V ∧ D = V ∩ {p | 0 ≤ p.1 + p.2 ∧ p.1 ≤ p.2})
    -- `Ω² > 0`, `Ω = 1` on `Σ`, regular centre
    (hOpos : ∀ p ∈ D, 0 < O p) (hOinit : ∀ s, 0 ≤ s → O (-s, s) = 1)
    (hRc : ∀ u, (u, u) ∈ D → R (u, u) = 0) (hRpos : ∀ p ∈ D, p.1 < p.2 → 0 < R p)
    -- Einstein's equations
    (hE : ∀ u v θ χ : ℝ, (u, v) ∈ D → 0 < u + v → u < v → Real.sin θ ≠ 0 →
      EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ])
    -- the radial null geodesics have infinite affine length
    (hout : ∀ u v0, (u, v0) ∈ D → ∀ C : ℝ, ∃ v, v0 ≤ v ∧ (u, v) ∈ D ∧ C < ∫ y in v0..v, O (u, y))
    (hin : ∀ v, 0 ≤ v → (v, v) ∉ D → ∀ C : ℝ, ∃ u, (u, v) ∈ D ∧ C < ∫ x in (-v)..u, O (x, v))
    -- condition (C)
    (hC : ∃ w : ℝ, 1 / 2 < w ∧ ∃ K s0 : ℝ, 0 < K ∧ 0 < s0 ∧ ∀ s, s0 ≤ s →
      pv R (-s, s) ∈ Icc (1 / K) K ∧ -pu R (-s, s) ∈ Icc (1 / K) K ∧ |Φ (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pv Φ (-s, s) / pv R (-s, s)| ≤ K * s ^ (-w) ∧
      |Φ (-s, s) + R (-s, s) * pu Φ (-s, s) / pu R (-s, s)| ≤ K * s ^ (-w) ∧
      ∃ a' : ℝ, HasDerivAt (fun t => Φ (-t, t) + R (-t, t) * pv Φ (-t, t) / pv R (-t, t)) a' s ∧
        |a'| ≤ K * s ^ (-1 - w)) :
    (∀ p : ℝ × ℝ, 0 ≤ p.1 + p.2 → p.1 ≤ p.2 → p ∈ D ∧ 0 < pv R p) ∧
    ∃ (T : C1Solution) (h : ℝ → ℝ), (∀ v, 0 ≤ v → h v = 1 + 2 * R (0, v)) ∧ StrictMonoOn h (Ici 0) ∧
      h '' Ici 0 = Ici 1 ∧
      (∀ u v, 0 ≤ u → u ≤ v → T.r (h u) (h v) = R (u, v) ∧ T.φ (h u) (h v) = Φ (u, v)) ∧
      T.Normalised ∧ ¬ T.BlowsUpAtInfinity ∧ T.GloballyBVScattering
```

Definitions printed above that this theorem also uses: `Einstein.pd`, `Einstein.christoffel`, `Einstein.ricci`, `Einstein.scalarCurvature`, `Einstein.stress`, `Einstein.box`, `Einstein.EinsteinScalar`, `Einstein.metric`, `CauchyCheck.pv`, `CauchyCheck.pu`, `Q`, `C1`, `C1Solution`, `C1Solution.Normalised`, `C1Solution.BlowsUpAtInfinity`, `C1Solution.GloballyBVScattering`.

**`Einstein.riemann`** (`ScalarCollapse/EinsteinCurv.lean`, lines 23–26)

```lean
/-- The Riemann tensor `R^a_{bcd} = ∂_c Γ^a_{bd} - ∂_d Γ^a_{bc} + Γ^a_{ce} Γ^e_{bd} - Γ^a_{de} Γ^e_{bc}`. -/
def riemann (a b c d : Fin 4) (x : Fin 4 → ℝ) : ℝ :=
  pd c (christoffel g a b d) x - pd d (christoffel g a b c) x +
    ∑ e, (christoffel g a c e x * christoffel g e b d x - christoffel g a d e x * christoffel g e b c x)
```

**`Einstein.riemannUp`** (`ScalarCollapse/EinsteinCurv.lean`, lines 28–29)

```lean
/-- The Riemann tensor with two upper indices, `R^{ab}_{cd} = g^{be} R^a_{ecd}`. -/
def riemannUp (a b c d : Fin 4) (x : Fin 4 → ℝ) : ℝ := ∑ e, (g x)⁻¹ b e * riemann g a e c d x
```

**`Einstein.kretschmann`** (`ScalarCollapse/EinsteinCurv.lean`, lines 31–33)

```lean
/-- The Kretschmann scalar `R_{abcd} R^{abcd} = R^{ab}_{cd} R^{cd}_{ab}` (the second form uses `R_{abcd} = R_{cdab}`). -/
def kretschmann (x : Fin 4 → ℝ) : ℝ :=
  ∑ a, ∑ b, ∑ c, ∑ d, riemannUp g a b c d x * riemannUp g c d a b x
```

### Theorem `Einstein.kretschmann_eq`

`ScalarCollapse/EinsteinCurv.lean`, lines 167–178

```lean
/-- **The Kretschmann scalar of a solution of Einstein's equations with a massless scalar field** for the metric
`-Ω² du dv + r² (dθ² + sin²θ dχ²)` (formula (6.3) of the text). `R`, `O`, `Φ` stand for `r`, `Ω²` and the scalar field. The
first term is `4 (2m/r³)²` with the Hawking mass `m = (r/2) (1 + 4 ∂_u r ∂_v r/Ω²)`; the last one is four times the square of
the Gauss curvature of `-Ω² du dv`. -/
theorem kretschmann_eq (hU : IsOpen U) (hR : ContDiffOn ℝ 2 R U) (hΦ : ContDiffOn ℝ 2 Φ U) (hO : ContDiffOn ℝ 2 O U)
    (hO0 : ∀ p ∈ U, 0 < O p) (hR0 : ∀ p ∈ U, 0 < R p) {u v θ χ : ℝ} (hp : (u, v) ∈ U) (hs : Real.sin θ ≠ 0)
    (h : EinsteinScalar (metric R O) (fun y => Φ (y 0, y 1)) ![u, v, θ, χ]) :
    kretschmann (metric R O) ![u, v, θ, χ] =
      4 * ((1 + 4 * pu R (u, v) * pv R (u, v) / O (u, v)) / R (u, v) ^ 2) ^ 2 +
      64 / (R (u, v) ^ 2 * O (u, v) ^ 2) *
        (pu (pv R) (u, v) ^ 2 + R (u, v) ^ 2 * pu Φ (u, v) ^ 2 * pv Φ (u, v) ^ 2) +
      4 * (2 * (pu (pv O) (u, v) * O (u, v) - pu O (u, v) * pv O (u, v)) / O (u, v) ^ 3) ^ 2
```

Definitions printed above that this theorem also uses: `Einstein.pd`, `Einstein.christoffel`, `Einstein.ricci`, `Einstein.scalarCurvature`, `Einstein.stress`, `Einstein.box`, `Einstein.EinsteinScalar`, `Einstein.metric`, `CauchyCheck.pu`, `CauchyCheck.pv`.

### Theorem `CauchyDev.kretschmann_ge`

`ScalarCollapse/EinsteinCurv.lean`, lines 204–208

```lean
/-- For a development with `Ω²` of class `C²` the Kretschmann scalar of the metric `-Ω² du dv + r² (dθ² + sin²θ dχ²)` is at least
`4 (2m/r³)²`, at all points off `Σ`, off the centre and off the axis of the coordinates. -/
theorem kretschmann_ge (S : CauchyDev) (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD) {u v θ χ : ℝ}
    (h : (u, v) ∈ S.D) (h0 : 0 < u + v) (huv : u < v) (hs : Real.sin θ ≠ 0) :
    4 * (2 * S.m u v / S.r u v ^ 3) ^ 2 ≤ kretschmann S.metric4 ![u, v, θ, χ]
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `CauchyDev.innerD`, `CauchyDev.m`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.riemann`, `Einstein.riemannUp`, `Einstein.kretschmann`, `Einstein.metric`, `CauchyDev.metric4`.

### Theorem `CauchyDev.NakedSingularity.kretschmann_unbounded`

`ScalarCollapse/EinsteinCurv.lean`, lines 222–228

```lean
/-- In type (N), if `Ω²` is `C²` off `Σ` and off the centre, the curvature of the spacetime is unbounded near the point at which
the centre ends: the Kretschmann scalar takes arbitrarily large values there. (In the definition of `NakedSingularity` this is
said of `2m/r³`.) -/
theorem NakedSingularity.kretschmann_unbounded {S : CauchyDev} {us : ℝ} (h : S.NakedSingularity us)
    (hO : ContDiffOn ℝ 2 (fun p : ℝ × ℝ => S.Om p.1 p.2) S.innerD) (C ε : ℝ) (hε : 0 < ε) :
    ∃ u v, (u, v) ∈ S.D ∧ us - ε < u ∧ u < v ∧ v < us + ε ∧
      ∀ θ χ : ℝ, Real.sin θ ≠ 0 → C < kretschmann S.metric4 ![u, v, θ, χ]
```

Definitions printed above that this theorem also uses: `E`, `C1E`, `CauchyDev`, `gStar`, `CauchyDev.m`, `CauchyDev.NakedSingularity`, `CauchyDev.innerD`, `Einstein.pd`, `Einstein.christoffel`, `Einstein.riemann`, `Einstein.riemannUp`, `Einstein.kretschmann`, `Einstein.metric`, `CauchyDev.metric4`.
