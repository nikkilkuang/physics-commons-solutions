# Response to review M3f (1 January 2027, 05:36 UTC)

All findings are accepted. The two major findings concern the disagreements at ξ = .2 and .3. Their cause was found at the same time as the review was written: an error in the treatment of a calculated term (second order in g₁₂, `history.md`, item 29). Version 11 contains the corrected term, and all fits at ξ ≤ .4 were repeated.

## Major

1. **"One of the 80 values".** You were right that this was too favourable: with one deviation free at a time there were three values beyond 2.5 posterior errors, and 4x_p·x_plaq was above 1 at all ξ = .15–.8. With the corrected term the deviations at ξ = .2 and .3 are gone: 4x_p·x_plaq − 1 is .33(.71)·10⁻⁵ and .25(.78)·10⁻⁵ instead of 2.06(.69) and 1.26(.75), and the rises of χ² are .5 and .2 instead of 9.2 and 9.5. The "21 %" is deleted. Section 1 gives the number of values beyond one posterior error and the largest one. `history.md`, item 29, quotes your numbers for version 10.
2. **"A single omitted term is enough".** Right, this was selective, and the explanation was wrong. The paragraph is replaced by the description of the error. With the corrected term the rises with the narrowest priors are .9 and .6 instead of 26 and 30.

## Minor

3. Level 2: Section 4.3 quotes your result for a free g⁴ coefficient of x_t; README says that the 41 % (now recomputed) refer to level 3.
4., 5. The sentences are deleted with the paragraph.
6. Section 4.5 gives the evidence for the two widths of the g⁶ amplitude, with free and with imposed relations.
7. XXZ: the larger deviation at w = .03 is given in Section 4.6. Section 4.3 gives the range of the tables of σ. The comment in `record7.py` is corrected.

Your support for the pole of γg₁₂g at x_p = .268 was obtained with the wrong g₁₂² term, which has the same exponent; it is therefore not quoted.
