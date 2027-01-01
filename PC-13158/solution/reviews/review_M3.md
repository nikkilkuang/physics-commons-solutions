# Review M3

Line numbers: `solution/solution.md` of the frozen copy; "README:n" is its `README.md`. Scripts and outputs: `reviews/scratch_M3/`. "Own code" is written from the model definition; the fits in A–C use a copy of the author's program with changed options. MAJOR: a claim or number in the README or Section 1 is wrong or stronger than the evidence. MINOR: imprecise or incomplete, no result changes.

## (a) Verdict

The data and the central result hold: my own transfer matrix reproduces the stored odd-N levels, and my own extrapolation of level/partner means with powers only gives x_t/4x_p = 1 within .003 for .6 ≤ ξ ≤ 2.6. Two headline statements are too strong, the blind-spot claim "x_t by .01: nowhere" and the account of the assumption "partner = level" (it enters all three levels and matters at every ξ; without it level 2 gives 1.019(9) instead of 1.0000(26) at ξ = 3), and the numbers of the negative control with reference priors are not converged. The claim type "partial result (numerical evidence, no proof)" is right: a complete answer is not reached, because for ξ ≳ 3 the test does not discriminate (at ξ = 4.0, beyond the end point, the relations pass too once one prior is widened), so the identification is not established *throughout* the segment.

## (b) Findings

**FATAL:** none.

### MAJOR

**A. "x_t by .01: nowhere" (README:27; line 91; Sections 6.2, 6.3; T11) holds only if the partner violates the relation by the same amount.** The injection adds the violation to both levels (`at7.py:397`). No text says so, and line 454 says there is no reason for equal deviations. I added ±.01(ℓ/20)^−.3 to x_t of even N only. Entries: χ² rise / shift in quoted errors; bold = invisible by the author's criterion (< 9 and < 3).

| ξ | reference, + | reference, − | seven free, + | seven free, − |
|---|---|---|---|---|
| 2.6 | 21.5 / 6.7 | 33.6 / 6.7 | 17.0 / 2.8 | 24.7 / 3.0 |
| 3.0 | 5.1 / 3.5 | 13.8 / 3.5 | **5.7 / 1.4** | 11.4 / 1.5 |
| 3.2 | **2.3 / 2.6** | 10.1 / 2.6 | **3.2 / 1.0** | **8.3 / 1.1** |
| 3.4 | **.7 / 2.0** | **7.5 / 2.1** | **1.7 / .8** | **5.7 / .8** |
| 3.5 | **.2 / 1.8** | **6.7 / 1.9** | **1.3 / .7** | **4.8 / .7** |

A constant unshared violation is not "returned completely" (line 536) but by about half (ξ = 3.4: +.0102 of .0195, χ² 14.0 → 15.1); g absorbs the rest. *Fix:* repeat 6.2, 6.3 and T11 with unshared violations; limit the statement to ξ ≤ 2.6.

**B. The role of the assumption "level and partner have equal dimension" is understated, and line 642 explains it wrongly.**

1. *Level 1 uses it* (one x for both, lines 179–181), but README:13 and line 25 say only the exponents are used. With a separate x for the partners I get x_t/4x_p = .994(6), 1.0009(33), 1.002(13), .987(25) at ξ = .2, 1.0, 1.8, 2.6 (author: .9947(21), 1.0004(15), 1.004(7), 1.009(17)).
2. *Level 2 uses it* (line 29), but no value without it is given. Mine, with the author's error rule:

| ξ | level 2, author | level 2, seven free | level 3, author | level 3, seven free: (x_t+x̃_t)/4(x_p+x̃_p) |
|---|---|---|---|---|
| .4 | .99996(3) | 1.0002(3) | 1.00001(2) | 1.00000(1) |
| 1.0 | .99996(6) | 1.0001(4) | 1.00000(2) | 1.00000(2) |
| 1.8 | .9999(2) | 1.0012(13) | 1.0000(2) | 1.0000(2) |
| 2.2 | .9999(7) | 1.0044(27) | 1.0000(4) | 1.0000(4) |
| 3.0 | 1.0000(26) | 1.019(9) | .9998(13) | 1.0000(12) |
| 3.4 | 1.000(4) | 1.045(30) | .9998(20) | .9999(19) |

   So README:14 (.003–.04 %, .3 %) becomes .03–.14 % for .1 ≤ ξ ≤ 1.8 and .9 % at ξ = 3. This is not a violation: with x̃_p = x_p kept, x_t and x̃_t deviate oppositely (1.013 and .987 at ξ = 3), i.e. along the marginal coupling g.
3. *It matters at every ξ.* README:26 and line 93 name only the end-point region, but the last column of the main table has 1.7–11 times the level-3 error everywhere.
4. *The decisive part is x̃_p = x_p, not x̃_t* (line 642). Posterior error of x_t/4x_p at ξ = 2.2 / 3.0 in 10⁻⁴: reference 4.0 / 12; x̃_t and x̃_plaq free 4.7 / 19; x̃_p free 10.6 / 27; no partners 12 / 33. The equality fixes T_c, because x_p and x̃_p move oppositely with T; without x̃_p the error of T_c is 2.4–32 times larger.
5. *This blind spot is not tested.* If x̃_p = 1.003 x_p, the reference x_t/4x_p shifts by −.0015, i.e. 3.8, 2.2, 1.1, .7 quoted errors at ξ = 2.2, 2.6, 3.0, 3.4, while χ² rises by at most 1.9.

*Fix:* name the assumption at all three levels, add the level-2 values and the x̃_p test, correct line 642. Also quote the ratio of means (last column, posterior errors): it needs no equality and has the full reference precision. It is what the precise number really tests.

**C. The control at ξ = 4.0 (Section 1, line 95; 6.5) has no settled numbers with the reference priors.** The fit evaluates some priors at its starting values, and "the result must not depend on them" (`at7.py:479`). At ξ = 4.0 it does: restarted from its own end point until it reproduces itself, χ² goes from 37 to 70–72 for 49 data (7 of 8 starts; x_t/4x_p stays .998(3)), and with (A)–(D) imposed from 48 to 64. The fits at ξ = 3.0, 3.4, 3.5 reproduce themselves at once. The stored ℓ ≥ 14 fits (106/63, imposed 98/63) are not mentioned in the text; they drift as well (106 → 161), and the best solution after settling (ln E higher by 35) has x_t/4x_p = .971(2), a violation of (B). With Ṽ widths × 3 and ℓ ≥ 16 the result is stable and passes (5.9 and 8.9 for 49 data). So the conclusion stands, but only with the wider priors. *Fix:* iterate to the end, correct 37/48, report ℓ ≥ 14.

### MINOR

**D. Second L = 24 prediction set (README:22, line 446).** It succeeds for c only because the predicted errors grew by factors of 1.3–2.4 for ξ ≥ 2.2. The rms of data − prediction for c at ξ ≥ 1.8 is 8.0·10⁻⁶ in both sets. The text says the widths were changed, not that the predictions did not improve.

**E. Error of ξ\* (line 652).** The largest change, .002, "is taken as the error", but .010 is printed: a hard-coded minimum (`build_solution.py:289, 372`).

**F. ξ = .3 (line 86).** "Not a significant violation" relies on wider priors. Line 429 says that the evidence disfavours them by 16–17 units and that s = .1 gives a rise of 28; Section 1 omits this.

**G. Dual operator (line 255).** At ξ = 3.4 the computed shape alone has local exponent 4.72 (data 3.70, bare 5.79), about half of the difference; free polynomials in γ² supply the rest. The effect on x_t/4x_p is negligible (T8).

**H. 5/8 levels (5.7).** For the phase, the second-order terms make the agreement worse at ξ = .02, 1.8, 2.6, 3.4 (3.4: +.0128 → +.0245); not mentioned. "To .003" (README:20) holds for N = 13 only (.0090 at N = 9, ξ = 3.4).

**I. Literature (line 693).** The published end point μ₁\* ≃ .36 corresponds to ξ ≈ 2.90, so ξ = 3.0–3.5 lie beyond it; not said.

**J.** `checks7.py control all 4` (README_code:48) stops with a `TypeError` (missing argument `F`).

## (c) Own checks

| check | mine | author |
|---|---|---|
| own diagonal matrix against enumeration (3×3, 3×4, 2×4) | ≤ 1.3·10⁻¹⁴ | – |
| ln\|q\| of the partners, N = 7 (19 ξ), 9 (7), 11 (4), own code | equal to 8·10⁻¹⁵ | stored |
| K = π+π/N levels, N = 5, 7, 9, five ξ, own code | equal in all printed digits | T22 |
| x_t − x̃_t, N = 21, ξ = .2 / 1.0 / 3.4, no fit | .00096 / .00992 / .07724 | same |
| own extrapolation of x_t/4x_p (pair means), ξ = .1 | 1.0010 [.9995, 1.0065] | 1.00000(7) |
| ξ = 1.0 | 1.0000 [.9997, 1.0004] | 1.00000(2) |
| ξ = 2.2 | 1.0000 [.9983, 1.0010] | 1.0000(4) |
| ξ = 3.0 | 1.0001 [.9990, 1.0070] | .9998(13) |
| ξ = 3.4 | 1.0009 [.994, 1.019] | .9998(20) |
| reference fits re-run, χ² (ξ = .05, .3, 1, 1.8, 3, 3.4) | 11.6, 31.3, 5.4, 4.0, 8.4, 13.9 | same |
| control ξ = 4.0, ℓ ≥ 16, author's procedure | .998(4), χ² 37.2 / 48.5 | same |
| predictions (100 / 88 / 51 numbers), rms | .92 / .56 / .81 | same |
| `build_solution.py` | md files byte-identical | – |

Brackets: 16–84 % of all fits with 2–4 AT exponents. My extrapolation uses pair means, so it also tests the ratio of means, not finding B. T_c is the author's; the pair means hardly depend on it (slope −10, against −371 for even N alone at ξ = 3.4).

## (d) Not checked

Perturbative coefficients (E3–E5, γ²g², κ, KT side); row-geometry and even-N spectra with own code; spectra with N ≥ 13; literature values read from figures; the time order of the stored predictions (`log.md` is not in the frozen copy); whether other fits settle in the sense of C (tested: those named there, table A, level 2 of table B for ξ ≥ 1.0).
