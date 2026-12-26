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

namespace PC27
open Set Filter Topology
noncomputable section

abbrev Plane := ℝ × ℝ
abbrev Field := Plane → ℝ
abbrev SmoothOn (f : Field) (s : Set Plane) := ContDiffOn ℝ (⊤ : ℕ∞) f s
abbrev SmoothAt (f : Field) (p : Plane) := ContDiffAt ℝ (⊤ : ℕ∞) f p

theorem halfOpen : IsOpen orbitHalfPlane :=
  isOpen_lt continuous_const continuous_fst

theorem atOpen {s : Set Plane} (hs : IsOpen s) {f : Field} (hf : SmoothOn f s)
    {p : Plane} (hp : p ∈ s) : SmoothAt f p :=
  (hf p hp).contDiffAt (hs.mem_nhds hp)

structure Jet (f : Field) (p : Plane) (a b : ℝ) : Prop where
  x : HasDerivAt (fun t => f (t,p.2)) a p.1
  y : HasDerivAt (fun t => f (p.1,t)) b p.2

namespace Jet
variable {f g : Field} {p : Plane} {a b c d : ℝ}

theorem dx (h : Jet f p a b) : dRho f p = a := h.x.deriv
theorem dy (h : Jet f p a b) : dZ f p = b := h.y.deriv

theorem ofDifferentiable (h : DifferentiableAt ℝ f p) :
    Jet f p (fderiv ℝ f p (1,0)) (fderiv ℝ f p (0,1)) := by
  constructor
  · exact h.hasFDerivAt.comp_hasDerivAt p.1
      ((hasDerivAt_id p.1).prodMk (hasDerivAt_const p.1 p.2))
  · exact h.hasFDerivAt.comp_hasDerivAt p.2
      ((hasDerivAt_const p.2 p.1).prodMk (hasDerivAt_id p.2))

theorem ofSmooth (h : SmoothAt f p) : Jet f p (dRho f p) (dZ f p) := by
  have h' := ofDifferentiable (h.differentiableAt (by simp))
  rwa [h'.dx, h'.dy]

theorem const (p : Plane) (k : ℝ) : Jet (fun _ => k) p 0 0 :=
  ⟨hasDerivAt_const _ _, hasDerivAt_const _ _⟩
theorem fst (p : Plane) : Jet Prod.fst p 1 0 :=
  ⟨hasDerivAt_id _, hasDerivAt_const _ _⟩
theorem snd (p : Plane) : Jet Prod.snd p 0 1 :=
  ⟨hasDerivAt_const _ _, hasDerivAt_id _⟩
theorem add (h : Jet f p a b) (k : Jet g p c d) :
    Jet (fun t => f t + g t) p (a+c) (b+d) := ⟨h.x.add k.x, h.y.add k.y⟩
theorem sub (h : Jet f p a b) (k : Jet g p c d) :
    Jet (fun t => f t - g t) p (a-c) (b-d) := ⟨h.x.sub k.x, h.y.sub k.y⟩
theorem mul (h : Jet f p a b) (k : Jet g p c d) :
    Jet (fun t => f t * g t) p (a*g p+f p*c) (b*g p+f p*d) :=
  ⟨h.x.mul k.x, h.y.mul k.y⟩
theorem div (h : Jet f p a b) (k : Jet g p c d) (hn : g p ≠ 0) :
    Jet (fun t => f t / g t) p ((a*g p-f p*c)/g p^2) ((b*g p-f p*d)/g p^2) :=
  ⟨h.x.div k.x hn, h.y.div k.y hn⟩
theorem pow (h : Jet f p a b) (n : ℕ) :
    Jet (fun t => f t ^ n) p (n * f p ^ (n-1) * a) (n * f p ^ (n-1) * b) :=
  ⟨h.x.pow n, h.y.pow n⟩
theorem exp (h : Jet f p a b) :
    Jet (fun t => Real.exp (f t)) p (Real.exp (f p)*a) (Real.exp (f p)*b) :=
  ⟨h.x.exp, h.y.exp⟩
theorem log (h : Jet f p a b) (hn : f p ≠ 0) :
    Jet (fun t => Real.log (f t)) p (a / f p) (b / f p) := ⟨h.x.log hn,h.y.log hn⟩

theorem congr (h : Jet f p a b) (e : g =ᶠ[𝓝 p] f) : Jet g p a b := by
  constructor
  · apply h.x.congr_of_eventuallyEq
    exact (continuousAt_id.prodMk continuousAt_const).tendsto.eventually e
  · apply h.y.congr_of_eventuallyEq
    exact (continuousAt_const.prodMk continuousAt_id).tendsto.eventually e

theorem divergence (h : Jet f p a b) (k : Jet g p c d) :
    axisymDiv f g p = ((f p + p.1*a) + p.1*d)/p.1 := by
  rw [axisymDiv, ((fst p).mul h).dx, ((fst p).mul k).dy]
  simp

end Jet

theorem partials {s : Set Plane} (hs : IsOpen s) {f : Field} (hf : SmoothOn f s)
    {p : Plane} (hp : p ∈ s) :
    SmoothAt (dRho f) p ∧ SmoothAt (dZ f) p ∧ dRho (dZ f) p = dZ (dRho f) p := by
  have reg := atOpen hs hf hp
  have rf : ContDiffAt ℝ (⊤ : ℕ∞) (fderiv ℝ f) p :=
    reg.fderiv_right (by simp)
  have hx : dRho f =ᶠ[𝓝 p] fun t => fderiv ℝ f t (1,0) := by
    filter_upwards [hs.mem_nhds hp] with t ht
    exact (Jet.ofDifferentiable ((atOpen hs hf ht).differentiableAt (by simp))).dx
  have hy : dZ f =ᶠ[𝓝 p] fun t => fderiv ℝ f t (0,1) := by
    filter_upwards [hs.mem_nhds hp] with t ht
    exact (Jet.ofDifferentiable ((atOpen hs hf ht).differentiableAt (by simp))).dy
  have sx : SmoothAt (dRho f) p := (rf.clm_apply contDiffAt_const).congr_of_eventuallyEq hx
  have sy : SmoothAt (dZ f) p := (rf.clm_apply contDiffAt_const).congr_of_eventuallyEq hy
  refine ⟨sx, sy, ?_⟩
  have heval (v : Plane) : fderiv ℝ (fun t => fderiv ℝ f t v) p =
      (ContinuousLinearMap.apply ℝ ℝ v).comp (fderiv ℝ (fderiv ℝ f) p) :=
    (((ContinuousLinearMap.apply ℝ ℝ v).hasFDerivAt).comp p
      (rf.differentiableAt (by simp)).hasFDerivAt).fderiv
  rw [(Jet.ofDifferentiable (sy.differentiableAt (by simp))).dx,
      (Jet.ofDifferentiable (sx.differentiableAt (by simp))).dy,
      hy.fderiv_eq, hx.fderiv_eq, heval, heval]
  exact (reg.isSymmSndFDerivAt (by simp)).eq _ _

theorem second_nonpos {f : ℝ → ℝ} {x : ℝ} (hm : IsLocalMax f x) (hc : ContinuousAt f x) :
    deriv (deriv f) x ≤ 0 := by
  by_contra! h
  have hn := isLocalMin_of_deriv_deriv_pos h hm.deriv_eq_zero hc
  have e : f =ᶠ[𝓝 x] (fun _ => f x) := by
    filter_upwards [hm, hn] with t ht ht'
    exact le_antisymm ht ht'
  have eq := e.deriv.deriv_eq
  simpa using (show ¬ (0 < deriv (deriv f) x) by simp [eq]) h

theorem maxPartials {f : Field} {p : Plane} (hm : IsLocalMax f p) (hc : ContinuousAt f p) :
    dRho f p = 0 ∧ dZ f p = 0 ∧ dRhoRho f p ≤ 0 ∧ dZZ f p ≤ 0 := by
  have cx : ContinuousAt (fun t : ℝ => (t,p.2)) p.1 := continuousAt_id.prodMk continuousAt_const
  have cy : ContinuousAt (fun t : ℝ => (p.1,t)) p.2 := continuousAt_const.prodMk continuousAt_id
  have mx := hm.comp_continuous cx
  have my := hm.comp_continuous cy
  exact ⟨mx.deriv_eq_zero, my.deriv_eq_zero, second_nonpos mx (hc.comp cx),
    second_nonpos my (hc.comp cy)⟩

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

theorem metricPartials {u : Field} {p : Plane} (hp : p ∈ orbitHalfPlane) (h : SmoothAt u p) :
    dRho (metricU u) p = dRho u p + 1/p.1 ∧ dZ (metricU u) p = dZ u p := by
  have hj := (Jet.ofSmooth h).add ((Jet.fst p).log (ne_of_gt hp))
  refine ⟨hj.dx, ?_⟩
  change dZ (fun t => u t + Real.log t.1) p = _
  simpa only [zero_div, add_zero] using hj.dy

/-- Trace of the differentiated Weyl quadratures. -/
theorem bulkTrace {u v χ ψ w α : Field}
    (h : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    dRhoRho α p + dZZ α p =
      -(dRho (metricU u) p ^ 2 + dZ (metricU u) p ^ 2) +
      3 * Real.exp (4*u p) * (twistThetaRho v χ ψ p ^ 2 + twistThetaZ v χ ψ p ^ 2) +
      Real.exp (2*u p) * (dRho χ p ^ 2 + dZ χ p ^ 2 + dRho ψ p ^ 2 + dZ ψ p ^ 2) := by
  have jet {f : Field} (hf : SmoothOn f orbitHalfPlane) := Jet.ofSmooth (atOpen halfOpen hf hp)
  have parts {f : Field} (hf : SmoothOn f orbitHalfPlane) := partials halfOpen hf hp
  have ux := Jet.ofSmooth (parts h.smooth_u).1
  have uy := Jet.ofSmooth (parts h.smooth_u).2.1
  have vx := Jet.ofSmooth (parts h.smooth_v).1
  have vy := Jet.ofSmooth (parts h.smooth_v).2.1
  have cx := Jet.ofSmooth (parts h.smooth_χ).1
  have cy := Jet.ofSmooth (parts h.smooth_χ).2.1
  have bx := Jet.ofSmooth (parts h.smooth_ψ).1
  have by' := Jet.ofSmooth (parts h.smooth_ψ).2.1
  have mx : dRho (metricU u) =ᶠ[𝓝 p] fun t => dRho u t + 1/t.1 := by
    filter_upwards [halfOpen.mem_nhds hp] with t ht
    exact (metricPartials ht (atOpen halfOpen h.smooth_u ht)).1
  have my : dZ (metricU u) =ᶠ[𝓝 p] dZ u := by
    filter_upwards [halfOpen.mem_nhds hp] with t ht
    exact (metricPartials ht (atOpen halfOpen h.smooth_u ht)).2
  have Ux := (ux.add ((Jet.const p 1).div (Jet.fst p) (ne_of_gt hp))).congr mx
  have Uy := uy.congr my
  have tx := (vx.sub ((jet h.smooth_ψ).mul cx)).add ((jet h.smooth_χ).mul bx)
  have ty := (vy.sub ((jet h.smooth_ψ).mul cy)).add ((jet h.smooth_χ).mul by')
  change Jet (twistThetaRho v χ ψ) p _ _ at tx
  change Jet (twistThetaZ v χ ψ) p _ _ at ty
  have e4 := ((Jet.const p 4).mul (jet h.smooth_u)).exp
  have e2 := ((Jet.const p 2).mul (jet h.smooth_u)).exp
  have xx := (Jet.fst p).mul <|
    ((((Ux.pow 2).sub (Uy.pow 2)).add (e4.mul ((tx.pow 2).sub (ty.pow 2)))).add
      (e2.mul ((((cx.pow 2).sub (cy.pow 2)).add (bx.pow 2)).sub (by'.pow 2))))
  have yy := ((Jet.const p 2).mul (Jet.fst p)).mul <|
    (((Ux.mul Uy).add (e4.mul (tx.mul ty))).add (e2.mul ((cx.mul cy).add (bx.mul by'))))
  have xx' := (xx.congr (g := dRho α) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht using h.quad_α_rho t ht)).dx
  have yy' := (yy.congr (g := dZ α) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht
    simpa only [mul_assoc] using h.quad_α_z t ht)).dy
  have hu := h.harmonic_u p hp
  have hv := h.harmonic_v p hp
  have hc := h.harmonic_χ p hp
  have hb := h.harmonic_ψ p hp
  rw [(e4.mul tx).divergence (e4.mul ty)] at hv
  rw [(e2.mul cx).divergence (e2.mul cy)] at hc
  rw [(e2.mul bx).divergence (e2.mul by')] at hb
  have hx := (metricPartials hp (atOpen halfOpen h.smooth_u hp)).1
  have hy := (metricPartials hp (atOpen halfOpen h.smooth_u hp)).2
  change dRho (dRho α) p + dZ (dZ α) p = _
  rw [xx', yy']
  simp only [axisymLaplacian, dRhoRho, dZZ, hx, hy,
    (parts h.smooth_u).2.2, (parts h.smooth_v).2.2, (parts h.smooth_χ).2.2,
    (parts h.smooth_ψ).2.2, twistThetaRho, twistThetaZ,
    Nat.cast_ofNat, Nat.reduceSub, pow_one, zero_mul, mul_zero, one_mul, mul_one,
    add_zero, zero_add, zero_sub] at hu hv hc hb ⊢
  have hn : p.1 ≠ 0 := ne_of_gt hp
  linear_combination (norm := (field_simp [hn]; ring))
    (2*p.1*(dRho u p+1/p.1))*hu +
    (2*p.1*(dRho v p-ψ p*dRho χ p+χ p*dRho ψ p))*hv +
    (2*p.1*dRho χ p)*hc + (2*p.1*dRho ψ p)*hb

/-- Euclidean length of a planar pair. -/
def mag (x y : ℝ) : ℝ := ‖(⟨x,y⟩ : ℂ)‖

theorem mag_sq (x y : ℝ) : mag x y ^ 2 = x^2 + y^2 := by
  rw [mag, Complex.sq_norm, Complex.normSq_apply]
  ring
theorem mag_nonneg (x y : ℝ) : 0 ≤ mag x y := norm_nonneg _

theorem mag_scale (k x y : ℝ) : mag (k*x) (k*y) = |k| * mag x y := by
  have e : (⟨k*x,k*y⟩ : ℂ) = (k : ℂ) * ⟨x,y⟩ := by apply Complex.ext <;> simp
  simp [mag, e, Complex.norm_real, Real.norm_eq_abs]

theorem square_triangle (a b c d : ℂ) :
    ‖a‖ ≤ ‖a+b+c+d‖ + ‖b‖ + ‖c‖ + ‖d‖ := by
  have h := norm_sub_le (a+b+c+d) (b+c+d)
  rw [show a+b+c+d-(b+c+d) = a by abel] at h
  linarith [norm_add_le b c, norm_add_le (b+c) d]

theorem bulkIneq {u v χ ψ w α : Field}
    (h : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    0 ≤ dRhoRho α p + dZZ α p + mag (dRho α p) (dZ α p) / p.1 := by
  have hp' : 0 < p.1 := hp
  let U : ℂ := ⟨dRho (metricU u) p, dZ (metricU u) p⟩
  let V : ℂ := ⟨twistThetaRho v χ ψ p, twistThetaZ v χ ψ p⟩
  let C : ℂ := ⟨dRho χ p, dZ χ p⟩
  let B : ℂ := ⟨dRho ψ p, dZ ψ p⟩
  let h4 := Real.exp (4 * u p)
  let h2 := Real.exp (2 * u p)
  let S := U^2 + (h4:ℂ)*V^2 + (h2:ℂ)*C^2 + (h2:ℂ)*B^2
  have eq : (⟨dRho α p, dZ α p⟩ : ℂ) = (p.1:ℂ) * S := by
    apply Complex.ext
    · simp only [S, U, V, C, B, h4, h2, Complex.mul_re, Complex.mul_im, Complex.add_re,
        Complex.add_im, Complex.ofReal_re, Complex.ofReal_im, pow_two, h.quad_α_rho p hp]
      ring
    · simp only [S, U, V, C, B, h4, h2, Complex.mul_re, Complex.mul_im, Complex.add_re,
        Complex.add_im, Complex.ofReal_re, Complex.ofReal_im, pow_two, h.quad_α_z p hp]
      ring
  have eqn : mag (dRho α p) (dZ α p) / p.1 = ‖S‖ := by
    rw [mag, eq, norm_mul, Complex.norm_real, Real.norm_eq_abs, abs_of_pos hp]
    field_simp [hp'.ne']
  have tri := square_triangle (U^2) ((h4:ℂ)*V^2) ((h2:ℂ)*C^2) ((h2:ℂ)*B^2)
  change _ ≤ ‖S‖ + _ + _ + _ at tri
  simp only [norm_pow, norm_mul, Complex.norm_real, Real.norm_eq_abs] at tri
  have h4pos : 0 < h4 := Real.exp_pos _
  have h2pos : 0 < h2 := Real.exp_pos _
  simp only [abs_of_pos h4pos, abs_of_pos h2pos] at tri
  have ns (x y : ℝ) : ‖(⟨x,y⟩ : ℂ)‖ ^ 2 = x^2+y^2 := mag_sq x y
  simp only [U, V, C, B, ns] at tri
  rw [bulkTrace h hp, eqn]
  dsimp only [h2, h4] at tri h4pos
  nlinarith [mul_nonneg h4pos.le (add_nonneg (sq_nonneg (twistThetaRho v χ ψ p))
    (sq_nonneg (twistThetaZ v χ ψ p)))]

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

def box (ε c d : ℝ) : Set Plane := Ioo (-ε) ε ×ˢ Ioo (c-ε) (d+ε)
def sqCoord (p : Plane) : Plane := (p.1^2,p.2)

theorem boxOpen (ε c d : ℝ) : IsOpen (box ε c d) := isOpen_Ioo.prod isOpen_Ioo
theorem boxMem {ε c d z : ℝ} (he : 0 < ε) (hc : c ≤ z) (hd : z ≤ d) :
    (0,z) ∈ box ε c d := by
  exact ⟨⟨by linarith,he⟩,⟨by linarith,by linarith⟩⟩
theorem continuous_sqCoord : Continuous sqCoord := continuous_fst.pow 2 |>.prodMk continuous_snd
theorem nearBox {ε c d z : ℝ} (he : 0 < ε) (hc : c ≤ z) (hd : z ≤ d) :
    ∀ᶠ p in 𝓝 ((0,z):Plane), sqCoord p ∈ box ε c d := by
  apply (continuous_sqCoord.tendsto _).eventually
  exact (boxOpen _ _ _).mem_nhds (by simpa [sqCoord] using boxMem he hc hd)

def EdgeBelow (f : Field) (z t : ℝ) : Prop :=
  ∀ᶠ p in 𝓝 ((0,z):Plane), p ∈ orbitHalfPlane → f p < t

theorem axisBelow {u v χ ψ w α : Field} {U : ℝ → ℝ} {I : Set ℝ} {v0 c0 b0 z t : ℝ}
    (h : HasSmoothRegularAxisRod u v χ ψ w α U I v0 c0 b0) (hz : z ∈ I) (ht : 0 < t) :
    EdgeBelow α z t := by
  obtain ⟨ε,he,F,G,H,K,W,A,_,_,_,_,_,hA,_,eq⟩ := h z z le_rfl (by simpa using hz)
  have h0 := boxMem he (le_refl z) (le_refl z)
  have h1 : ContinuousAt (fun p : Plane => A (sqCoord p)) (0,z) :=
    ((atOpen (boxOpen _ _ _) hA h0).continuousAt.comp_of_eq
      continuous_sqCoord.continuousAt (by simp [sqCoord]))
  have h2 := (continuousAt_fst.pow 2).mul h1
  have h3 : ∀ᶠ p in 𝓝 ((0,z):Plane), p.1^2*A (sqCoord p) < t :=
    h2.tendsto.eventually_lt_const (by simpa using ht)
  filter_upwards [nearBox he (le_refl z) (le_refl z), h3] with p hp hp' hx
  rw [(eq p.1 p.2 hx hp.1.2 hp.2).2.2.2.2.2]
  exact hp'

theorem horizonBelow {u v χ ψ w α : Field} {a b Ω κ z : ℝ}
    (h : HasSmoothNonExtremalHorizonRod u v χ ψ w α a b Ω κ) (hz : z ∈ Ioo a b) (t : ℝ) :
    EdgeBelow α z t := by
  obtain ⟨ε,he,F,G,H,K,W,A,_,_,_,_,_,hA,_,eq⟩ := h.2.2 z z hz.1 le_rfl hz.2
  have h0 := boxMem he (le_refl z) (le_refl z)
  have h1 : ContinuousAt (fun p : Plane => A (sqCoord p)) (0,z) :=
    ((atOpen (boxOpen _ _ _) hA h0).continuousAt.comp_of_eq
      continuous_sqCoord.continuousAt (by simp [sqCoord]))
  have h2 : ∀ᶠ p in 𝓝 ((0,z):Plane), A (sqCoord p) < A (0,z) + 1 :=
    h1.tendsto.eventually_lt_const (by simp [sqCoord])
  have h3 : ∀ᶠ p in 𝓝 ((0,z):Plane), p.1 < Real.exp (t - A (0,z) - 1) :=
    continuousAt_fst.tendsto.eventually_lt_const (Real.exp_pos _)
  filter_upwards [nearBox he (le_refl z) (le_refl z),h2,h3] with p hp ha hx hxp
  rw [(eq p.1 p.2 hxp hp.1.2 hp.2).2.2.2.2.2]
  have hl := (Real.log_lt_iff_lt_exp hxp).2 hx
  change A (p.1^2, p.2) < _ at ha
  linarith

def displacement (q : ℝ) (p : Plane) : ℂ := ⟨p.2-q,p.1⟩
def radius (q : ℝ) (p : Plane) : ℝ := ‖displacement q p‖
def den (q : ℝ) (p : Plane) : ℝ := p.1^2+(p.2-q)^2

theorem radius_sq (q : ℝ) (p : Plane) : radius q p ^ 2 = den q p := by
  rw [radius, Complex.sq_norm, Complex.normSq_apply]
  dsimp [displacement, den]
  ring

theorem radius_nonneg (q : ℝ) (p : Plane) : 0 ≤ radius q p := norm_nonneg _
theorem radius_cont (q : ℝ) : Continuous (radius q) := by
  unfold radius
  simp only [Complex.norm_def, Complex.normSq_apply, displacement]
  fun_prop

theorem poleBelow {α : Field} {q R C γ : ℝ} {L : ℝ → ℝ}
    (hR : 0 < R) (hγ : 0 < γ) (hL : ∀ θ ∈ Ioo 0 Real.pi, L θ ≤ 0)
    (hh : ∀ r ∈ Ioo 0 R, ∀ θ ∈ Ioo 0 Real.pi,
      |α (r*Real.sin θ,q+r*Real.cos θ) - L θ| ≤ C*r^γ) {t : ℝ} (ht : 0 < t) :
    EdgeBelow α q t := by
  have rzero : radius q (0,q) = 0 := by simp [radius, displacement, Complex.norm_def, Complex.normSq_apply]
  have hsmall : ∀ᶠ p in 𝓝 ((0,q):Plane), radius q p < R :=
    (radius_cont q).continuousAt.tendsto.eventually_lt_const (by simpa [rzero] using hR)
  have cts : ContinuousAt (fun p : Plane => C * radius q p ^ γ) (0,q) :=
    continuousAt_const.mul ((Real.continuousAt_rpow_const _ _ (.inr hγ.le)).comp
      (radius_cont q).continuousAt)
  have err := cts.tendsto.eventually_lt_const (u := t) (by simpa [rzero, hγ.ne'] using ht)
  filter_upwards [hsmall,err] with p hr herr hp
  let d := displacement q p
  have hi : 0 < d.im := hp
  have harg : d.arg ∈ Ioo 0 Real.pi :=
    ⟨lt_of_le_of_ne (Complex.arg_nonneg_iff.mpr hi.le)
      (fun h => hi.ne' (Complex.arg_eq_zero_iff.mp h.symm).2),
      Complex.arg_lt_pi_iff.mpr (Or.inr hi.ne')⟩
  have hpos : 0 < radius q p := by
    apply norm_pos_iff.mpr
    intro ez
    have : d.im = 0 := congrArg Complex.im ez
    linarith
  have h := hh (radius q p) ⟨hpos,hr⟩ d.arg harg
  have ex : radius q p * Real.sin d.arg = p.1 := Complex.norm_mul_sin_arg d
  have ey : q + radius q p * Real.cos d.arg = p.2 := by
    change q + ‖d‖ * Real.cos d.arg = p.2
    rw [Complex.norm_mul_cos_arg]
    dsimp [d,displacement]
    ring
  rw [ex,ey] at h
  linarith [(abs_le.mp h).2, hL d.arg harg]


end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

def kernel (q : ℝ) (p : Plane) : ℝ := p.1 / den q p
def poly (t : ℝ) : ℝ := t^2 + t^3
def barrier (q : ℝ) (p : Plane) : ℝ := poly (kernel q p)

theorem den_pos (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) : 0 < den q p :=
  add_pos_of_pos_of_nonneg (sq_pos_of_pos hp) (sq_nonneg _)

theorem denJet (q : ℝ) (p : Plane) : Jet (den q) p (2*p.1) (2*(p.2-q)) := by
  have j := ((Jet.fst p).pow 2).add (((Jet.snd p).sub (Jet.const p q)).pow 2)
  convert j using 1 <;> first | rfl | norm_num

theorem kernelJet (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    Jet (kernel q) p ((den q p-2*p.1^2)/(den q p)^2) ((-2*p.1*(p.2-q))/(den q p)^2) := by
  have j := (Jet.fst p).div (denJet q p) (den_pos q hp).ne'
  convert j using 1 <;> first | rfl | ring

theorem kernelSmooth (q : ℝ) : SmoothOn (kernel q) orbitHalfPlane := by
  intro p hp
  apply ContDiffAt.contDiffWithinAt
  unfold kernel
  exact contDiffAt_fst.div (by unfold den; fun_prop) (den_pos q hp).ne'

theorem kernelLap (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    dRhoRho (kernel q) p + dZZ (kernel q) p = 0 := by
  have jd := denJet q p
  have hn := (den_pos q hp).ne'
  have xx := ((jd.sub ((Jet.const p 2).mul ((Jet.fst p).pow 2))).div (jd.pow 2)
    (pow_ne_zero 2 hn)).congr (g := dRho (kernel q)) (by
      filter_upwards [halfOpen.mem_nhds hp] with t ht using (kernelJet q ht).dx)
  have yy := ((((Jet.const p (-2)).mul (Jet.fst p)).mul ((Jet.snd p).sub (Jet.const p q))).div
    (jd.pow 2) (pow_ne_zero 2 hn)).congr (g := dZ (kernel q)) (by
      filter_upwards [halfOpen.mem_nhds hp] with t ht using (kernelJet q ht).dy)
  rw [dRhoRho,dZZ,xx.dx,yy.dy]
  dsimp [den] at hn ⊢
  field_simp
  ring

theorem kernelMag (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    mag (dRho (kernel q) p) (dZ (kernel q) p) = 1/den q p := by
  have H := mag_sq (dRho (kernel q) p) (dZ (kernel q) p)
  have eq : dRho (kernel q) p ^ 2 + dZ (kernel q) p ^ 2 = (1 / den q p)^2 := by
    rw [(kernelJet q hp).dx,(kernelJet q hp).dy]
    have hn := (den_pos q hp).ne'
    dsimp [den] at hn ⊢
    field_simp
    ring
  have nn : 0 < 1/den q p := one_div_pos.mpr (den_pos q hp)
  nlinarith only [H, eq, nn, mag_nonneg (dRho (kernel q) p) (dZ (kernel q) p)]

theorem polyJet {f : Field} {p : Plane} {a b : ℝ} (h : Jet f p a b) :
    Jet (fun t => poly (f t)) p ((2*f p+3*(f p)^2)*a) ((2*f p+3*(f p)^2)*b) := by
  convert (h.pow 2).add (h.pow 3) using 1 <;> first | rfl | (norm_num; ring)

theorem barrierJet (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    Jet (barrier q) p ((2*kernel q p+3*kernel q p^2)*dRho (kernel q) p)
      ((2*kernel q p+3*kernel q p^2)*dZ (kernel q) p) :=
  polyJet (Jet.ofSmooth (atOpen halfOpen (kernelSmooth q) hp))

theorem barrierSmooth (q : ℝ) : SmoothOn (barrier q) orbitHalfPlane :=
  ((kernelSmooth q).pow 2).add ((kernelSmooth q).pow 3)

theorem strictBarrier (q : ℝ) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    0 < dRhoRho (barrier q) p + dZZ (barrier q) p -
      mag (dRho (barrier q) p) (dZ (barrier q) p) / p.1 := by
  have h := Jet.ofSmooth (atOpen halfOpen (kernelSmooth q) hp)
  have g := ((Jet.const p 2).mul h).add ((Jet.const p 3).mul (h.pow 2))
  have pr := partials halfOpen (kernelSmooth q) hp
  have xx := (g.mul (Jet.ofSmooth pr.1)).congr (g := dRho (barrier q)) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht using (barrierJet q ht).dx)
  have yy := (g.mul (Jet.ofSmooth pr.2.1)).congr (g := dZ (barrier q)) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht using (barrierJet q ht).dy)
  have hp' : 0 < p.1 := hp
  have hK : 0 < kernel q p := div_pos hp' (den_pos q hp)
  have hg : 0 < 2*kernel q p + 3*kernel q p^2 := by positivity
  have hL := kernelLap q hp
  have hN := mag_sq (dRho (kernel q) p) (dZ (kernel q) p)
  rw [kernelMag q hp] at hN
  have tr : dRhoRho (barrier q) p + dZZ (barrier q) p =
      (2+6*kernel q p)*(1/den q p)^2 := by
    rw [dRhoRho,dZZ,xx.dx,yy.dy]
    unfold dRhoRho dZZ at hL
    dsimp
    linear_combination (2*kernel q p+3*kernel q p^2)*hL - (2+6*kernel q p)*hN
  rw [tr,(barrierJet q hp).dx,(barrierJet q hp).dy,mag_scale,abs_of_pos hg,kernelMag q hp]
  dsimp [kernel]
  have hd := den_pos q hp
  field_simp
  nlinarith only [hp', hd, mul_pos hp' hd, sq_pos_of_pos hp']

theorem linJet (c : ℝ) {f g : Field} {p : Plane} (hf : SmoothAt f p) (hg : SmoothAt g p) :
    Jet (fun t => f t+c*g t) p (dRho f p+c*dRho g p) (dZ f p+c*dZ g p) := by
  simpa only [zero_mul,zero_add] using
    (Jet.ofSmooth hf).add ((Jet.const p c).mul (Jet.ofSmooth hg))

theorem linTrace (c : ℝ) {f g : Field} (hf : SmoothOn f orbitHalfPlane) (hg : SmoothOn g orbitHalfPlane)
    {p : Plane} (hp : p ∈ orbitHalfPlane) :
    dRhoRho (fun t => f t+c*g t) p + dZZ (fun t => f t+c*g t) p =
    dRhoRho f p + dZZ f p + c*(dRhoRho g p+dZZ g p) := by
  have F := partials halfOpen hf hp
  have G := partials halfOpen hg hp
  have J {t : Plane} (ht : t ∈ orbitHalfPlane) := linJet c (atOpen halfOpen hf ht) (atOpen halfOpen hg ht)
  have xx := ((linJet c F.1 G.1).congr (g := dRho (fun t => f t+c*g t)) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht using (J ht).dx)).dx
  have yy := ((linJet c F.2.1 G.2.1).congr (g := dZ (fun t => f t+c*g t)) (by
    filter_upwards [halfOpen.mem_nhds hp] with t ht using (J ht).dy)).dy
  simp only [dRhoRho,dZZ,xx,yy]
  ring

theorem noBarrierMax {u v χ ψ w α : Field}
    (fields : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α) (q : ℝ)
    {c : ℝ} (hc : 0 < c) {p : Plane} (hp : p ∈ orbitHalfPlane) :
    ¬ IsLocalMax (fun t => α t + c*barrier q t) p := by
  intro hm
  have fa := fields.smooth_α
  have hs := barrierSmooth q
  have a := atOpen halfOpen fa hp
  have b := atOpen halfOpen hs hp
  have h := maxPartials hm (a.continuousAt.add (continuousAt_const.mul b.continuousAt))
  have j := linJet c a b
  have ex : dRho α p = -c*dRho (barrier q) p := by linarith [h.1, j.dx]
  have ey : dZ α p = -c*dZ (barrier q) p := by linarith [h.2.1, j.dy]
  have hi := bulkIneq fields hp
  rw [ex,ey,mag_scale,abs_neg,abs_of_pos hc, mul_div_assoc] at hi
  have hn := strictBarrier q hp
  have ht := linTrace c fa hs hp
  linarith [h.2.2.1,h.2.2.2, mul_pos hc hn]

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

theorem dist_le_radius (q : ℝ) (p : Plane) : dist p ((0,q):Plane) ≤ radius q p := by
  rw [dist_eq_norm,Prod.norm_def]
  apply max_le
  · simpa [Real.norm_eq_abs, displacement, radius] using Complex.abs_im_le_norm (displacement q p)
  · simpa [Real.norm_eq_abs, displacement, radius] using Complex.abs_re_le_norm (displacement q p)

theorem radiusInfinity (q : ℝ) : Tendsto (radius q) (cocompact Plane) atTop := by
  refine tendsto_atTop.mpr fun R => ?_
  filter_upwards [(tendsto_norm_cocompact_atTop (E := Plane)).eventually_ge_atTop (R+|q|)]
    with p hp
  have h := dist_triangle p ((0,q):Plane) 0
  have hn0 : ‖((0,q):Plane)‖ = |q| := by simp [Prod.norm_def, Real.norm_eq_abs]
  rw [dist_zero_right,dist_zero_right,hn0] at h
  linarith [dist_le_radius q p]

theorem alphaInfinity {u v χ ψ w α : Field}
    (flat : IsAsymptoticallyFlatWeylPapapetrou u v χ ψ w α) {t : ℝ} (ht : 0 < t) :
    ∀ᶠ p in cocompact Plane, p ∈ orbitHalfPlane → α p < t := by
  obtain ⟨R,hR,C,hC,h⟩ := flat
  have lim : Tendsto (fun p => C*((radius 0 p)⁻¹)^2) (cocompact Plane) (𝓝 0) := by
    simpa using (tendsto_const_nhds (x := C)).mul
      ((tendsto_inv_atTop_zero.comp (radiusInfinity 0)).pow 2)
  filter_upwards [(radiusInfinity 0).eventually_ge_atTop R,lim.eventually_lt_const ht] with p hr he hp
  have eq : Real.sqrt (p.1^2+p.2^2) = radius 0 p := by
    rw [← Real.sqrt_sq (radius_nonneg 0 p), radius_sq]
    simp [den]
  have hi := (h p hp (by simpa only [eq] using hr)).2.2.1
  rw [eq] at hi
  rw [div_eq_mul_inv, ← inv_pow] at hi
  exact lt_of_le_of_lt ((le_abs_self _).trans hi) he

/-- For each positive tolerance there are arbitrarily large semicircles on
which the field is below that tolerance. Values between the chosen
semicircles are unrestricted. -/
def HasUpperExhaustion (f : Field) : Prop :=
  ∀ R t : ℝ, 0 < t → ∃ L > R, ∀ p ∈ orbitHalfPlane, radius 0 p = L → f p < t

theorem outsideRadius {P : Plane → Prop} (h : ∀ᶠ p in cocompact Plane, P p) :
    ∃ R : ℝ, ∀ p : Plane, R < radius 0 p → P p := by
  obtain ⟨K,hK,hsub⟩ := mem_cocompact.mp h
  obtain ⟨R,hR⟩ := (hK.image (radius_cont 0)).bddAbove
  exact ⟨R,fun p hp => hsub (fun hk => hp.not_ge (hR ⟨p,hk,rfl⟩))⟩

theorem upperExhaustionOfTail {f : Field}
    (tail : ∀ t > 0, ∀ᶠ p in cocompact Plane, p ∈ orbitHalfPlane → f p < t) :
    HasUpperExhaustion f := by
  intro R t ht
  obtain ⟨A,hA⟩ := outsideRadius (tail t ht)
  refine ⟨max R A+1,by linarith [le_max_left R A], ?_⟩
  intro p hp hL
  exact hA p (by rw [hL]; linarith [le_max_right R A]) hp

/-- A positive value yields a positive local maximum inside a sufficiently
large comparison semicircle when the finite boundary upper limits are zero
or negative. -/
theorem nonposOfNoMax {f : Field} (cf : ContinuousOn f orbitHalfPlane)
    (edges : ∀ z t : ℝ, 0 < t → EdgeBelow f z t)
    (shells : HasUpperExhaustion f)
    (nm : ∀ p ∈ orbitHalfPlane, 0 < f p → ¬ IsLocalMax f p) :
    ∀ p ∈ orbitHalfPlane, f p ≤ 0 := by
  intro p hp
  by_contra! hpos
  let t := f p/2
  have ht : 0 < t := half_pos hpos
  have ht' : t < f p := half_lt_self hpos
  let S := {z : Plane | z ∈ orbitHalfPlane ∧ t ≤ f z}
  have hcl : IsClosed S := by
    rw [← isOpen_compl_iff, isOpen_iff_mem_nhds]
    intro z hz
    rcases lt_trichotomy z.1 0 with hn|h0|hpz
    · filter_upwards [continuousAt_fst.tendsto.eventually_lt_const hn] with a ha
      exact fun (hs : a ∈ S) => (not_lt_of_ge (le_of_lt hs.1)) ha
    · have e : ((0,z.2):Plane) = z := Prod.ext h0.symm rfl
      have h := edges z.2 t ht
      unfold EdgeBelow at h
      rw [e] at h
      filter_upwards [h] with a ha
      exact fun (hs : a ∈ S) => (ha hs.1).not_ge hs.2
    · have hlt : f z < t := lt_of_not_ge fun hl => hz ⟨hpz,hl⟩
      have hct := (cf z hpz).continuousAt (halfOpen.mem_nhds hpz)
      filter_upwards [hct.tendsto.eventually_lt_const hlt] with a ha
      exact fun (hs : a ∈ S) => ha.not_ge hs.2
  obtain ⟨L,hL,cap⟩ := shells (radius 0 p) t ht
  let K := S ∩ {z : Plane | radius 0 z ≤ L}
  have hclosed : IsClosed K := hcl.inter (isClosed_le (radius_cont 0) continuous_const)
  have hcomp : IsCompact K := (isCompact_closedBall (0 : Plane) L).of_isClosed_subset
    hclosed (fun z hz => (dist_le_radius 0 z).trans hz.2)
  have pK : p ∈ K := ⟨⟨hp,ht'.le⟩,hL.le⟩
  obtain ⟨a,ha,hm⟩ := hcomp.exists_isMaxOn ⟨p,pK⟩ (cf.mono (fun _ h => h.1.1))
  have hta := ht'.trans_le (isMaxOn_iff.mp hm p pK)
  have inside : radius 0 a < L := lt_of_le_of_ne ha.2 (fun h => (cap a ha.1.1 h).not_ge ha.1.2)
  have ac := (cf a ha.1.1).continuousAt (halfOpen.mem_nhds ha.1.1)
  have Knh : K ∈ 𝓝 a := by
    filter_upwards [halfOpen.mem_nhds ha.1.1, ac.tendsto.eventually (lt_mem_nhds hta),
      (radius_cont 0).continuousAt.tendsto.eventually_lt_const inside] with x hx htx hrad
    exact ⟨⟨hx,htx.le⟩,hrad.le⟩
  exact nm a ha.1.1 (ht.trans hta) (hm.isLocalMax Knh)

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

/-- Extending the kernel across the excised half-disk makes the maximum
principle apply on a fixed half-plane. -/
def capDen (q δ : ℝ) (p : Plane) := max (den q p) (δ^2)
def capKernel (q δ : ℝ) (p : Plane) := p.1 / capDen q δ p
theorem capDen_pos (q : ℝ) {δ : ℝ} (hδ : 0 < δ) (p : Plane) : 0 < capDen q δ p :=
  (sq_pos_of_pos hδ).trans_le (le_max_right _ _)
theorem capDen_cont (q δ : ℝ) : Continuous (capDen q δ) := by unfold capDen den; fun_prop
theorem capKernel_cont (q : ℝ) {δ : ℝ} (hδ : 0 < δ) : Continuous (capKernel q δ) :=
  continuous_fst.div (capDen_cont q δ) (fun p => (capDen_pos q hδ p).ne')
theorem capKernelInfinity (q : ℝ) {δ : ℝ} (hδ : 0 < δ) :
    Tendsto (capKernel q δ) (cocompact Plane) (𝓝 0) := by
  apply squeeze_zero_norm' _ (tendsto_inv_atTop_zero.comp (radiusInfinity q))
  filter_upwards [(radiusInfinity q).eventually_gt_atTop 0] with p hp
  have hd := capDen_pos q hδ p
  rw [Real.norm_eq_abs,capKernel,abs_div,abs_of_pos hd, div_le_iff₀ hd]
  calc |p.1| ≤ radius q p := Complex.abs_im_le_norm (displacement q p)
       _ = (radius q p)⁻¹ * den q p := by rw [←radius_sq]; field_simp
       _ ≤ (radius q p)⁻¹ * capDen q δ p :=
         mul_le_mul_of_nonneg_left (le_max_left _ _) (inv_nonneg.mpr hp.le)

/-- One smooth finite axis interval. The conformal factor supplied to this
structure has had this interval's constant defect subtracted. Only the
one-sided bounds on the axis lapse are needed at the adjacent poles. -/
structure AxisInterval (u v χ ψ w α : Field) (U_axis : ℝ → ℝ) where
  left : ℝ
  right : ℝ
  ordered : left < right
  v0 : ℝ
  χ0 : ℝ
  ψ0 : ℝ
  regular : HasSmoothRegularAxisRod u v χ ψ w α U_axis (Ioo left right) v0 χ0 ψ0
  left_pole : ∃ R > 0, ∃ C : ℝ, ∀ z ∈ Ioo left (left+R),
    |U_axis z - (1/2 : ℝ)*Real.log (|z-left|)| ≤ C
  right_pole : ∃ R > 0, ∃ C : ℝ, ∀ z ∈ Ioo (right-R) right,
    |U_axis z - (1/2 : ℝ)*Real.log (|z-right|)| ≤ C

/-- Data used in the maximum argument at a putatively largest finite defect.
The normalization subtracts that defect from α. Upper bounds hold at finite
boundary points and along an exhaustion by semicircles. A single horizon
provides the source for the comparison. -/
structure NormalizedAxisInterval where
  u : Field
  v : Field
  χ : Field
  ψ : Field
  w : Field
  α : Field
  U_axis : ℝ → ℝ
  gap : AxisInterval u v χ ψ w α U_axis
  field_equations : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α
  edges : ∀ z t : ℝ, 0 < t → EdgeBelow α z t
  infinity : HasUpperExhaustion α
  source : ∃ q, EdgeBelow α q (-1)

theorem quadraticBound (D : NormalizedAxisInterval) :
    ∃ W : Field, Continuous W ∧ (∀ p, 0 < W p) ∧
      ∀ p ∈ orbitHalfPlane, D.α p + p.1^2 * W p ≤ 0 := by
  obtain ⟨q,hq⟩ := D.source
  obtain ⟨e,he,heball⟩ := Metric.mem_nhds_iff.mp hq
  let δ := e/2
  have hd : 0 < δ := half_pos he
  let L := 1/δ
  have hL : 0 < L := one_div_pos.mpr hd
  have hpoly : 0 ≤ poly L := by dsimp [poly]; positivity
  let c := (1+poly L)⁻¹
  have hden : 0 < 1+poly L := by linarith
  have hc : 0 < c := inv_pos.mpr hden
  have hprod : c*poly L < 1 := by
    change (1+poly L)⁻¹*poly L < 1
    rw [← div_eq_inv_mul, div_lt_one hden]
    linarith
  let k := capKernel q δ
  let h : Field := fun p => D.α p + c*poly (k p)
  have kc : Continuous k := capKernel_cont q hd
  have added : Continuous (fun p => c * poly (k p)) := continuous_const.mul
    ((kc.pow 2).add (kc.pow 3))
  have localneg (p : Plane) (hp : p ∈ orbitHalfPlane) (hin : den q p ≤ δ^2) : h p < 0 := by
    have hr : radius q p ≤ δ := by nlinarith only [hin, radius_sq q p, hd]
    have hb : p ∈ Metric.ball ((0,q):Plane) e :=
      (dist_le_radius q p).trans_lt (hr.trans_lt (half_lt_self he))
    have ha : D.α p < -1 := heball hb hp
    have hx : p.1 ≤ δ := (le_abs_self _).trans ((Complex.abs_im_le_norm (displacement q p)).trans hr)
    have hk0 : 0 ≤ k p := div_nonneg (le_of_lt hp) (capDen_pos q hd p).le
    have hk : k p ≤ L := by
      change p.1 / max (den q p) (δ^2) ≤ 1/δ
      rw [max_eq_right hin, div_le_div_iff₀ (sq_pos_of_pos hd) hd]
      nlinarith [mul_le_mul_of_nonneg_right hx hd.le]
    have hpol : poly (k p) ≤ poly L := by unfold poly; gcongr
    dsimp only [h]
    linarith [mul_le_mul_of_nonneg_left hpol hc.le]
  have hnp : ∀ p ∈ orbitHalfPlane, h p ≤ 0 := by
    apply nonposOfNoMax (f := h) (D.field_equations.smooth_α.continuousOn.add added.continuousOn)
    · intro z t ht
      have zero : c*poly (k (0,z)) = 0 := by simp [k,capKernel,poly]
      have sm := added.continuousAt.tendsto.eventually_lt_const
        (show c*poly (k (0,z)) < t/2 by rw [zero]; exact half_pos ht)
      filter_upwards [D.edges z _ (half_pos ht),sm] with p ha hsmall hp
      dsimp only [h]
      linarith [ha hp]
    · intro R t ht
      have lim := capKernelInfinity q hd
      have sl : Tendsto (fun p => c*poly (k p)) (cocompact Plane) (𝓝 0) := by
        simpa [poly,k] using (tendsto_const_nhds (x := c)).mul ((lim.pow 2).add (lim.pow 3))
      obtain ⟨R',small⟩ := outsideRadius (sl.eventually_lt_const (half_pos ht))
      obtain ⟨L,hL,cap⟩ := D.infinity (max R R') (t/2) (half_pos ht)
      refine ⟨L, (le_max_left R R').trans_lt hL, ?_⟩
      intro p hp hr
      have hs := small p (by rw [hr]; exact (le_max_right R R').trans_lt hL)
      dsimp only [h]
      linarith [cap p hp hr]
    · intro p hp hpos hm
      have hout : δ^2 < den q p := lt_of_not_ge fun hin => (localneg p hp hin).not_gt hpos
      have ds : Continuous (den q) := by unfold den; fun_prop
      apply noBarrierMax D.field_equations q hc hp
      apply hm.congr
      filter_upwards [ds.continuousAt.tendsto.eventually (lt_mem_nhds hout)] with x hx
      simp [h,k,capKernel,capDen,barrier,kernel,max_eq_left hx.le]
  refine ⟨fun p => c/(capDen q δ p)^2, continuous_const.div ((capDen_cont q δ).pow 2)
    (fun p => pow_ne_zero 2 (capDen_pos q hd p).ne'), fun p => div_pos hc (sq_pos_of_pos (capDen_pos q hd p)), ?_⟩
  intro p hp
  have hk0 : 0 ≤ k p := div_nonneg (le_of_lt hp) (capDen_pos q hd p).le
  have hsum := hnp p hp
  change D.α p + c*((k p)^2+(k p)^3) ≤ 0 at hsum
  have heq : p.1^2*(c/(capDen q δ p)^2) = c*(k p)^2 := by
    dsimp only [k,capKernel]
    rw [div_pow]
    ring
  rw [heq]
  linarith [mul_nonneg hc.le (pow_nonneg hk0 3)]

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

/-- A smooth chart about one interior point of a regular rod, in the
coordinates (rho squared, z). All claims about raw fields are made off axis. -/
structure AxisChart (D : NormalizedAxisInterval) (z : ℝ) where
  O : Set Plane
  opn : IsOpen O
  mem : (0,z) ∈ O
  F : Field
  G : Field
  H : Field
  K : Field
  A : Field
  regF : SmoothOn F O
  regG : SmoothOn G O
  regH : SmoothOn H O
  regK : SmoothOn K O
  regA : SmoothOn A O
  trace : (fun y => F (0,y)) =ᶠ[𝓝 z] D.U_axis
  eqs : ∀ p ∈ orbitHalfPlane, sqCoord p ∈ O →
    metricU D.u p = F (sqCoord p) ∧
    D.χ p = D.gap.χ0 + p.1^2*H (sqCoord p) ∧
    D.ψ p = D.gap.ψ0 + p.1^2*K (sqCoord p) ∧
    D.v p = D.gap.v0 + D.gap.ψ0*(p.1^2*H (sqCoord p)) - D.gap.χ0*(p.1^2*K (sqCoord p)) +
      (p.1^2)^2*G (sqCoord p) ∧
    D.α p = p.1^2*A (sqCoord p)

theorem middleChart (D : NormalizedAxisInterval) {z : ℝ}
    (hz : z ∈ Ioo D.gap.left D.gap.right) : Nonempty (AxisChart D z) := by
  let l := (D.gap.left+z)/2
  let r := (z+D.gap.right)/2
  have h1 : D.gap.left < l := by dsimp [l]; linarith [hz.1]
  have h2 : l < z := by dsimp [l]; linarith [hz.1]
  have h3 : z < r := by dsimp [r]; linarith [hz.2]
  have h4 : r < D.gap.right := by dsimp [r]; linarith [hz.2]
  obtain ⟨ε,he,F,G,H,K,W,A,hF,hG,hH,hK,_,hA,tr,eq⟩ :=
    D.gap.regular l r (h2.le.trans h3.le) (by
      intro y hy; exact ⟨h1.trans_le hy.1,hy.2.trans_lt h4⟩)
  refine ⟨⟨box ε l r,boxOpen _ _ _,boxMem he h2.le h3.le,
    F,G,H,K,A,hF,hG,hH,hK,hA,?_,?_⟩⟩
  · filter_upwards [Icc_mem_nhds h2 h3] with y hy using (tr y hy).symm
  · intro p hp hsq
    obtain ⟨hU,hv,hc,hb,_,ha⟩ := eq p.1 p.2 hp hsq.1.2 hsq.2
    refine ⟨hU,?_,?_,?_,ha⟩
    · dsimp [sqCoord]; linarith
    · dsimp [sqCoord]; linarith
    · dsimp [sqCoord]; rw [hc,hb] at hv
      linear_combination hv

theorem axisContinuous (D : NormalizedAxisInterval) {z : ℝ}
    (hz : z ∈ Ioo D.gap.left D.gap.right) : ContinuousAt D.U_axis z := by
  obtain ⟨a⟩ := middleChart D hz
  have c := (atOpen a.opn a.regF a.mem).continuousAt.comp
    (continuousAt_const.prodMk (continuousAt_id (x := z)))
  exact c.congr_of_eventuallyEq a.trace.symm

theorem poleDistance {R d : ℝ} (hR : 0 < R) (hd : 0 < d) (C v : ℝ) :
    ∃ e > 0, e < R ∧ e < d ∧ (1/2 : ℝ)*Real.log e+C < v := by
  let B := min R (min d (Real.exp (2*(v-C))))
  have hp : 0 < B := lt_min hR (lt_min hd (Real.exp_pos _))
  have hl : B/2 < R := (half_lt_self hp).trans_le (min_le_left _ _)
  have hr : B/2 < d := (half_lt_self hp).trans_le ((min_le_right _ _).trans (min_le_left _ _))
  have he : B/2 < Real.exp (2*(v-C)) :=
    (half_lt_self hp).trans_le ((min_le_right _ _).trans (min_le_right _ _))
  refine ⟨B/2,half_pos hp,hl,hr,?_⟩
  linarith [(Real.log_lt_iff_lt_exp (half_pos hp)).mpr he]

theorem middleMaximum (D : NormalizedAxisInterval) :
    ∃ z ∈ Ioo D.gap.left D.gap.right, IsLocalMax D.U_axis z := by
  let m := (D.gap.left+D.gap.right)/2
  have h1 : D.gap.left < m := by dsimp [m]; linarith [D.gap.ordered]
  have h2 : m < D.gap.right := by dsimp [m]; linarith [D.gap.ordered]
  obtain ⟨R,hR,C,hl⟩ := D.gap.left_pole
  obtain ⟨S,hS,B,hr⟩ := D.gap.right_pole
  obtain ⟨e,he,heR,hem,heval⟩ := poleDistance hR (sub_pos.mpr h1) C (D.U_axis m)
  obtain ⟨d,hd,hdS,hdm,hdval⟩ := poleDistance hS (sub_pos.mpr h2) B (D.U_axis m)
  let l := D.gap.left+e
  let r := D.gap.right-d
  have hleft : D.gap.left < l := by dsimp [l]; linarith
  have hright : r < D.gap.right := by dsimp [r]; linarith
  have hlm : l < m := by dsimp [l]; linarith
  have hmr : m < r := by dsimp [r]; linarith
  have vl := (abs_le.mp (hl l ⟨hleft,by dsimp [l]; linarith⟩)).2
  have vr := (abs_le.mp (hr r ⟨by dsimp [r]; linarith,hright⟩)).2
  rw [show |l-D.gap.left| = e by simp [l,abs_of_pos he]] at vl
  rw [show |r-D.gap.right| = d by simp [r,abs_of_pos hd]] at vr
  have middle : ∀ x ∈ Icc l r, x ∈ Ioo D.gap.left D.gap.right :=
    fun x hx => ⟨hleft.trans_le hx.1,hx.2.trans_lt hright⟩
  have hm : m ∈ Icc l r := ⟨hlm.le,hmr.le⟩
  obtain ⟨z,hz,mx⟩ := isCompact_Icc.exists_isMaxOn ⟨m,hm⟩
    (fun x hx => (axisContinuous D (middle x hx)).continuousWithinAt)
  have zm := isMaxOn_iff.mp mx m hm
  have hzl : l < z := lt_of_le_of_ne hz.1 (by rintro rfl; linarith)
  have hzr : z < r := lt_of_le_of_ne hz.2 (by rintro rfl; linarith)
  exact ⟨z,middle z hz,mx.isLocalMax (Icc_mem_nhds hzl hzr)⟩

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

theorem sqPullJet {f : Field} {p : Plane} (h : SmoothAt f (sqCoord p)) :
    Jet (fun t => f (sqCoord t)) p (dRho f (sqCoord p)*(2*p.1)) (dZ f (sqCoord p)) := by
  have j := Jet.ofSmooth h
  have ds : HasDerivAt (fun t : ℝ => t^2) (2*p.1) p.1 := by
    simpa using hasDerivAt_pow 2 p.1
  exact ⟨j.x.comp (h := fun t : ℝ => t^2) p.1 ds, j.y⟩

theorem weightExp {u : Field} {p : Plane} (hp : p ∈ orbitHalfPlane) {F : ℝ}
    (h : metricU u p = F) (n : ℕ) :
    Real.exp (n*u p) = Real.exp (n*F)/p.1^n := by
  have e : u p = F - Real.log p.1 := by unfold metricU at h; linarith
  rw [e, mul_sub, Real.exp_sub, Real.exp_nat_mul (Real.log p.1), Real.exp_log hp]

/-- Sum of the normal derivative of alpha divided by rho and the nonnegative
tangential energies; all apparent singular weights have cancelled. -/
def axisTest {D : NormalizedAxisInterval} {z : ℝ}
    (a : AxisChart D z) (s : Plane) : ℝ :=
  2*a.A s + 2*s.1*dRho a.A s + (dZ a.F s)^2 +
    Real.exp (4*a.F s)*s.1^2*(dZ a.G s-a.K s*dZ a.H s+a.H s*dZ a.K s)^2 +
    Real.exp (2*a.F s)*s.1*((dZ a.H s)^2+(dZ a.K s)^2)

theorem axisTestCont {D : NormalizedAxisInterval} {z : ℝ}
    (a : AxisChart D z) : ContinuousAt (axisTest a) (0,z) := by
  have ca := (atOpen a.opn a.regA a.mem).continuousAt
  have cf := (atOpen a.opn a.regF a.mem).continuousAt
  have ch := (atOpen a.opn a.regH a.mem).continuousAt
  have ck := (atOpen a.opn a.regK a.mem).continuousAt
  have cda := (partials a.opn a.regA a.mem).1.continuousAt
  have cdf := (partials a.opn a.regF a.mem).2.1.continuousAt
  have cdg := (partials a.opn a.regG a.mem).2.1.continuousAt
  have cdh := (partials a.opn a.regH a.mem).2.1.continuousAt
  have cdk := (partials a.opn a.regK a.mem).2.1.continuousAt
  have twist := (cdg.sub (ck.mul cdh)).add (ch.mul cdk)
  have normal : ContinuousAt (fun s : Plane => 2*a.A s+2*s.1*dRho a.A s) (0,z) :=
    (continuousAt_const.mul ca).add ((continuousAt_const.mul continuousAt_fst).mul cda)
  have ce (n : ℝ) : ContinuousAt (fun s => Real.exp (n*a.F s)) (0,z) :=
    Real.continuous_exp.continuousAt.comp (continuousAt_const.mul cf)
  unfold axisTest
  refine ((normal.add (cdf.pow 2)).add ?_).add ?_
  · exact ((ce 4).mul (continuousAt_fst.pow 2)).mul (twist.pow 2)
  · exact ((ce 2).mul continuousAt_fst).mul ((cdh.pow 2).add (cdk.pow 2))

theorem axisTestNonneg {D : NormalizedAxisInterval} {z : ℝ}
    (a : AxisChart D z) {p : Plane} (hp : p ∈ orbitHalfPlane) (hs : sqCoord p ∈ a.O) :
    0 ≤ axisTest a (sqCoord p) := by
  have xs := (Jet.fst p).pow 2
  have pull {f : Field} (h : SmoothOn f a.O) := sqPullJet (atOpen a.opn h hs)
  have near : ∀ᶠ t in 𝓝 p, t ∈ orbitHalfPlane ∧ sqCoord t ∈ a.O := by
    filter_upwards [halfOpen.mem_nhds hp,continuous_sqCoord.continuousAt.tendsto.eventually (a.opn.mem_nhds hs)] with t h1 h2
    exact ⟨h1,h2⟩
  have ju := (pull a.regF).congr (g := metricU D.u) (by
    filter_upwards [near] with t ht using (a.eqs t ht.1 ht.2).1)
  have H := xs.mul (pull a.regH)
  have K := xs.mul (pull a.regK)
  have jc := ((Jet.const p D.gap.χ0).add H).congr (g := D.χ) (by
    filter_upwards [near] with t ht using (a.eqs t ht.1 ht.2).2.1)
  have jb := ((Jet.const p D.gap.ψ0).add K).congr (g := D.ψ) (by
    filter_upwards [near] with t ht using (a.eqs t ht.1 ht.2).2.2.1)
  have jv := ((((Jet.const p D.gap.v0).add ((Jet.const p D.gap.ψ0).mul H)).sub
    ((Jet.const p D.gap.χ0).mul K)).add ((xs.pow 2).mul (pull a.regG))).congr (g := D.v) (by
      filter_upwards [near] with t ht using (a.eqs t ht.1 ht.2).2.2.2.1)
  have ja := (xs.mul (pull a.regA)).congr (g := D.α) (by
    filter_upwards [near] with t ht using (a.eqs t ht.1 ht.2).2.2.2.2)
  have cy : dZ D.χ p = p.1^2*dZ a.H (sqCoord p) := by simpa using jc.dy
  have by' : dZ D.ψ p = p.1^2*dZ a.K (sqCoord p) := by simpa using jb.dy
  have vals := a.eqs p hp hs
  have ty : twistThetaZ D.v D.χ D.ψ p = (p.1^2)^2*
      (dZ a.G (sqCoord p)-a.K (sqCoord p)*dZ a.H (sqCoord p)+a.H (sqCoord p)*dZ a.K (sqCoord p)) := by
    rw [twistThetaZ,jv.dy,cy,by',vals.2.1,vals.2.2.1]
    ring
  have xp : 0 < p.1 := hp
  have raw : 0 ≤ dRho D.α p / p.1 + dZ (metricU D.u) p ^ 2 +
      Real.exp (4*D.u p) * twistThetaZ D.v D.χ D.ψ p ^ 2 +
      Real.exp (2*D.u p) * (dZ D.χ p ^ 2+dZ D.ψ p ^ 2) := by
    rw [D.field_equations.quad_α_rho p hp, mul_div_cancel_left₀ _ xp.ne']
    nlinarith only [sq_nonneg (dRho (metricU D.u) p),
      mul_nonneg (Real.exp_pos (4*D.u p)).le (sq_nonneg (twistThetaRho D.v D.χ D.ψ p)),
      mul_nonneg (Real.exp_pos (2*D.u p)).le
        (add_nonneg (sq_nonneg (dRho D.χ p)) (sq_nonneg (dRho D.ψ p)))]
  have e2 : Real.exp (2*D.u p) = Real.exp (2*a.F (sqCoord p))/p.1^2 := weightExp hp vals.1 2
  have e4 : Real.exp (4*D.u p) = Real.exp (4*a.F (sqCoord p))/p.1^4 := weightExp hp vals.1 4
  rw [ja.dx,ju.dy,ty,cy,by',e2,e4] at raw
  convert raw using 1
  dsimp [axisTest,sqCoord]
  field_simp

theorem contradictionAtMaximum (D : NormalizedAxisInterval) {z : ℝ}
    (a : AxisChart D z) (mx : IsLocalMax D.U_axis z) : False := by
  obtain ⟨W,cW,posW,bound⟩ := quadraticBound D
  have df : dZ a.F (0,z) = 0 := a.trace.deriv_eq.trans mx.deriv_eq_zero
  have xt : Tendsto (fun x : ℝ => (x,z)) (𝓝[>] 0) (𝓝 ((0,z):Plane)) :=
    (continuousAt_id.prodMk continuousAt_const).tendsto.mono_left nhdsWithin_le_nhds
  have st : Tendsto (fun x : ℝ => sqCoord (x,z)) (𝓝[>] 0) (𝓝 ((0,z):Plane)) := by
    have e : sqCoord (0,z) = (0,z) := by simp [sqCoord]
    exact e ▸ (continuous_sqCoord.tendsto _).comp xt
  have dom := st.eventually (a.opn.mem_nhds a.mem)
  have xp : ∀ᶠ x : ℝ in 𝓝[>] 0, 0 < x := self_mem_nhdsWithin
  have good : 0 ≤ axisTest a (0,z) :=
    ge_of_tendsto ((axisTestCont a).tendsto.comp st) (by
      filter_upwards [dom,xp] with x hxO hx
      exact axisTestNonneg a hx hxO)
  simp [axisTest,df] at good
  have ca := (atOpen a.opn a.regA a.mem).continuousAt
  have bad : a.A (0,z)+W (0,z) ≤ 0 :=
    le_of_tendsto ((ca.tendsto.comp st).add ((cW.tendsto _).comp xt)) (by
      filter_upwards [dom,xp] with x hxO hx
      have h := bound (x,z) hx
      rw [(a.eqs (x,z) hx hxO).2.2.2.2] at h
      apply nonpos_of_mul_nonpos_right (a := x^2) _ (sq_pos_of_pos hx)
      change x^2 * (a.A (sqCoord (x,z)) + W (x,z)) ≤ 0
      simpa only [mul_add] using h)
  linarith [posW (0,z)]

end
end PC27

namespace PC27
open Set Filter Topology
noncomputable section

theorem impossibleMaximalInterval (D : NormalizedAxisInterval) : False := by
  obtain ⟨z,hz,mx⟩ := middleMaximum D
  obtain ⟨a⟩ := middleChart D hz
  exact contradictionAtMaximum D a mx

/-- Adding a constant to the choice of origin for α preserves the interior
equations. This lemma uses the normalization α-b. -/
theorem subtractDefect {u v χ ψ w α : Field}
    (fields : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α) (b : ℝ) :
    IsElectrovacuumWeylPapapetrouSolution u v χ ψ w (fun p => α p-b) where
  smooth_u := fields.smooth_u
  smooth_v := fields.smooth_v
  smooth_χ := fields.smooth_χ
  smooth_ψ := fields.smooth_ψ
  smooth_w := fields.smooth_w
  smooth_α := fields.smooth_α.sub contDiffOn_const
  harmonic_u := fields.harmonic_u
  harmonic_v := fields.harmonic_v
  harmonic_χ := fields.harmonic_χ
  harmonic_ψ := fields.harmonic_ψ
  quad_w_rho := fields.quad_w_rho
  quad_w_z := fields.quad_w_z
  quad_α_rho p hp := by simpa only [dRho, deriv_sub_const] using fields.quad_α_rho p hp
  quad_α_z p hp := by simpa only [dZ, deriv_sub_const] using fields.quad_α_z p hp

theorem edgeBelowSub {α : Field} {z t b : ℝ} :
    EdgeBelow (fun p => α p-b) z t ↔ EdgeBelow α z (t+b) := by
  simp only [EdgeBelow, sub_lt_iff_lt_add]

/-- For a finite collection of smooth interior axes with signed defects,
every finite defect is negative and the corresponding interaction force is
positive. At each height the boundary upper limit of α is bounded by zero
or by one of the finite defects. Only one horizon is needed to start the
comparison. The remaining fields have no charge or angular velocity
restrictions. -/
theorem finite_axis_defects_negative {ι : Type*} [Finite ι]
    {u v χ ψ w α : Field} {U_axis : ℝ → ℝ} (defect : ι → ℝ)
    (axes : (i : ι) → AxisInterval u v χ ψ w (fun p => α p-defect i) U_axis)
    (fields : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α)
    (infinity : HasUpperExhaustion α)
    (horizon : ∃ l r Ω κ, HasSmoothNonExtremalHorizonRod u v χ ψ w α l r Ω κ)
    (boundary : ∀ z : ℝ, (∀ t > 0, EdgeBelow α z t) ∨
      ∃ i : ι, ∀ t > defect i, EdgeBelow α z t) :
    ∀ i : ι, defect i < 0 ∧ 0 < (Real.exp (-(defect i))-1)/4 := by
  intro i
  let _ : Nonempty ι := ⟨i⟩
  obtain ⟨j,hj⟩ := Finite.exists_max defect
  have neg : defect j < 0 := by
    by_contra! hnonneg
    obtain ⟨l,r,Ω,κ,hrod⟩ := horizon
    have hq : (l+r)/2 ∈ Ioo l r := by constructor <;> linarith [hrod.1]
    apply impossibleMaximalInterval
    refine { u := u, v := v, χ := χ, ψ := ψ, w := w, α := fun p => α p-defect j,
             U_axis := U_axis, gap := axes j, field_equations := subtractDefect fields _,
             edges := ?_, infinity := ?_, source := ?_ }
    · intro z t ht
      apply edgeBelowSub.mpr
      rcases boundary z with hzero | ⟨k,hk⟩
      · exact hzero _ (by linarith)
      · exact hk _ (by linarith [hj k])
    · intro R t ht
      obtain ⟨L,hL,cap⟩ := infinity R (t+defect j) (by linarith)
      exact ⟨L,hL,fun p hp hr => (sub_lt_iff_lt_add).2 (cap p hp hr)⟩
    · exact ⟨(l+r)/2, edgeBelowSub.mpr (horizonBelow hrod hq _)⟩
  have hi := (hj i).trans_lt neg
  exact ⟨hi, div_pos (sub_pos.mpr (Real.one_lt_exp_iff.mpr (neg_pos.mpr hi))) (by norm_num)⟩

/-- The angular profile at a pole, with its adjacent axis defect and a real
positive error exponent. One-sided axis bounds for U live in AxisInterval. -/
def HasPoleProfile (α : Field) (z b : ℝ) (profile : ℝ → ℝ) : Prop :=
  ∃ R > 0, ∃ C > 0, ∃ γ : ℝ, 0 < γ ∧
    ∀ r ∈ Ioo 0 R, ∀ θ ∈ Ioo 0 Real.pi,
      |α (r*Real.sin θ,z+r*Real.cos θ) - b - profile θ| ≤ C*r^γ

theorem poleCeiling {α : Field} {z b : ℝ} {profile : ℝ → ℝ}
    (pole : HasPoleProfile α z b profile)
    (nonpos : ∀ θ ∈ Ioo 0 Real.pi, profile θ ≤ 0) :
    ∀ t > b, EdgeBelow α z t := by
  obtain ⟨R,hR,C,_,γ,hγ,h⟩ := pole
  intro t ht
  have cap := poleBelow (α := fun p => α p-b) hR hγ nonpos h (sub_pos.mpr ht)
  simpa only [sub_add_cancel] using edgeBelowSub.mp cap

/-- A nondegenerate horizon and its two signed half-angle estimates. -/
structure HorizonInterval (u v χ ψ w α : Field) (below above : ℝ) where
  left : ℝ
  right : ℝ
  Ω : ℝ
  κ : ℝ
  smooth : HasSmoothNonExtremalHorizonRod u v χ ψ w α left right Ω κ
  lower : HasPoleProfile α left below (fun θ => Real.log (Real.sin (θ/2)))
  upper : HasPoleProfile α right above (fun θ => Real.log (Real.cos (θ/2)))

/-- The real boundary is covered by the two exterior axes, the open finite
axes and the closed horizon rods. The adjoining defect at every pole is
either zero or the signed trace of one of the finite axes. -/
structure RodDecomposition (ι η : Type*) (defect : ι → ℝ)
    (u v χ ψ w α : Field) (U_axis : ℝ → ℝ) where
  firstPole : ℝ
  lastPole : ℝ
  lowerAxis : ∃ v0 χ0 ψ0, HasSmoothRegularAxisRod u v χ ψ w α U_axis (Iio firstPole) v0 χ0 ψ0
  upperAxis : ∃ v0 χ0 ψ0, HasSmoothRegularAxisRod u v χ ψ w α U_axis (Ioi lastPole) v0 χ0 ψ0
  gaps : (i : ι) → AxisInterval u v χ ψ w (fun p => α p-defect i) U_axis
  lowerDefect : η → ℝ
  upperDefect : η → ℝ
  lowerAdjacent : ∀ j, lowerDefect j = 0 ∨ ∃ i, lowerDefect j = defect i
  upperAdjacent : ∀ j, upperDefect j = 0 ∨ ∃ i, upperDefect j = defect i
  horizons : (j : η) → HorizonInterval u v χ ψ w α (lowerDefect j) (upperDefect j)
  cover : ∀ z : ℝ, z < firstPole ∨ lastPole < z ∨
    (∃ i, z ∈ Ioo (gaps i).left (gaps i).right) ∨
    ∃ j, z ∈ Icc (horizons j).left (horizons j).right

/-- A positive interaction force on each of an arbitrary finite collection
of finite axis rods. All boundary ceilings are derived from the smooth axes,
nondegenerate horizons and pole estimates in the rod decomposition. At
infinity only an upper exhaustion for the conformal factor is required. -/
theorem finite_rod_forces_positive {ι η : Type*} [Finite ι] [Nonempty η]
    {u v χ ψ w α : Field} {U_axis : ℝ → ℝ} {defect : ι → ℝ}
    (fields : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α)
    (infinity : HasUpperExhaustion α)
    (rods : RodDecomposition ι η defect u v χ ψ w α U_axis) :
    ∀ i, defect i < 0 ∧ 0 < (Real.exp (-(defect i))-1)/4 := by
  let source := rods.horizons (Classical.arbitrary η)
  apply finite_axis_defects_negative defect rods.gaps fields infinity ⟨_,_,_,_,source.smooth⟩
  intro z
  have fromTrace {y a : ℝ} (ha : a = 0 ∨ ∃ i, a = defect i) (cap : ∀ t > a, EdgeBelow α y t) :
      (∀ t > 0, EdgeBelow α y t) ∨ ∃ i, ∀ t > defect i, EdgeBelow α y t := by
    rcases ha with rfl | ⟨i,rfl⟩
    · exact Or.inl cap
    · exact Or.inr ⟨i,cap⟩
  rcases rods.cover z with hz | hz | ⟨i,hz⟩ | ⟨j,hz⟩
  · obtain ⟨_,_,_,axis⟩ := rods.lowerAxis
    exact Or.inl (fun _ ht => axisBelow axis hz ht)
  · obtain ⟨_,_,_,axis⟩ := rods.upperAxis
    exact Or.inl (fun _ ht => axisBelow axis hz ht)
  · refine Or.inr ⟨i,fun t ht => ?_⟩
    have cap := axisBelow (rods.gaps i).regular hz (sub_pos.mpr ht)
    simpa only [sub_add_cancel] using edgeBelowSub.mp cap
  · let h := rods.horizons j
    change h.left ≤ z ∧ z ≤ h.right at hz
    by_cases hl : z = h.left
    · subst z
      apply fromTrace (rods.lowerAdjacent j) (poleCeiling h.lower ?_)
      intro θ hθ
      exact Real.log_nonpos (Real.sin_nonneg_of_nonneg_of_le_pi
        (by linarith [hθ.1]) (by linarith [hθ.2,Real.pi_pos])) (Real.sin_le_one _)
    by_cases hr : z = h.right
    · subst z
      apply fromTrace (rods.upperAdjacent j) (poleCeiling h.upper ?_)
      intro θ hθ
      exact Real.log_nonpos (Real.cos_nonneg_of_mem_Icc
        ⟨by linarith [hθ.1,Real.pi_pos],by linarith [hθ.2]⟩) (Real.cos_le_one _)
    exact Or.inl (fun t _ => horizonBelow h.smooth
      ⟨lt_of_le_of_ne hz.1 (Ne.symm hl), lt_of_le_of_ne hz.2 hr⟩ t)

/-- With two horizons, their ordering alone supplies the boundary cover.
The finite trace may be any real number in the input data. -/
theorem two_horizon_force_positive {u v χ ψ w α : Field} {U_axis : ℝ → ℝ} {b : ℝ}
    (fields : IsElectrovacuumWeylPapapetrouSolution u v χ ψ w α)
    (infinity : HasUpperExhaustion α)
    (first : HorizonInterval u v χ ψ w α 0 b) (second : HorizonInterval u v χ ψ w α b 0)
    (middle : AxisInterval u v χ ψ w (fun p => α p-b) U_axis)
    (leftMatch : middle.left = first.right) (rightMatch : middle.right = second.left)
    (lowerAxis : ∃ v0 χ0 ψ0, HasSmoothRegularAxisRod u v χ ψ w α U_axis (Iio first.left) v0 χ0 ψ0)
    (upperAxis : ∃ v0 χ0 ψ0, HasSmoothRegularAxisRod u v χ ψ w α U_axis (Ioi second.right) v0 χ0 ψ0) :
    b < 0 ∧ 0 < (Real.exp (-b)-1)/4 := by
  let lower : Bool → ℝ := fun j => if j then b else 0
  let upper : Bool → ℝ := fun j => if j then 0 else b
  let horizons (j : Bool) : HorizonInterval u v χ ψ w α (lower j) (upper j) :=
    match j with
    | false => first
    | true => second
  have geometry : RodDecomposition Unit Bool (fun _ => b) u v χ ψ w α U_axis := by
    refine { firstPole := first.left, lastPole := second.right, lowerAxis := lowerAxis,
             upperAxis := upperAxis, gaps := fun _ => middle,
             lowerDefect := lower, upperDefect := upper, horizons := horizons,
             lowerAdjacent := ?_, upperAdjacent := ?_, cover := ?_ }
    · intro j
      cases j
      · exact Or.inl rfl
      · exact Or.inr ⟨(),rfl⟩
    · intro j
      cases j
      · exact Or.inr ⟨(),rfl⟩
      · exact Or.inl rfl
    · intro z
      by_cases h1 : z < first.left
      · exact Or.inl h1
      by_cases h2 : z ≤ first.right
      · exact Or.inr (Or.inr (Or.inr ⟨false, le_of_not_gt h1, h2⟩))
      by_cases h3 : z < second.left
      · have hm : z ∈ Ioo middle.left middle.right := by
          rw [leftMatch,rightMatch]
          exact ⟨lt_of_not_ge h2,h3⟩
        exact Or.inr (Or.inr (Or.inl ⟨(),hm⟩))
      by_cases h4 : z ≤ second.right
      · exact Or.inr (Or.inr (Or.inr ⟨true, le_of_not_gt h3, h4⟩))
      exact Or.inr (Or.inl (lt_of_not_ge h4))
  exact finite_rod_forces_positive fields infinity geometry ()

/-- Embed the challenge's balanced pole profiles into the signed formulation. -/
def registeredHorizon {u v χ ψ w α : Field} {U_axis : ℝ → ℝ} {l r Ω κ : ℝ}
    (horizon : HasSmoothNonExtremalHorizonRod u v χ ψ w α l r Ω κ)
    (poles : HasRegularPoleAsymptotics α U_axis l r) : HorizonInterval u v χ ψ w α 0 0 where
  left := l
  right := r
  Ω := Ω
  κ := κ
  smooth := horizon
  lower := by
    obtain ⟨R,hR,C,hC,γ,hγ,h,_⟩ := poles.1
    exact ⟨R,hR,C,hC,(γ : ℝ),by exact_mod_cast hγ,by simpa only [sub_zero,Real.rpow_natCast] using h⟩
  upper := by
    obtain ⟨R,hR,C,hC,γ,hγ,h,_⟩ := poles.2
    exact ⟨R,hR,C,hC,(γ : ℝ),by exact_mod_cast hγ,by simpa only [sub_zero,Real.rpow_natCast] using h⟩

/-- The middle gap of the registered balanced two-rod problem. -/
def balancedInterval (D : SmoothBalancedTwoChargedRotatingBlackHoles) :
    AxisInterval D.u D.v D.χ D.ψ D.w (fun p => D.α p-0) D.U_axis where
  left := D.z₁_plus
  right := D.z₂_minus
  ordered := D.horizons_ordered.2.1
  v0 := D.v₂
  χ0 := D.χ₂
  ψ0 := D.ψ₂
  regular := by simpa only [sub_zero] using D.axis_rod₂
  left_pole := by
    obtain ⟨R,hR,C,_,_,_,_,h⟩ := D.pole_asymptotics₁.2
    exact ⟨R,hR,C,h⟩
  right_pole := by
    obtain ⟨R,hR,C,_,_,_,_,h⟩ := D.pole_asymptotics₂.1
    exact ⟨R,hR,C,h⟩

end
end PC27

/-- There is no smooth balanced two-horizon electrovacuum rod configuration. -/
theorem no_smooth_balanced_two_charged_rotating_black_holes :
    ¬ Nonempty SmoothBalancedTwoChargedRotatingBlackHoles := by
  rintro ⟨D⟩
  have h := PC27.two_horizon_force_positive D.field_equations
    (PC27.upperExhaustionOfTail (fun _ ht => PC27.alphaInfinity D.asymptotically_flat ht))
    (PC27.registeredHorizon D.horizon_rod₁ D.pole_asymptotics₁)
    (PC27.registeredHorizon D.horizon_rod₂ D.pole_asymptotics₂)
    (PC27.balancedInterval D) rfl rfl
    ⟨_,_,_,D.axis_rod₁⟩ ⟨_,_,_,D.axis_rod₃⟩
  exact (lt_irrefl (0 : ℝ)) h.1
