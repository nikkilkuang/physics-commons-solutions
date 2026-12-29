# Review 2 (analysis): every formula, inequality and constant of `revision/step4_stationarity.md`

Reviewed version: md5 `1e34edd7025e03d2ce8caef5739c3498`, 391 lines (state of 2026-12-29T03:01Z, unchanged at 03:31Z).
All numbers below come from my own code in `/workspace/scratch/review_analysis/` unless I say otherwise.

## Verdict

**Holds after minor repairs.** One step is wrong as written: section 4 says that the a_j commute exactly with every packet that went out more than D₀ earlier. This can be repaired with one more error term, which goes to zero. κ = 0.04255 does not change. I found no false inequality, wrong sign, wrong constant or divergent quantity in the numbered equations.

Independence: objection 1 is not my discovery. I read it in the author's `log.md` (entry of 03:06Z) while I was setting up; in my first reading of the text I had accepted (1) as an assumption. The log also names the kind of repair. The proof that no choice of packets helps, the numbers, the bound for the extra term and its test are mine. Near the end I also saw a summary of the other review in the log. I did not open that review.

## Objections

### FATAL
None.

### MAJOR

**1. The a_j do not commute with packets that went out more than D₀ = ¼ r_h ln S₀ earlier (section 1, assumption (1); section 4, before and after (4.1)).**

*Problem.* Section 4 uses "by (1) they commute … with all packets that went out more than D₀ before", and concludes that the d_j "are operators of R_p". (3.2) needs exactly this. But the packets (2.1) have tails. By the text's own law (1.2), (2.4) the commutator is [f_i, a_j*] = r̂_{i−j}, which is not zero for |i−j|T > D₀. It is also not "negligible" in the sense of section 1 (smaller than every power of 1/S₀), so it cannot be removed by "adding negligible multiples of the modes".

*Why no other packets help.* Negligible at t = ¼ r_h ln S₀ for all large S₀ means smaller than e^{−bt} for every b. By the Paley–Wiener theorem, a nonzero function of t with only positive frequencies cannot decrease exponentially, not even on one side, because ∫ ln|F(t)|/(1+t²) dt must be finite.

*Consequence.* Read as an exact hypothesis, (1) is false for the linear wave equation on a fixed Schwarzschild background, so the theorem would exclude its own model case. It is also stronger than the package. There, assumption 1 says "much later", and R7 puts all earlier packets, "however early", into B.

*Evidence* (`far.py`, real barrier, photon ℓ = 1, band 0.1–2.0, η = 0.05, q = 10⁻⁴):

| D₀ / r_h | largest \|r̂_d\| beyond D₀ | largest \|[c, f*]\| beyond D₀ | 1/S₀ |
|---|---|---|---|
| 100 | 2.5·10⁻³ | 0.11 | 10⁻¹⁷⁴ |
| 800 | 3.5·10⁻⁹ | 5.6·10⁻⁵ | 10⁻¹³⁹⁰ |
| 3200 | 2·10⁻¹⁶ (rounding level) | 3.3·10⁻⁹ | 10⁻⁵⁵⁵⁹ |

([c, f*] is given here by the Fourier coefficients of r̂*y, without the cut |l| ≤ k₁ and the factor (1+ε′)^{−1/2}.)

*The author's check does not test this claim.* `check_toy.py` puts everything that has gone out into B, not only the rows in 𝓘 ("on a periodic axis nothing commutes exactly"). I ran a copy with the text's literal 𝓘. Its own test "largest commutator of a c with what has gone out" then fails: 1.2·10⁻⁶ against the limit 10⁻¹⁰. With all rows, as in the author's version, it is 4·10⁻¹². In my two-channel model the values are 3·10⁻⁵ (rows in 𝓘) and 4·10⁻¹⁵ (all rows).

*Repair.*
- Replace (1) by a quantitative statement: |[f_β(φ_i), a_α(φ_j)*]| ≤ β_β((j−i)T) for (j−i)T > D₀, where β_β(t) decreases faster than every power of t. The linear law satisfies this. "o(1) as a matrix" is not enough for these early rows, because the quanta in them are not bounded by those of one period.
- Let the sum in (4.1) run over all packets of the slot that went out before the end of the period, with the true B. Then the d_j commute exactly with all of them. With N(u_{ν−1}) the distance is ≥ λ/2, and there the error is negligible.
- (4.5) stays as it is, because more rows only lower C = ‖X‖² − ‖BX‖².
- (4.6) gets a fifth error, δ_k⁵ = (1+ε′)^{−1/2} Σ_l y_l* Σ_{early (β,i)} B_{(β,i),k+l} φ_{β,i}. In (7.3) the 4 becomes 5, and the braces get the extra term Y₁² (Σ_β τ_β)(Σ_β τ_β N̄_β), with τ_β := Σ_{d>D₀/T} β_β(dT).
- This term goes to zero for fixed parameters, because D₀/T → ∞. I derived it with the Cauchy–Schwarz inequality and (6.1), and it held in a test with aligned phases (`farfix.py`).

### MINOR

**2. The κ_per table (section 12) does not use the choices of section 11.** The table minimises over k₁, b, ε and κ₁, sets ε₃ = 0 and L/(n_P P) = 1, and includes the cost κ₁s_∞, which (11.1) books elsewhere. With the stated choices k₁ = b = ⌊√m⌋, ε = 1/m, κ₁ = a^{1/2} the values also go to zero, but later:

| q = 10⁻⁴, P / r_h | 10⁵ | 10⁶ | 10⁷ | 10⁸ | 10⁹ |
|---|---|---|---|---|---|
| table of the text | 0.14 | 0.019 | 0.0024 | 0.0003 | 0.00004 |
| mine, best parameters | 0.141 | 0.0186 | 0.00235 | 0.00029 | 0.000036 |
| mine, choices of section 11 | 6.6·10² | 12 | 0.094 | 0.0105 | 0.0017 |

Fix: say that the parameters are optimised, and that P belongs to ln S₀ = 4P/r_h.

**3. The count of waves with ω < ω_min (section 10) is asserted, and Lemma D cannot give it.** With the lower limit ω_IR = S₀^{−b}T_H of A1, the error C ln S₀/ω_IR in Lemma D is far too large. Also, the "four kinds" leave out modes that straddle ω_min or Ω in frequency (I estimate about S₀^{1/2} per channel, harmless).
Fix: symmetrise the kernel, ½(ω/ω′ + ω′/ω) = 1 + (ω−ω′)²/(2ωω′). For frequencies in [ω_a, ω_b] this gives at most (ω_b−ω_a)(|I|+λ/2)/2π + (1/2π²) ln²(ω_b/ω_a) functions. The stated number 170 S₀^{15/16} is then safe.

**4. (0.1) needs "for S₀ larger than a value that depends on the parameters".** The Proposition says "for every choice of the parameters". The proof uses m ≥ 64 (for the choice k₁ = ⌊√m⌋), k₁T + D₀ + T ≤ λ/2, n_P ≥ 1 and the "large S₀" of Lemma D.

**5. Index ranges in (5).** (5) covers the f_i "not earlier than D₀ before the first a_j" and the a_j "in one period". 𝓘 begins ⌈D₀/T⌉T ≥ D₀ before a_{1−k₁}, which can be one row too many, and j starts at 1−k₁, before the period. Fix: use ⌊D₀/T⌋, or word (5) for these ranges.

**6. Remark after (3b).** "The mean of κ̂ is the mean of Σh_αN_slot up to a constant" is only an inequality. In the slot −ln ρ_H has the matrix ln(1+K^{−1}) ≤ PhP (Jensen), so ⟨κ̂⟩ − const ≤ Σ∫hN_slot, which is the wrong direction for an upper bound on Σ∫hN_slot. In a short test slot the difference was 0.1 % to 1.6 % for Hawking's own state (`khat.py`). It is an edge effect, but it needs a sentence. Nothing breaks, because (3b) is assumed.

**7. Lemma D needs a bounded N.** The functions lie in I only "up to negligible errors", and ∫N dω < ∞ does not control N on these errors. Both uses (N_H and an indicator function) are bounded.

**8. "Everything else … in the proof of Theorem 9 stays" is not right for the paragraph "A device".** It uses f_j, X_j and R_j of the replaced text. The device statement is not claimed in Part I, and the draft `changes.md` (item 16) already notes this. The header should say so too.

**9. Small points, no effect on the result.**
- ϑ(x)+ϑ(1−x) = 1 is not needed for (2.2).
- Gravitons of even parity have r′ times a phase (Zerilli against Regge–Wheeler). This changes none of the printed digits of κ_per.
- The entry 3.3 (q = 10⁻⁸, P = 10⁵) is from a coarse grid; I find 2.6.
- The toy of section 13 uses n·ω²/(ω²+0.15²), not n. With the exact n the ratio is again 0.993.
- The author's toy has one channel, so it does not test cross-channel errors or N̄_𝒜. My tests do, without a failure.

*Remark, not an objection.* The text says that the bounds are only asymptotic. In numbers: in the first parameter set κ_per < 0.01 needs P ≈ 2·10⁶ r_h, that is ln S₀ ≈ 8·10⁶.

## Answers to the points I was asked to check

- **δ¹ to δ⁴ add up exactly:** yes, to 6·10⁻¹⁵, with each δ computed separately from its formula.
- **Omitted rows:** the smallest |i−j| is k₁+1 for i > m and ⌈D₀/T⌉+1 for early rows, so |i−j| > k₀ is right.
- **Is (6.1) applicable to each δ?** Yes. δ¹, δ², δ³ are fixed functions, shifted in time. δ⁴ is reduced to single packets first. The factor (m+k₁+⌈D₀/T⌉)/m′ is right.
- **Matrix order in Lemma B:** right as written. The opposite order gives the complex conjugate matrix, with the same 𝒮.
- **Singular N in (A1):** no problem, also if the empty mode is a mixture of F and C.
- **Order of limits:** κ_per → 0 and E_tot = o(S₀) with the stated choices, once objection 1 is repaired.
- **Σ_α∫N_H(1+h_α) is finite:** 1.7573·10⁻² / r_h, dominated by photons with ℓ = 1; ℓ = 7 adds about 2·10⁻¹³.

## Table of the numbered equations

"Tested" means with my own code. "Slack" is right side minus left side.

| Equation | How checked | Result |
|---|---|---|
| (0.1) | re-derived from (3.1), (8.4), (9.5); not evaluated as a whole | right, given objections 1 and 4 |
| (0.2) | re-derived from (11.1) | right, given objection 1 |
| (1.1), (1.2) | re-derived | right; range of (5): objection 5 |
| (2.1)–(2.5) | re-derived, tested | right, to 10⁻¹² |
| (2.6), (2.7) | re-derived, tested (20 000 random cases) | right |
| (3.1), (3.2) | re-derived; (3.2) tested with true entropies, two channels | right if the c's commute exactly (objection 1) |
| (4.1) | re-derived, tested | algebra right; "operators of R_p" wrong as written (objection 1) |
| (4.2)–(4.5) | re-derived, tested with random and adversarial B errors | right, smallest slack 0.33 |
| (4.6), δ¹–δ⁴ | re-derived, tested | right |
| (A1) | re-derived, tested in Fock space (squeezed, coherent, fixed number, singular N) | right |
| (A2), (A3) | re-derived, tested by minimising the slack | right |
| (6.1)–(6.4) | re-derived; (6.1), (6.4) tested | right |
| (7.1)–(7.4) | re-derived; tested with correlated, modulated emission and B different for every x, p, s | right |
| (8.1), (8.2) | re-derived, tested (real barrier and random symbols, each part of the proof) | right |
| (8.3) | re-derived, tested for 4 bands | right |
| (8.4) | re-derived, evaluated for the table | right |
| (9.1)–(9.4) | re-derived, tested in a slot space built as in Section 3.1 | right |
| Lemma D | re-derived, constants tested | right for bounded N (objection 7) |
| (9.5) | re-derived, tested | right |
| (10.1), (10.2) | re-derived | right; (10.2) needs ε₃ ≤ 0.038 |
| (10.3) | re-derived, arithmetic evaluated | right for large S₀; count of low waves: objection 3 |
| (11.1) | re-derived | right |

## Numbers

| Quantity | Text | Mine |
|---|---|---|
| κ | 0.04255 | 0.0425452 |
| σ | 1.884·10⁻³ | 1.88371·10⁻³ |
| 1+κ without c at Γ < 10⁻⁶, 10⁻⁵, 10⁻⁴ | 1.0427, 1.0438, 1.0495 | 1.04275, 1.04381, 1.04951 |
| κ_par, four parameter sets | 0.059, 0.016, 0.0047, 0.0004 | 0.0594, 0.0161, 0.0047, 0.0004 |
| κ_per, q = 10⁻⁶, P = 10⁵ … 10⁹ | 0.51, 0.068, 0.0086, 0.0011, 0.00013 | 0.51, 0.066, 0.0083, 0.0010, 0.00013 |
| κ_per, q = 10⁻⁸, P = 10⁵ … 10⁹ | 3.3, 0.29, 0.036, 0.0046, 0.0006 | 2.6, 0.28, 0.036, 0.0045, 0.0005 |
| ε₅ that adds 0.001 | about 10⁻⁵q | 2.4·10⁻⁵q (q = 10⁻⁴), 1.4·10⁻⁵q (q = 10⁻⁶) |
| time after the Page time | 163.5 S₀r₀ | 163.46 S₀r₀ |
| solvable hole, stationary / modulated | 0.993 / 0.504 | 0.993 / 0.504 |
| one lattice, emission modulated with T | 0.97 … 1.03 | 0.972 … 1.027 |

Method: Frobenius series at the horizon, Taylor steps in r, matching to the asymptotic series. Twelve values were compared with 40-digit arithmetic (relative error of Γ ≤ 3·10⁻¹⁰). ℓ ≤ 5 as asked; ℓ = 6 and 7 do not change the digits. The author's table of Γ agrees with mine to 1.2·10⁻⁷.

## The author's scripts

All seven stored outputs are reproduced exactly from a copy (with at most 6 processes). The scripts test what the text claims, with two exceptions: the c's of `check_toy.py` are defined differently from (4.1) (objection 1), and the κ_per of `check_constants.py` is minimised over the parameters (objection 2).

## Not checked

- Whether the physical assumptions are true.
- The argument about labels and frames in section 10. I checked only its counting and arithmetic.
- (0.1) as one inequality with all explicit error terms.
