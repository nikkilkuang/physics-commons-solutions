# Third code check: candidate c6 (code 644305a, table 20d946b2...)

2026-12-30, 11:00 to 11:40 UTC, at most 8 cores. README version checked: sha256 0d285f0f... (written 11:00; copy in /tmp/audit3/README_audited.md). The version that the changed template of 11:15 would give was checked for its new sentences only.

**Result.** No violation of the task rules or of the stricter rules found, no bug found that changes a number. The retrained final table is byte-identical. S on V, T and W is reproduced to all digits with my own code.
The findings concern the README: one plainly wrong sentence, one incomplete disclosure, and several sentences that are too strong, imprecise or not supported by the file they cite. None of them changes a score.

No new S on validation was computed. New numbers of mine that touch data are listed at the end.

## Findings, by importance

**1. README 268-269, acceptance criteria of c6: disclosure incomplete, supporting number too strong. (Facts certain.)**
- `log.md` 243-244 fixed the rule before any result: "If all three hold, c6 replaces c5 ... If not, c5 stays." One did not hold, so by this rule c5 had to stay. README says that a criterion failed and was set aside, but not that the written rule then demanded c5.
- The first criterion was "simulation gives the true c back within about 2 % from 25 to 85 GeV". README calls it "agreement with the simulation" and counts it as met. In the simulation that README describes it is not met as written: fitted / true c - 1 is +2.2 to +16.5 % (`submission/val/simulation.txt`,
  first block, line "corrected bias"). It is nearly met (-0.4 to -3.0 %) only in the simulation without a common vertex (`simulation.json`, "plain_smooth"). The later comparison is with a fit at the generated pT, which deviates in the same way. I consider this change justified (finding 4), but it has to be said.
- "a fit at the generated pT fails it as well (-18 +- 4)": the file gives -18.0 with an error of 9.2 for one sample of about the size of the data; +-3.2 is the error of the mean of 8 samples. One sample is at 2.0 sigma, so a perfect fit fails the 2 sigma criterion in about half of the cases, not always. (The data value -40 +- 15 agrees with
  the -21 +- 10 expected for the fit of c6.)

**2. README 277, last sentence: wrong. (Certain.)** "The table that was scored on V differs from its retrainings only in its description text." It does not differ at all: `runs/c6_V`, `c6_rep1`, `c6_rep2`, `c6_rep3` all have sha256 cbc35da8... (`runs/c6_final.log`, `submission/val/reproducibility.json`). Left over from c5; it contradicts
"give the scored file, byte for byte" in the same item.

**3. README 105, "The likelihood used for the choice of settings is therefore a different one: c is taken at the muon's own corrected pT ...": wrong order of events. (Certain.)** The settings were chosen earlier with other criteria: pT smoothing, reach and fade-out with c at the pT predicted by the partner (`log.md` 197-203, 01:21 UTC), K2 and h with
the ordinary likelihood (c4). The likelihood at the own corrected pT was used at 07:42 to scan 19 changes around these settings, and "no setting changed" (`log.md` 260-261). It confirmed the choice. The header of `settings_scan.txt` ("criterion of the choice") has the same problem.

**4. README 83-92, "with a known c": the fit does not return the known c, and README does not say so. (Certain.)** The table shows only the difference to a fit at the generated pT. Both fits lie above the c put in: +2 % at 25-38 GeV, +6 % at 47, +16.5 % at 70-85, +20 % above 85 GeV (`simulation.txt`). My own simulation gives the same (+1.5 to +22.5 %, +32 % above 85 GeV).
Reason: the c put in is the best one for back-to-back pairs, and pairs with a high-pT muon are not back-to-back. So a part of the pT dependence of c comes neither from the spectrum nor from the track, but from the geometry of the Z pairs. It is harmless: the fitted c stays 5 to 15 % below the best c for a single muon in every pT class
(`simulation.txt` against the factors 1.16 to 1.27 in `single_muons.txt`), so the single muon is corrected in the right direction and never too much. README should state both.

**5. README 74-76 and `bsc/model.py` 26-32, "the spectrum cannot enter": too strong. (Certain, small.)** It enters in second order, for two reasons: the c that is best for pairs is smaller than the one that removes the correlation of a single muon with `dxybs`, and only the pT argument of g uses the corrected pT, while `relPtErr/pT` and r
stay at the measured pT (`bsc/model.py` 181-189; README does not mention this). Size: 0.4 % at most in README's own table, 0.5 % in my simulation (1.1 % below 30 GeV in the barrel). Suggestion: "the spectrum enters only in second order; the effect on c is below 0.5 %".

**6. README 240, "less than 0.0001 GeV in S": not what the record says. (Fairly sure.)** `trials.jsonl` line 718 gives S = 1.20062 with the offset taken out and 1.20095 without, a difference of 0.0003 GeV on the same pairs. The number in README is the likelihood gain converted to GeV. Suggestion: give both.

**7. README 229, scale maps "with ridge penalties or boosted trees: at most +13": incomplete. (Certain.)** The boosted trees in eta, phi and charge gave +60 +- 14 and +61 +- 14 (`trials.jsonl` 375, 376). The +13 is the ridge result "beyond" a common offset that is worth +92 (`trials.jsonl` 431). The offset is the peak position assumed in the likelihood
(`log.md` 176-177), so there is no missing map, but the sentence needs "apart from one common factor".

**8. README 126, "without the digest check": wrong. (Certain.)** The check is still there, with the digest of `skim_trainval.npz` (header of `proxy_check.py`, change 1; `SKIM_DIGEST`).

**9. README 277, sources of two numbers. (Certain.)** "at most 1.5*10^-5" for 2 and 8 threads is not in `reproducibility.json`. The value is right as a limit: I find 1.3*10^-5 on all runs and 6*10^-6 on validation (`table_facts.txt`).
"(required: within 0.0005 GeV)" is right, but it is a requirement of the order and not of the task package, which asks for max(1 sigma_paired, 0.002 GeV) (`task.md` 401, `check.py` 76-77). A reader who has only the task cannot find it; name the source.

**10. README 301, h(eta) "is worth only 0.0002 GeV". (Certain.)** The ablation gives 0.0001 (1.20045 against 1.20038) or 0.00035 +- 0.00012 with the influence function (`submission/val/ablation.json`, "noh").

**11. README 267, "decided before c6 had been scored": unclear. (Certain.)** S of c6 on the held-out train blocks was known at 06:48 (1.20028, c5 1.20034; `log.md` 247), before the final decision at 07:42. These are the runs of T and of four blocks of W. Say "before c6 had been scored on V, T or W", as in the sentence on c5.

**12. README 65-66, "It is of second order in the correction, because c contains the measured relPtErr and pT": this explains only about a third of the fall. (Fairly sure.)** I evaluated the same tables with the predicted pT in place of the measured pT, and with `relPtErr` scaled to it (`shift_cause.txt`, data, held-out tables of W).
Slope of the mean shift against the predicted pT, 10^-4 per unit of ln pT, for pairs with 81-101 GeV:

| | data | my simulation (two samples) |
|---|---|---|
| as it is | -2.0 +- 0.35 | -1.1, -1.1 (+- 0.3) |
| part from the measured pT and `relPtErr` in c | -0.5 to -0.7 | -0.5 to -1.0 |
| part from the mean of `dxybs` in the class (effect of the test) | -0.7 | -0.3, -0.3 |
| not explained | -0.6 to -0.8 (+- 0.4) | -0.3 to +0.2 (+- 0.3) |

The second part depends on the mass window (data: -0.35 for 70-110 GeV, -1.3 for 85-97 GeV), because the window itself selects on the errors. The author's `work/c6/audit/t14_offset.txt` shows it, too: the slope goes from -2.35 to -1.58 when `dxybs` is centred per class.
The third part is 1.6 to 2.3 sigma here (0.8 to 2.4 over three mass windows); I have no explanation for it. It is too small to matter. In classes of the true pT, which only the simulation has, the slope is -0.2 +- 0.3 and +0.1 +- 0.3 (70-110 GeV, `toy_shift.txt`; narrower windows give positive slopes, away from a pull).
And if the whole slope of the data were a pull towards 45 GeV, it would be worth at most 0.0004 GeV of the gain of 0.0087 GeV, the unexplained part 0.0001 GeV (`pull_worth.txt`: a pull inserted in the simulation changes S by -1.7 GeV times its slope). Suggestion: "partly because c contains ..., partly an effect of the test", and the last number.

**13. Small ones. (Certain.)**
- README 3-4: "judged at 5e38497c..." agrees with the order. `/task/EXCLUDED.txt` names 6ead2e77bf24 as the commit at which Physics Commons judges; the folder is identical. Not wrong; one half-sentence would avoid the question.
- README 302: the -0.036 and -0.048 GeV are values of v1.0 with the old fit (`task.md` 438-443), not of the fit with fixed tails. The expectation hardly changes (`final_checks.txt`, last line of part 2).
- README 228: "0.00003 GeV" for phi; `log.md` 213 and `plan.md` say 0.00004. No result file holds an S for it.
- README 176: the 1.6 GeV is from `diagnostics_V.txt`; the cited figure shows 1.5 GeV (90.09 to 91.58).
- README 107: refers to section 5 for V and T; the values of T are in section 4.
- README 321: `submission/val/third_check/` does not exist yet (expected).
- README 254 and `manifest.json` 341: 817 trials; `trials.jsonl` now has 820. `attempt_log.jsonl` equals its first 817 lines. Update when packaging.
- `submission/code/README.md` 6: "about 5 minutes"; declared are 433 s, seen 347 to 471 s (mine: 362 s).
- New template, section 7: "No class ... offers more than 0.0001 GeV"; the file says 0.00012 (|dxybs| of 3 to 5 widths). The other new sentences agree with their files.

## What I checked, in order

**1. Code.** All of `submission/code` read, and the changes since a776cc1.
- Columns read: `run` (only to select declared runs), `pt eta phi charge ptErr dxyErr dxybs`. No `dxy`, `dz`, isolation, `lumi`, `event`.
- The partner enters through the pair mass, its expected resolution, its background fraction and the choice of pairs within 5 widths. The predicted pT is no longer used in the fit.
- The submitted table (read directly, `table_facts.txt`): features `eta phi pt relPtErr dxyErr dxybs`, linear terms in `dxybs pt relPtErr dxyErr eta`, 4 tables, 19,745 bins, constants up to 0.0099, slopes up to 2.8, a_0 - 1 = 1.71e-4, first table with the multiplicative constants of Rochester unchanged, |b(eta)| up to 3.15e-5.
- 46 declared runs, no test run; `train.py` and `data.py` refuse test runs and undeclared edges. The bin edges come from the 35 train runs.
- No sign flip for all muons of the skim, for 4 million random combinations of their quantities, or outside the ranges of the table (|dxybs| to 5 cm, `dxyErr` to 3 cm, `relPtErr` to 3, pt to 1.2 TeV); smallest k'/k 0.40 (`extremes.txt`).

**2. Does c follow the spectrum, does the table pull?** Own simulation, written before I read the author's: real angles and track quality, true pT known, common vertex, `dxybs` offset, tails tuned to the data. The shipped fit was run unchanged on it.
- Dependence of c on pT that comes from the spectrum: none above 0.5 %. Fitted c against a fit at the true pT, in 14 classes from 10 to above 85 GeV: -0.4 to +0.3 %. With the muons at their measured pT it is +3.7 to -2.5 % (`toy_eval_toy1.txt`). With a true g that does not depend on pT the fit makes no structure at 45 GeV (`toy_eval_toy2.txt`).
- Data, held-out tables of W, 925,764 pairs (`swap_test.txt`): the Z peak chooses a factor on the correction in 11 classes of pT. In classes of the predicted pT c6 agrees with 1 (chi2 4.0 for 11), c5 has 12.6, c4 84.3. (Split by |eta_1 - eta_2| it is 9.1, 27.0 and 12.8. The 27.0, probability 0.5 %, is for 0.55-1.1 and comes mostly from one class, -18 +- 6 % at 10-30 GeV; with a dozen such rows I take it as a fluctuation.) In classes of the own corrected pT: c6 20.5, c5 37.0, c4 62.3; what is left for c6 (-3 % at 41-47, +5 % at 50-55 GeV, errors 2 %)
  has the shape and about twice the size that my simulation gives for a correct fit.
- I also compared pairs with small and large |eta_1 - eta_2|, whose spectra differ strongly at the same pT. In classes of the measured pT, where the effect must appear, the two halves differ by -63 +- 6 % at 44-47 GeV; in classes of the own corrected pT by -14 +- 6 % (chi2 15.9 for 11 classes), in classes of the predicted pT by -9 +- 5 % (chi2 13.6 for 11). The mean factors of the two halves are 0.982 +- 0.010 and 1.006 +- 0.008.
- Pull: the submitted table on simulated muons changes the mean ln pT at a given true pT by +0.3 to +1.4e-4 between 10 and 85 GeV, without a trend towards 45 GeV; dividing this out changes S of the simulation by 0.00001 and 0.00003 GeV in two samples (`toy_table.txt`, `pull_worth.txt`; mean over 16 binnings. The single fits in `shift_worth.txt` scatter by up to 0.0002 GeV and say less). The rms error of single muons falls by a factor 0.916 (refitted pilot 0.934, published 0.937),
  and it falls more than with the pilot in every pT class.
- Data, held-out runs, at a given predicted pT: shift by `dxybs` +1.6e-4 at 20-30 GeV to -0.6e-4 above 70 GeV (`own_shift.txt`), 15 times below the limit of the guard. This confirms the numbers of README 64-66; for the cause see finding 12.
- Answer: I find no movement towards the usual momenta. In the simulation there is none at a given true pT; in the data a slope of the size of a pull of 0.6 to 0.8 * 10^-4 per unit of ln pT stays unexplained at about 2 sigma (finding 12), worth about 0.0001 GeV. The gain comes from a better measurement of the single muon.

**3. Retraining and S.** Fresh clone, `env -i`, 4 threads, 362 s, 2.90 GB: `corrections.json` byte-identical (`retrain.log`). S with my own table code and mass, with the fit of the task and with my own fit (`own_score.log`):

| | this work | my own fit | refitted pilot (line) | line - S |
|---|---|---|---|---|
| V | 1.202698 | 1.202641 | 1.209807 | +0.007109 |
| T | 1.196919 | 1.196889 | 1.205415 | +0.008496 |
| W | 1.200769 | 1.200755 | 1.209494 | +0.008725 |

Blocks of W: +0.010472, +0.007648, +0.011215, +0.008097, +0.007109. The code asserts that no scored run is in the fit of its table or of its pilot, and that the five blocks are all 46 runs. The scoring command of `manifest.json` runs as written and gives the known S on V (`manifest_command.txt`).

**4. README.** Every number compared with the result files, the log or `trials.jsonl`. Not in the list above means: it agrees. The generator, run with output to /tmp, reproduces the text except for the new sentences. The chance of 80 % / 91 % uses only the 0.0060 condition; the 3 sigma condition lowers it by at most 1 % (`record_chance.txt`).

The four calibration numbers of the coordinator (README 127) agree with the first four entries of `trials.jsonl` in S and in its error, to all digits given; the paired differences agree when the shipped pilot is taken as the line, as the coordinator did (-0.0830, -0.0009, +0.0004 GeV).

**5. Package.** Section 11 of `task.md` is complete: table, code with commit, seeds, manifest, lock file (identical to `/opt/venv/freeze.txt`), resources, key figure, attempt log. The hash and all numbers of `manifest.json` agree with the files. All 249 values in the JSON result files that belong to S were compared: every S on validation is in `trials.jsonl`;
the only unmatched value is an error, not an S (`trials_check.txt`). The values printed in the text files of the earlier checks are there, too.

## Not checked

- Test runs: not available. Guards and score there are unknown.
- I retrained only the final table. For V I rely on the hashes of the author's retrainings; the tables of T and of the folds of W were checked for runs, edges and logs, but not retrained.
- The search for the bin edges was not repeated.
- The author's simulations were read, not run again. My simulation is one sample per setting.
- Taken from `log.md` or `trials.jsonl` without recalculation: the tests in section 7, the factor 1.3 for the Upsilon, "about 90 other settings" (the number itself I could not confirm), "eight other table structures".
- The first two checks left outputs but no report, so README 271-273 could be compared only with `log.md`.
- Literature and web references (no network).

## New numbers computed here that touch data

- S on T of the shipped pilot, 1.204125 (train runs; in sample for that pilot).
- S on the held-out train blocks 0-3 of W for the tables of c6, 1.200285, and with a faulty version of `shift_worth.py`, 1.199891. That version divided out a function of the predicted pT, which contains the pair mass, so it is not a valid test and was replaced.
- Factor tests without S on held-out pairs of all 46 runs, validation included, for c6, c5 and c4 (`swap_test.txt`), and mean shifts on the same runs (`own_shift.txt`, `toy_shift.txt`, `shift_cause.txt`).
- No new S on validation.

A remark on sources: when I looked for left-over processes of mine with `ps aux`, the command line of the main program showed the text of the order. I had not looked for it. I used it for three points only: the limit of 0.0005 GeV (finding 9), the commit (13) and the calibration numbers.
Before that I had listed the first two as unsupported and the third as not checked.

I changed no file outside `work/audit3/` and `/tmp`. Git commands in `submission/code` may have refreshed the time stamp of `.git/index`; HEAD and files are unchanged.
