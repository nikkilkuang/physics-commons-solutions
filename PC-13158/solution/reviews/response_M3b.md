# Response to review M3b (final check of version 8)

All findings were accepted. Version 9 contains the corrections; no spectrum and no reference fit changed.

| finding | change |
|---|---|
| 1 (MAJOR), README summary | rewritten: the level-1 range is given without equal dimensions, T T̄ and T²+T̄² are named as input, and the values below 1 at ξ = .15–.4 are stated in the same place |
| 2 (MAJOR), μ₁ in the comparison with arXiv:2401.14830 | `compare7.py` uses the values given in the caption of their Fig. 11; the positions read from the figure only check the assignment. T14, Section 8: T_c differences .001–.004 for μ₁ ≥ 0; the row μ₁ = .36 is ξ = 2.917. The numbers of the review are reproduced |
| 3, meaning of x_t/4x_p at levels 2 and 3 | new paragraph "What is measured" in Section 1 and in the README, with the change of x_p between ℓ = 31 and ∞ that is taken from the flow |
| 4, pair means | wording corrected in Sections 1 and 5.6 and in the README; the test with a splitting changed by 20 % is now part of the package (`checks7.py split`, T20b) and confirms the numbers of the review |
| 5, violations of opposite sign | added to `checks7.py inject`, to the table of Section 6.3, T11, the list of blind spots in Section 1 and the README; same result as in the review |
| 6, runaway at level 2 | `pottsend()` now includes the fits with seven free deviations; the sentence was false and is corrected |
| 7, 79 for 80 constraints | the sum is given separately for ξ ≤ .3 and ξ ≥ .4, and for ℓ ≥ 14 and ℓ ≥ 17; Section 5.1 no longer says that the errors are on the conservative side without this restriction |
| 8, list of deviations in the README | threshold 1.95 errors, the one-sided level-2 values for ξ ≥ 1.8 (x_t/4x_p with free partners, c) added |
| 9, `run_spectra.sh` | creates `odd_tx`; Section 11 lists `data/odd_tx` |
| 10, open part | new item in the README: from which ξ on the identification depends on the assumed flow, and which points lie beyond the published end point |
| 11, x_t of Morita et al. | comment added in Section 8 |

## Found by the author while the review was running

The rise of χ² at ξ = .001 and .005 (14 and 17 for four constraints each) had been called insignificant in Section 1 of version 8 with reference to an unknown g⁵ term in the flow. This was too quick. New: `kside7.py` and an extension of `efscan7.py`. The rise is carried by the energy levels near the level crossing; it becomes smaller when the orders g⁷–g¹⁰ get amplitudes of natural size. They were missing in the reference fits although g ≈ .39 at the smallest size. They are now a variation in the error budget of the KT side (Section 5.3).
