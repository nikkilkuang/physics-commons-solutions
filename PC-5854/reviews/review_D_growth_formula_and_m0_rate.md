# Review D: item (I3), the growth formula for m ≠ 0, and the rate for m = 0

**Reviewed file:** `/workspace/scratch/v2/solution_v2.md` (834 lines)
sha256 `ea9e2409f1814b24760e1e71aaad4e7c0da012c697ef6088841a001e0d1ba3e3`
Hash taken at the start (Wed Dec 30 10:18:44 UTC 2026) and again before writing (Wed Dec 30 11:19:35 UTC 2026): identical.

**These verdicts hold for this hash only.** `/workspace/solution/solution.md` was changed by others while I worked (at 11:22:57 UTC it had 889 lines and differed from the reviewed file in 219 places, some of them in my scope). I have not reviewed those changes; line numbers below refer to the hash above.

**Prior result used:** `/workspace/prior/PC-980/proof.md`, sha256 `0ed9185f3e546e9da2a54a539b40a1e6546b4c902bfbcbab8489da86879c2a77`.

**Scope:** (1) item (I3) with its proof; (2) Sections 11.1–11.3 and Theorem B(b); (3) Section 12 up to (12.1), and the first statement of Theorem B(c). The statements of Sections 3–8 and (I1), (I2) are assumed; I checked that they are applied within their hypotheses.

**Independence.** All code is my own, in `/workspace/scratch/revD/`. I did not open the author's scripts or the other review files (I only listed those directories). At the start I also read the project's `plan.md`, `log.md`, `status.json` and `README.md`; nothing below relies on them.

"CORRECT" below means that I re-derived the step by hand. The numerics are additional support and prove nothing by themselves.

---

## 1. Verdicts

No step in the scope is wrong. One sentence is missing (Section 2). One citation should be replaced by a one-line proof (Section 2b, recommended).

| Item | Claim | Lines | Verdict |
|---|---|---|---|
| 1 | (I3), m ≠ 0, exponent 4/3 | 139–156 | CORRECT, given (I1); see Section 2b on the source of (R16) |
| 1 | (I3), m = 0, exponent 3/2 | 139–156 | CORRECT, given (I1) |
| 2 | (11.1) | 668–676 | CORRECT |
| 2 | (11.2), normalisation of H_L, H_R | 678–686 | CORRECT |
| 2 | (11.3), definition of I₀ and W₀ | 688–692 | CORRECT AFTER A SMALL FIX: say that I₀ does not depend on χ |
| 2 | (11.4); Lemma B4(c) for both signs of d; \|W₀\| ≥ c | 692–699 | CORRECT |
| 2 | (11.5), other levels, interpolation | 701–710 | CORRECT |
| 2 | z → 0; term ℰ; series; Fourier formula; error terms; integration in τ | 715–730 | CORRECT |
| 2 | (11.6) | 732 | CORRECT |
| 2 | lower bound for \|P\|, every m ≥ 1 | 734–740 | CORRECT |
| 2 | Theorem B(b), (1.7) | 84–91, 666, 740–743 | CORRECT AFTER THE SAME SMALL FIX, given Sections 3–8 and I₀ ≢ 0 (Section 11.4, not my scope) |
| 3 | Proposition 12.1 | 786–799 | CORRECT |
| 3 | (12.1) | 801–803 | CORRECT |
| 3 | Theorem B(c), first statement | 92, 805 | CORRECT, given Sections 3–8 |
| – | Citations of PC-980 in these parts (B1–B4, C2, C3, (R16), (R17), A9, Part II §3) | | CORRECT; each says what is used, hypotheses satisfied. But PC-980 marks (R16)–(R22) "argued; not audited" (Section 2b) |

---

## 2. The one required fix

**Gap.** Line 679 chooses the cut-off χ with an ϵ₁ that depends on the support of the data, and (11.3) defines I₀ through ĝ, hence through χ. Theorem B(b) (lines 86–87) and line 775 ("By its definition I₀ is a continuous linear functional of the data") speak of *one* functional on the whole data space. Data with different supports need different ϵ₁, so both well-definedness and linearity need the independence of χ. The text does not say this.

**It is true, and one sentence closes it.** Let χ, χ′ be two admissible cut-offs for the same data. Then (χ−χ′)u has compact support in (t,y), and V = e^{iω_*t}H_R(ω_*,y)S_*(θ) satisfies the transposed equation, because 𝔏_ω is symmetric for the bilinear pairing with dy sinθdθ and i∂_t transposes to −i∂_t. Hence ∫V𝔏((χ−χ′)u) = 0. For two data take the smaller ϵ₁. For supports in a fixed compact set ϵ₁ can be fixed, and I₀ is then continuous in the C^∞ topology.

**Suggested text after (11.3):** "I₀ does not depend on χ: for two admissible cut-offs, (χ−χ′)u has compact support and e^{iω_*t}H_R(ω_*,·)S_* solves the transposed equation, so the difference vanishes after integration by parts. Hence I₀ is linear on the whole data space, and continuous on data supported in a fixed compact set."
(It also follows from (11.6) and |P| ≥ c, or from the formula in line 767.)

**Severity:** small. No rate or constant changes.

**Numerical confirmation** (`r13_*.log`, m = 1, 2): I₀ with a sharp cut-off at τ = 0 and with smooth cut-offs switching in (0.02, 0.12) and (0.05, 0.35) agree to a relative 1.2e-9 or better. For a late window (0.2, 0.9) the difference is about 1e-5. For m = 1 I traced this to truncation at large x: it is unchanged when the radial or the time resolution is increased, and falls (2.1e-5, 1.2e-5, 8.7e-6) as the outer cut goes to x = 90, 181, 403. My test data are Gaussian in log x, not compactly supported, and have reached infinity by then; the manuscript's small ϵ₁ excludes this case.

---

## 2b. Recommended: do not rest on (R16)–(R17) of PC-980

Line 832 lists (R16)–(R17) among the inputs taken from the "accepted result #8644". The proof map of PC-980 (§I.0, step 9) gives (R16)–(R22) the status **"argued; not audited"**. The other lemmas cited in my scope (A7–A9, B1–B5, C1–C3) are written out in its Appendix A, which was audited.

This is not a gap in the manuscript, because neither estimate is really needed:
- (R17) is reproved in full in lines 145–156.
- (R16) is used once (line 147). It follows in one line from |m| ≤ ℓ, |ω| < 1/1024 and x ≥ 64 on J_ω: λ_ℓ−k² ≥ (ℓ+½)²−2(ℓ+1)|ω|−(1/16+2|ω|+(ℓ+2|ω|)/64)², which is at least 2.2397 at ℓ = 1 and increases with ℓ. I checked this by hand; the numerical minimum over 1720 cases is 2.2447 (`r15.log`).

I recommend to put this line into the proof of (I3) and to remove (R16)–(R17) from line 832.

---

## 3. What I re-derived

### Item 1: (I3)
- |u|″ ≥ (λ−k²)|u| in the sense of distributions; the maximum principle applies since λ−k² > 0.
- m ≠ 0: for |ω| < 1/1024, λ−k² ≥ (|m|+½)²−2|ω|(1+|m|)−(1/16+2|ω|+(|m|+2|ω|)/64)² ≥ 2.2397 > 16/9.
- m = 0: λ ≥ 9/4−2|ω|, ϱ ≤ 1/4, ∫ϱ ≤ 1. The Green-function bound, e^{−3|y−y′|/2}E(y′) ≤ E(y), P₀ ≤ DE and hence P ≤ (3/2)DE are all correct.
- hq′−h′q = K_ℓ at every v, also after ∂_y, ∂_{y′}, because only homogeneous solutions are used. N ≥ 2, so the length 1/N fits in the unit interval.
- Weights: l−a₀ = log(32T_N) for m = 0; l = log 64 for m ≠ 0; b₀−r = log(16T_N). The product gives N³(1+log N)²w³w′³e^{−γL} ≤ CN⁴w³w′³e^{−γL}.
- No constant depends on ω or m, and the N-dependence is as stated.

### Item 2: Sections 11.1–11.3
- (11.1): λ_* ≥ ¼; trial function with ⟨cosθ⟩ = 1/(m+1); right side exactly −1/10 for m = 1; ν²/m² ≥ 0.354 for m ≥ 2.
- (11.2): H_L = d^{s−½+2iω}𝒫_HΦ, also for d < 0 with arg d = π; Wr = H_LH_R′−H_L′H_R matches the unit jump of ∂_yK.
- (11.3), (11.4): A_e, B_e rederived from the Whittaker connection formula, with the gamma-function identity for ρ_ν.
- Lemma B4(c) covers the closed upper half-disk, hence both signs of d. On 0 ≤ Im t ≤ π, |W₀| ≥ 2ν|A_LA_R|e^{−πν}(1−ρ_ν) > 0.
- (11.5): the replacements cost |d|^{−1}Λ, the other levels |d|^{−1/2}Λ³. (6.6) at z = 0 needs no subtraction, since σ_H = −1. Interpolation between i = 0 and i = 3 gives the exponent −1−i/6, that is −4/3 at i = 2.
- z → 0 is dominated by |h|q^{−3/2} ≤ |h|^{−1/2}. The series is dominated by Cρ_ν^n|d|^{−3/2} for both signs of d, and is summable after three integrations by parts.
- The Fourier formula holds at Re α = 3/2 because h(h+i0)^{−α} = (h+i0)^{1−α} is locally integrable.
- |P|: cosh(πy_n) ≤ e^{2πνn}cosh(πy₀), and both ρ_ν and the prefactor decrease in ν on ν < m. The bound is 0.2734 for m = 1 and below 0.01 for m ≥ 2, so |P| ≥ 0.72|c₀|, and c₀ ≠ 0.
- Lemma 8.1 is used with e = −1/3 (here) and e = 0, 5/6 (Section 12), all inside its range; its proof covers z = 0 for e > −1.

### Item 3: Proposition 12.1 and (12.1)
- For x ≤ 1, ρ(x) ≍ max(x,|ω|). The contributions of x′ ≥ 1, of x′ ≤ 1 and of the two commutator terms are as stated, and so is the arm.
- M_β = 1 for the class (0,½).
- The induction closes: S^if₁ lies in this class by (6.5), and A_{i,i′}ψ^{(i′)} is O(qΛ^p) at H with ∫₀^{κ̂}|∂_z(·)|dz ≤ Cκ̂Λ^p, and is as in Prop. 6.4 at I.
- (12.1) follows from Lemma 8.1; |ω| ≤ q ≤ 2q^{5/6} is right since q ≤ 1+κ̂.

---

## 4. Numerical checks

| Check | Result | Log |
|---|---|---|
| (3.1) at both ends, s = ±1; normalisation of H_L, H_R; A(m/2); trial values | exact (sympy) | `r1_algebra.py` |
| ν for m = 1, 2, 3, 4, 5 | 0.383916, 1.336090, 2.198032, 3.054495, 3.911494 | `r2`, `r5` |
| (11.1) and the \|P\| bound, m = 1…80 | no violation; min ν/m = 0.668 for m ≥ 2 | `r8_Pbound.py` |
| Σ_{n≥1}\|c_n/c₀\| | 0.0243 (m = 1), 1.1e-5 (m = 2) | `r8_Pbound.py` |
| (11.4), m = 1, 2, 3, 5 | both sides agree to 15 digits | `r2_m*.log` |
| Lemma B4(c), both signs, \|d\| = 1e-1…1e-12: \|Wr−W₀\|/(\|d\|^{1/2}(1+\|log\|d\|\|)) | ≤ 0.49 at \|d\| = 0.1, falling to ≤ 2.4e-6 at 1e-12 | `r2_m*.log` |
| \|W₀\| divided by the lower bound above | ≥ 1.000 in all cases | `r2_m*.log` |
| (11.5), 3 levels, both signs: \|ψ_*/(I₀𝒢)−1\| at \|h\| = 1e-3, 1e-5, 1e-7 | m = 1: 2.3e-2, 4.2e-4, 5.8e-6; m = 2: 1.8e-3, 1.6e-5, 1.3e-7 (last value h > 0 only) | `r3_m*.log` |
| (11.5): \|h\|^{4/3}\|(h∂_h)^iℰ\|, i ≤ 2 | ≤ 0.12, tends to 0 | `r3_m*.log` |
| (I3): sup\|K_ij\|e^{γd_ω}/(N⁴w³w′³), C₂ = 300, all i, j | ≤ 49.5 (N = 2); decreases in N and as ω → 0; ≤ 7.1e-4 for d_ω ≥ 2 | `r6_s*.log`, `r6b_*.log` |
| (I3), m = 0, ℓ = 1: N sup\|K\|e^{γd_ω}, \|ω\| = 9e-4…1e-12 | 0.667 throughout for γ = 3/2; grows 1.36 → 83.7 for γ = 1.6, so 3/2 is sharp | `r6b_a.log` |
| sup P/(DE), bound 3/2 | 1.003 for the true ϱ; 1.408 for ϱ = ¼ on length 4 | `r15b.log` |
| Prop. 12.1: sup_{x≤1}\|S^iψ\|, i = 0…3, source e^{−4x}, \|ω\| = 1e-3…1e-9 | ℓ = 1: i = 0 grows like ⅓log(1/\|ω\|) (1.69 → 6.23), i = 1…3 bounded by 0.334, 0.118, 0.083; ℓ = 2, 4, 7: uniformly bounded, i = 0 values 0.250, 0.0556, 0.0185 | `r14_k*.log` |

The logarithm in Prop. 12.1 is really present for ℓ = 1.

**(11.6) end to end, without any fitted constant.** Ratio of the computed e^{imτ/2}a(τ) to I₀τ^{1/2−im}P(log τ), with I₀ from (11.3):

| m | frequency side, 7 levels, τ = 1e5 (`r5_m*.log`) | own time evolution (`r10`, `r11`) |
|---|---|---|
| 1 | 1.000246 − 0.000151i | 1.00184 − 0.00147i at τ = 512 |
| 2 | 1.000002 + 0.000017i | 0.99687 + 0.00557i at τ = 512 |
| 3 | 0.999944 + 0.000020i | 0.98848 + 0.00879i at τ = 256 |
| 4 | 1.000063 + 0.000130i | 0.98661 + 0.00817i at τ = 256 |
| 5 | 0.999983 + 0.000070i | not run |

The time-domain entries agree between two radial resolutions to about 1.4e-4 or better (1e-6 for m = 3, 4). On the frequency side (τ = 30…1e5) the absolute error times τ^{1/2} stays between 0.3 and 2.7 and grows slowly, so the true error looks like τ^{−1/2}log τ; the claimed O(τ^{1/3}L^p) holds with much room.

**(12.1) end to end.**
- Frequency side (`r9*.log`): τ|φ(τ,0)| = 0.283, 0.309, 0.323, 0.329, 0.332, 0.3328, 0.3331 at τ = 30, 100, 300, 1e3, 3e3, 1e4, 3e4.
- Own time evolution (`r12_*.log`), three data sets that do not vanish on H⁺ or at infinity: τ‖φ‖ on H⁺ is 4.41, 7.14, 0.294 at τ = 512 and changes by at most 2.2 % in the last doubling of τ; τ‖Tφ‖(z+1/τ)^{−5/6} stays bounded. With the limit 1/3 seen on the frequency side, this shows that the rate τ^{−1} is attained.

---

## 5. How to read my logs (failures of my own code)

Some files in `/workspace/scratch/revD/` contain values that look like counterexamples. They are errors of my programs:

- `r7c_k3.log` (ℓ = 4) shows sup|ψ| up to 1.2e11. This is cancellation in the representation ψ = g+a·f. The expected rounding error is 7.5e-2, 7.5e4, 7.5e10 at |ω| = 1e-5, 1e-7, 1e-9, matching the bad rows. `r14` recomputes without cancellation, reproduces ℓ = 1, 2 and gives 0.0556 for ℓ = 4. `r7b.log` contains only a crash.
- `r10_*`, `r11_*`: the ratio breaks down at late times (τ ≥ 512 at NX = 90; τ ≥ 1024 is not converged at any resolution used). The discrete generator has spurious eigenvalues with real part 0.0094, 0.0055, 0.0034, 0.0019 for NX = 60, 90, 130, 190 (m = 1), and the breakdown moves accordingly. I quote only rows that agree between two resolutions.
- `r15.log`, part (c), shows sup P/E = 2.13. This is an unstable shooting method; `r15b.log` replaces it.
- `r9a`–`r9c`: values away from the horizon are spoiled by cancellation; use `r9d_*`.
- `r6b_a.log`: four rows (N = 31, |ω| ≤ 1e-5) overflowed and are discarded.

The four `r14` runs took about 8 minutes each, longer than the requested minute.

---

## 6. Not verified

- Section 11.4 (I₀ ≢ 0); the conserved charge and the data with 𝒬 ≠ 0; Theorem B(a).
- The statements of Sections 3–8, Lemma 7.1, (I1) and (I2) themselves.
- The descriptions of the author's test scripts.
- (I3) numerically only for m ∈ {0, 1, 2, −2, −7} and N ≤ 12 (N = 31 only for m = 0, |ω| = 9e-4); (11.5) numerically only for m = 1, 2; time evolution only for m = 0…4. Beyond that the evidence is the proof.

---

## 7. Minor remarks (optional)

1. **Lines 85–89, 690, 715.** S_* is written as a function of θ, while Ψ₋(τ,r₊,·) carries e^{imφ̃*}. Say that the factor is stripped (or included in S_*), and fix the normalisation (2π).
2. **Lines 87–89.** P is called explicit but not given: refer to (11.6). Say that the constant in O(τ^{1/3}L^p) depends on the data (through their support), not only on D^K.
3. **Line 683.** For H_R the power is t^{−s−1/2}, not t^{s−1/2}; "similarly" hides the change s → −s.
4. **Line 690.** The symbol r := B_LB_R/(A_LA_R) clashes with the radius r. The letters r and q in the proof of (I3) also clash with the radius and with q_e(z).
5. **Line 682.** δ₀ is decreased after Sections 6–8 have used it. This is harmless; say so.
6. **Line 707.** Choose S_{ℓ₀}(ω) real with positive overlap with S_*; otherwise ⟨S_*,S_{ℓ₀}(ω)⟩ = 1+O(d²) holds only up to sign.
7. **Lines 151–156.** If l = y or r = y′ the end-point values are one-sided limits. Mention that the power obtained is N³(1+log N)² ≤ CN⁴.
8. **Line 728.** Three integrations by parts give O(τ^{−3}); the stated τ^{−2} is correct but weaker.
9. **Line 738.** Only "ρ_ν is decreasing in ν" is stated; the prefactor (1+4(m−ν)²)^{1/2} is decreasing too, and this is used for m = 1.
10. **Lines 792–794.** The factor F_ℓ is missing in the bounds for |𝒫f_ℓ| and |𝒫_I(z_*)|V_I (or say F_ℓ = 1).
11. **Line 803.** State the range of τ in (12.1); bounded τ follows from Lemma 7.1.
12. **Line 744.** "Differences of order 1/τ": my data suggest (log τ)/τ.
