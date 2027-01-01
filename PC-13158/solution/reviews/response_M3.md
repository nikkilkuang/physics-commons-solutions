# Response to report M3

All findings are accepted. Section and table numbers refer to `solution/solution.md` and `solution/tables.md` of the new version. The version that was reviewed is kept in `reviews/frozen_M3/`. The claim type stays "partial result (numerical evidence, no proof)".

| finding | what was done | where |
|---|---|---|
| A injected violations shared by the partner | `checks7.py inject` was rewritten: both signs, constant and ∝ ℓ^−0.3, for x_t and x_plaq with and without the partner, for x_t also in the fits with seven free deviations, for x_σ, c, and for a difference between x_p and x̃_p. The table gives the shift in quoted errors and the rise of χ²; invisible cases are bold. The statement "x_t by .01: nowhere" is withdrawn; Section 1, README and status.json name the fugacities for the shared and for the unshared violation separately. Section 6.2 says that a constant unshared violation is returned only in part by the reference fit. | 1, 6.2, 6.3, T11 |
| B equal dimensions of a level and its partner | (1), (2) The assumption is named for all three levels before the results. x_t/4x_p without it is given at all fugacities for all levels (level 1: a dimension of its own for every partner level, `checks7.py light`; level 2: seven free deviations, `minfree`), in a second table of Section 1 and in the summary table of the README. (3) "at all fugacities" instead of "near the Potts end". (4) New table of posterior errors of x_t/4x_p and T_c for five assumptions about the partners (fits "partner of x_p free" and "partners of x_t, x_plaq free" were added to `record7.py`); the explanation in Section 7.2 is corrected: x̃_p = x_p fixes T_c and matters most. (5) x̃_p = 1.003·x_p is one of the injected violations. The ratio of the pair means is given at all ξ ≥ .15 with total errors, and the text says that this is the statement the data support with full precision without the assumption. | 1, 3, 5.6, 6.2, 7.2, README |
| C control at ξ = 4.0 | `at7.fit` repeats every fit until it reproduces itself (couplings, b_T, χ²; at most 30 times), and a fit that does not is counted as not converged. All fits of the paper were made again with this rule; on the critical line nothing changes. At ξ = 4.0 the reference fit has the high χ² that the reviewer found; the text now says that the relations pass there only with the wider prior of the Ṽ term, and reports the fits with ℓ ≥ 14. | 1, 5, 6.5, 7.2 |
| D second set of predictions for L = 24 | The text and the README say that the second set is better for c only because its predicted errors are larger; the root mean square difference at ξ ≥ 1.8 is given for both sets. | 5.5, README |
| E error of ξ* | The text says that .010 is a minimum error set by hand and gives the largest change found in the variations. | 7.2, README |
| F χ² rise at ξ = .3 | Section 1 gives the rises for wider and narrower priors and says that the evidence does not favour the wider ones and that the reading as an underestimated theory error is not proved by the data. | 1, 5.2 |
| G dual operator | The local exponent of the calculated shape alone is computed for all ξ (`checks7.py pairs`); the text says which part of the difference it explains and that the rest is fitted. | 4.3 |
| H levels of dimension 5/8 | Section 5.7 lists where the second-order terms of the phase improve and where they worsen the agreement; the README gives the size N for the quoted accuracy and the value at N = 9. | 5.7, README |
| I published end point | Section 8 gives the fugacity that corresponds to μ₁* ≃ .36 and says that the points above it lie beyond that end point. | 8, README |
| J `checks7.py control all 4` | repaired | `checks7.py` |

## New since the reviewed version

Two fugacities next to the close-packed end, ξ = .005 and .001, were computed while the review was running (predictions of T_c and x_p stored before, Section 7.1). They showed that the mixing term used for ξ ≤ .1 was wrong in form; it is replaced by a two-level analysis (Section 4.3, `twolevel7.py`, T23, `history.md`, item 20). At ξ = .02, .05, .1 the results hardly change.

Also new, after the corrections above had been made:

- **Test without a fit** (Section 3, `crossing7.py`, T24). The reviewer's own extrapolation of the pair means (report, (a) and (c)) suggested it. At the temperature where x_p (even N) equals its partner (odd N) the ratio (x_t+x̃_t)/4(x_p+x̃_p) of the raw levels is extrapolated with one power of N. Section 3 also explains with the calculated corrections why this works for .6 ≤ ξ ≤ 2.6 and not at the ends.
- **Close packing, ξ = 0** (Section 7.1, `kt0.py`): the KT temperature from a level crossing without logarithmic corrections, and the fit of the theory at this point.
- **The test without a fit beyond the end point** (Section 6.5, `control2.py`): ξ = 4, 6 and 8.

These parts were examined separately (report `review_M3b1.md`, answer in `response_M3b1.md`).
