# Review B: Section 10 (horizon flux for m ≠ 0) and the input (I3)

Time stamp: 2026-12-30 10:23 UTC (`date -u`). Text reviewed: `/workspace/solution/solution.md`, md5 93a863a727d0890bc2710a994f645de4
(unchanged from the start to the end of this review). Line numbers refer to that file.
Scripts and logs: `/workspace/scratch/revB/`. No existing file was modified.

**Overall: I looked for a gap and did not find one. Given Sections 1–9 and the PC-980 inputs, (1.4) for m ≠ 0 is proved.**
Section (ii) lists five omissions. All are one-line additions; none affects an estimate.

---

## (i) Verdicts

1. **(I3), lines 134–148: correct.** The PC-980 quotations are correct too.
2. **Proposition 10.1: correct.**
3. **Vector field (10.2) and Lemma 10.2: correct after a small repair (R1).** The commutator formula is exactly right.
4. **Proposition 10.3: correct** (R2 asks for one more sentence). Lemma 6.2 applies, the source is in the required class, the loss of derivatives is finite.
5. **Lemma 10.4: correct.** The polynomial solution is right and the jump vanishes.
6. **Final proof of (1.4): correct** (R4 and R5 are missing references, not missing arguments).

---

## (ii) Problems found (all cosmetic)

**R1. Lines 614–620, used at line 627.** Lemma 10.2 bounds A_i and D^jA_i on U_H but not ∂_zD^jA_i. The proof of Prop. 10.3 needs the
latter for the integral part of (5.2) at H⁺ ("on U_H everything is bounded"). It is true: by Lemma 6.1 the A_i are smooth functions of
(ω,x,θ) on x ∈ [0,1], and κ_H stays away from 0. *Repair:* add "and ∂_zD^jA_i" to the statement.

**R2. Line 626.** "Lemma 6.2 holds for 𝒮 with the same proof, because near each end 𝒮 has the form (6.1)". The cut-off ϖ(|ω|x) now
depends on ω, which the proof of Lemma 6.2 did not have. It does no harm. Where ϖ = 1 the flow is x_η = xω/ω_η, so |ω|x is constant along
it and the region |ω|x ≥ 2 is invariant. The transition zone 1 ≤ |ω|x ≤ 2 is a compact x-set at fixed ω. Lemma 6.2 is an identity at fixed
ω, so no uniformity in ω is needed there; the uniform bound comes afterwards from Prop. 10.1. *Repair:* say this in one sentence.

**R3. Lines 604–606.** The bound for x ≤ 1 from sources in x′ ≥ 1 is stated without the computation. It is the display of line 599 at x = 1,
because ρ = 64 for all x ≤ 1. *Repair:* one clause.

**R4. Line 644.** The ω-derivative of ρ(ω)(−iω)^iD^jψ also contains D^jψ itself. That term is bounded by Prop. 10.1 with β = 0 on U_H,
which is not cited here.

**R5. Lines 648–652.** At x = 0, t̃* = τ♮ + const. The step from the τ♮-weighted Plancherel bound to ∫_τ^∞ dt̃* needs τ larger than twice
this constant. For the remaining bounded range of τ use Lemma 7.1, which the text invokes only for τ ≤ 2.

**Remark on the inputs (not a defect).** The PC-980 proof map marks (R16)–(R22) "argued; not audited". Section 10 does not depend on that:
(R16) is an elementary inequality that I verified exactly, and lines 140–148 reprove the kernel bound from (I1) alone.

---

## (iii) What I verified, and how

### Item 1: (I3)
- *Quotations.* (I1) follows from Lemma A9 for N ≥ N_* (it allows any C₂ ≥ 3K₀ = 300) and from A7, A8, B5 below N_*. The passage from
  groups to levels uses (G3), N/4 ≤ B ≤ 4C₀N, and is right. (R16) and (R17) are quoted correctly, with b = w³ and g = 4/3.
- *Proof, by hand.* |u|″ ≥ (λ−k²)|u| holds because 2is∂_yk is imaginary. The cosh comparison gives e^{−2L/3} for each factor on the middle
  unit interval, so e^{−4L/3} for the product. K = hq′ − h′q is correct with the unit jump. Powers of N: N·N from (I1), N from the
  midpoint derivative and (1+log N)² from the weights, together ≤ CN⁴. End-point distances: b₀ − r = log(16T_N) for every m;
  l − a₀ = log(32T_N) for m = 0; l = log 64 for m ≠ 0. J_ω is non-empty because |ω| < 1/1024.
- *(R16) exactly* (`r16.py`): after subtracting 16/9, the polynomial in ℓ−1 has coefficients 0.99976, 2.9955, 0.4619, all positive. For
  m = 0 the margin is 0.461. With true eigenvalues, min(λ−k²) on J_ω over 280 cases is 2.245 (16/9 = 1.778 is needed).
- *Numerics with my own kernel* (`kernel.py`, agrees with mpmath to 2e−12; `test_I3b.py`): 480 cases, m = 0, ±1, 3, s = ±1, five levels,
  |ω| from 9e−4 to 1e−10, both signs, all four derivative entries, C₂ = 300. Worst ratio to the (I1) bound 601, to the (I3) bound 75. Both sit
  in the arm corner, where PC-980 Lemma A8(e) predicts 2C₂/N. In the core the (I3) ratio is ≤ 0.044. No growth as ω → 0.

### Item 2: Proposition 10.1
- I recomputed all integrals of lines 599–606 for both β. β = 0: x^{−4/3} + x^{−3/2}. β = −7/6: the three terms are
  ≤ Cx^{−1/3} = Cx^{−3/2−β}. For x ≥ X₀, for the commutator terms at both ends, for the sources in x′ ≤ 1 and for the terms χ_eu_e the
  stated bounds hold. The conversion |ψ| = x^{3/2}|u|, with x ≤ T_Nr₀ in the core, gives r₀^{1/6} + r₀^{−β}, i.e. q^{min(β,−1/6)}. The arms
  follow from Lemma 4.1(iii), with q ≍ |ω| at infinity and q ≍ 1 at H⁺. The claim on U_H holds because ∫x′^{−4/3−3/2−β}dx′/x′ converges.
- `test_prop101.py`: the operator with absolute values, |𝒫|^{−1}∫|K||𝒫|q^β dy′ on [a₀,b₀], divided by the claimed bound, does not change
  between |ω| = 9e−4 and 1e−10 (m = 1, ℓ = 1: about 745 on U_I and 1280 on U_H for both β; the size comes from C₂ = 300).
- `largeN.py`: no growth in N up to ℓ = 28. (My ℓ = 40 rows failed their Wronskian check and are not used.)
- `test_p101_full.py`: complete solutions, arms included, for random sources that saturate (5.2): ratios ≤ 0.31, uniform for
  |ω| = 9e−4 … 1e−8, both β.

### Item 3: Lemma 10.2
- `comm.py` (sympy, own derivation with generic functions): (3.1) at both ends, (C3), the formula of line 618 for A₂, A₁, A₀ for both signs
  of ω, and (6.2) with h = 1 at H⁺ all hold identically.
- Bounds by hand: q/z = 1 + |ω|x ≤ 3 for x ≤ 2X₀ covers the support of ϖ′. For x ≥ 2X₀ only −4iD + ∂_ωc + ω^{−1}Dc is left, with
  |∂_zD^jA₀| ≤ C|ω|^{−1} ≤ Cq^{−2}.

### Item 4: Proposition 10.3
- *Lemma 6.2 for 𝒮:* applicable, see R2.
- *Source class, β_I = −7/6.* Sup part: q^{−1}·q^{−1/6}. Integral part: |ω|·|ω|^{−2−1/6} = |ω|^{−7/6}. At H⁺ (β_H = 0) all terms are bounded.
- *The term ω^{−1}ϖDf:* ≤ C|ω|^{−1/2} in both parts, using (D^{j+1}f)(ω,I) = 0 and ∂_zD^{j+1}f ∈ L². This is well below |ω|^{−7/6}.
- *Derivatives:* Prop. 10.1 is used twice, with J+2 in between because of A₂D²ψ. The loss is finite.
- `test_source.py`: both parts of the norm of 𝒮f − [𝒮,L]ψ, for j = 0, 1, 2, stay bounded for |ω| = 9e−4 … 1e−8. sup q^{7/6}|𝒮ψ| on U_I and
  sup|𝒮ψ| on U_H are constant to about 4 %. (For j = 2 the entries are large and
  fluctuate, because my cut-off is steep and only just resolved; they show no growth as ω → 0.) L(𝒮ψ) = 𝒮f − [𝒮,L]ψ holds numerically to between 1e−10 and 9e−5.

### Item 5: Lemma 10.4
- *Static solution:* checked exactly for ℓ = 1…8, m = 1, 2, 3, both as a solution of x²Φ″+2imΦ′−ℓ(ℓ+1)Φ = 0 and after multiplication by
  x^{−1/2}e^{−im/x} in 𝔏₀u = 0. All coefficients are non-zero. The change of gauge from |𝒫_H| = x^{−1/2} to |𝒫| = x^{−3/2} gives growth x^{ℓ+2} ≥ x³,
  against the allowed x^{1/6}(1+log x)^p.
- *Growth bound:* (10.3) is used only for |ω| ≤ 1/x, i.e. x ≤ X₀, where it holds.
- *Test requested in the assignment* (`colloc.py`, `test_omega0.py`): my own multi-domain collocation solver, s = +1, four coupled levels,
  f ≠ 0 at both ends. For m = 1, |ψ(ω,0)| → 0.93125407 from both sides and |∂_ωψ(ω,0)| → 3.4922734 from both sides. There is no logarithm down
  to |ω| = 1e−9. The jump |ψ(ω,0)−ψ(−ω,0)| is 6.985|ω|. The same picture holds for m = −1, 2, 3.
- `uniform.py`, m = 1, −2, 6, 10, source fixed in the manuscript's gauge: the jump and its x-derivative vanish linearly in ω, uniformly on [0,1].
  In the manuscript's gauge, sup_{U_H}|∂_ωψ| and sup x^{−7/6}|∂_ωψ| on 1 ≤ x ≤ X₀ are constant in ω. (The other scripts use an analytic gauge
  that differs from it by a factor smooth up to both ends.)
- `static.py` (mpmath): the static Green value built from Φ and its decaying partner agrees with ψ(±1e−7, 0) to relative 1e−6 = O(ω), for
  (m,ℓ) = (1,1), (1,2), (−2,2), (3,4).
- `cross.py`: the solver and the Green-kernel formula agree to 2e−9 … 2e−8. (Different methods, but both use my gauge coefficients and
  differentiation matrix; the kernel was checked separately against mpmath.) ∂_ωψ agrees with central differences to 6e−8 … 2e−5.

### Item 6: final proof
- Absolute continuity: ψ is differentiable for ω ≠ 0 with an integrable bound on the derivative, and the one-sided limits agree. Plancherel is
  applied in the Hilbert space H^k(S²) for fixed x with a constant independent of x. Fatou at x = 0 is justified because CΛ^pd₀ dominates.
  The flux integrand is a first-order expression in T, Z, ∇̊ of Ψ₊ at x = 0 (e₄ = 4K/Σ there), so it is covered.
- *Threshold m/2* (`thr_m2.py`): |ψ₁(ω,0)|/|κ_H|^{1/2} and the same quotient for h∂_hψ₁ stay bounded for |κ_H| = 1e−2 … 1e−12, m = 1, 2, 3.
  For m = 1 they are log-periodic.
- *Time domain* (`timedomain.py`, `tdlong.py`): direct evolution of the s = +1 equation on slices that reach both ends, data non-zero at both
  ends. It starts from equation (2.1) with ω → i∂_τ, so it tests the conclusion without the frequency-side argument, but it does not test (2.1).
  - m = 1: |φ|τ^{3/2} on H⁺ is 50.7, 53.6, 55.3, 56.3, 57.0 at τ = 200, 400, 800, 1600, 3200 and 57.2 at 4800.
    (1+τ)²·Σ_{t≥τ}|φ|² (value only, step 1, `fluxconv.py`) is 1406, 1511, 1575, 1612, 1632 at the same five times. The increments shrink, so
    there is no hidden power of τ. Two resolutions give the same numbers; pointwise they agree to 1 % up to τ = 4503.
  - m = 2: (1+τ)²·flux is 524 and 539 at τ = 200 and 400. m = −1: 290 and 133 at τ = 50 and 100; this run is resolved only to τ ≈ 370.
  - The m = 2 and m = −1 values also lie in the range where two resolutions agree to 1 %.
- *The ω ≈ 0 part alone* (`lowpass.py`): filtering the m = 1 time-domain signal to |ω| < 0.3 leaves a part with local exponents −4.4 to −7.5
  for τ = 100 … 400 (after that, noise). ∫τ²|W⁽⁰⁾|²dτ has converged by τ = 200. This is the statement Section 10 needs, with a wide margin.

---

## (iv) Overall verdict

**Yes: (1.4) for m ≠ 0 is proved, given Sections 1–9 and the PC-980 inputs.** The argument is not circular. It uses the earlier results within
their hypotheses: Lemma 4.1 with κ_H = −m ≠ 0 at ω = 0; Lemma 5.1 and Prop. 5.2 only for ω ∉ {0, m/2}; Lemma 6.2 at fixed ω; Prop. 8.2 only
for the other two contributions. The exponents −1/6 and 7/6 are not sharp, but the proof does not need them to be.

---

## (v) Not checked

- Sections 4–9 were read, not refereed. Of these I re-derived (3.1), (C3) and (6.2), followed the proofs that Section 10 quotes, and tested
  the behaviour at m/2 numerically. Not verified: Lemma 7.1 (energy estimate up to null infinity), Lemma 7.2, Prop. 7.3, and the frame
  computations behind (9.5), except e₄ at H⁺.
- The proof of (R3) in PC-980 and the mode stability theorem it uses. I only tested (I1) numerically.
- Dependence of the constants on m: only m between −3 and 10 was sampled, and nothing is claimed.
- The numerics are finite tests in double precision. They support the estimates and do not prove them; the verdicts rest on the derivations.
