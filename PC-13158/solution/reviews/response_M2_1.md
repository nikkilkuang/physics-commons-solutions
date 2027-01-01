# Response to report M2-1

The analysis was redone (new theory module, new optimiser, 16 instead of 8 fugacities, N up to 22). Section numbers refer to the second draft of `solution/solution.md`; T1–T15 are in `solution/tables.md`.

| point | what was done | where |
|---|---|---|
| 1 discarded variations | `record.py` is no longer used. All 21 variations, 6 subsets and 2 constrained fits are stored with χ² and convergence flag and all are printed. The rule for the error budget (converged and χ²/data < 2) and every exclusion are listed. The optimiser was replaced (variable projection), so that nearly all fits converge | 5.3, T6–T8 |
| 2 "prediction" of N = 20 | dropped as evidence; the failure at ξ = .6 is described | 9, item 2 |
| 3 precision conditional on AT, parameter count | results at three levels of input side by side in Section 1; fits with exponents only; fits with 25–32 parameters whose error comes from the scatter; parameter counts given everywhere | 1, 3, 5.1, 5.2, T2–T5 |
| 4 injection test | constant violations are called what they are (a parameter of the fit); violations decaying like ℓ^−0.3 are injected at all fugacities; the loss of power for ξ ≥ 2.6 is part of the result | 6.2, 6.3, T11 |
| 5 χ²/n, "one γ₀" | statement that χ²/n ≤ 1 is no evidence; table of wrong theories at all fugacities, with all free amplitudes and in the low-parameter fits | 5.1, 5.2, 6.1, T9, T10 |
| 6 side checks | all fugacities for every check (raw values, slopes, exponents-only fits), including the failures | 3, 6.4, T1, T2, T12 |
| 7 provenance | Section "History of the analysis" | 9 |
| 8 package | relative paths, `build.sh`, job list, merge step, stored outputs of all tests, `run_analysis.sh`; tried in a separate directory | 11, `code/README_code.md` |
| 9 use of [P] | level assignment inside a sector and all perturbative coefficients are [N] | 2.2, 4.4, 10 |
| 10 K = π | corrected: real eigenvalues in pairs ±\|q\| | 2.1 |
| 11 slowest correction | range given | 4.1 |
| 12 sign of the (0,2) effect on σ | + | 3, 4.3 |
| 13 x_σ > 1/8 for ξ ≤ .4 | stated with the reason | 3 |
| 14 T_c against Alet et al. | all differences given and commented | 8 |
| 15 Morita et al. Fig. 9 | compared; v ≥ .8 mentioned | 8 |
| 16 scope | ξ = .02–3.2; loss of power towards the end point; ξ = 3.4, 3.5 only as consistency check | 1, 6.3, 7.2 |
| 17 interpolation error | all sizes were rerun at one temperature close to T_c with exact temperature derivatives | 2.3 |

New since the first draft: third- and fourth-order coefficients, cross terms with the spin-4 currents, T T̄ dressing (Section 4).
