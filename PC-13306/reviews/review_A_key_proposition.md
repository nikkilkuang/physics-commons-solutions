# Referee report A: Sections 1-3 (Facts F1-F4, Proposition 2.1, Steps 1-6)

Version reviewed: `solution/solution.md`, sha256 `dd3b7982...e51942f03`, modified 2026-12-31 14:55:01 UTC. The file changed
while I was working. I re-read Sections 1-3 of this version in full; only Sections 5-6 differ from what I had read first.

Not reviewed: Section 4 (looked at only to answer "are the hypotheses consistent?"), Sections 5-7, and Theorem 1.6 of [JZ].

## (i) Verdict: no gap found

I re-derived every displayed claim of Sections 1-3 by hand and found no wrong statement on which the proof depends. The contradiction
argument is sound, not circular and not vacuous. All objections below are minor: one degenerate parameter value, and places where a
quantifier, a constant or a routine detail should be written out. None of them changes the argument. The verdict rests on the hand
derivations; the numerics listed at the end are supporting evidence only.

## (ii) Objections

No fatal and no must-fix objections.

1. **(3.17), degenerate value. Minor.** If b²c_φ = 5M² exactly, the first alternative gives τ₁ = 0, hence T_j = 0, and (1.7) on a one-point
   interval says nothing. *Repair:* "τ₁ = 1 if b²c_φ ≥ 5M²". (The conclusion is true in this case anyway: (H3) forces
   liminf_j ‖z₂^{0,j}‖²_Ḣ² ≥ b²‖φ''‖² ≥ b²c_φ = 5M² > M².)

2. **Remark after Proposition 2.1 (lines 78-79). Minor.** "the Ḣ² norm must exceed M before time O(δ^(2α) log(M/|b|))" reads as a uniform
   quantitative statement. What is proved is: for a given sequence satisfying (H0)-(H3), for j ≥ j₀, where j₀ comes from a compactness argument and is not explicit. The
   constant also depends on φ (through c_φ), contrary to the convention for C in Section 1. *Repair:* add "for δ ≤ δ₀, with δ₀ not explicit and
   depending on M, b, φ and on the rates in (H1)-(H3)".

3. **Lemma 3.5, order of quantifiers. Minor.** The slope estimate uses g(c(t)±h) > 0 for *every* t ≤ T_j, so "for j large" has to be uniform over all
   characteristics with |x(0)−x_j| ≤ δ_j^(2/3) and all t_* ≤ T_j. It is: fix ε from α and τ₁, then take j ≥ j_ε from Lemma 3.4, and use that sup(|x(t)|+|G(t)|) → 0
   uniformly over these curves. This should be said. Two half-sentences are also missing: the backward solution stays in
   |x| ≤ |c(t_*)|+½δ_j^(2/3)+UT_j, so it exists on all of [0,t_*]; and if y = |x−c| vanishes somewhere, integrate only from 0 to its first zero.

4. **Lemma 3.3, approximation step. Minor.** Say that (3.5) ⇒ (3.6) is an identity for an arbitrary pair of graphs with u^{ext} kept fixed (the approximants are not
   boundaries of a solution), and that convergence in H²(−r,r) gives convergence in C^{1,1/2}. Hence |(f_i^{(n)})'| ≤ 1/3, uniform ½-Hölder bounds, and the gap bound with half the
   constant hold for n large. Then the stated majorants and Young's inequality give convergence in L¹_loc.

5. **Lemma 3.1, dependence of constants. Minor.** State that r₁ is chosen for i = 1, 2 simultaneously and depends only on the f_i⁰ (not on j, M, τ₁), whereas
   j₀ depends on r, M, U, α, τ₁. This is needed later: the constants C(r) in Lemma 3.4 and in e_i must not depend on j.

6. **(3.13c), constants. Minor.** C in the bound for |p_ik(X,X')²−p_ik(0,X')²| and in the last display depends on M and R₀. By the convention of Section 1 it would
   depend on α, θ only. Write C(M,R₀).

7. **Range of α. Minor (remark).** Sections 1-3 never use α ≤ 1/6. Beyond 0 < α < 1/2 only α < 1/4 is used, in the last integral of (3.13c). Saying so would spare the reader a
   search for a hidden use. Also, (3.13b) is not uniform as α → 0 (the tail is O(R^(−2α)/α)). This is harmless because α is fixed, but j₀ degenerates.

8. **Step 6, first line. Minor.** K₀, K₁ are not integrable, so K̂₀, K̂₁ are transforms of tempered distributions. Say that both are locally integrable functions without a
   mass at ξ = 0, so that K_ik∗ψ' has transform iξK̂_ikψ̂. Afterwards only compact subsets of (0,∞) are used.

9. **Small wording points. Minor.** "Fix M ≥ 1": add "without loss of generality". Lemma 3.2: the o(h) in (1.7) is not uniform in t and the limit is one-sided at t = 0, T_j;
   only the pointwise derivative and the continuity of v_i are needed.

## (iii) What I confirmed, and how

**Section 1**
- **(1.1') and the sign remark: correct.** Green gives ∮F dz = ∫∇^⊥F, so (1.5) = −Σθ∫(∇^⊥K)(x−y)dy = +Σθ∮K dz. A disc agrees to 10 digits for three α. The minus
  sign in (1.6) of [JZ] is indeed inconsistent with (1.5), and harmless here.
- **(1.2'), F1: correct.** Direct differentiation; near/far splitting at 2|x−x'|. The far integral ∫_{2d}^∞ρ^(−1−2α)dρ converges because α > 0.
- **F2: correct.** The linear homotopy stays within ε of im γ, and winding numbers of PSC curves are 0 or 1.
- **F3: correct.** |N(t)−N(s)| ≤ d_F gives continuity, |Ω_i| ≤ πN², and Gronwall for Dini derivatives needs (1.7) only pointwise in t. (1.4) gives ℓ ≤ N²M².
- **F4: correct.** Immediate from F1-F3.

**Step 1**
- **Lemma 3.1 (i), (ii): correct.** Constants recomputed: 4ϱ/ℓ₀ ≤ ε₀, Mℓ₀^(1/2) ≤ ε₀, so |𝐓₂| ≤ 3/32; |y| ≤ r₁/16+r₁/256 < r₁/8.
- **Lemma 3.1 (iii): correct.** J is closed and lies in the interior of I. Strict monotonicity excludes single points and tangential contact with |x| = r. Two components, or a
  decreasing one, contradict the monotonicity of γ̃⁰₁ on I. The orientation then puts Ω on the stated side. κ²ds = f''²(1+f'²)^(−5/2)dx is right.
- **Lemma 3.1 (iv), (3.2): correct.** Order of choices: h and |x| first, then j.

**Step 2**
- **Lemma 3.2: correct.** q_h → (x,f_i(x,t)) because im z_iᵗ meets the vertical line {x}×[−r/4,r/4] in one point; then a first-order expansion. Both partial derivatives are
  continuous, so f_i is C¹.
- **(3.4), (3.5): correct.** Orientation gives σ₁ = −1, σ₂ = +1. Each patch is treated separately; no relation between the two patches is used.
- **Lemma 3.3, (3.6): correct.** With P = K(x−x',d_ik)(f_k'(x')−f_i'(x)), one has (∂_x+∂_{x'})P = K(f_k''−f_i'') − ∂_YK(f_k'−f_i')², and the boundary term is −[P]. Agreement with finite
  differences to 1.3e-13 for α = 0.02, 0.1, 1/6.

**Step 3**
- **Lemma 3.4: correct.** ∫min(|X|^(−2α), |g||X|^(−1−2α))dX = C|g|^(1−2α). The sign of g is not used.
- **Lemma 3.5: correct.** The formula for G' follows from (3.3). G^(2α) turns the non-Lipschitz inequality into a linear one, and (3.9) keeps G away from 0. Backward characteristics:
  y^(2α) changes by at most Cτ₁δ^(2α), which is ≪ δ^(4α/3), so they start inside the window of (H2). Slope: g(c)/h ~ 2δ^(1/3) and Mh^(1/2) ~ Mδ^(1/3) balance, so δ^(2/3) is the right window.
  Non-uniqueness of the characteristics is harmless. (3.13c) needs only a slope o(δ^(1/4)).

**Step 4**
- **(3.10), (3.11): correct.** Change of variables; F₂(0,τ) → 1 is (3.8), and slopes tend to 0 by (3.2).
- **Lemma 3.6, (3.12): correct,** including all signs, scaling exponents and both parts of e_i. The f_i''-terms combine to −λ_if_i'' as stated. I evaluated both sides of (3.12), with e_i explicit, at
  δ = 0.05 and 0.01: they agree to 1.5e-10.
- **|e_i| ≤ Cδ^(2α): correct.** First part: δ^(2α−1)·O(δ). Second part: δ^(2α−1/2)·O(δ^(1/2)), using ∫ψ' = 0. On barely-H² data |e_i|/δ^(2α) stays between 0.06 and 0.23 for δ from 1e-2 to 1e-10, so the exponent is essentially sharp.

**Step 5**
- **(3.13a): correct.** Uniform convergence for |X'| ≤ R, tail O(R^(−1/2−2α)) uniformly in j and τ.
- **(3.13b): correct.** λ₂^∞ = −θ₁∫(K₁−K₀)+θ₂∫(K₀−K₁) = (θ₁+θ₂)a. Tails O(R^(−2α)); limit in j first, then in R.
- **(3.13c): correct.** All four powers recomputed. The subtraction of Q^{far}(0) is essential, since Q^{far}(0) itself can grow like δ^(2α−1/2). It is legitimate because ∫ψ' = 0 and Q^{far}(0) is finite for each j.
- **Compactness and (3.15): correct.** ‖W_i^j(τ)‖_{L²(J)} = ‖f_i''‖_{L²(−r,r)} ≤ 2M for every τ, including τ₁, because the solution lives on the closed interval [0,T_j]. Weak limits do not increase the norm.
- **(3.16): correct.** Products are k_ik^j (strong) × W_k^j (weak) and Λ_i^jψ' (uniform) × W_i^j (weak). The Q and e_i terms tend to 0. The integrands are bounded in τ.
- **A natural worry that does not materialise.** (H3) is only local, so W_i^j(0) may carry L²-mass that escapes to |X| = ∞ (for example the other bumps in part (b)). It does not feed back, because
  k_ik^j → k_ik strongly in L² on the whole line.

**Step 6**
- **p, q, 𝒢, a: correct.** Duplication and reflection formulas give q = p𝒢; (s^ν𝖪_ν)' = −s^ν𝖪_{ν−1} < 0 gives monotonicity. Quadrature confirms p and p−q to about 3e-15, and a to 30 digits.
- **Matrix 𝒜: correct.** From (3.16) with ψ̂(−ξ) = h, 𝒜_ik = −σ_kθ_kK̂_ik+λ_i^∞δ_ik. Independent check: the operator applied to localised functions in physical space agrees with the Fourier matrix to 4e-13.
- **Exponential, k_*, growth: correct.** N² = −s²Id; p decreases from ∞ to 0 and 0 < a < ∞, so k_* exists (k_* = 1.0105, 1.0469, 1.0710 for α = 0.02, 0.1, 1/6). n₀/s is real on B, so the modulus is ≥ cosh. The ODE in
  L²(B) has a bounded generator, so the solution formula holds.
- **c_φ > 0: correct.** φ̂ is entire and not identically zero.
- **Contradiction: correct.** 5M² > 4M² = (2M)².
- **Citation of [HSZ, Section 4]: correct.** For gap 2h = 1 and κ₀ = 1 their (3.7), (3.10) give b₁ = p, b₂ = q, and v = −½(Θ₊−Θ₋)a. With Θ₊ = gθ₂, Θ₋ = −gθ₁ their discriminant (4.4) is 4g²ξ²s².

### Answers to the specific questions

1. **Use of the solution for t > 0.** Only: z_iᵗ ∈ PSC, (1.7), continuity in d_F, and the Ḣ² bound. Positivity of the gap is derived from (H2), and only within ½δ^(2/3) of c(t). Crossings elsewhere are
   allowed: far-field estimates use only horizontal separation. Neither (1.9), uniqueness, nor area conservation is used.
2. **Lemma 3.1.** r does not depend on j, M or τ₁; j₀ does depend on M and τ₁, which is allowed (objection 5).
3. **Lemma 3.5.** Correct; see objection 3 for the order of quantifiers.
4. **Lemma 3.6 and (3.6).** Correct, checked by hand and at finite δ.
5. **(3.13a-c).** Correct for each fixed α, however small. At the diagonal the worst singularity is |X−X'|^(−2α); at infinity every tail converges because α > 0.
6. **Limit.** Every product is weak × strong, the equation holds up to and including τ₁, and (3.15) is legitimate.
7. **Step 6 and quantifiers.** B and σ₀ depend on α, θ; c_φ also on φ; so τ₁ = τ₁(M,b,φ,α,θ) is fixed before j. Consistent with Proposition 2.1.
8. **Circular or vacuous?** No. (H0)-(H3) hold for f₁ = 0, f₂ = x²+δ+bδ^(3/2)φ(x/δ), x_j = 0, closed up smoothly. W₂(0) = bφ'' ≠ 0. For θ₁θ₂ < 0 the argument fails exactly at s² > 0, as it must in view of Theorem 1.6.

### Numerical checks (all in `scratch_revA`)

| Script | What it tests | Result |
|---|---|---|
| `check_36_312.py` | (3.6) and (3.12) with explicit e_i, α = 0.02, 0.1, 1/6 | agree to 1.3e-13 and 1.5e-10 |
| `check_313.py` | (3.13b,c) on barely-H² data | at δ = 1.5e-10 all errors ≤ 7.4e-3 (α = 0.02) and ≤ 4.6e-4 (α = 1/6), decreasing as δ → 0 |
| `check_313a_sign_fast.py` | (3.13a) in L²(J); sign of (1.1') | L² distance ≤ 7.3e-5 at δ = 1.5e-10; sign confirmed |
| `check_ei_rough2.py` | size of e_i on barely-H² data | bounded multiple of δ^(2α) |
| `check_step6.py`, `check_a.py` | p, q, a, 𝒜, k_*, exponential | see Step 6 above |
| `end_to_end.py` | lower bound b²c_φcosh²(σ₀τ) against the exact linear flow | holds at all five times tested (far from sharp) |
| `nonlinear_own.py`, `nonlinear_dt.py`, `nonlinear_dt2.py` | own nonlinear code, periodic strip, δ = 1e-6, against (3.16) at τ = 1.75 | ‖W₁‖ 0.94395 vs 0.94476, ‖W₂‖ 3.21506 vs 3.21730 at the finest step |

Limits of these checks, and runs that failed:
- The nonlinear test uses a periodic strip, not closed curves.
- With time step 0.07, `nonlinear_own.py` gives ‖W₂‖ about 10% too low at τ = 3.5. This is RK4 damping of high modes: at τ = 1.75 the error falls from 3.2% to 0.34% to 0.07% as the step is halved twice from 0.035.
- The nonlinear part of `end_to_end.py` blew up because the step was too large; it was replaced by `nonlinear_own.py`.
- `check_313.py`: rows with δ below about 1e-12 are dominated by rounding and should be ignored.
- `check_ei_rough.py` used data violating (H2) for small δ and is superseded by `check_ei_rough2.py`. `check_313a_sign.py` timed out and is superseded by the `_fast` version.
- The first quadrature for a in `check_step6.py` is inaccurate for small α (error 1.8e-4 at α = 0.02); `check_a.py` replaces it.
