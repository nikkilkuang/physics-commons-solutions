# Response to report M2-3

All nine findings are accepted. Section and table numbers refer to `solution/solution.md` and `solution/tables.md` of the new version. The version that was reviewed is kept in `reviews/frozen_M2_3/`.

| finding | what was done | where |
|---|---|---|
| 1 level 2 at ξ = 3.4, runaway flows | `at5.fit` now detects a flow that has left the range x_p ∈ (.1, .55) or crossed the separatrix after 80 e-folds, stores a flag, and forms x_t/4x_p and 4x_p·x_plaq with x_p(20) in that case. All fits at ξ = 3.4 and 3.5 (reference, variations, subsets, level 2, checks) were repeated with it. Every runaway is marked † in the table of Section 1, in T3 and in T8. The sentences on the largest deviation and on the pulls are generated from the new values. Section 1 (Potts end) says that the flow of the level-2 fit at ξ = 3.4 runs away and that "critical at ξ = 3.4" is a result of level 3 or of the fits with (A)–(D) imposed only. | 1, 5.2, 7.2, T3, T8, `at5.py` |
| 2 level 1 at ξ = 3.4, 3.5 | The x_p in the exponents has the lower limit .1285, so that the exponents of the marginal operator cannot drop out; points where the limit is active are marked ‡. The text says that level 1 gives no useful result there. With the extended prior grid (finding 5) the same happens at ξ = 3.2. | 1, 3, T2, `checks5.py light` |
| 3 ξ = 4.0 | New Section 6.5 (negative control): the unchanged reference fit with deviations free and with (A)–(D) imposed, started from eight points, all minima listed, with ξ = 3.2, 3.4, 3.5 for comparison. The conclusion is drawn in Section 1 (own item), in Section 7.2 and in the README: near the Potts end passing the test is no evidence that a point is critical. | 1, 6.5, 7.2, `checks5.py control` |
| 4 level-2 deviations | All deviations of the central version above three scatter errors are listed (generated from T3). | 5.2 |
| 5 level 1, close-packed side | Section 1 says that the ratio is below 1 at all eight ξ ≤ .6. The grid of prior scales was extended in both directions (amplitude .001–1, l₀ 2–8, factor 1–100); the choice with the highest evidence is inside the grid at all fugacities (`edge` in `check_light.json`). | 1, 3, T2 |
| 6 normalisation at ξ = 3.5 | x_p(20) is used now for every runaway, as the text says. | 1, 5 |
| 7 ξ = .02 | The sentence was added, with the χ² of the same wrong theory at the neighbouring fugacities. | 6.1 |
| 8 T_c difference | corrected to .0001–.004 | 8 |
| 9 priors | The missing priors were added to the table. `reviews/` and `log.md` are in the run folder; the package copies the reports to `solution/reviews/`. | 5.1 |
| "18 fugacities" | 17 on the line and one slightly beyond its end point | 1, 10 |

## After the check of the corrections (`review_M2_3b.md`, 17:46 UTC)

The check passed the corrected version and left seven minor points. All of them are worked in:

| point | what was done |
|---|---|
| C1 one runaway not flagged (ξ = 3.2, "+", ℓ ≥ 14) | The flag was computed from the stored couplings for all 691 stored fits (`flagrun.py`); this was the only one missing (x_t/4x_p 1.0231 → 1.0225; the quoted value 1.014(12) is unchanged). Section 1 mentions it, † is explained in T8. |
| C2 level-1 errors at ξ = 3.4, 3.5 too small | The table of Section 1 and the figure contain no level-1 values for ξ = 3.2, 3.4, 3.5 any more (‡). Section 3 gives the larger errors of the check. |
| C3 slope test and T6 at ξ = 3.5 | The level x_t is formed with x_p(20) now (.5066; the slope exponent .527(11) is +1.8 errors away); T6 has no error for an asymptotic x_p there. |
| C4 "beyond the end point" is conditional | "if the AT description holds" added in Sections 1, 6.5, 10 and in the README; Section 6.5 says how far ξ = 3.5 and 4.0 are from ξ* and that the published T* does not exclude 4.0. |
| C5 Section 6.5 | corrected: factor 4 in the errors, of which about 2 from the missing sizes; the second minimum violates (B) and (C) by 4.7 and 8.6 posterior errors. |
| C6 wording | corrected in Section 1 and in the README. |
| C7 Section 8 | "by up to .045". |
