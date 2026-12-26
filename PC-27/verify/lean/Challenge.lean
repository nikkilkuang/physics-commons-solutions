import Mathlib

/-!
# PC-000027: Stationary balance of two non-extremal charged rotating black holes

Weyl–Papapetrou / complex-hyperbolic singular harmonic-map formulation of the stationary,
axisymmetric, asymptotically flat four-dimensional Einstein–Maxwell two-black-hole equilibrium
problem with non-extremal rotating electrically charged horizons, vanishing magnetic charges, and
smooth conical-singularity-free symmetry axis (Weinstein 1996, `arXiv:gr-qc/9412036`; Hennig 2019,
`arXiv:1906.04847`; Han–Khuri–Weinstein–Xiong 2026, `arXiv:2609.11140`).
-/

/-- The open Weyl–Papapetrou orbit half-plane `{(ρ, z) ∈ ℝ² | ρ > 0}`. -/
def orbitHalfPlane : Set (ℝ × ℝ) :=
  {p : ℝ × ℝ | 0 < p.1}

/-- Partial derivative with respect to the cylindrical radial coordinate `ρ`. -/
noncomputable def dRho (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  deriv (fun ρ => f (ρ, p.2)) p.1

/-- Partial derivative with respect to the axial coordinate `z`. -/
noncomputable def dZ (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  deriv (fun z => f (p.1, z)) p.2

/-- Second partial derivative `∂²f / ∂ρ²`. -/
noncomputable def dRhoRho (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  dRho (dRho f) p

/-- Second partial derivative `∂²f / ∂z²`. -/
noncomputable def dZZ (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  dZ (dZ f) p

/-- Axisymmetric Euclidean Laplacian `f_ρρ + f_zz + ρ⁻¹ f_ρ` on `ℝ³ \ {ρ = 0}`. -/
noncomputable def axisymLaplacian (f : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  dRhoRho f p + dZZ f p + dRho f p / p.1

/-- Axisymmetric Euclidean divergence `ρ⁻¹ (∂_ρ (ρ F_ρ) + ∂_z (ρ F_z))` on `ℝ³ \ {ρ = 0}`. -/
noncomputable def axisymDiv (F_rho F_z : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  (dRho (fun q => q.1 * F_rho q) p + dZ (fun q => q.1 * F_z q) p) / p.1

/-- Weyl–Papapetrou metric exponent `U(ρ, z) = u(ρ, z) + log ρ`, where `g_φφ = ρ² e^{-2U} = e^{-2u}`. -/
noncomputable def metricU (u : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  u p + Real.log p.1

/-- `ρ`-component of the charged twist 1-form `Θ = dv - ψ dχ + χ dψ`. -/
noncomputable def twistThetaRho (v χ ψ : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  dRho v p - ψ p * dRho χ p + χ p * dRho ψ p

/-- `z`-component of the charged twist 1-form `Θ = dv - ψ dχ + χ dψ`. -/
noncomputable def twistThetaZ (v χ ψ : ℝ × ℝ → ℝ) (p : ℝ × ℝ) : ℝ :=
  dZ v p - ψ p * dZ χ p + χ p * dZ ψ p

/-- Smooth (`C^∞`) stationary axisymmetric electrovacuum solution of the Einstein–Maxwell equations
on the open orbit half-plane `ρ > 0`, consisting of the complex-hyperbolic harmonic-map system for
`Φ = (u, v, χ, ψ) : ℝ³ \ Γ → ℍ²_ℂ` together with the Weyl–Papapetrou quadratures for the rotation
coefficient `w` and conformal factor `α`. -/
structure IsElectrovacuumWeylPapapetrouSolution
    (u v χ ψ w α : ℝ × ℝ → ℝ) : Prop where
  smooth_u : ContDiffOn ℝ (⊤ : ℕ∞) u orbitHalfPlane
  smooth_v : ContDiffOn ℝ (⊤ : ℕ∞) v orbitHalfPlane
  smooth_χ : ContDiffOn ℝ (⊤ : ℕ∞) χ orbitHalfPlane
  smooth_ψ : ContDiffOn ℝ (⊤ : ℕ∞) ψ orbitHalfPlane
  smooth_w : ContDiffOn ℝ (⊤ : ℕ∞) w orbitHalfPlane
  smooth_α : ContDiffOn ℝ (⊤ : ℕ∞) α orbitHalfPlane
  harmonic_u : ∀ p ∈ orbitHalfPlane,
    axisymLaplacian u p =
      2 * Real.exp (4 * u p) * (twistThetaRho v χ ψ p ^ 2 + twistThetaZ v χ ψ p ^ 2) +
      Real.exp (2 * u p) * (dRho χ p ^ 2 + dZ χ p ^ 2 + dRho ψ p ^ 2 + dZ ψ p ^ 2)
  harmonic_v : ∀ p ∈ orbitHalfPlane,
    axisymDiv (fun q => Real.exp (4 * u q) * twistThetaRho v χ ψ q)
      (fun q => Real.exp (4 * u q) * twistThetaZ v χ ψ q) p = 0
  harmonic_χ : ∀ p ∈ orbitHalfPlane,
    axisymDiv (fun q => Real.exp (2 * u q) * dRho χ q)
      (fun q => Real.exp (2 * u q) * dZ χ q) p -
      2 * Real.exp (4 * u p) *
        (twistThetaRho v χ ψ p * dRho ψ p + twistThetaZ v χ ψ p * dZ ψ p) = 0
  harmonic_ψ : ∀ p ∈ orbitHalfPlane,
    axisymDiv (fun q => Real.exp (2 * u q) * dRho ψ q)
      (fun q => Real.exp (2 * u q) * dZ ψ q) p +
      2 * Real.exp (4 * u p) *
        (twistThetaRho v χ ψ p * dRho χ p + twistThetaZ v χ ψ p * dZ χ p) = 0
  quad_w_rho : ∀ p ∈ orbitHalfPlane,
    dRho w p = 2 * p.1 * Real.exp (4 * u p) * twistThetaZ v χ ψ p
  quad_w_z : ∀ p ∈ orbitHalfPlane,
    dZ w p = -2 * p.1 * Real.exp (4 * u p) * twistThetaRho v χ ψ p
  quad_α_rho : ∀ p ∈ orbitHalfPlane,
    dRho α p = p.1 * (
      dRho (metricU u) p ^ 2 - dZ (metricU u) p ^ 2 +
      Real.exp (4 * u p) * (twistThetaRho v χ ψ p ^ 2 - twistThetaZ v χ ψ p ^ 2) +
      Real.exp (2 * u p) * (dRho χ p ^ 2 - dZ χ p ^ 2 + dRho ψ p ^ 2 - dZ ψ p ^ 2))
  quad_α_z : ∀ p ∈ orbitHalfPlane,
    dZ α p = 2 * p.1 * (
      dRho (metricU u) p * dZ (metricU u) p +
      Real.exp (4 * u p) * twistThetaRho v χ ψ p * twistThetaZ v χ ψ p +
      Real.exp (2 * u p) * (dRho χ p * dZ χ p + dRho ψ p * dZ ψ p))

/-- Smooth (`C^∞`, without assuming real analyticity) axis regularity and absence of conical
strut/string singularities (`b_j = α|_{Γ_j} = 0`) along an open symmetry-axis interval `I ⊆ ℝ`,
with constant potential traces `(v₀, χ₀, ψ₀)`. -/
def HasSmoothRegularAxisRod
    (u v χ ψ w α : ℝ × ℝ → ℝ) (U_axis : ℝ → ℝ)
    (I : Set ℝ) (v₀ χ₀ ψ₀ : ℝ) : Prop :=
  ∀ c d : ℝ, c ≤ d → Set.Icc c d ⊆ I →
    ∃ ε > 0, ∃ F G H K W A : ℝ × ℝ → ℝ,
      let rect := Set.Ioo (-ε) ε ×ˢ Set.Ioo (c - ε) (d + ε)
      ContDiffOn ℝ (⊤ : ℕ∞) F rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) G rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) K rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) W rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) A rect ∧
      (∀ z ∈ Set.Icc c d, U_axis z = F (0, z)) ∧
      (∀ ρ z : ℝ, 0 < ρ → ρ ^ 2 < ε → z ∈ Set.Ioo (c - ε) (d + ε) →
        metricU u (ρ, z) = F (ρ ^ 2, z) ∧
        v (ρ, z) - v₀ - ψ₀ * (χ (ρ, z) - χ₀) + χ₀ * (ψ (ρ, z) - ψ₀) = ρ ^ 4 * G (ρ ^ 2, z) ∧
        χ (ρ, z) - χ₀ = ρ ^ 2 * H (ρ ^ 2, z) ∧
        ψ (ρ, z) - ψ₀ = ρ ^ 2 * K (ρ ^ 2, z) ∧
        w (ρ, z) = W (ρ ^ 2, z) ∧
        α (ρ, z) = ρ ^ 2 * A (ρ ^ 2, z))

/-- Smooth (`C^∞`) non-extremal Killing horizon rod `(z_minus, z_plus)` with horizon angular
velocity `Ω` (`w|_{H} = -Ω`) and strictly positive constant surface gravity `κ > 0`. -/
def HasSmoothNonExtremalHorizonRod
    (u v χ ψ w α : ℝ × ℝ → ℝ) (z_minus z_plus Ω κ : ℝ) : Prop :=
  z_minus < z_plus ∧ 0 < κ ∧
  ∀ c d : ℝ, z_minus < c → c ≤ d → d < z_plus →
    ∃ ε > 0, ∃ u_H v_H χ_H ψ_H w_H α_H : ℝ × ℝ → ℝ,
      let rect := Set.Ioo (-ε) ε ×ˢ Set.Ioo (c - ε) (d + ε)
      ContDiffOn ℝ (⊤ : ℕ∞) u_H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) v_H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) χ_H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) ψ_H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) w_H rect ∧
      ContDiffOn ℝ (⊤ : ℕ∞) α_H rect ∧
      (∀ z ∈ Set.Icc c d,
        w_H (0, z) = -Ω ∧ Real.exp (2 * u_H (0, z) - α_H (0, z)) = κ) ∧
      (∀ ρ z : ℝ, 0 < ρ → ρ ^ 2 < ε → z ∈ Set.Ioo (c - ε) (d + ε) →
        u (ρ, z) = u_H (ρ ^ 2, z) ∧
        v (ρ, z) = v_H (ρ ^ 2, z) ∧
        χ (ρ, z) = χ_H (ρ ^ 2, z) ∧
        ψ (ρ, z) = ψ_H (ρ ^ 2, z) ∧
        w (ρ, z) = w_H (ρ ^ 2, z) ∧
        α (ρ, z) = Real.log ρ + α_H (ρ ^ 2, z))

/-- Standard pole asymptotics at the lower pole `(0, z_minus)` and upper pole `(0, z_plus)` of a
nondegenerate horizon rod adjacent to conical-singularity-free symmetry axes (`b = 0`). -/
def HasRegularPoleAsymptotics
    (α : ℝ × ℝ → ℝ) (U_axis : ℝ → ℝ) (z_minus z_plus : ℝ) : Prop :=
  (∃ r₀ > 0, ∃ C > 0, ∃ γ > 0,
    (∀ r ∈ Set.Ioo 0 r₀, ∀ θ ∈ Set.Ioo 0 Real.pi,
      |α (r * Real.sin θ, z_minus + r * Real.cos θ) - Real.log (Real.sin (θ / 2))| ≤
        C * r ^ γ) ∧
    (∀ z ∈ Set.Ioo (z_minus - r₀) z_minus,
      |U_axis z - (1 / 2 : ℝ) * Real.log (|z - z_minus|)| ≤ C)) ∧
  (∃ r₀ > 0, ∃ C > 0, ∃ γ > 0,
    (∀ r ∈ Set.Ioo 0 r₀, ∀ θ ∈ Set.Ioo 0 Real.pi,
      |α (r * Real.sin θ, z_plus + r * Real.cos θ) - Real.log (Real.cos (θ / 2))| ≤
        C * r ^ γ) ∧
    (∀ z ∈ Set.Ioo z_plus (z_plus + r₀),
      |U_axis z - (1 / 2 : ℝ) * Real.log (|z - z_plus|)| ≤ C))

/-- Asymptotically flat fall-off at spatial infinity `r = √(ρ² + z²) → ∞` in Weyl–Papapetrou
coordinates (`U = O(r⁻¹)`, `w = O(r⁻¹)`, `α = O(r⁻²)`, `|∇α| = O(r⁻³)`, and bounded potentials). -/
def IsAsymptoticallyFlatWeylPapapetrou
    (u v χ ψ w α : ℝ × ℝ → ℝ) : Prop :=
  ∃ R₀ > 0, ∃ C > 0, ∀ p ∈ orbitHalfPlane,
    let r := Real.sqrt (p.1 ^ 2 + p.2 ^ 2)
    R₀ ≤ r →
      |metricU u p| ≤ C / r ∧
      |w p| ≤ C / r ∧
      |α p| ≤ C / r ^ 2 ∧
      Real.sqrt (dRho α p ^ 2 + dZ α p ^ 2) ≤ C / r ^ 3 ∧
      |v p| + |χ p| + |ψ p| ≤ C

/-- Smooth, regular, asymptotically flat stationary axisymmetric electrovacuum configuration
containing two disjoint non-extremal (`κ₁, κ₂ > 0`), rotating (`Ω₁, Ω₂ ≠ 0`), electrically
charged (`Q₁^e, Q₂^e ≠ 0`) black hole event horizons with vanishing magnetic charges
(`Q₁^b = Q₂^b = 0`) and no conical singularities on any symmetry-axis rod. -/
structure SmoothBalancedTwoChargedRotatingBlackHoles where
  u : ℝ × ℝ → ℝ
  v : ℝ × ℝ → ℝ
  χ : ℝ × ℝ → ℝ
  ψ : ℝ × ℝ → ℝ
  w : ℝ × ℝ → ℝ
  α : ℝ × ℝ → ℝ
  U_axis : ℝ → ℝ
  z₁_minus : ℝ
  z₁_plus : ℝ
  z₂_minus : ℝ
  z₂_plus : ℝ
  Ω₁ : ℝ
  Ω₂ : ℝ
  κ₁ : ℝ
  κ₂ : ℝ
  v₁ : ℝ
  v₂ : ℝ
  v₃ : ℝ
  χ₁ : ℝ
  χ₂ : ℝ
  χ₃ : ℝ
  ψ₁ : ℝ
  ψ₂ : ℝ
  ψ₃ : ℝ
  horizons_ordered : z₁_minus < z₁_plus ∧ z₁_plus < z₂_minus ∧ z₂_minus < z₂_plus
  rotating₁ : Ω₁ ≠ 0
  rotating₂ : Ω₂ ≠ 0
  nonextremal₁ : 0 < κ₁
  nonextremal₂ : 0 < κ₂
  vanishing_magnetic_charge₁ : ψ₂ = ψ₁
  vanishing_magnetic_charge₂ : ψ₃ = ψ₂
  nonzero_electric_charge₁ : χ₂ ≠ χ₁
  nonzero_electric_charge₂ : χ₃ ≠ χ₂
  field_equations : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α
  axis_rod₁ : HasSmoothRegularAxisRod u v χ ψ w α U_axis (Set.Iio z₁_minus) v₁ χ₁ ψ₁
  axis_rod₂ : HasSmoothRegularAxisRod u v χ ψ w α U_axis (Set.Ioo z₁_plus z₂_minus) v₂ χ₂ ψ₂
  axis_rod₃ : HasSmoothRegularAxisRod u v χ ψ w α U_axis (Set.Ioi z₂_plus) v₃ χ₃ ψ₃
  horizon_rod₁ : HasSmoothNonExtremalHorizonRod u v χ ψ w α z₁_minus z₁_plus Ω₁ κ₁
  horizon_rod₂ : HasSmoothNonExtremalHorizonRod u v χ ψ w α z₂_minus z₂_plus Ω₂ κ₂
  pole_asymptotics₁ : HasRegularPoleAsymptotics α U_axis z₁_minus z₁_plus
  pole_asymptotics₂ : HasRegularPoleAsymptotics α U_axis z₂_minus z₂_plus
  asymptotically_flat : IsAsymptoticallyFlatWeylPapapetrou u v χ ψ w α

/-- **Open Problem PC-000027**: No smooth, asymptotically flat, stationary and axisymmetric
electrovacuum spacetime with vanishing magnetic charges can contain two disjoint non-extremal,
rotating, electrically charged black hole event horizons in stationary balance without conical
singularities on the symmetry axis (formulated unconditionally in `C^∞` Weyl–Papapetrou /
harmonic-map coordinates, without assuming real analyticity along the symmetry axis). -/
theorem no_smooth_balanced_two_charged_rotating_black_holes :
    ¬ Nonempty SmoothBalancedTwoChargedRotatingBlackHoles := by sorry
