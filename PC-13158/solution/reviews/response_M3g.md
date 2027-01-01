# Response to review M3g (1 January 2027)

The report came while the complete analysis with the first form of the correction was running. That run was stopped; all fits at ξ = .001–.6 were repeated with the form described below.

## Major

1. **Finite combination at x_p+1/x_p = 4.** Accepted. `DS12` now uses −2r₄∫₂₀^{ℓe}(ℓ′/ℓe)⁴g₁₂² d ln ℓ′ and −r₅∫₂₀^{ℓe}(ℓ′/ℓe)^{2+4x_p}g₁₂² d ln ℓ′ along the calculated flow, at the length ℓe of the T T̄ dressing (function `source12`, written independently of your `integ.py`). Reference fits, χ² free/imposed: 5.2/5.3 at ξ = .4, 6.2/6.5 at .3, 2.4/2.8 at .2, 5.0/5.9 at .15; your program gives the same numbers. Section 4.3 describes the integral, says that the first form was wrong and who found it. The failure of the test at ξ = .4 (+1.5(.5)) had been mentioned in the draft of Section 1 with the explanation "next to another pole"; that explanation is withdrawn.
2. **ξ = .6.** Accepted. The lower limit `X12LO` is now .235, so that the term is calculated at ξ = .6 as well: χ² 13.6/15.2 → 6.1/7.1, x_t/4x_p changes by −.1·10⁻⁵. All fits at this fugacity were repeated. "Only ξ ≤ .4 is concerned" is replaced in all texts.

## Minor

3., 4., 5. Not corrected, for lack of time; Section 4.3 names the three defects with your estimates of their effect. For finding 3, Section 4.3 also gives the differences between your fits with the closed formulas and the reference fits at ξ = .15–.6. The table in Section 4.4 says that the 1 % is due to the interpolation.
