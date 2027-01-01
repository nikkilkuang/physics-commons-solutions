# Review M3g: pole terms of S12_j

## (a) Verdict

The correction is right: signs, factors, geometry sign, and the missing [ρ_j(x_p)−ρ_j(x0)]/(x_p+1/x_p−3). It is incomplete: the combination at D = x_p+1/x_p = 4 is finite on paper, not in the program (matters at ξ = .4), and ξ = .6 still has the old mistake. The reference ratios at ξ = .15–.6 move by less than their errors.

## (b) Findings

**FATAL:** none.

### MAJOR

**1. `DS12` part (2); 4.3 "finite form".** The pole cancels only if g12² ∝ ℓ^−2(D−2) between 20 and the same ℓ. But (i) g12 is taken at ℓe (T T̄ dressing), the subtracted power at ℓ (`o['lam']`); (ii) g12 follows the flow with −M√N gγ: at ξ = .4 g12² falls as ℓ^−3.67, not ℓ^−3.83, which about doubles the term. Error in x_t (row): −36, −8, +1·10⁻⁵ at ℓ = 16, 20, 31.
*Fix:* −2r₄∫₂₀^ℓe(ℓ′/ℓe)⁴g12² dlnℓ′; likewise r₅.

| χ² free/imposed, ξ = .4 | now | (i) fixed | both |
|---|---|---|---|
| reference | 11.0/12.4 | 9.2/10.5 | 5.2/5.3 |
| narrowest priors | 41/44 | 27/29 | 13/13 |

δ(ξ = .4) goes from +1.5(.5), a 3σ failure that Section 1 lists without comment, to −.3(.3). Elsewhere (ξ ≤ .3) χ² changes by ≤ 1 (except .02: two minima); narrowest priors: −2/−3 at .15, +2/+3 (worse) at .3.

**2. ξ = .6.** For x_p < .262 S12 is set to 0, but the flow still returns s g12²ρ_j/(D−3). With the calculated term (and fix 1) χ² falls from 13.6/15.2 to 6.1/7.1. "Only ξ ≤ 0.4 is concerned" is wrong, "left to the free amplitudes altogether" too optimistic.

### MINOR

**3. Splines.** S12 of x_plaq is off by .028 (of .187) at x_p = .2748; use Gamma functions. r₄ follows the zero modes exactly; "1 %" is spline error.

**4. `OT` (c3γ)** has a pole at x_p = 1/3 and is splined through it; ξ = .15 lies there. Ratios change ≤ .04·10⁻⁵.

**5. `POLE31`** has flaw (ii): at ξ = 1.4 its sign is opposite to the flow integral. |Δχ²| ≤ 1.4. `R1` has flaw (i).

## (c) Checked

| item | result |
|---|---|
| flow returns (5/8, 5/48)g12²/(D−3) | yes, analytic and numerical |
| table: 0, p, t, pl at 11 x_p | equals Gamma formula; regularised sum at 3 x_p |
| σ, 4 x_p, own twisted-sector sum | agrees to 3·10⁻⁴ |
| residues at D = 3 | −ρ_j exactly |
| flow+S12+DS12 without g, γ, T T̄; both geometries, x̃_p | equals exact second order (pl: see 3) |
| double counting, `par` | none |
| χ² free/imposed, ξ = .2; .3 | 21.7/30.9 → 2.7/3.2; 30.3/39.8 → 6.3/6.5, confirmed |

## (d) Not checked

Values of other tables (pole handling only read), ξ ≥ 2.6, other starting points. Three processes ran for about 15 s (limit 2). Scripts: `scratch_M3g/`.
