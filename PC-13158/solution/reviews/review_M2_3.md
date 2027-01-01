# Referee report M2-3 (PC-013158)

Reviewed: `reviews/frozen_M2_3/`. My programs and outputs: `reviews/scratch_M2_3/my/`.
Order of work: my transfer matrices, extrapolation and finding 1 were done before I opened the earlier reports and responses; the fit variations were finished after that, and findings 2, 3 and the end-point check came later. The ξ = 4.0 data of finding 3 had already been pointed out in M2-1, point 16.

## 1. Verdict

**Verdict: passed after the listed corrections.** c, x_σ, x_t and x_p are extrapolated at 17 fugacities of the line, with an x_t = 4x_p test and an error budget. My own transfer matrices agree with the stored levels, and my own extrapolation without priors agrees with the submitted values within its larger errors. No new spectra are needed. But near the Potts end two rows of the headline table are wrong (findings 1, 2), and data beyond the end point are in the package and not reported (finding 3).

**Claim type "partial result (numerical evidence, no proof)": correct.** No FATAL finding.

Section 1, by statement:
- "Compatible with (A)–(D) at all 18 fugacities": supported up to ξ = 3.4 as "no deviation seen", with little power for ξ ≥ 2.6; at 3.5 only a statement about ℓ ≤ 31, as the text says.
- Table: level 1 supported except ξ = 3.4, 3.5 (finding 2); level 2 supported except x_t/4x_p at 3.4, which is wrong (1); level 3 supported as a conditional result.
- "level 2: … largest -1.4": wrong (1).
- Blind spots, conditional precision, no exclusion of a crossover, ξ* = 3.482(14) given AT: supported.
- "ξ = 3.4 is the last fugacity on the critical line": supported only at level 3 or with (A)–(D) imposed (1).

Section 10: [P] and [C] right; [N] "at 18 fugacities" should be 17, plus one beyond the end point.

## 2. Findings

**1. MAJOR – Level 2 at ξ = 3.4: x_t/4x_p = 1.001(13) is computed with x_p = 0.6, the clip value of the flow integrator.** (Section 1 table, `fig/test.png`, T3, T8; `at5.py` CLIP and line 294; `build_solution.py:36`)
In all three "+" fits at 3.4 the flow runs away. T3 prints x_p = 0.6 without a flag, because the flag tests only x_p < .115 or an x_σ error > .05. I repeated the ℓ ≥ 16 fit from five starting points: always w(20) = −.013, g(20) = .111, with x_p = .124 at ℓ = 20, .118 ten e-folds later and .6 after 30. So δ_t is divided by 2.4 instead of .5. With x_p(20) of each fit and the author's error rule:

|ξ = 3.4, level 2|as computed|with x_p(20)|
|---|---|---|
|x_t/4x_p|1.001(13)|1.006(15)|
|4x_p·x_plaq|.77(22)|.952(28), −1.7 errors|

T8 has the same defect: "row only" changes from 1.009(10) to 1.046(51) at 3.4 and from 1.016(9) to 1.083(48) at 3.5, so the only pull above 2.5 in Section 5.3 (+2.8) becomes +1.8; "N, L ≤ 20" at 3.5 uses x_p = .031. The "computed only" fits at 3.4 stay critical for ℓ ≥ 14 and 16 (x_p = .127, .126).
*Fix:* use x_p(20) wherever the flow runs away, or print "–"; correct table, figure, T3, T8 and the sentences on deviations and pulls; flag every runaway; say that the quoted level-2 version runs away at 3.4.

**2. MAJOR – Level 1 at ξ = 3.4, 3.5 omits the marginal operator, and its errors are too small.** (Section 1 table, Section 3, T2; `checks5.py`, `exponents`)
The iteration stops at its cap with x_p = .1090 and .1050 in the exponents, below 1/8. Then 16x_p − 2 < 0 and all exponents of the marginal operator drop out; 2x_p, 4x_p, 6x_p, 2, 2+2x_p, 4, 6 remain. This is why the error of x_σ falls from .017 (ξ = 3.2) to .006. With x_p = .1285 in the exponents (same program and evidence rule, ℓ ≥ 14; ln E lower by 5.8 and 3.6, inside the author's window of 10):

|ξ|x_σ: quoted → mine|x_t/4x_p|c|
|---|---|---|---|
|3.4|.127(6) → .126(16)|1.02(8) → 1.09(46)|.79(18) → .59(49)|
|3.5|.128(6) → .129(17)|1.03(8) → 1.10(48)|.76(21) → .56(50)|

Section 3 says that the iteration does not settle and that these values are rough. It does not say that the marginal exponents are gone or that the errors are 2.4–6 times too small.
*Fix:* keep x_p ≥ 1/8 in the exponents and quote the larger errors, or give no level-1 result there.

**3. MAJOR – Data at ξ = 4.0, beyond the claimed end point, are in the package but not mentioned.** (`data/prod/d*_4.0.jsonl`, `data/row/r*_4.0.jsonl`, N ≤ 20, L ≤ 18; Sections 1, 7.2)
They are a natural negative control. The unchanged reference fit (ℓ ≥ 16, posterior errors, ratios with x_p(20)) gives:
- Deviations free, best minimum: x_σ = .1240(46), x_t/4x_p = .982(23), 4x_p·x_plaq = 1.000(15), c = 1.006(17), χ² = 2.4/37. Four of five starting points give compatible values (χ² 2.4–3.1). The fifth ends in a worse minimum (χ² 8.6, ln E lower by 3.6) that violates the relations: .950(11) and 1.030(4). At ξ = 3.4, cut to the same sizes, three starts agree.
- (A)–(D) imposed: χ² = 3.8/37, w(20) = −.151; the flow runs away after 14 e-folds.

So (A)–(D) are also accepted at a point that the author's own analysis places in the first-order region. Section 1 concedes this blindness for 3.5 and says larger fugacities "are not covered", but the test exists and should be shown. Near the Potts end, passing is no evidence that a point is critical; that comes only from w(20), g(20) relative to the separatrix, i.e. from assuming AT.
*Fix:* report ξ = 4.0, including the second minimum; draw this conclusion in Sections 1 and 7.2.

**4. MINOR – Section 5.2 omits some level-2 deviations.** In scatter errors: c −11.0, −8.1, −4.5 at ξ = .1, .15, .6; x_σ +3.4, +3.0 at .1, .15; at 3.2 x_σ −5.1, x_t/4x_p +3.4, 4x_p·x_plaq −3.7. Only the spread between versions covers them. *Fix:* list them.

**5. MINOR – Level 1, close-packed side.** x_t/4x_p is below 1 at all eight ξ ≤ .6 (at most 1.2 errors); my prior-free fits agree (.990 at .2, .997 at .4). Section 3 says this for x_t; Section 1 should say it for the ratio. The grid of prior scales does not bracket the evidence maximum: at ξ = .2 a factor 30 (grid: 1, 3, 10) gains 3.3 in ln E and gives .9948(23). *Fix:* extend the grid.

**6. MINOR – Normalisation at ξ = 3.5.** Section 1 says the relations are tested with the running x_p(ℓ). The ratio is formed with x_p after 80 e-folds, .1224(81), on its way to the runaway; x_p(20) = .1270. The effect is 4 % of δ_t. *Fix:* use x_p(20) or say so.

**7. MINOR – ξ = .02.** Section 6.1 gives the shift +.0129 for "g² terms = 0". It should add that this wrong theory fits better (χ² 5 against 10).

**8. MINOR – Section 8,** "higher by .001–.004 for μ₁ ≥ 0": the table gives .0008 at μ₁ = .36 and .0003/.0001 at .38.

**9. MINOR – Completeness.** Section 5.1 lacks the priors of g̃₀, c₃, the descendants of ε and V, the (2,2) term of σ and the ℓ^−(x_p+1/x_p) term of the row splitting (`at5.py` lines 232, 245–248, 253, 264). The cited `reviews/` and `log.md` are not in the frozen copy.

## 3. Verified independently

**Transfer matrices** (own code from the model definition): row L = 8, 10, 12 and diagonal N = 8, 10 at ξ = .1, 1.0, 3.4. The largest difference to the stored spectra is 5.5·10⁻¹². L = 12, ξ = 1.0, T = .4793: .122375463, .135698858, .221765316, .874604445, 1.121085699. The sector assignment is right.

**Extrapolation** (plain least squares, powers only, 11 exponent sets, ℓ ≥ 11 and 14, no priors; median and full range of fits with rms < 3·10⁻⁶; x_σ with T_c fixed at the submitted value, the rest with T_c free and x_σ = 1/8 imposed):

|ξ|x_σ|x_t/4x_p|c|x_p|submitted level 1: x_σ; ratio; c|level 3: ratio; x_p|
|---|---|---|---|---|---|---|
|.1|.1250 [.1249,.1253]|.991 [.956,1.000]|1.004 [.992,1.021]|.3616|.1251(7); .997(7); 1.001(3)|1.0000(3); .3619|
|.4|.1250 [.1249,.1251]|.997 [.993,1.003]|1.001 [.990,1.014]|.2750|.1249(2); .998(2); 1.000(3)|1.0000(1); .2750|
|1.0|.1250 [.1248,.1255]|1.001 [.997,1.005]|1.002 [.981,1.031]|.2178|.1249(3); 1.001(3); .999(4)|1.0000(2); .2178|
|1.8|.1251 [.1246,.1258]|1.003 [.984,1.007]|1.000 [.956,1.087]|.1792|.1243(8); 1.002(9); .996(14)|.9999(7); .1790|
|2.2|.1252 [.1244,.1260]|1.002 [.977,1.010]|.98 [.93,1.22]|.1646|.1246(15); .994(15); .988(25)|.9998(14); .1642|
|3.0|.1256 [.1236,.1283]|.99 [.95,1.08]|.7 [.2,2.0]|.140|.125(9); 1.01(6); .92(14)|.999(4); .1394|
|3.4|.126 [.120,.130]|1.02 [.89,2.4]|no result|.130|see finding 2|.998(9); .1282|

Compatible everywhere. Without computed corrections, (B) is supported to better than 1 % for .4 ≤ ξ ≤ 1, to about 2 % at 1.8–2.2, and hardly at all from 3.0 on.

**Theory.** By hand: flow coefficients −1/8, −9/2, −5/4, −5/24; −S₀(V) in closed form at five w (equal to the code to 10⁻⁸); the two-loop SU(2)₁ limit. Text and code agree on the flow equations.

**Error budget.** Of 21 variations of my own at ξ = 1.8, 3.0, 3.4 (E3 ± 10 %, S_j ± 3 %, E4 × 1.5, κ, ℓ ≥ 18, ℓ ≥ 19, ℓ ≤ 28.5, …), 20 move the ratio by at most .4 quoted errors. The exception is r_u = 0 (1.5 errors at 3.0, χ² 4 → 30). The level-3 errors are sound as conditional errors.

**End point.** An uncomputed γ⁴g² term of natural size in dx_p/dt, couplings refitted, gives ξ* = 3.4815 and 3.4832; r_u ± 10 % gives 3.4828 and 3.4816.

**Reproduction.** `build.sh` and `at5.py 1.0` work; `build_solution.py` returns both documents byte-identical. Five stored fits, level 1 at ξ = .1 and 1.0, the statistics of Section 5.5 and the blind-prediction statistics are reproduced.

## 4. Points of the earlier reports

- **M2-1:** dealt with, except point 16 in part: ξ = 4.0 is still not mentioned (finding 3).
- **M2-2:** points 2–6, 8, 9 dealt with. Point 1: level 2 is now true least squares, but its 3.4 row is wrong (finding 1). Point 7: level 1 now uses its own x_p, which produces finding 2. Point 10: runaway fits are said to be marked in T3; the rule misses x_p = .6.

## 5. Not checked

- The integrals E3, E4, E5, R_j, S_j, h, r_u (only the influence of most of them on the result).
- Spectra for N > 10, L > 12 with my own code.
- The scans T11, T15, T16, the 144 runs for other minima, the full `run_analysis.sh`.
- Literature quotations, digitised values, novelty (no network).

Rule not kept: for some minutes two of my background jobs used up to about 8 and 6 threads, because a variable was not set. I stopped them and restarted with one thread.
