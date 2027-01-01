# Referee report on Theorem A (review_A_1)

Reviewed: `solution/parts/A_counterexample.md` and `solution/code/thmA_cas.py`. Nothing else in the run folder was read.
My scripts are in `scratch/review_A/`.

## Verdict: CORRECT AFTER MINOR FIXES

I tried to break every step and found no wrong step and no gap that needs a new idea. Every issue below can be fixed in a few lines.

- **First incomplete step in reading order:** issue 3 (A.1, "so (A1) holds" is shown only for r>0, the theorem claims r>−r₀).
- **Only place where the stated reason does not imply the claim:** issue 2 (A.5(vi), second ρ-derivatives). The claim itself is true.
- **Most important for how the result is quoted:** issue 1 ("asymptotically locally AdS5" is not defined, and the headline sentence is true or false depending on the definition).

## Issues

No fatal issues. No gaps.

### 1. [minor, but fix before quoting] "Asymptotically locally AdS5" is undefined
*Where:* Theorem A item 3; the sentence "So the statement ... is false for solutions that are asymptotically *locally* AdS5"; A.5(vi).

The boundary metric −dt²/L² + b₀²dz² + d₀²dΩ² is **not conformally flat**: its Weyl tensor satisfies C_{abcd}C^{abcd} = 4/(3d₀⁴) ≠ 0. Consequently K_{tz}+1/L² and K_{θφ}+1/L² ≃ 1/(3d₀² r²), i.e. the bulk Weyl tensor decays like r^{−2}, not r^{−4} (confirmed numerically: 5.47e−6 at r=1000 for a=0.7).

- If the term means "conformally compact, curvature → −1/L², arbitrary boundary metric" (Fefferman–Graham / ALH usage), the claim is proved.
- If it means "boundary locally conformal to that of AdS5" (conformally flat boundary), the claim is false for this solution.

*Fix:* put the definition into the theorem and say explicitly that the boundary is not conformally flat.

### 2. [minor, incomplete justification] Second ρ-derivatives in A.5(vi)
*Quote:* "its second ρ-derivative is bounded because (a),(b),(c) express f'', B'', D'' through the lower-order quantities."

This does not follow as stated. For y = ρ²e^{2D},

    d²y/dρ² = 2 e^{2D} ρ^{−2} [ ρ² + D'' − 2D'(ρ − D') ],

with a prefactor of size ρ^{−4}. The bracket must therefore be O(ρ⁴), but ρ² and D'' are each of order ρ². A cancellation is needed. It does hold:

    D''  = γ/f − (f'/f + S)D' = 4ρ² − (2ρ+3ρ)ρ + O(ρ⁴) = −ρ² + O(ρ⁴)      (same for B),
    (ρ²f)'' = 2f − 2f'/ρ + f''/ρ²,   f = (l/4)ρ^{−2}+O(1),  f' = (l/2)ρ^{−1}+O(ρ),  f'' = 2α−Sf' = l/2+O(ρ²),
              so the ρ^{−2} terms l/2 − l + l/2 cancel.

*Fix:* add these lines. They also supply f''→l/2 and fB'', fD''→−l/4, which the limits of K_{tr}, K_{rz}, K_{rθ} need and the text never states.
Numerically the second derivatives converge to 2L²b₀²/(3d₀²), −L²/3 and 2/(3d₀²) for ρ²e^{2B}, ρ²e^{2D}, ρ²f.

### 3. [minor, omission] The field equations for −r₀ < r ≤ 0
*Where:* A.1, "then con_=0 and d_=0 **on (0,R)**, so (A1) holds"; A.6, first sentence.

The theorem says (g,F) solves (A1) on (−r₀,∞). The argument given covers r>0 only, and the quoted CAS check uses the static chart, which is singular at f=0.

*Fix:* "E_{μν} is analytic in r on (−r₀,∞) and vanishes for r>0, hence everywhere." In the chart (A2) no division by f occurs: I find
E_vv = f a_, E_vr = −a_, E_rr = −d_, E_zz = −e^{2B}b_, E_θθ = −e^{2D}c_.

### 4. [minor, wording] "all sectional curvatures tend to −1/L²"
*Where:* Theorem A item 3.

In Lorentzian signature this is false if read uniformly over planes. The plane spanned by e_z and cosh χ e_t + sinh χ e_r has K = K_{tz} + sinh²χ (K_{tz} − K_{rz}), which is unbounded in χ at every finite r because K_{tz} ≠ K_{rz} (a=1, r=10⁵, χ=20: K+1/L² = 1.7·10⁷).

*Fix:* "all components of R_{abcd} + L^{−2}(g_{ac}g_{bd} − g_{ad}g_{bc}) in the static orthonormal frame tend to 0." The list in (vi) suffices for this because the curvature operator is diagonal in that frame; I checked that, but the text should say so.

### 5. [minor, wording] Remark: "stationary non-static versions with the same properties"
For ξ = α∂_v + β∂_z one finds ξ♭∧dξ♭ ∝ αβ(2fB' − f')e^{2B}. This vanishes for ξ=∂_v whatever the identification, so ∂_v is still timelike and hypersurface-orthogonal on r>0. By the usual (Frobenius) definition the quotient is still static.

*Fix:* "locally static but not globally static (t is not single-valued)". "The same properties" then has to exclude the global form of item 2.
Optional: e^{2B}/f is strictly decreasing, since Uf'/2 − UfB' = ∫₀^r 2Q_e²/U > 0, so the bound is simply c² < b₀²L².

### 6. [minor, incomplete caveats] "What Theorem A does not say"
Three limitations are missing.

- **λ is never defined in this file.** I assume it is the Chern–Simons coupling. Then the solution does not extend to λ≠0 as it stands, because F∧F = 2Q_e p e^{−B−2D} dv∧dr∧vol ≠ 0. The headline sentence should repeat "λ=0".
- **F does not vanish at the conformal boundary.** Its pull-back is p vol ≠ 0, a fixed magnetic flux 4πp through the boundary S².
- **"Dipole charge" is misleading.** Here the horizon S² can be moved out to the S² of the conformal boundary, so 4πp is a net magnetic (string) charge measured at infinity. For a ring in global AdS5 the boundary sections are S³ with H₂(S³)=0, so the flux through the ring's S² is not a charge at infinity; that is what "dipole charge" normally means. The present solution is an extremal dyonic black string wrapped on a circle.

### 7. [typo] Heading
"with horizon S¹×S² **in locally AdS5**": the spacetime is not locally AdS5. Should read "asymptotically locally AdS5".

### 8. [typo] Notation clashes
- r₁ is the supremum in Claim 1 and the asymptotic shift in item 3 and A.5(v).
- X, Y are Uf'/2, UfB' in A.5(v); Y is also the unknown vector in A.3, and X the causal vector in A.6.
- R is the Ricci scalar, the end of the existence interval and the real line. L is the Lagrangian and the AdS radius.

### 9. [typo] Wrong reference in A.5(v)
"by (A5) 1/S − r/3 is increasing": this follows from (1/S)' ≥ 1/3 in the line above (A5), not from (A5).

### 10. [typo] Scalar majorant in A.3
"majorise the norms of those of G": specify that the coefficient of r^j y^k in 𝒢 is at least Σ_{|κ|=k}|G_{jκ}|, i.e. all components of Y are replaced by y. The argument is then the standard one and is right.

### 11. [cosmetic] `thmA_cas.py`
- Line 16 prints "dF=0" as checked, but only d⋆F=0 is asserted (dF=0 is trivial and true).
- Line 45 prints "eigenvalues of L/psi0"; it should say M/psi0 (L is Λ in that script).
- Most checks print True/False instead of asserting.
- The script does not cover the system (A3) or J. The text does not claim that it does.

## What I checked independently, and how

| Item | Result | How |
|---|---|---|
| Action ⇒ (A1) | OK | by hand (trace-reversal), plus the θθ equation of RN-AdS5 |
| (a),(b),(c),(d),(con), (I1),(I2) | OK | `r1_equations.py`: own Riemann code in the chart (v,r,z,θ,φ) with jet variables; also G^{rr}−T^{rr} = f·con_ |
| "Consequence" in A.1 | OK for r>0 | by hand; see issue 3 for r≤0 |
| p², Q_e², ψ₀, M, eigenvalues 2ψ₀ and 2/(3a²), v | OK | `r2_horizon.py`, symbolic |
| (A3), G(0,Y₀)=0, spectrum of J | OK | `r2_horizon.py`: full 6×6 J has characteristic polynomial (σ+1)(σ+2)[(σ+1)(σ+2)−2][(σ+1)(σ+2)−m₂]; no positive integer root for any a²l>0 |
| Convergence (Briot–Bouquet), (A3) ⇒ (a),(b),(c) | OK | by hand; `r3_series.py`: own recursion from (a),(b),(c), exact rationals, all five equations hold through order 22 for 5 parameter pairs; root test gives a radius of about 2 to 3 |
| (A4), strictness | OK | by hand and symbolically: both margins equal (2/3)Q_e²e^{−4D}(1−e^{−2B}), so e^{−2B}<1 is used correctly and the first inequality is strict for r>0 |
| Claims 1 and 2 | OK | by hand; f increasing keeps f away from 0, so the continuation argument is complete |
| A.5(i)–(iii) | OK | by hand; `r9_table.py`, `r10_iii.py` (C = 4ψ₀ works in (iii)) |
| A.5(iv),(v), including the second pass with η=0 | OK | by hand; `r7_boundary.py`, `r8_attacks.py`: the O(r^{−2}) terms are sharp, see below |
| A.5(vi) curvature formulas and limits | OK | `r6_bruteforce.py`: finite differences of the 5D metric agree with all seven formulas; off-diagonal frame components vanish |
| Full 5D equations on the solution | OK | `r6_bruteforce.py`: residual at finite-difference level at r = −0.5, −0.05, 0, 0.05, 0.5, 2, 20, 500 (a=0.7) |
| A.6 horizon | OK | by hand: ∂_v is null and normal at r=0, κ = f'(0)/2 = 0, r is affine on ingoing null rays; section S¹×S² with metric dz²+a²dΩ² |
| A.6 event horizon | OK | by hand; X^r ≤ (f/2)X^v had 0 violations in 135,396 random causal vectors; ∫^∞ dr/f < ∞ |
| Charges | OK | by hand: ∫⋆F = ±(2πR_z)(4π)Q_e, Q_e² ≥ a²/2 > 0, p² = a²/2 > 0 |
| Author's script | runs in 3 s | output agrees with the text |

Asymptotic expansion I derived and confirmed numerically (x = r+r₁):

    xB' − 1 ≃ −L²/(3d₀²x²),   xD' − 1 ≃ +L²/(6d₀²x²),   L²f/x² − 1 ≃ +L²/(3d₀²x²).

Optional: C^{1,1} is far from sharp. The formal expansion has no odd terms below ρ⁴, and the ρ⁴ log ρ coefficient is proportional to a² − L²/6 (confirmed numerically), so ρ²g is not C⁴ unless a = L/√6.

## Independent numerical test

Own integrators: DOP853 in flux variables (`r4_integrate.py`) and a 35 to 50 digit Taylor method (`taylor.py`, `r5_highprec.py`). Starts: (A) r=10⁻⁴ with leading plus next order only; (B) r=0.2 from my high-order series. The two agree at r=10⁴ to better than 10⁻⁸ relative.

a=1, L=1 (r₁ = 3.005743887, b₀ = 0.31383884, d₀ = 0.34298420):

| r | B' | D' | S(1+r) | S(3+r)/3 | (r+r₁)B' | (r+r₁)D' | L²f/(r+r₁)² |
|---|---|---|---|---|---|---|---|
| 0.001 | 0.3156842 | 0.3419911 | 1.000666 | 0.99999954 | 0.949182 | 1.028280 | 1.44e−6 |
| 0.2 | 0.2960889 | 0.3206651 | 1.124903 | 0.99991369 | 0.949185 | 1.027970 | 0.043549 |
| 4.817 | 0.1242462 | 0.1296596 | 2.231245 | 0.99945836 | 0.971961 | 1.014309 | 0.971706 |
| 116.02 | 8.39965e−3 | 8.40216e−3 | 2.949447 | 0.99995175 | 0.999801 | 1.000100 | 1.000198 |
| 2794.5 | 3.57463e−4 | 3.57463e−4 | 2.997849 | 0.99999795 | 0.99999964 | 1.0000002 | 1.0000004 |
| 10⁵ | 9.99970e−6 | 9.99970e−6 | 2.999940 | 0.99999994 | 1.0000000 | 1.0000000 | 1.0000000 |

All claims are **confirmed**: B'>0, D'>0, f'>0; 1/(1+r) ≤ S ≤ 3/(3+r); AdS5 asymptotics. The high-precision run repeats this for a = 0.05, 1, 5, 40. A double-precision scan of 25 values a = 10⁻³ … 10³ had no failure (there the upper bound on S was tested only to 10⁻¹⁰).

The numbers quoted in A.7 are consistent with mine: at r=10⁴ the largest deviation is 7.7·10⁻⁶ (a=0.05), below the stated 10⁻⁵.

**Two apparent violations were my own numerical error:**
- Start A gave S(3+r)/3 − 1 = +5.7·10⁻⁹ for a=5. That is the truncation error of the two-order start; at high precision the margin is strictly positive everywhere.
- For a=40, "1/S − r/3 increasing" failed on 8 steps at 35 digits, where the true increments are below the integration error. At order 60 and 50 digits there are no failures.

## What I could not check

- `code/thmA_flow.py` (A.7), which I was told not to open. I reproduced its quoted deviations, not its 10⁻¹² constraint figure.
- The meaning of λ, and the definition of "asymptotically locally AdS5" used elsewhere in the work.
- Novelty or agreement with the literature on dyonic black strings in AdS5 (no network access).
- The analytic arguments (majorant series, l'Hôpital, comparison) were checked by hand, not by a proof assistant.
