# Response to review M3e (1 January 2027, 05:07 UTC)

All findings are accepted. No quoted value or error of the main table changes.

## Major

1. **Widened prior.** README ("Deviations that were seen", level 3), Section 1, Section 4.5 and Section 9 (item 11) now say that the prior width of the g⁶ amplitude of x_t was raised from 2 to 10 in version 10 and that with the former width the rise of χ² at ξ = .3 is 18 instead of 9. Section 4.5 says that the first reason for it (−5 to −9 in a first comparison with the chain) no longer holds, and what remains as a reason: by power counting the g⁶ coefficient has a pole at w = 4/3, next to ξ = .3 (w = 1.41). The comment in `at7.py` is corrected. The fitted amplitude with the relations imposed (−21 ± 7 in your refit) is 2.1 prior widths; Section 1 gives the largest amplitude of all fits in units of its width (2.3).
2. **g³, g⁴ coefficients at ξ = .3, .4.** Correct, and a real gap of the text. New paragraph "Range of the tables of F and H" in Section 4.3 (values of w, poles and their residues, `pole32.py`), a sentence in 4.5, a bullet in the README. The difference is now free in an additional variation (`record7.py`, 'g^3,g^4 free beyond w=1.3', with four and with seven free deviations), which is part of the error budget: x_t/4x_p changes by .1 and .6·10⁻⁵, the rise of χ² is 8.7 and 1.2 (reference: 9.5 and 2.8). Your numbers for free amplitudes (10.2 and .4) differ a little because the widths differ. The tables were not extended: for w > 3/2 the integrals need one more subtraction, and next to the pole the coefficient is useful only together with a correspondingly large ℓ⁻⁶ amplitude. (Continuing the table with the ℓ⁻⁶ prior unchanged makes the fits worse, as you saw.)
3. **Two units.** README and Section 1 now give the largest deviation in posterior errors as well: 3.0 for 4x_p·x_plaq at ξ = .2. "No sign of a violation at any fugacity" is replaced.

In addition the origin of the rise of χ² at ξ = .2 and .3 with narrow priors was examined (`narrow7.py`, end of Section 1's paragraph on the priors): one omitted term with a ten times wider prior lowers the rises from 26 and 30 to 9 and 6; free g³, g⁴ coefficients lower that at ξ = .3 to 12. (For x_plaq at ξ = .2 this term probably stands for another one, because its fitted coefficient changes sign together with γ; Section 1 says so.) At these two fugacities ln E with the relations imposed is lower for the narrowest widths than for the reference (your finding 8).

## Minor

4. Section 4.6, k₅ and k₆ from the chain: the explanation by k₈g⁸ is withdrawn. The fit is now given for three sets of additional terms; the spread (k₅ .35–.42, k₆ −.12 to −.21) is the uncertainty. "Status" in 4.2 says "only to about .05".
5. README, XXZ test: levels as x_j − c/12, the range of w, and the larger deviation for short chains (2·10⁻⁴ at N = 32) are given.
6. Review M3c is now quoted correctly (Section 9, item 11; `history.md`, item 25). README and item 11 say that the XXZ levels showed the missing term before the trial with the dimer data. Item 11 explains the two sets of numbers (first test, final set-up). The sentence on version 9 in 5.3 is corrected (k₅ = 0, r₄ = 8, no r₆).
7. Section 5.1: the second minimum at ξ = .02 is mentioned.
8. See above; in Section 1.
9. Table in 5.3 repaired; .384 and .285 rounded consistently; 4.2 says that the Potts end gives .39–.68 only; Section 1 says "follow … by an argument given in Section 4.2".

Two statements of `response_M3c.md` were wrong: the run-away of the level-2 version `7 17+` at ξ = .001 is not named in the text (it no longer occurs with the corrected constants; one version of the seven-deviation fits would be named if it did), and the deviation of (C) at level 1 (+1.7 errors at ξ = .8) was not named. It is now in the README.

## Addendum (version 11)

The explanation given above for the rises of χ² at ξ = .2 and .3 (an omitted term with a wider prior) was wrong. Their cause was an error in the use of a calculated term, the second order in the coupling of the (1,2) operator, found at 05:31 UTC (`history.md`, item 29; `solution.md`, Section 4.3). With the corrected term the rises are small for the narrowest priors as well, and the prior width of the g⁶ amplitude of x_t (finding 1) hardly matters any more. The answers to the other findings are not affected.
