# Response to report M2-2

The corrections were made in a new version of the analysis (not only in the text), because a check after the review showed that two computed coefficients of the second draft were wrong (below). Section and table numbers refer to `solution/solution.md` and `solution/tables.md` of the new version.

| finding | what was done | where |
|---|---|---|
| 1 level 2 is not free of the priors | Level 2 is a least-squares fit now: assumed data error 10⁻⁹, far below all residuals; prior widths have no influence; errors from the scatter with the factor √(n/(n−p)); versions with fewer than 8 degrees of freedom are not made. The error contains the largest difference between the converged versions; versions that failed or ran away are marked in T3. | 5.2, T3, `checks5.py minfree` |
| 2 blind spots | Section 1 lists for x_σ, x_t and c the fugacities at which a violation ∝ (ℓ/20)^−.3 is not noticed (χ² rises by less than 9 and the returned deviation is below three quoted errors), and those at which only χ² would not reveal it but the fit would return it as a constant deviation. The lists are generated from T11. | 1, 6.3, T11 |
| 3 level-1 x_t | Cause: the T T̄ term, whose amplitude for x_t (≈ −24 at the KT end) is far outside the common prior scale. T T̄ and T²+T̄² exist in every conformal theory; they are now included at level 1 with one free coupling each. The remaining differences are given in units of the level-1 error. | 3, T2 |
| 4 end point | The flow is followed for 60 e-folds (γ < 10⁻³ then) and compared with the separatrix w = √2g − g²/2. New value ξ* = 3.482(14), T* = .3138(5) with the new theory; variations in T13. So ξ = 3.5 lies slightly beyond the end point; this is stated in Sections 1 and 7.2. A further error was found in the routine while this version was written (trajectories that ran away and came back were counted as critical); it had moved ξ* to 3.64 and is corrected (Section 9, item 9). | 7.2, T13, `endpoint5.py` |
| 5 ξ = 3.4, 3.5; joint fit | The sentence was removed. ξ = 3.4 and 3.5 are part of the analysis now and are listed with their χ². The joint fit and the earlier value .992(3) are described. | 1, 7.2, 9 |
| 6 blind prediction | Described, including the later comparison with L = 22 and N = 22, where the second draft failed for c at ξ ≥ 2.6. | 5.5, 9 (item 10) |
| 7 ingredients not stated | All stated: exponentiated first-order term of x_t (its linear form is one of the variations), priors of the main couplings, tanh limit. Level 1 now uses its own x_p in the exponents. | 3, 4.3, 5, 5.3 |
| 8 operator (6,0) | added to the list of omitted operators | 4.1 |
| 9 Alet et al. | T* = 0.29(2) and .6635 at ξ = 0 added | 8 |
| 10 small items | "comparable evidence" replaced by the number (30 units of ln E); runaway fits flagged; the range x_p > .366 added; comment on w₃₃ near ξ = .6; number of variations generated from the data; the three reports and the responses are in the package (`solution/reviews/`). | 5.2, 4.1, 5.4, 5.3 |

**New since the second draft** (reasons and order of events in Section 9, items 11–13):

- Two of the coefficients that the report lists as "not checked" were wrong: E3 of x_t in the row geometry (up to 7 %) and E4 (.001–.002). They were replaced; effect on x_t/4x_p of the second draft ≤ 1.4·10⁻⁴.
- Terms of order γ²g², the γ⁴g term of x_t, the anomalous dimension of γ and the mixing of O and (1,2) at the KT end were computed and added.
- ℓ ≥ 16 instead of ℓ ≥ 14 in the reference fits. The reason and the fact that this choice was made after seeing a drift of x_t/4x_p near the Potts end are stated in Section 9, item 13.
- Data: L = 22 at all fugacities, N = 22 at all fugacities, ξ = 3.4 and 3.5.
