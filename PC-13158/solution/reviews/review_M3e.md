# Review M3e: last check before hand-over (version 10)

## (a) Verdict

No fatal error: the new numbers follow from the stored fits, and the claim type "partial result (numerical evidence, no proof)" is right. But README and Section 1 omit two facts that matter for the agreement at ξ = .3 and .4 (findings 1, 2), and give the old and the remaining deviations in different units (3). Correct these before hand-over.

## (b) Findings

**FATAL:** none.

### MAJOR

**1. A widened prior is not reported (README, Section 1, `response_M3c.md`).** Version 10 raised the prior width of the g⁶ amplitude of x_t from 2 to 10. With all new constants the largest rise of χ² (ξ = .3, four constraints) is 17.7 for width 2 and 9.5 for width 10 (p = .001, .05); the total is 42 and 33 (`kside.txt`).
- With (A)–(D) imposed the amplitude becomes −21 ± 7 (my refit). The XXZ test gives at most 1.3, but only for w ≤ .38.
- At ξ = .3 ln E prefers width 10 only with the relations imposed (4.1; free: .2). At ξ ≤ .2 it prefers width 2 (.7–1.4).
- The original reason (h = −5…−9) is withdrawn in history 26 (h), but still stands in `at7.py`, line 280.

*Fix:* both rises and the −21 in README and Section 1.

**2. The "computed" g³, g⁴ coefficients are not computed at ξ = .3, .4 (4.3, 4.5).** Their tables end at w = 1.3; beyond, `theory.py` (`WMAX`) keeps the last value. But w(20) = 1.41 and 1.64, on either side of the pole of the x_t coefficient at w = 3/2. The text does not say so. My refits:

| ξ | g⁴ coefficient of x_t | rise of χ² | x_t/4x_p − 1 [10⁻⁵] |
|---|---|---|---|
| .4 | as published | 2.8 | +.7(.9) |
| .4 | free amplitude added | .4 | +.3(.9) |
| .4 | table continued | 15–19 | +1.3…1.8(.9) |
| .3 | published / free / continued | 9.5 / 10.2 / 13–16 | +.7 / +.8 / +1.0…1.1(.8) |

My continuation is a rough extrapolation: it shows sensitivity, not a violation. All shifts stay below the quoted errors (1.5, 1.8).
*Fix:* say it; compute the coefficients at w ≈ 1.41 and 1.64, or free the difference.

**3. Two units.** README gives the old deviation in *posterior* errors (3–4; not defined), the remaining ones in *quoted* errors (≤ 1.6). In posterior errors 4x_p·x_plaq at ξ = .2 is off by 2.98 (2.06(.69)·10⁻⁵, rise 9.2), as much as x_t/4x_p at ξ = .001 in version 9 (3.0). Section 6.2 lists three such cases; Section 1 says "no sign of a violation at any fugacity". *Fix:* name them in README and Section 1.

### MINOR

**4. 4.6, "k₅ and k₆ from the chain".** The shift of k₆ (−.032…−.035) is explained by k₈g², which is +.002…+.008: wrong sign, too small. With k₈, k₉, r₁₀ in the flow I still get −.028…−.033; with one amplitude more or fewer −.07…+.02. Weaken this support in "Status" (4.2).

**5. README, XXZ test.** "1.4·10⁻⁸ or better" holds for x_j − c/12 at w ≥ .09; x_p and x_t themselves are off by 1.6·10⁻⁸ there, by 2.6 and 3.4·10⁻⁸ at w = .03. Not said: at N = 32 and 16, the dimer sizes, x_t is off by 2.4·10⁻⁴ and 1.6·10⁻³ (spin-2 operators, 4.6).

**6. Order of events (README; 9, item 11; history 25, 26).** The main sequence is told fairly. But:
- M3c is misquoted. It objected that k₅ = +3 moves the ratio *away* from 1 and that no variation moved it far enough towards 1; this was its minor finding 4, not its "main objection".
- README and item 11 omit that the XXZ levels showed the missing g⁶ term before the trial (26 d).
- Same configuration, different numbers: −2.7, −2.3·10⁻⁴ (item 11); −2.5, −2.2·10⁻⁴ (5.3).
- 5.3, "the state … until version 9": version 9 had k₅ = 0, r₄ = 8.

**7. 5.1 contradicts Section 1 at ξ = .02.** 5.1: best other minimum 29.7 lower in ln E. Stored: two runs end only .3 lower (γ = −.129, χ² 10.9), as Section 1 says.

**8. Leftovers.**
- 5.3: the separator row of the new table uses U+2212; the table does not render.
- 4.5: g ≈ .39 is .384. 6.5: "at least .29" is .285.
- 4.2: k₅ = 3/8 "follows" from both end points; the Potts end gives .39–.68.
- Section 1: "known exactly"; 4.2: "an argument … not a proof".
- "The evidence prefers narrower widths" is true for the sum, not at ξ = .2 (−3.5, −4.5); this supports the author's reading.

## (c) Checked

| item | result |
|---|---|
| M3c 1–9 | corrected, except: runaway of `7 17+` not named as claimed (it no longer occurs); (C) at level 1 (+1.7 errors, ξ = .8) not named |
| tables of 4.4, 4.6, 5.3, 6.5 against `record7`; T14 against README | agree |
| error budget of (B), (C), recomputed | agrees; at most .64 and 1.61 errors |
| χ², ln E sums for the prior choices; level-1, level-2 numbers of README | agree |
| refits at ξ = .001, .005, .02 (cut flow), .3, .4 | reproduce |

## (d) Not checked

Perturbative integrals, derivation in 4.2, two-level analysis, spectra, time stamps, figures, full reruns, numbers of version 9 (not in the material). Scripts: `reviews/scratch_M3e/`.
