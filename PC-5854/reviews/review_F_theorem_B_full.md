# Review F: Theorem B(b), Theorem B(c), example data, Section 1 remarks, Section 13, README

- Text reviewed: `/workspace/scratch/v3/solution_v4.md`, sha256 `677f7a71c1f24d647c30cef33be75e7346b56fa0f634604210f53eae6e738647`.
- README.md was edited by others while I worked. My verdict is for the version of 12:03:49 UTC, sha256 `2257f42a263b034a4fa93569712158fb71e97d1efabc074788286e487d31f0fa`
  (copy: `/workspace/scratch/revF/README_copy.md`), called R below. An earlier version, `8cc9f802...` (seen from 11:46 to 12:00 UTC), is called R-old.
- Time of this report: 2026-12-30 12:05 UTC (`date -u`).
- Taken as given, as instructed: Sections 3-10 and the PC-980 inputs. I checked that they are applied under their hypotheses.
- "l." means line of the reviewed text, "R 20" means line 20 of README.md in version R.

## Result

I found no gap and no false mathematical step in Section 11, Section 12 or (I3) for m = 0. Theorem B(b) and B(c) are proved, given the inputs.
Still open: two small fixes in the text (Problems 1 and 2), one sentence of the README about the source paper (Problem 3), one wording point (Problem 4).
Already repaired in the README at 12:03 UTC: the growth formula stood there without its hypothesis (Problem 5).

## Verdicts

| Item | Lines | Verdict |
|---|---|---|
| (1.1), frame, conversion to Ψ₊, Ψ₋ | 18-37 | CORRECT |
| Foliation remark (6.02 against 2.14) | 23-31 | CORRECT |
| One form = two scalars; real fields | 39-44 | CORRECT |
| Data norm; Cauchy-Riemann remark on υ; comparison with Ē_p | 51-66 | CORRECT. No existence statement for data is used silently |
| Statement of Theorem B | 102-117 | CORRECT (in (1.7) the constant of the O-term depends on the data; this could be said) |
| (I3) for m = 0, exponent 3/2 | 171-188 | CORRECT, and 3/2 is sharp for ℓ = 1 |
| Upper bound in B(b); reduction to m > 0 | 704-705 | CORRECT |
| 11.1, (11.1) | 707-715 | CORRECT |
| 11.2, (11.2), (11.3), (11.4), bound for W₀ | 717-742 | CORRECT |
| (11.5) and its proof | 744-753 | CORRECT |
| 11.3, (11.6), bounds for P, step to (1.7) | 758-787 | CORRECT; wording in l. 787 (Problem 4) |
| 11.4, (11.7), (11.8), A_V, Stokes, independence of the cut-off | 789-812 | CORRECT; SMALL FIX in l. 794 (Problem 1) |
| 11.4, I₀ is not identically zero | 814-820 | CORRECT |
| Prop. 12.1 and (12.1) | 829-850 | CORRECT |
| Conserved charge, limit −(√2/4)𝒬 | 852-857 | CORRECT |
| Data (12.2), 𝒬 = 32π/3 | 859-872 | CORRECT |
| Section 13, checks and numerics | 878-884 | CORRECT (logs agree with the text; the nine `check_*` scripts pass in my copy) |
| Section 13, what the proof relies on | 886 | SMALL FIX (Problem 2) |
| Section 13, not claimed | 888 | CORRECT |
| README, growth formula | R 20-22, 113-114 | CORRECT now; in R-old the hypothesis was missing (Problem 5) |
| README, what [BT] prove and conjecture | R 33 | SMALL FIX (Problem 3) |
| README, all other mathematical statements | R 14-19, 23-25, 34-37, 42-56, 96-115 | CORRECT as a summary of the text (Theorem A, B(a): compared with the text only; Table 1 of Casals-Zimmerman, R 23 and 37: not verified) |

## Problems still open

**1. l. 794: a factor 2 in υ is passed over.** [BT] define υ^{[0]} = −ρ̂+iσ̂ in (3.39). With their definitions of ρ, σ, α, ᾱ this is 2ϰ²φ̂₁. But the
printed (3.40)-(3.43) are equivalent to d𝓕 = 0 only for υ = ϰ²φ̂₁. So (3.39) and (3.40)-(3.43) do not fit together in [BT], and l. 794 uses the
second normalization without saying so. Check by hand at a = 0: the paper's equation for ∇̸₄ᾱ gives
(1/√2)(e₁−ie₂)(−ρ̂+iσ̂) = (r³/Δ)e₄(r^{−1}α^{[−1]}), the printed (3.41) has r³/(2Δ).
*Effect:* none on any theorem. υ occurs in no statement, and l. 56-61, 794-812 and 865-872 use only (3.40)-(3.43).
*Repair:* one sentence in l. 794. (R 101 now says it correctly, and the current `check_F_pairing.py`, block F7, finds the same factor.)

**2. l. 886 (also l. 140): the inputs from PC-980 are not described completely.**
(a) Also used are (R5) (l. 294), Lemma C2(b) (l. 152) and the constants and ratio of Part II §3 (l. 731-737). L. 133 and l. 721 say "B1-B4", l. 886 says "B2, B4".
(b) The text calls the inputs an "accepted result". PC-980's own proof map (`proof.md`, table in I.0, rows 5 and 9) gives the status **"argued; not audited"**
to the steps that contain (R5) and (R16)-(R17). The reviewed text does not say this. (The steps behind (I1), (I2), B2 and B4 were audited and are written out in PC-980's Appendix A.)
It is not a gap here, because what the proof needs from the unaudited steps is elementary or is proved again:
 - (R16) is elementary. For |ω| < 1/1024 and 64 ≤ x ≤ 1/(16|ω|): λ_ℓ ≥ (|m|+½)²−2|ω|(1+|m|) and |k| ≤ 1/16+2|ω|+(|m|+2|ω|)/64, so
   λ_ℓ−k² ≥ 2.23 for |m| = 1 and more for larger |m|; needed is 16/9.
 - (R17) is proved again in l. 177-188. For m = 0, the case used in Theorem B(c), that proof does not even use (R16).
 - From (R5) the text needs only the classical expansion at an irregular singular point. PC-980's Lemmas A7, B2 and C2 use the construction
   behind (R5); its contraction argument is written out again in the proof of Lemma B2(b).

*Repair:* complete the list and add the two status entries with these three reasons. (R 108 already refers to such a list in Section 13. The reviewed text has none.)

**3. R 33: Conjecture 5.6 is described wrongly.** The README says that [BT] "state the case |a| = M as Conjecture 5.6". They state it for all |a| ≤ M with a constant
that is uniform in a, and stress this in a remark after it (`target.md`, l. 53-54, says so too). Proved here is only the case |a| = M. The README nowhere says that the
uniformity in a is not proved, so R 33 can be read as a proof of the whole conjecture.
*Repair:* "state Conjecture 5.6, uniformly in |a| ≤ M; here its case |a| = M is proved, not the uniformity in a". The same words would be useful in R 109 and in l. 888.
*Without it:* R 4, 14 and 29 and the reviewed text (l. 3, 72, 89) state the scope correctly.

**4. l. 787 (wording, numerics only): "differences of order 1/τ".** True for m = 2, 3. For m = 1 the author's log `growth_m1_horizon.log` gives
local exponents 0.66, 0.74, 0.77, 0.79 between τ = 64 and 1024. The right statement is (log τ)/τ. This fits my numbers for (11.5): |ψ/(I₀𝒢)−1|/|d| grows like
log(1/|d|) for m = 1 (6.5, 11, 15, 20, 24 at |d| = 1e-2, ..., 1e-6) and stays near 1 for m = 2.

## Problem found in R-old and repaired in R

**5. The growth formula stood in the README without its hypothesis.** R-old, l. 20-22, gave the formula and ‖rᾱ‖ ≥ c|I₀|τ^{1/2} for "the data". The text proves (1.7) only for data
that are compactly supported in r > r₊ (l. 108, l. 717); the proof needs this, because (11.2) is evaluated "to the left of supp ĝ". R 20-22 and R 113-114 now state the
hypothesis, name the scalar Ψ₋, and say that for data reaching H⁺ only the upper bound is proved. That is right. The reviewed text never had this problem.
(Trivial, also repaired: R-old said that `test_growth_constant.py` needs numba. It does not.)

## What I verified myself

Own code in `/workspace/scratch/revF/`, no code shared with the author. Logs are next to the scripts.

*Algebra, 60-digit exterior calculus in Boyer-Lindquist coordinates* (`forms.py`, `f1`-`f4`):
- Frame, g(e₃,e₄) = −2, self-duality of the three basis forms: errors ≤ 1e-59. α^{[+1]} = φ̂₀, α^{[−1]} = 2ϰ²φ̂₂. Problem 1.
- (11.7) for arbitrary υ and u, m = 1, 2: relative error ≤ 1e-20. (11.8) pointwise, m = 1, 2, 3: ratio 1 to 1e-30.
- F3: dA_V∧𝓕′ = 0 to 1e-19. F4: ratio 1 to 1e-19. F5: determinant exactly −{(λ−¼)²+4ω(m−ω)}.
- Data (12.2): φ = x sinθ+O(x²); υ, A₊ = O(x²); Tυ, Tφ, TA₊ = O(x); 𝒬 = 33.51032 = 32π/3.

*Frequency side, own angular and radial solver* (`rad.py`, `n1`, `n2`, `n6`, `n9b`, `n10`):
- ν = 0.383916, 1.336090, 2.198032 for m = 1, 2, 3. (11.1) holds for m = 1-5, 8, 12, 20, 40. (11.4) holds to 15 digits.
- Exact Wronskian against W₀, m = 1, 2, both signs of d: relative error ≤ 2e-7 at |d| = 1e-8. (11.5): ψ/(I₀𝒢)−1 ≤ 2.4e-5 at |d| = 1e-6, both signs.
- Fourier integral of 𝒢 against ∂_τ(τ^{1/2−im}P(log τ)): 1.5e-7 at τ = 400, 2e-11 at τ = 1500. With the term n = 0 alone it is 1.4e-2 for m = 1, so the sum is needed and right.
- Bounds for P: 0.273 ≤ 0.28 (m = 1), 0.0012 < 0.01 (m = 2). True |P|/|c₀| lies in [0.977, 1.025] for m = 1.
- (I3), m = 0, both spins, ℓ = 1, 2, 3: across the interval J, |K|e^{(3/2)|J|} stays in [0.20, 0.26] for ℓ = 1 while |J| grows from 7.1 to 20.7. With 1.6 in place of 3/2 it grows by the expected factor 3.9. For ℓ = 2, 3 the decay is faster, with exponent ℓ+½.
- Prop. 12.1, size part, worst case over all phases of the source: sources in x ≥ 1 give at most 0.24 down to |ω| = 1e-6, sources in x ≤ 1 grow like log(1/|ω|), as l. 835-842 say. Sizes like |ω|^{−3/2} = 1e9 do not occur.

*Time domain, own evolution, absolute comparison without a fitted amplitude* (`evo.py`, `n3`, `n4`, `n5`, `n7`, `n8`):
- Maxwell data dη: I₀ from the Cauchy data and −∫A_V∧dη agree to 1.2e-8 (m = 1) and 7e-6 (m = 2). Evolution divided by (1.7): 1.0014−0.011i (m = 1, τ = 1024), 0.9898+0.0006i (m = 2, τ = 512).
- General Teukolsky data: 1.0051−0.0072i (m = 1, τ = 1024), 0.9951+0.0025i (m = 2, τ = 768). A fit with a free limit c and corrections (A+B log τ)/τ gives |c−1| ≤ 2.1e-3 in all runs from τ ≥ 64 on. So amplitude, phase τ^{−im} and P are right.
- m = −1: equal to the reflected complex conjugate of m = +1 (difference ≤ 1e-8 up to τ = 256), with growth τ^{1/2}.
- m = 0, data (12.2) with a smooth decaying factor in place of χ̃: 𝒬 constant to 3e-7 up to τ = 1024; the ∇̸₃ integral is −11.8553 against −(√2/4)𝒬 = −11.8477, error halving with each doubling of τ; τ‖Ψ₋‖ → 3.83. For data away from H⁺ 𝒬 ≈ 0 and the integral tends to 0.

*By reading:* every line of Sections 11, 12, 13, of 1.1-1.3 and of l. 171-188. The statements about [BT] in l. 23-31, 57-66, 823 and R 33, 96-104, against the TeX source.
The statements of Lemmas A7, A9, B0-B5, C1-C3 of PC-980, to see that their hypotheses hold where the text uses them. They cover m = 0, where both ends degenerate at ω = 0, and both signs of d.

## What I did not verify

- The proofs in Sections 3-10 and in PC-980; Theorem A and Theorem B(a).
- Table 1 of Casals-Zimmerman (l. 822, R 23, R 37) and the arXiv searches (R 38): no network. That Section 7.2 of [BT] quotes both rates is confirmed.
- README statements about other reviews and opened sources (R 3-7, 117-123).
- `solution/solution.md`. It was rewritten at 12:03:49 UTC. I was told to read no version but the one named above, so I do not know whether it already contains repairs for Problems 1, 2 and 4, or anything new.
- My evolutions resolve the layer at H⁺ only up to about τ = 1000, so (1.7) is tested up to there.

## Answers, given the PC-980 inputs and Sections 3-10

- Theorem B(b), upper bound: **yes**.
- Theorem B(b), formula (1.7) and growth: **yes**.
- Theorem B(c): **yes**.
- README.md makes no claim beyond the proof: **yes** for the version `2257f42a...`, as far as its own results are concerned; R 33 misdescribes Conjecture 5.6 and must be
  corrected (Problem 3). For R-old: **no** (Problem 5).
