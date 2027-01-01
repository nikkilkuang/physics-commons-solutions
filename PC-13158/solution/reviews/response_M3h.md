# Response to review M3h (1 January 2027)

The report refers to the copy frozen at 06:19 UTC.  All findings are accepted.  No number of the results changes.

## Major

1. **"All fits at ξ ≤ .6 were repeated."** Not true in the frozen copy, whose history.md said so, while README and Section 9 did not. The missing runs were in progress; they finished at 06:20:23 (low-parameter fits at ξ ≤ .1), 06:21:25 (their comparison with level 3) and 06:22:24 (scan of r₆). All fits and checks at ξ ≤ .6 are now in the final form, so that the sentence is right; history.md, item 29, no longer lists exceptions. Changes: x_t/4x_p of level 2 at ξ = .001 from .9987(15) to .9990(13), the other values by at most .0001; r₆ preferred by the dimer data −24.9 ± 4.3 and −20.8 ± 1.8 instead of −24.3 ± 4.8 and −20.2 ± 1.9 (exact −17.10). The word "compatible" for the latter was replaced by the distances, 1.8 and 2.1 errors.
2. **Narrowest priors.** README and Section 1 now give the sum for all 80 constraints (44), the largest rises (5.6, 4.8, 4.7 at ξ = 3.5, .8, 3.4) and x_t/4x_p at ξ = .15 (2.0 posterior errors below 1). "This does not depend on the assumed size" is replaced by: that no violation is significant does not depend on it, the numbers do. The headline in status.json gives both sums.
3. **What did not improve.** Added in Section 1 after the table, in the README and as a remark in Section 9, item 12 ("at ξ = .2–.4 the improvement is much larger …").
4. **Level-2 deviations in units of the scatter.** Added to the README for x_t/4x_p and 4x_p·x_plaq.
5. **"Their findings are corrected."** The README and status.json now say that the major findings are corrected and that three small defects named in review M3g were left as they are.

## Minor

1. Reworded as proposed (1.96 and 1.95 errors). 2. Ratio of the pair means added for levels 1 and 2. 3. δ with two digits, largest values named. 4. Errors of level 2 at ξ ≤ .05 with two digits. 5. "With equal dimensions … and 1.0 without" added; status.json says "reference priors, equal dimensions". 6. Items 26, 27, 29 added to the list of errors. 7. No longer needed. 8. One wording for ξ = .6. 9. The failed test of the first form is now mentioned in Section 1.

The corrections of this last round were checked by the author only.
