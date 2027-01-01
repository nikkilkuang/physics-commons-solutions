# Response to review M3c (check of the corrections, version 9)

All findings were accepted. They are corrected in version 10. Version 10 also contains a corrected theory of the corrections to scaling next to close packing (last section), so that several numbers the review refers to have changed.

| finding | change |
|---|---|
| 1 (MAJOR), "far from the separatrix" for ξ ≤ 2.2 | the statement was false for ξ ≤ .02. Section 6.5 has a table of the distance from the separatrix for all fugacities (`margin7.py`); README, Section 1, Section 6.5 and Section 10 name the range where the couplings are far from it on both sides, and make the reservation for ξ ≤ .02 as well as for ξ ≥ 3. The runaway of the level-2 version `7 17+` at ξ = .001 is named |
| 2, direction of the change of χ² with the prior widths | the sentence in 5.1 is deleted; both directions are given (5.1, README), with the free fits for the two narrower choices computed for this purpose (`chiat7.py`), and the statement that the evidence prefers the narrower widths |
| 3, splitting changed by 20 % | "about 2 errors"; the term is now changed in the form in which the fits contain it (`checks7.py split`) |
| 4, Section 5.3 on the g⁵ term and g⁷–g¹⁰ | superseded: the coefficient of g⁵ is not a free constant, see below. The section is rewritten; free and constrained fits are started from several points |
| 5, number of points, size of the deviations | "19 + 1" and the largest deviation in units of the error are given separately for (B) and for the other relations |
| 6, c = 1.01 at level 2; "scatter" | the smaller residuals for c = 1.01 at ξ ≥ 3 are in the README; "the error that follows from the scatter of the residuals" |
| 7, ξ = 4.0 | x_p < 1/8 at ξ = 4.0 is stated as the reason that this point is not on the critical line |
| 8, README read alone | all symbols are defined, "level" is explained, the outcome of the comparison with arXiv:2401.14830 is stated |
| 9, small points | missing fits are shown as missing, not as "noticed"; the figure is Fig. 11 of the paper (file `Fig11.eps`, the 13th figure environment of the source); (C) at level 1 is in the list of deviations |

## Found by the author after the review: the flow equations next to close packing

Finding 4 led to the question whether the coefficient k₅ of g⁵ in dg/dt is free at all. It is not, and looking for the remaining constants showed that one term was missing and one constant was rounded too coarsely in versions 1–9:

- r₄ in du/dt is 8.00998, not 8 (my tables of the calculated fourth order contain it; I had rounded it);
- du/dt has a term r₆g⁶ with r₆ = −17.10, which had been left out;
- k₅ = 3/8 (versions 1–9 used 0 with a variation ±1, later ±3), k₆ = −.17715, k₇ = −.52108.

All of them follow from exact results for the XXZ chain (S. Lukyanov, arXiv:cond-mat/9712314), without data of the dimer model; the derivation and its checks are in Sections 4.2, 4.4 and 4.6 of `solution.md`, programs `ttbar7.py`, `sym7.py`, `xxz7.py`. With these constants the deviation of x_t/4x_p at ξ ≤ .02 that version 9 reported (−24, −21 and −7·10⁻⁵ at ξ = .001, .005, .02, with a rise of χ² of 14, 17 and 8) is gone. So the reading "omitted terms of the theory of the corrections" in version 9 was right, but it had been an assumption there.

The order of events matters for the weight of this result: the deviation was known before the constants were corrected, and a trial value of r₆ had been seen to remove it before the exact value was calculated (`history.md`, item 26). The exact value was not adjusted.
