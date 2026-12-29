# Attempt log

Every configuration tried is one row of `attempt_log.csv` (446 entries, 334 of them with a proxy leakage), written from `trials.jsonl`.

- **No test or test_aux event was ever evaluated.** They are not in the container. All numbers are proxies on train + validation (out-of-fold).
- The proxy leakage of one configuration has a statistical error of about 0.00045 (about 48 leaking ER events); variants of the final model differ by a few events, which is noise. Choices were therefore made on low-noise measures (held-out likelihood, class log-loss), not on the smallest leakage in this table.
- Entries marked in the note as entered afterwards come from studies whose output had first only been printed.
- `ratio_to_mean_pilot_C` uses 0.00436, the mean of three reproductions of the scoring-line model on the same folds.
- Leakages here are rounded to the nearest fifth decimal (48 of 14,980 = 0.00320); the README and `proxy_results.json` round up like the task (0.00321).
- The three official runs are the group with seeds 1, 2 and 3. They were run once each, after the code was frozen.
- Seed 0 is the seed of the task authors and appears only in reproductions of their pilots. All other trials have seeds of 1000 or more. Diagnostic entries that start from the official scores of seed 1 without any new training (blends with pilot C, corrections near the thresholds) say so in their notes or seed column.

| Group | entries | proxy leakage, min - max |
|---|---|---|
| Simple references | 2 | 0.00534 - 0.05047 |
| Reproductions of the authors' pilots A, B, C | 11 | 0.00387 - 0.00494 |
| Mixture-density networks for ln S2 (input sets, sizes, regularisation) | 26 | 0.00347 - 0.00828 |
| Structured model: first versions | 9 | 0.00327 - 0.00367 |
| Structured model: forms of the S1-side prior | 7 | 0.00314 - 0.00347 |
| Structured model: regularisation scan (held-out likelihood) | 23 | not computed |
| Residual-information tests with boosted trees | 20 | 0.00314 - 0.00401 |
| Structured model: extra S1-side observables (held-out likelihood) | 20 | not computed |
| Leakage integrated over fitted densities (diagnostic) | 12 | not computed |
| Photon-number and position variants (held-out likelihood) | 15 | not computed |
| Production pipeline, complete chain refitted in every fold | 17 | 0.00314 - 0.00354 |
| Milestone 1 checks | 2 | 0.00534 - 0.00534 |
| Residual-information tests with permutation control | 7 | 0.00314 - 0.00340 |
| Other studies (regressions, score tests, diagnostics) | 44 | 0.00320 - 0.00334 |
| Density variants on pipeline v2 features | 8 | 0.00320 - 0.00340 |
| Converged fits: residual families and priors | 21 | 0.00314 - 0.00334 |
| Converged fits: detector-map variants | 34 | 0.00307 - 0.00334 |
| Ablation | 23 | 0.00314 - 0.00467 |
| Converged fits: tail-focused comparison | 18 | 0.00314 - 0.00334 |
| Bottom-array response: size and training length | 4 | 0.00314 - 0.00320 |
| Final runs (seeds 1, 2, 3) | 3 | 0.00320 - 0.00320 |
| Configurations scored by the review sub-agents | 18 | 0.00300 - 0.00354 |
| Checks of the documented commands and of the retraining | 2 | 0.00320 - 0.00320 |
| Corrections of the final score near the thresholds (second round) | 54 | 0.00300 - 0.00340 |
| Converged fits: free widths and class-specific maps (second round) | 12 | 0.00314 - 0.00334 |
| Neural networks on all raw data, tests for unused information (second round) | 16 | 0.00320 - 0.00354 |
| Raw data near the thresholds, tests for unused information (third round) | 18 | 0.00307 - 0.00327 |
