# Review M3b: final check of version 8

## (a) Verdict

The numbers hold: more than 300 checked against the stored fits, 100 against the raw spectra, raw levels recomputed with my own transfer matrices; no wrong digit in the main tables, no FATAL error. The claim type "partial result (numerical evidence, no proof)" is right: a complete answer is not reached, because the precision of levels 2 and 3 is conditional on the AT form of the corrections and passing near the Potts end does not show criticality. Correct before publication: the exponents-only sentence at the top of the README and the μ₁ values in the comparison with arXiv:2401.14830; the rest are missing definitions, incomplete lists, one false sentence, one broken script.

## (b) Findings

**FATAL:** none.

### MAJOR

**1. README:7, "In short": "within 0.08–0.8 % for .1 ≤ ξ ≤ 1.8 with the exponents of the corrections as the only input".** Finding B.1 of M3 again: this is the column *with* equal dimensions (without: 0.09–1.3 %, README:18), and T T̄, T²+T̄² are input too. Nor does it hold within this: x_t/4x_p = .9947(25), .9947(21), .9968(12), .9975(16) at ξ = .15, .2, .3, .4 is 2.1, 2.6, 2.8, 1.6 errors low (README:27), in a paragraph that begins "No deviation". *Fix:* 0.09–1.3 %, name the inputs and these deviations.

**2. Section 8, T14 (required comparison; its conclusion stays): μ₁ as digitised instead of nominal.** `compare7.py` uses .2584, .27847, …, .35875, .37882; column 1 prints .26, .28, …, .36, .38. All 15 digitised values are round numbers on the plot grid (step .0025, common offset −.2 steps), so the nominal ones are right. T_c(CTMRG, Δμ) − T_c(here) in 10⁻⁴:

| μ₁ | .16 | .26 | .28 | .30 | .32 | .34 | .36 | .38 |
|---|---|---|---|---|---|---|---|---|
| report | 31 | 14 | 12 | 11 | 10 | 11 | 8 | 3 |
| nominal | 29 | 21 | 20 | 19 | 18 | 19 | 16 | 11 |

"Higher by .0001–.004" becomes .001–.004; row .36 is ξ = 2.917, not 2.899 (text and README: 2.92), row .38 is 3.250, not 3.228; x_p changes by ≤ .0006. *Fix:* nominal values.

### MINOR

**3. Logic (a): what "x_t/4x_p" is at levels 2–3 is not said in README or Section 1 (only for ξ = 3.5; δ_t in line 29 is undefined there).** It is 1 + δ_t/4x_p(∞): δ_t is a constant added to x_t(ℓ), which otherwise follows 4x_p(ℓ) of the AT flow, and x_p(∞) is this flow after 80 e-folds. Shown is "no size-independent offset at 16 ≤ ℓ ≤ 31", not an extrapolated ratio; only level 1 extrapolates. From ℓ = 31 to ∞ the flow changes x_p by 12, 9, 5.5, 2.6, 1.0 % at ξ = .001, .005, .02, .05, .1 and .25, .7 % at 3.0, 3.4; at ξ = .001 that is 300 times the quoted .04 %. *Fix:* define it there.

**4. Logic (b): the pair means are not free of assumptions** ("needs no assumption about the partners", line 37; "without further assumptions", 5.6, bold). At levels 2–3 the fits impose the AT form of the splitting. I changed its first-order term in x̃_t alone by 20 % (seven free deviations): at ξ = 3, 3.2, 3.4 the pair mean moves by 3.8, 3.8, 4.0 quoted errors and χ² by only 3.7, 1.7, .4; at ξ = .6–2.6 χ² shows it (≥ 14). *Fix:* "no equal dimensions, but the AT form of the splitting"; only level 1 (.08–1.0 %) and Section 3 need neither.

**5. Blind spots: the opposite-sign violation is untested**, although Section 3 names it as invisible to R. I added ±.01(ℓ/20)^−.3 to x_t and ∓ to x̃_t. Seven free deviations: invisible by the author's criterion at ξ = 2.6–3.5 (2.6: 2.7 errors, Δχ² 7.3; 3.0: 1.2, 3.4), so the blind range starts at 2.6, not 3. Reference fits: invisible at 3.2–3.5 (≤ .5 errors, Δχ² ≤ 3.6); at 2.6, 3.0 only χ² shows it (61, 12). *Fix:* add to 6.3, T11, README.

**6. Section 1, "Potts end": "At level 2, with free deviations, no fit at ξ ≤ 3.4 runs away" is false for seven free deviations.** T3, row "3.4 | 7 16", runs away; in `check_minfree.json` also 7 14, 7 17 (3 of 6 versions) and 7 17+ at .001. `pottsend()` skips the keys with "7 ". *Fix:* include them; the program then prints its own alternative sentence.

**7. "χ² rises by 79 for 80 constraints" hides two atypical halves.** ξ ≤ .3: 69.2 for 32 (p = 1.5·10⁻⁴); ξ ≥ .4: 9.5 for 48. The sums for ℓ ≥ 14 and ≥ 17 (107, 53), stored in `check_chiat.txt`, are not given. Section 5.1 ("errors on the conservative side") contradicts Section 1 ("underestimated by the reference priors", ξ ≤ .3). *Fix:* split the sum, qualify 5.1.

**8. README:27, deviations of the first two lines, is incomplete.** Missing: ξ = .6, level 2, 1.000054(27), 2.0 errors; level 2 with partners free: all seven ξ ≥ 1.8 above 1, by .12–4.4 %, 1.0–2.2 errors (only in 5.6); level 2, c: above 1 by 10–17 scatter errors for ξ ≥ 1.8; at ξ ≥ 3 the residual with c = 1.01 is 2.4–3.5 times smaller than with c = 1 (only in 5.2, T10).

**9. `run_spectra.sh` fails:** it does not create `../data_new/odd_tx/`, to which 108 jobs of `jobs.tsv` write (FileNotFoundError, exit 123). Section 11 omits `data/odd_tx`. *Fix:* mkdir.

**10. README, open part,** does not say from which ξ on the identification is open (6.5: no ambiguity for ξ ≤ 2.2), nor that 3.0–3.4 lie beyond the published end point and the data do not decide (Section 8 does). *Fix:* one sentence.

**11. Section 8, Morita et al.:** their x_t = 1.212(7), 1.252(11) is 9.5, 2.4 of their errors below 1.2786 here, without a comment.

**Status of the corrections.** M3: A, C–H, J done (control rerun: same numbers); B done except README:7 (finding 1) and the wording in finding 4; I done in the text, not in T14 (finding 2). M3b1: all done, except that the driver cannot regenerate the new spectra of MINOR 3 (finding 9). README:3 ("All findings were … corrected", "is running") must be updated.

## (c) Own checks

| quantity | mine | report |
|---|---|---|
| raw levels, own matrices: L = 8, N = 8, 9 at ξ = .2, 1, 3.4; L = N = 10 at ξ = 1 | equal to 9 digits | stored |
| T1, N = 22 and L = 24, five ξ (70 numbers); ξ = 1, N = 22: x_σ, x_p, x_t, x_plaq, c | .12406 .21792 .87606 1.15050 .9890 | same |
| R(21)−1 at T_c, ξ = .2/.6/1/1.8/2.6/3.4, 10⁻⁴ | −131.4/5.4/20.8/21.0/23.3/42.7 | same |
| ξ = 1, T_×: R(21); level; partner | 1.00209; 1.0078; .9964 | 1.00208; same |
| limits of R, ξ = 2.6: N⁻²; free power; slow term | 1.00020; 1.00035; .9989–1.0001 | same |
| orientation average, ξ = .3/.6/1: x_σ; c | .1253/.1250/.1251; 1.0000/.9999/1.0002 | .1253/.1250/.1252; .9999/.9997/1.0003 |
| x_ε from slopes of σ/p, powers N⁻², N⁻⁴ only: ξ = .6; 1 | .9977/.9993; .8725/.8751 | .997(4); .872(7) |
| ξ = 0 crossing, 1/N² and 1/N | .659895, .659876 | .65989, .65987 |
| 5/8 levels, N = 13: ξ = 1, 3.4, .02 | .62347 .51263 .58283 | .62347 .51263 .58287 |
| Section 1, 20 ξ × 10 columns, own error budget; level 2, 95 values | agree | |
| README, 80 numbers | agree except 1, 8 | |
| `run_all.py 4 1.0` (all fits at ξ = 1, 7285 numbers, 16 checks); `checks7.py control` | identical | |
| `at7.py 1.0`, `crossing7.py`, `twolevel0.py`, `control2.py`, `kt0.py`, `blind7.py`, `build_solution.py`, 13 others | pass, identical | |

## (d) Not checked

Perturbative coefficients and flow equations; larger spectra with my own matrices; curvature in T of most T_× values; literature values against the original figures; time stamps of the predictions (`log.md` not available); `figures.py`; `run_all.py` at the other 19 ξ.
