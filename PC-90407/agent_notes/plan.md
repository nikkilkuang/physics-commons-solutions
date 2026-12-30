# Plan and checklist (PC-90407, cms-dimuon-resolution v1.2.1, task commit 5e38497c8a28576f394c44dcdbb4ba37875c02a6)

First version 2026-12-29 13:30 UTC, this version 2026-12-30 16:26 UTC. Deadline 2026-12-31 13:24 UTC; M1 due 2026-12-30 01:24, M2 due 2026-12-31 01:24.

## Working hypothesis (from the first version, confirmed)
The only independent handle on a prompt muon's curvature error in the allowed inputs is the beam-spot impact parameter (`dxybs`):
k' = k - Cov(k, d) / (Var(d) + sigma_BS^2) * dxybs. The pilot uses one average coefficient per (eta, charge, pt) bin. The covariance differs from
track to track; the per-muon uncertainties (relPtErr, dxyErr) carry that. Second, smaller handle: constant curvature offsets per eta region.

## Checklist
- [x] M1: validation proxy (copy of check.py), calibration, time-ordered proxy T, pilot retrained on both (2026-12-29 13:30).
- [x] Data survey: dxyErr, relPtErr, dxybs widths, tunepRelPt; luminous region 8.4 um x 7.9 um; nothing in tunepRelPt, layers, stations, dzErr.
- [x] Fitter for the coefficient: penalised maximum likelihood on the Z line shape, all pairs of the fixed set.
- [x] Selection on held-out blocks of the train runs; validation scored six times (c1-c6), never used for tuning.
- [x] Table form: sum of three tables, edges by dynamic programming and random restarts; cost measured on held-out pairs.
- [x] First code audit (subagent): found that c4 follows the momentum spectrum slightly. c4 withdrawn (2026-12-30 00:57).
- [x] c5: coefficient fitted at the pt predicted by the partner; settings chosen with a criterion that cannot reward the spectrum; fade-out for displaced muons; code points of the audit fixed.
- [x] c5 on T (+0.0094 +- 0.0020), V (+0.0066 +- 0.0022) and W (+0.0085 +- 0.0009, complete training repeated in every fold).
- [x] Ablation, simulation, placebo test, response split into its parts, origin of the gain, all for c5.
- [x] Reproducibility: seeds 1, 2, 3 identical; 2 and 8 threads give the same S; 265 s, 3.0 GB on 4 threads; clean-environment retraining from submission/ identical.
- [x] Final refit on the 46 train+validation runs from the committed code; guards in sample.
- [x] README generated from the result files, manifest, val/, attempt log, figures.
- [x] Second check (new subagent): no rule violation; records completed, README corrected, documentation commit a776cc1, final trainings repeated (identical), c5 packaged again (2026-12-30 05:00).
- [x] c6, design: the same model, muons placed at their own corrected pt in the fit, dxybs relative to its mean per charge and |eta| bin; the partner enters only through the mass. Simulation within 0.4 % of a fit at the generated pt. Of the criteria fixed in log.md before any result, the held-out likelihood at the
  partner-predicted pt is not met (-40 +- 15); set aside because in the simulation it also ranks a fit at the generated pt below c5 (-18 +- 9 for one sample; log.md, 06:48 and 07:42 UTC; wording corrected 16:02 UTC, "a perfect fit fails it, too" was too strong). Settings confirmed (19 changes, none better by 2 sigma).
- [x] c6, bin edges: searches on the 35 train runs, the 29 early runs and folds 0-3 of W (finished 09:56 UTC).
- [x] c6 on V (+0.0071 +- 0.0022), T (+0.0085 +- 0.0021) and W (+0.0087 +- 0.0009), all guards pass; class test, ablation. c6 replaces c5, as decided before the score.
- [x] c6: diagnostics, commit 644305a, clean retrainings, final refit, coin-tossed signs, repetition of the audit tests, README, packaging (2026-12-30 10:58 UTC).
- [x] c6, further simulation tests: bias of the class test, improvement of single muons (96 % of the best possible).
- [x] Third check by a subagent (finished 11:40 UTC): code and table pass; README corrected (broken acceptance rule now stated), documentation commit 54a9b50, six identical retrainings, packaged again, README again (11:54 UTC).
- [x] Robustness: undeclared rows in the skim do not reach the training; guards on 400 samples of test-set size: none fails; S and likelihood agree on the size of the correction (2026-12-30 11:15 UTC).
- [x] M2 with c6: 0.59 % of the line and 3.2 sigma on V, same direction on T, all guards, reproducible, 7 minutes / 4 threads / 2.9 GB.
- [x] Gain in time blocks: constant in the likelihood; README section 10 extended; packaged again.
- [x] Search for the bin edges repeated from the final commit: same edges to the last digit.
- [x] Terms without dxybs on all held-out runs: +0.0002 +- 0.0003 GeV.
- [x] Hidden scatter of the best coefficient: 0 to 0.3, not visible in any allowed input (trees gain only what a momentum-scale map gains).
- [x] Submission compared with the binding sections of task.md once more; wall times in hours; no sign flip for 16 million random muons with extreme inputs (2026-12-30 14:59 UTC).
- [x] Short guide for the level-2 audit with checked line numbers (README section 12, 2026-12-30 15:06 UTC).
- [x] Fourth check by a subagent (text written after the third one, audit guide): no rule violation, no number that changes a score; 11 findings entered in README, manifest and plan (2026-12-30 16:02 UTC).
- [x] Cause of the slope that README called unexplained: 0.2 % of the muons, long tracks that are measured too low (work/check4/sens/corner*.txt).
- [x] Sensitivity to the fixed line shape and to the classes of the mean of dxybs in the fit (nine runs, nothing chosen; work/check4/sens/sensitivity.txt).
- [x] Final training repeated with an imitation of the full skim (false rows in place of the test runs): byte-identical table (2026-12-30 16:10 UTC).
- [x] Tables of T and of folds 0-3 of W trained again from the final commit: all byte-identical (2026-12-30 16:25 UTC).
- [x] Statements of README sections 6, 7 and 10 that no check had recalculated: compared with the records or calculated again; one wrong sentence (table structures) and two missing sources corrected.
- [x] Last consistency check of all numbers (tools/consistency.py, 2026-12-30 16:26 UTC); status.json final.

## Decision rule for the rest of the time
More exploration only if something could bring clearly more than 0.0002 GeV. What is left according to the held-out likelihood: noise of the fit about 0.0002 GeV, table form about
0.0001-0.0002, dependence on phi 0.00004, on dxyErr 0.00002. So: no further candidate for a better score. c6 is only meant to remove the partner-predicted pt from the fit.

## Rules I must not break (short form)
Inputs only eta phi charge pt relPtErr nTrackerLayers nStations dxyErr dxybs dzErr tunepRelPt. No term that can hold a spectrum prior: no a/b term that acts without dxybs and depends on pt or on a
pt-correlated quantity, and no coefficient of dxybs that is fitted as a function of the measured pt. No quantity of the partner in the fit except the pair mass and the choice of pairs. No test runs. All trials into trials.jsonl.
