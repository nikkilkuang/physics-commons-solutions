# Plan: xenon1t-er-nr v1.1 (PC-90340), task commit 6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3

Deadline 2026-12-31 00:53 UTC. M1 by 2026-12-29 12:53, M2 by 2026-12-30 12:53.

## Checklist
- [x] Proxy (5-fold OOF on train+validation, authors' folds) built from /data/public, stored fold ids
- [x] Calibration: band, A, B, C on the authors' folds with bootstrap sigma (targets 0.00534 / 0.00514 / 0.00487 / 0.00441)
- [x] Baseline reproduction of ref_s2s1.py dt and pilot.py C (final-style training) -> M1
- [x] Anatomy of the leaking ER events (why do they leak?), noise floor estimate
- [x] Information study: S1 pulse shape at fixed S1, hit-pattern position, photon counting, S2 shape / mis-pairing
- [x] Candidate methods, every one logged in trials.jsonl with paired delta to pilot C (mixture-density networks, structured likelihood ratio v1-v3, variants)
- [x] Artefact checks (gain in every range of S1, drift time, radius and in both official splits; calibration; no batch structure; held-out events cannot influence the fold models)
- [x] M2 decision: not met (ratio 0.70-0.76, needs 0.67). Taken early, on 2026-12-29 about 06:20 UTC, because every remaining idea had been tested and was flat
- [x] Final code (train.py / predict.py), 3 seeds, timing on 4 cores, mock prediction file, row-order test (code frozen at d55b834; official runs done at 07:02 UTC, once each)
- [x] Rule review (sub-agent): no rule break, mistakes fixed
- [x] Exploration reopened on 2026-12-29 07:33 (M2 time not over): is anything left that could reach the margin? Learning curve, photon number learned from raw S1 data, anatomy of the highest S1 bins. Result: no; expected ratio at the limit of the data about 0.7
- [x] Package review (sub-agent, report in review2/REPORT.md)
- [x] Findings of the package review corrected in README, manifest, attempt log, status.json, log
- [x] Manifest, README, figures, attempt log, status.json final

## Exploration until M2 (2026-12-30 12:53 UTC), second round, opened 2026-12-29 08:03 UTC
The package above is the fallback and stays frozen. A new method replaces it only if it is clearly better in class log-loss AND lowers the expected leakage enough to matter (about 10 % or more). It would then need its own three official runs, and both sets would be reported.
- [x] PMT-specific photon weights (so far all bottom PMTs share one area spectrum and weight 1): no gain, held-out variance explained -0.003 +- 0.003 % at best
- [x] Free nonlinear regression (boosted trees) of the S2 residual on all raw S1 data: -0.13 +- 0.04 %, the same as with a shuffled target (-0.12 +- 0.04 %)
- [x] Free nonlinear regression of the S2 residual on photon number, drift time, x, y, light (structure missing in the maps): -0.09 +- 0.03 %, nothing
- [x] Is the ordering right near the NR medians, where the leakage is decided? 63 logistic fits restricted to that region: smallest p 0.09, 54 scored variants leak 45 to 51 ER (final: 48), nothing to correct
- [x] Widths and skewness free to change at high S1 and long drift time (where more ER leak than the fitted densities expect); local map separate for ER and NR: 12 variants, 47 to 50 leaks, best log-loss change -0.0003 +- 0.00014 (2.3 sigma, best of 12), far from the replacement rule
- [x] Neural network on all raw data of S1 and S2, started from the final ratio, against the same network with permuted inputs (boosted trees are weak on linear combinations of many PMTs): no gain (class log-loss +0.00012 +- 0.00005, 48 leaks). Positive control: from the ratio without photon number and S2 correction it recovers 41 % of the known deficit
- [x] S2 charge from a neural network on the raw S2 data (target: photon number at given S2; so far ridge regression and boosted trees): explains 0.38 +- 0.06 % for the uncorrected S2 but only 0.02 +- 0.01 % after the correction already in the method

Result of the second round: no idea meets the replacement rule; the package stays as it is.

## Third round, opened 2026-12-29 08:28 UTC (same replacement rule)
- [x] Closure of the noise budget: the 62 % rest of the ER band variance is attributed to recombination and energy spread. These act before the drift, so the rest must not depend on drift time, radius or azimuth, and the drift-time part must follow the binomial loss. If not: find the detector effect. Result: flat in radius and azimuth, no growth with drift time (loss term 0.65 +- 0.15 for ER and 0.94 +- 0.08 for NR of the binomial expectation) -> no hidden detector effect
- [x] Retraining risk: train.py with data files that hold additional events (as the evaluator's complete files may) against files without them: bit-identical, 41 of 41 arrays
- [x] Reread task.md word by word against the final package: required citations (section 3) were incomplete in README and manifest, now added; everything else agrees
- [x] Outliers instead of averages: is a small sub-population of damaged events (S2 split or truncated, wrong S1) hidden among the leaking ER events? Both classes have a small excess in the extreme low tail of S2 (ER 48 against 37 expected, NR 63 against 43). Rank of every observable of each tail event among ordinary events of equal S1 or S2, drift time and radius. Result: none of the 48 leaking events has unusually many extreme observables (97 tested, smallest p 0.009); no damaged sub-population
- [x] Unused information in the raw data exactly where the leakage is decided (the network tests are dominated by events far from the cut): 182 raw observables, fitted only to events near the thresholds, never improve the held-out log-loss; the same test finds an artificial observable that would lower the leakage by 6 % (2.5 and 4.4 sigma). From 0.73 to 0.67 takes 8 %

Result of the third round: no hidden detector effect and no recognisable sub-population. Nothing meets the replacement rule; the package stays as it is, with better documentation (citations, retraining check)

## Principles
- Selection only on train+validation CV; test never available here.
- Number of compared configurations is reported; selection bias estimated (README, 'Selection effects': the 85 variants of the converged density leak 46 to 50 events, median 48, and the chosen one 48).
