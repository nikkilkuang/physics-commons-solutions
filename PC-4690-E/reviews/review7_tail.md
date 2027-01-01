# Referee report: Section S4.1 and Section S6 of `slope_bound.md` (Proposition S.7)

**Verdict: yes, after the corrections listed.** Proposition S.7 is true by the given proof once one small logical gap in Lemma S.9 is closed (finding 1): a hypothesis of the lemma contains an unknown supremum, and it is verified only with the bound that the lemma itself derives from this hypothesis. The repair takes a few lines and needs no new computation. All other findings are without consequence.

Referee: AI agent (Claude Opus 5.6) with a fresh context. Start: Fri Jan 1 07:24:40 UTC 2027. End: see the last line.

Files reviewed (sha256):

| file | sha256 |
|---|---|
| `slope_bound.md` | `78beceb633bdd4d8342b569c92aa67516339fc470450fdad483db51922bc152e` |
| `check_near_one_tail.py` | `7bfa23f3bb8bf6b755809fda18a2b8e71fcc21aeb46f7b65dafc363cc1f3d27b` |
| `near_tail.txt` | `37f0e833c46ecd1e12ff6139c55675d92dd107c1b726d4d8df57f0d23700234b` |
| `check_slope_tail.py` (function `numbers`) | `16b68b74b0a97492f54bea65d2f8614ea9f15a8080148afc7669f3a2e2d74f06` |
| `check_tail_family.py` | `9d379b2a23414a565d2b6917e6d41556d8db979acc3c36f84838ffc6161f5f52` |
| `extension.md` (Sections 1, 2, 4, 6, 7) | `e431d05db06c0042e302efcb784e03174812153b0890536fe04d761286018bb4` |
| `certify_family.py` (only the end of a strip) | `0277fe63357d3605e79804b77c4e567dcea9dea877f85f6b3ad8cd593d57e580` |

## Findings

**1. Lemma S.9, condition "▸ h − 2K₊ − ½τ\*𝔇 > 0" - GAP (circular; small, repairable without new computation).**
𝔇 = sup|D|/T is the true, unknown supremum. The lemma proves: *if* the condition holds, then D(0) < 0, hence (S35), hence 𝔇 ≤ 𝔇₀/(1−𝔣). The program (`need(h - 2*K_p - tau*Dmax/2 > 0, "D(0) < 0")`) and item 5 of the list for a ≥ 40 verify the condition with this last number in place of 𝔇. So what is proved is only "if 𝔇 is not huge, then 𝔇 is small". The case 𝔇 ≥ 2(h−2K₊)/τ\* is not excluded; the only bound available before the lemma is 𝔇 ≤ 2.24 b/T, which does not help for T → 0. The bound for 𝔇 is used in (S37), (S42), (S43), Lemma S.11 and from (S45) on (Lemma S.10 does not use it), so the final inequality depends on it.

*Repair.* Show that 𝔇 ≤ 𝔇₀/(1−𝔣) holds whatever the sign of D(0) is, if 𝔣 < ½ and 4K₊ ≤ h.
 - If D(0) < 0, the proof in the text works as it stands (it uses only the sign).
 - Let D(0) ≥ 0. The formula for D(0)∫k gives 0 ≤ D(0)∫_I k ≤ T(−h + 2K₊ + ½τ\*𝔇) ≤ ½Tτ\*𝔇, so 0 ≤ D(0) ≤ Tτ\*𝔇/(2(1−ε_κ)). The two formulas of the proof for D(σ) and D(−v) then give |D(σ)| ≤ T[2σ + 4K(σ) + 𝔣𝔇] and |D(−v)| ≤ T[max{2v, 4K(−v)} + 𝔣𝔇]. Here 2σ + 4K(σ) ≤ 𝔇₀ and 2v ≤ 𝔇₀ by (S35), and 4K(−v) ≤ 4K₊ ≤ h ≤ d₀ ≤ 𝔇₀ (the first entry at σ = 0 is d₀). So again 𝔇 ≤ 𝔇₀ + 𝔣𝔇.
 - Now the inequality that the program checks, h − 2K₊ − ½τ\*·𝔇₀/(1−𝔣) > 0, really proves D(0) < 0, and (S35) follows.

 The extra condition 4K₊ ≤ h is true in all 960 boxes (I computed it there: K₊ ≤ 0.597, h ≥ 13.99), and for a ≥ 40 by K₊ ≤ 1.35, h ≥ 79. One line `need(4*K_p <= h, ...)` in the program would record it.

**2. `check_near_one_tail.py`, function `large`, first line under "# 4" - ERROR WITHOUT CONSEQUENCE.**
The line checks 2.24·(2.26·0.2**/B** + 25) ≤ 58. The factor 1/B (B = 40) is wrong: the first integral in R₀ is at most (length 2.26 b)·(0.2 E), which has the same factor b E as the tail 25 b E. The correct check is 2.24·(2.26·0.2 + 25) = 57.01 ≤ 58. It is true, so item 4 of the list holds as stated. Delete `/ B`.

**3. Proof of Lemma S.12, "All quantities in Sections S6.4 to S6.6 are increasing functions of the quantities from which they are formed" - UNCLEAR, without consequence.**
This is not literally true. φ₀ in (S42) jumps *up* at m = 0.8, from 0.448 to 4·0.8·e^{−1.6} = 0.646. So inserting a lower bound for m⁺ need not give an upper bound of the function F̄ of the text (in my comparison the program's F̄ and 𝓜₀ were up to 21 % and 2 % smaller than the text's in some cells). The proof is not affected: φ₀(m′) bounds |φ| on |u| ≥ m′, hence also on |u| ≥ m for every m ≥ m′, and F̄ is only used as a bound for |F|. Also d₀(G−1) in (S35) decreases in d₀ when G < 1; harmless, because the other entry of the maximum is then larger. Repair: put φ₀(m) = min{0.448, 4me^{−2m}} for m > 0.8 (with this change all my comparisons have the right sign), and restrict the sentence accordingly.

**4. Lemma S.8(e) - UNCLEAR.** That y₋ = 2h − z − b is positive is used (limits of the integrals, and "w′ < T₋, so T₋y₋ ≥ T₊b − 1") but not said. Reason: for σ in [z, z+b] we have σ − b in [0, z], so N(σ−b) ≥ 0 and w decreases on [z, z+b]; hence w(z+b) < 0 and 2h > z + b.

**5. Proof of Lemma S.12(i), "(4.23) is at most 1.378·10⁻⁴" - TYPO (rounded in the wrong direction).** The program's upper bound is 1.3783998·10⁻⁴; the output line prints it with `%.4g`. Write 1.379·10⁻⁴. No consequence, since 𝔢\* = 1.6·10⁻⁴.

**6. Description of the program - UNCLEAR (two steps are not described; both are correct).**
 (a) The supremum over ζ₀ in τ\* is bounded by |∫_{ζ₀−b}^{σ−b} ĝ| ≤ G(σ) + (j₊+ε_j)·sup ĝ over [−b−j₊, −b+ε_j]. The text does not say so.
 (b) ε₁, …, ε_m and j₊ are replaced by their upper bounds for the whole box, which also changes m and I⁺. This is allowed, because Lemma S.8 and all later proofs remain true for larger numbers taken in the order of (S27); a sentence like the paragraph "Rounding" in Section 4.3 of `extension.md` is missing.

I found no other error. In particular I found no wrong sign, no bound used outside its range, and no constant that fails for some T in (0, 1/9].

## What I checked, and how

**Reading.** I derived every formula of S4.1 and S6.1 to S6.6 by hand and the algebraic ones also with sympy (`t1_symbolic.py`): (S13), (S20) to (S26), (S30) to (S38), (S40) to (S49), all parts of Lemma S.8, the numbers (S27), and the numerical constants (4/3, 1/3, 2.3 T, 0.08, 1.12, 2.3, 0.448, 0.77, ...). After the tests I read and derived S4.1, S6.1 to S6.6 and the program a second time, with the same result.
 - *Differentiability:* W(θ) = X_a(s₁/P + θ/2)/T₊ − artanh T, and X_a, P, s₁/P are C¹ in a; so W and, by (S21), ∂_θW are C¹. This justifies (S24) and (S38).
 - *Other possible circles:* sup|ζ| and sup|ζ_e| are finite and appear linearly, and the conditions of Lemmas S.10 and S.11 contain only explicit numbers, so no circle there. ē, ϑ, δ̄ do not contain χ; so δ > 0 is known before the case χ ≥ δ is refuted, and "χ > 0" is not an assumption.
 - *Order of b and h−b:* (S46) is proved for both orders, so r < ½ is really derived.
 - *Quotations:* the results of `extension.md` are quoted correctly. a\* = a₀(c) ≤ 4.8 < 7 for c ≥ 0.8: `certify_family.py` ends a strip in the mode α exactly at a₀(c).

**Lemma S.8(h)** (`t11_S8h.py`). The orbits that I computed never reach the cases j < 0 or v > y₋ (on 11 orbits that I tested for this, j > 0 and |j − j₀| ≤ 1.2·10⁻⁴ j₀; `t12_final.py`). So I tested the case analysis abstractly, with the bounds (a), (c), (d), (e) and arbitrary j, h in the ranges of (f): 6000 random (T, a, j, h), T down to 10⁻⁹. No violation; smallest slack 0.014.

**Program against text.** Each line of `Profile`, `m`, `F`, `box`, `Dat`, `large`, `main` bounds what it stands for in the safe direction (apart from finding 2).
 - *NaN and undecided balls* cannot pass: comparisons with NaN are `False`, `arb.min`/`arb.max` propagate NaN, `need` accepts only `True`. Undecided cases add a cell or a piece of m, or take the weaker bound. `box` rejects NaN and infinite input.
 - *Not vacuous:* boxes at a = 5, 6, 6.5, boxes with 𝔢\* = 0.003 and boxes that are too long are rejected.
 - *Covering:* my complete run (2 processes, 98 s) reproduces `near_tail.txt` apart from the running time. I checked with exact fractions that the 16 × 60 boxes cover [0, 1/9] × [7, 40]; no box had to be divided. The c-intervals cover [0.79, 1].
 - *T₀ = 0:* the entries that are divided by T are omitted, as the text says.
 - *`numbers` with a₀ = 7:* (4.7), (4.10) to (4.13), (4.19), (4.23), (4.24) are all verified there, and the function is a literal copy of the first part of `chain`. My own version of Section 4.3 to 4.5 (`t4_frak_e.py`) gives (4.23) ≤ 8.2·10⁻⁵ at single values of c; the program's numbers are on the safe side of mine.

**Second implementation** (`mybounds.py`, written from the text). Program divided by mine, at single points T in {0.001, 0.03, 0.07, 0.111}, a in {7, 9, 15}:
 - all 20 upper bounds have a ratio ≥ 1, and the right-hand side of (S49) is never larger than mine: no difference in the unsafe direction;
 - ratios are at most 1.55, except τ\* (up to 6.2, because of the crude step in finding 6(a));
 - example T = 0.111, a = 7: left-hand side of (S49) 0.296 (mine 0.236), right-hand side 0.9843 (mine 0.9847).

 In 37 boxes of the real run, at 4 points (T, a, h) each (`t3_boxes.py`), all numbers and about 60 random cells per side were on the safe side, except F̄ and 𝓜₀, see finding 3. Stress test of the periodic continuation of m near 0, ±b, h−b: 108 000 samples, no violation. On a grid in [0, 1/9] × [7, 40] the quotient of the two sides of (S49) is at most 0.24, at the corner T = 1/9, a = 7.

**True orbits** (`orbit.py`: Fourier collocation and Newton for w and h, linearised system for the derivative in log b; `t2_orbits.py`). 23 points, T from 10⁻⁴ to 1/9, a from 7 to 30, including several at a = 7 and at T = 1/9.
 - *Identities:* (S22) and (S24) hold to 3·10⁻¹⁵, (S38) to 3·10⁻¹¹ or better.
 - *Inequalities:* all parts of Lemma S.8, k ≤ ½ĝ, ∫k, (S35), (S37), the claims in the proof of S.10, (S39), (S42) to (S44), (S45) to (S48) hold. The terms with χ were tested with |χ| in place of χ, because χ ≤ 0 on these orbits. A few margins are negative at the level of rounding errors (at most 4·10⁻¹³ absolute; for (S47), which I divide by T² = 10⁻⁶, 2·10⁻¹⁰). The ratio |N_e|/N̄_e first came out above 1 at a ≥ 20 because of cancellation; with a formula without cancellation it is at most 0.998.
 - *Sharpness:* the largest |D|/D̄ is 0.99, and sup|ζ| comes very close to 𝔷₀ for large a (always below it), so the tests are sensitive.
 - *Conclusion:* χ < δ everywhere. Within rounding χ is never positive: for T = 1/9, a = 7, χ = −1.2·10⁻⁴, δ = 0.01233, P′ = 4.05044.
 - *Coefficients of χ:* they are hardly tested by true orbits. I solved (S38) with χ = ±1 and 10 and an additional localized forcing (`t7b_chi_parts.py`): no violation, large slack.
 - *Original equation:* direct time integration of x′ = −f_c(x(s−a)) for 4 pairs (c, a) gives the same P to 10 decimals and the same P′ to 7 decimals (c = 0.8, a = 7: 4.0504401). This tests (S21) and (S23).

**The list for a ≥ 40** (`t5_large.py`). Items 1 to 3 (pairs, the pairs of τ\*, tails) by brute force for 28 values of T, 7 of a, 5 of h; items 4 to 8 against the real integrals for 7 values of T, 4 of a, 2 of h. Every item is true (largest quotient 0.99, for 𝔷₀ ≤ 0.79), and each follows from the earlier ones. The ε's decrease in b, and the coefficients take their worst value at T = 1/9. Finding 1 applies to item 5 too.

## What I did not check

 - Theorem E and the lemmas of `extension.md` (taken as proved, as instructed), and Sections S2, S3, S4.2, S5 of `slope_bound.md`. The text itself says that Proposition S.1 is not yet proved because its run is not finished; so this report says nothing about Theorem S as a whole.
 - The correctness of Arb / python-flint. My comparisons are in floating point; they are tests, not proofs.
 - `strips.json` is not in the folder; for a\* = a₀(c) I relied on the code of `certify_family.py`.
 - Time limit: the last of the 24 planned orbit points (T = 0.03, a = 30) was not completed in `t2_orbits.py`. For a > 30 I computed only three orbits (a = 40, 40, 45) and only χ, δ, h; there χ is zero within rounding.

Scripts and outputs are in `reviews/ext_T_tail/`. Nothing in `material7/` was changed.


End: Fri Jan  1 08:17:07 UTC 2027
