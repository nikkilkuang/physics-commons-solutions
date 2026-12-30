# Fourth check: README passages written after the third check, and the guide for the audit

2026-12-30, 15:08 to about 15:50 UTC, at most 4 threads. Checked: `README_checked.md` (365 lines, sha256 0599b813..., identical to `/workspace/README.md` during the whole check), code at 54a9b50 (working tree clean). "README 68" means line 68 of that file. Paths without a folder in front are below `/workspace/submission/val/`; my own scripts and outputs are in `/workspace/work/check4/toy/`.

**Changed since the first version of 15:37**, which `/workspace/log.md` 357-362 already uses:
- Finding 1: one of my controls (a pull put in by hand) does not show what I said. It is replaced by a better one, and the proposed wording is weaker now. **`log.md` 358 repeats the old statement ("a pull put in by hand is found again") and should be corrected.**
- Finding 3: the origin of the line-shape numbers is now in `log.md` 360.
- Finding 2: `bsc/layout.py` 273, not 274. Finding 3, proposed wording: "common momentum scale". Finding 9, the row for README 361 in section 3 and one line number in finding 11: my wording was not exact.

**Result.** I would not refuse the submission. I found no rule violation, no use of test runs, and no number that changes a score. All 13 findings of the third check are settled in the README; five need a small addition.
What is left are two answers of the audit guide that are wrong or incomplete as worded (random numbers; numbers stored in the code), one disclosure that is weaker than the data (the "unexplained" slope, for which I found the cause), and some incomplete statements.

## 1. Findings, by importance

### 1. README 67-68: "A slope of 0.6 to 0.8 (± 0.4) stays unexplained." The error is three times too large, and the slope can be explained
This is the only place where the README leaves open something that looks like a pull towards the usual momenta, which is the subject of the audit.
- **The error.** ± 0.4 is the error of the whole slope. The unexplained part is a difference of quantities that fluctuate together. With the definitions of `third_check/shift_cause.py` and resampled pairs it is −0.61 ± 0.14 and −0.81 ± 0.14 (`rest_data.txt`); single simulated samples scatter by 0.15 and 0.16 (`rest_sim.txt`). So the remainder is not a 2 sigma effect but one of 4 to 6 sigma. An auditor who repeats the test will see that. (The number in the README agrees with the third report; the third report has the wrong error.)
- **The cause.** The third check took the mean of charge * `dxybs` out in classes of |eta| and predicted pT. This mean also depends on the quality of the track (r, `dxyErr`), and so does c. With 6 classes of r added, the remainder is **−0.05 ± 0.09** (`rest_quality_data.txt`), in the simulation −0.03 ± 0.03 (`rest_quality_sim.txt`). It is −0.05 to +0.07 for all three mass windows and also with 12 classes of r (`windows.txt`).
- **What this does not show.** In classes that contain the arguments of c, "mean shift = c times mean of `dxybs`" is nearly an identity. The remainder is therefore small for other tables, too: +0.03 ± 0.09 for c5, and −0.21 ± 0.09 for c4, which did follow the spectrum (`other_tables.txt`). It says that the list of causes is complete, not that there is no pull. My first version claimed more, because a pull of −1.0 put in by hand came back as −0.96 (`pull_test.txt`). That control is not valid here: the pull I put in does not depend on `dxybs`, and the table has no such term.
- **What speaks against a pull.** (i) If the mean is taken in classes of |eta|, r and `dxyErr`, without classes of pT, it already gives −1.41 ± 0.09 of the slope (`offset_only.txt`). In the simulation, whose offset depends on |eta| only, the same step gives +0.61 ± 0.06 (`offset_control.txt`). In the classes with pT this part is about the same for all three tables (−1.45, −1.27 and −1.51 for c6, c5 and c4). So most of the fall comes from an offset of the tracks, not from the fit. (ii) The part that reacted in c4 is the one from the measured pT inside c: −1.00 ± 0.02 for c4, −0.58 ± 0.02 for c5, −0.51 ± 0.03 for this work. It is not zero for a correct c either, because c depends on pT. It is worth 0.0001 GeV. (iii) The direct tests are those in README 99-103.
- **Open:** whether the mean depends on r because of the detector, or because `relPtErr` contains a part of the momentum error. I cannot separate the two. With `relPtErr` scaled as well (variant c of the third check) +0.15 ± 0.09 is left, simulation +0.42 ± 0.02; the difference would be worth 0.00005 GeV at most.
- **Same lines, smaller:** the slope has lost its minus sign. "+0.3 ± 0.3" at a given generated pT is one sample and one mass window (`third_check/toy_shift.txt`, first sample, 81-101 GeV). For the same sample without a window the file cited in README 109 prints −0.73 ± 0.30 (`third_check/toy_table.txt` line 6), which looks like a contradiction. The statement itself is right: over 8 samples I get 0.00 ± 0.11 without a window and +0.87 ± 0.11 for 81-101 GeV; with a true c that does not depend on pT (4 samples) −0.34 ± 0.15 and +0.87 ± 0.16 (`own_slope.txt`). `pull_worth.txt` is named without its folder.

How sure: error and numbers certain; that the mean of `dxybs` makes the slope, fairly sure; why it depends on the track quality, not known. Written and read only by me.

Proposed (needs the scripts of `work/check4/toy` in `submission/val/fourth_check/`):
> The third code check took this fall apart (slope −2.01 ± 0.35, in 10⁻⁴ per unit of ln pT; `submission/val/third_check/shift_cause.txt`), and the fourth one found the part that was missing (`submission/val/fourth_check/`). About −0.5 comes from the measured pT inside c. The rest, about −1.5, is c times the mean of `dxybs`. This mean is not exactly zero. It depends on |η|, on the quality of the track (r, `dxyErr`) and, through the mass window of the test, on pT. Taken in classes of |η|, r and `dxyErr` only, it already gives −1.4 ± 0.1. So most of the fall comes from an offset of the tracks. This alone does not prove that c is free of the spectrum; the tests for that are in point 3. Even the whole slope would be worth at most 0.0004 GeV of the gain of 0.0087 GeV (`submission/val/third_check/pull_worth.txt`). At a given *generated* pT the simulation shows no fall (0.0 ± 0.1, eight samples without a mass window).

Smallest possible change: "A slope of −0.6 to −0.8 (± 0.15) stays unexplained."

### 2. README 364: "Is anything random? | `bsc/tables.py` 358 | Only the points of the `oddness` test." Wrong for the code as a whole
- `make_layout.py` 48 (`default_rng(seed)`, start of the search) and `bsc/layout.py` 266, 273, 278 (random choice and removal of edges) use random numbers. README 301 says "The one random step is the search for the bin edges". So 301 and 364 contradict each other, and each leaves out what the other names.
- For `train.py` alone the answer is right (searched all files for `random`, `default_rng`, `seed`; the sampling in `bsc/density.py` is systematic).

How sure: certain. Proposed for 364, "Where to look": `bsc/tables.py` 358, `make_layout.py` 48, `bsc/layout.py` 266. Answer:
> In the training only the points of the `oddness` test; no random number enters the table. `--seed` is recorded and changes nothing. The search for the bin edges, which is not part of the training, is random (seeds 1401 to 1409, 1404 was the best); repeated from this commit it gave the same edges.

And in 301: "The one random step that has an influence on the table is the search ...".

### 3. README 363: "Is a fit result stored in the code? ... Stored are knots, smoothing, limits, the constants 0.5 and 10 µm, and the bin edges". The list is incomplete
"No coefficient" is right. An auditor who looks for numbers will also find
- the fixed line shape of the fit: `bsc/lineshape.py` 11, peak 91.09 GeV, tail 1.7 and 1.2, background 3 %, slope −0.03;
- typical values for the weights: `bsc/tables.py` 49-53 (1.1, 0.0165, 1.8 GeV, units); `bsc/model.py` 134 (90 % background at 8 widths);
- in `settings.json`: `resolution_start` 1.15 (line 100), widths of the priors 1.2e-5 and 0.07 (101, 125), weight 0.02 for muons outside the Z set (152).

`submission/code/README.md` 29 says where they are, the README does not mention them. The five numbers of the line shape appear first in `/workspace/explore/lib.py` 47. Their origin was written nowhere when I checked; since 15:40 `log.md` 360 says that they are round values from the first hour, near the task's own fit, and were never varied. (I found no record in `trials.jsonl` in which they were varied, either.) They look harmless (they are close to the tails of the task, 1.65-1.78 and 1.01-1.43, and the common scale comes from the three peaks), but "91.09" is what I would ask about first. That the result does not depend on them has not been shown so far.

How sure: certain that the list is incomplete. Proposed:
> No coefficient. Stored are settings: knots, smoothing, limits, widths of the priors, the constants 0.5 and 10 µm (`settings.json`), the fixed line shape of the fit (peak 91.09 GeV, tail 1.7 and 1.2, 3 % background; `bsc/lineshape.py` 11; round values near the fit of the task, chosen at the start and never varied), typical values for the weights of the table fit (`bsc/tables.py` 49-53), and the bin edges, which `make_layout.py` made from the 35 train runs. The common momentum scale does not come from the 91.09: `bsc/scale.py` sets it from the J/ψ, Υ and Z peaks.

### 4. README 313 and 365 (and `manifest.json`, command `train`): the evaluator has the full skim, and the README does not say that it can be used
- All commands name `skim_trainval.npz`. The evaluator has the pinned full skim with 1,492,071 pairs. The author knows the answer ("So the full pinned skim gives the same table", `log.md` 303), but it is not in the README.
- I tested it with a file of that size: 357,016 scrambled copies of rows, labelled with the 13 test-run numbers, behind the real rows. `load_declared` returns identical arrays. Manifests with a test run in `train_runs`, only in `selection_runs`, or written as text are refused; so are edges from an undeclared run.
- 365 promises "with the same type of CPU the same file". README 300 adds "and the same order of the rows"; the versions of numpy, scipy and BLAS belong there, too.

How sure: certain. Proposed, added to 313: "The full pinned skim can be given instead: only rows of the declared runs are read, and the arrays are identical." In 365: "With the same type of CPU, the packages of `submission/environment/` and the rows in the order of the skim the same file, ... Otherwise S within about 0.0001 GeV."

Useful for the same reader: the edge search fits into the sandbox as well. One search takes 38 minutes and 2 GB (`/workspace/runs/L6r/b.json`), so 9 searches with `--jobs 4` need about 2 hours (my estimate; measured are 40 minutes with 9 processes).

### 5. README 242: "About 70 other settings of the smooth function (knots, smoothing, reach in `dxybs`, the constants 0.5 and 10 µm, ...)". Too low by about 100
70 is the number of records of `modelcv.py` and `modelcv2.py` (45 + 15 + 10, `log.md` 313). Before them, on 29 December, the same quantities had been scanned with other scripts: 102 records in `trials.jsonl` (lines 121-132, 137-166, 175-186, 214-261: 9 of K2 and the beam-spot term, 19 of the smoothing, 17 of the base function, 57 of the reach in `dxybs`; a few of them are repeated references).

How sure: certain that they exist, fairly sure that they belong in this count. Proposed: "About 170 other settings of the smooth function (...; about 100 of them before candidate c3)".

### 6. README 102-103: the largest deviation is left out
"In classes of the muon's own corrected pT χ² is 20.5 for this work, with factors of −3 % at 41-47 GeV and +5 % at 50-55 GeV ... in its simulation a correct fit shows about −2 % and +3 % there." The largest contribution is another class: −4.3 ± 1.7 % at 30-35 GeV, 6.4 of the 20.5 (`third_check/swap_test.txt` line 7). The simulation does not show it (−0.2 ± 2.1 and +0.9 ± 1.4, `toy_swap.txt` lines 4 and 32). Only the two deviations that the simulation explains are named.
There is no problem behind it: against the mean of the two simulated samples I get χ² = 10.0 for 11 classes (against 1: probability 4 %).

How sure: certain. Proposed:
> ... χ² is 20.5 for this work (probability 4 %), with factors of −4 % at 30-35 GeV, −3 % at 41-47 GeV and +5 % at 50-55 GeV (errors 2 %). In its simulation a correct fit shows about 0, −2 % and +3 % there. Compared with this simulation instead of 1, χ² is 10 for 11 classes.

### 7. README 244 and 262: trees "at most +38 ± 16"
+38 is the result with |`dxybs`| as an input after a free scale map. Without |`dxybs`|, where no such precaution was made, the trees reach +49 ± 12 (24 leaves) and +45 ± 16 (8 leaves): `hidden_spread.txt` lines 57-58; `log.md` 336 quotes the +45. "Any function of all allowed inputs except pT" is also not exact: `tunepRelPt` is not an input, and `relPtErr` enters only as r (`/workspace/work/c6/hidden/trees.py`). The conclusion stays the same (compare 1,100).

How sure: certain. Proposed: "... (without `tunepRelPt`; `relPtErr` as r): at most +49 ± 12 without |`dxybs`| as an input. With it they seem to gain up to +149 ± 26. ... If a free scale map is fitted first, +38 ± 16 is left." In 262: "The gains of 40 to 50 found by the trees compare with about 1,100 ...".

### 8. README 287: "Criterion 1 holds only without a common vertex in the simulation"
Even there it holds only nearly. Criterion: within about 2 % from 25 to 85 GeV. Result: −0.4 to −2.2 % up to 63 GeV, −2.6 % at 63-70 GeV, −3.0 ± 0.4 % at 70-85 GeV (`simulation.json`, `plain_smooth`, `corrected`; a fit at the generated pT has −2.8 % there). The third check had written "nearly met". In a paragraph that admits a broken rule, this should be exact.
Also, criterion 2 had a second half, "and the c4 pattern has an amplitude compatible with zero" (`log.md` 243). It is met (+0.17 ± 0.20, README 100) but not mentioned.

How sure: certain. Proposed: "Criterion 1 is met only without a common vertex in the simulation, and there only nearly (−0.4 to −3.0 %)."

### 9. README 359, partner muon: the answer is right, the references are incomplete
Missing: the mass window 70-110 GeV that defines the Z set (`train.py` 50-52); the weight 0.02 of muons whose pair lies outside it (`train.py` 106, 127-128); the pair mass and its resolution in the weights of c̄(η) (`bsc/model.py` 264-269). The condition that both muons lie below 100 µm for the J/ψ and Υ peaks (`bsc/scale.py` 18) is inside the cited lines, but not in the answer. An auditor who searches for the pair mass finds these places and will compare them with the list.

How sure: certain. Proposed: add the references, and in the answer: "For the choice of the pairs (mass window, both muons within 5 widths of the beam line; within 100 µm for the J/ψ and Υ peaks), the pair mass with its expected resolution and background fraction, the weights of the muons in the table fit and in c̄(η), and the peak fits of the global factor."

### 10. README 362 (and 78): "at most 0.5 % of c in the simulations"
True for pT classes averaged over |η|, as 78 says; 362 drops this condition. In the third check's simulation it is +1.1 % for |η| < 0.9 at 25-30 GeV (`third_check/toy_eval_toy1.txt` line 7). Certain, small. Proposed for 362: "at most 0.5 % of c in any class of pT in the simulations (1.1 % in one class of pT and |η|)".

### 11. Small ones (all certain unless marked)
| README | Point | Proposal |
|---|---|---|
| 22 | "no number in this document is a test score": 1.2048 in line 21 and the values in 324-326 are test values of public tables, taken from the task | "... is a test score of this table" |
| 62 | "noise" is right for S. In the likelihood the table with `dxybs` = 0 is worse than Rochester by −102.8 ± 21.9 in the same file, probably the global factor against the fixed peak of the likelihood | add half a sentence |
| 97 | "5 to 15 % below": needs `simulation.txt` together with `single_muons.txt` (I get 5.2 to 15.2 %). "Within 3 % above 75 GeV" has no source: `third_check/toy_swap.txt`, "best c (single muon)", +2.5 ± 2.2 and −3.1 ± 2.2 | name both files |
| 131 | smallest k'/k 0.29 is the scan of the corners; the random muons in the cited file reach 0.284 at 1.18 TeV (line 26) | "0.28" |
| 137, 334 | "coordinator" is not explained | "the coordinator, who has the test runs" |
| 291 | "three subagents" | four, with this check |
| 295 | "only documentation was changed after it (commit 54a9b50)": the commit is of 11:33:38, the third report of 11:38:59 | "since the version it checked (`644305a`) only documentation was changed" (I confirm: syntax trees without docstrings identical) |
| 299 | "The order for this work asks for 0.0005 GeV": a reader cannot find this order. The rule of the task is the larger of the two values | "(The task allows the larger of 1 σ and 0.002 GeV.)" |
| 299 | "at most 1.4·10⁻⁵" for 2 and 8 threads: the file has 1.447·10⁻⁵ (rounding only, but it says "at most") | 1.5·10⁻⁵ |
| 308 | inference 0.0004 h (1.3 s for the table); `manifest.json` has 0.001 h (3.5 s with loading) | same definition in both |
| 320-327 | sources exist but are not named: `shipped_vs_retrained.txt`, `final_checks.txt`, `zdiff_w.txt` | name them; they are also missing in section 11, as are `displaced.txt`, `smoothing.txt`, `final_training/`, `vs_shipped.json`, `inference_resources.json` |
| 346 | "`toy_make.py` and `toy_fit.py` make them again": true, `toy_table.txt` comes out identical. But the seed of the first sample is written nowhere; it is 7001 | add "seeds 7001, and 7002 with `flat`" |
| `plan.md` 25 | "a perfect fit fails it, too" contradicts README 288 (one sample: 18 ± 9, so in about half of the cases) | correct or leave as history |

## 2. The findings of the third check, one by one

| No. | Subject | In the README now | Settled |
|---|---|---|---|
| 1 | broken acceptance rule | 286-290: rule, "c5 would have had to stay", 18 with an error of 9, comparison with a fit at the generated pT | yes; see finding 8 for "holds" |
| 2 | wrong last sentence on the V table | gone; 299 "the scored file, byte for byte" (all runs with 4 threads: cbc35da8) | yes |
| 3 | order of settings and criterion | 113-114, header of `settings_scan.txt` | yes |
| 4 | fit lies above the c put in | 96-97 with 2, 6, 16 % and the reason | yes; sources, finding 11 |
| 5 | "cannot enter" | 77-78, `bsc/model.py` 26-32 | yes; barrel value, finding 10 |
| 6 | "less than 0.0001 GeV" for the offset | 252 gives both numbers (S 1.20062 against 1.20095; +39.0 ± 6.3; −32.5 ± 5.4) | yes |
| 7 | scale maps | 239-240: common factor +92, trees +61 | yes |
| 8 | digest check | 136 | yes |
| 9 | sources of 1.5·10⁻⁵ and 0.0005 GeV | 299; now in `reproducibility.json` | yes; wording, finding 11 |
| 10 | value of h(η) | 324: 0.0001 to 0.0004 GeV | yes |
| 11 | "before c6 had been scored" | 284-285, with the S values known at that time | yes |
| 12 | origin of the fall of the mean shift | 66-68, as proposed | yes; but finding 1 |
| 13 | small ones | commit 3-4; v1.0 values 326; 0.00004 238; source of 1.6 GeV 186; sections 4 and 5 116; `third_check/` exists; 868 trials; "6 to 8 minutes" in the code README; 0.00012 259 | yes, all |

## 3. Section 12, row by row

| Row | Verdict | Attempted counterexample |
|---|---|---|
| Data read (357) | true, complete for the skim | from `/task` the code also reads `dimuon.py`, the Rochester table and `split.json` (only to refuse); could be added |
| Test run (358) | true | four manifests, see finding 4. The check of the edges trusts the text `train_runs` in `layout.json`; the repeated search (301) covers that |
| Partner (359) | true, references incomplete | finding 9 |
| Terms without `dxybs` (360) | true | in the written table every constant and slope of the bin around `dxybs` = 0 is exactly 0, except the slope in `dxybs` |
| Constants in the outer bins (361) | true, and stronger than written | in all 19,521 bins of the three tables the constants and the slopes in pT, `relPtErr`, `dxyErr` and η have exactly opposite signs for +d and −d (sum 0.0, not only below 10⁻¹⁵), and the slope in `dxybs` is the same on both sides. The answer names only the slopes in pT and `relPtErr` |
| Spectrum (362) | true with a condition | finding 10; see also finding 1 |
| Stored fit result (363) | incomplete | finding 3 |
| Random (364) | wrong as worded | finding 2 |
| Retraining (365) | true, conditions missing | finding 4; range of times in the logs 296 to 471 s |

All 16 references to files and lines point to the right code.

## 4. As the evaluator of level 2

- **Refuse? No.** The table reads only allowed inputs of the muon itself. No test run can enter. The partner is used only to derive the table, which section 4 of the task allows. No term acts on pT, `relPtErr` or `dxyErr` without `dxybs`. c does not follow the spectrum beyond the second-order effect that the README names. The table has 19,745 of 20,000 bins and |b| up to 0.0099 of 0.01, both within the limits.
- **I would ask back, with the README as it is:** (a) What are the fixed numbers 91.09, 1.7, 1.2 and 1.1, 0.0165, 1.8, and from which runs? (b) Can I pass the full skim? (c) What is the unexplained slope of the mean shift? (d) Can I repeat the search for the edges, and is it random? Findings 1 to 4 answer these questions.
- The broken acceptance rule for c6 is disclosed openly and well enough. It would not make me refuse: neither the table nor the rules of the task depend on it, and S of c5 and c6 is the same within errors. I would note that c5 has 2.98 σ and c6 3.2 σ on V; the README says so itself.

## 5. Checked and found right

- **Section 1, 2:** commit note (4); W values without `dxybs` (62); mean shift 0.0 to +1.7, +0.9 to −0.8, slope −2.01, 0.0004 GeV (66-68); description of the placement (77-78, `bsc/model.py` 183-191); mean of `dxybs` 0.6 to 4.3 % (80-81); simulation table (87-92); 2, 6, 16 % (96); all χ² and amplitudes (99-103); 0.916, 0.934, 0.937, better in every class (109; repeated by me with the same result); +0.0002 ± 0.0002, 19 changes, none above 2 σ (113-114).
- **Section 3 to 5:** 19,745 bins, 56 and 30 bins with 2.9 and 0.00 %, corner scan to 1.2 TeV, 16 million random muons, 2·10⁻⁵ to 2·10⁻⁴ (120-133); no slope in the open last bins (my own look at the table); header of the proxy (136); 1.6 and 0.07 GeV (186).
- **Section 7:** +18 and 0.00004, +13, +92, +61, +34 ± 9 (238-240); +149 ± 26 (244); 39 ± 6, 0.0003, −33 ± 5 (252); 0.986 ± 0.014, 0.992 ± 0.006, 0.00012 (258-259); 0.22 ± 0.04, 0.004 and 0.009 GeV, 1,100, 384 to 26,578 cells, 5 to 14 % (261-262); `tunepRelPt` (90 % exactly 1, 10 % one step below).
- **Section 8, 9:** 868 trials, 22 + 35 values on V, 1.2033 to 1.2037 (271-273); 1.2003 and 1.2004, −40 ± 15, 18 (9), 21 (10), 49 ± 14, 2.98 and 3.2 σ, same order of the fits as with the generated masses (284-290); hashes, threads, Haswell, random order, nine seeds with the same losses, edge difference 0 (299-301); resources (308-311).
- **Section 10, 11:** +0.0079 ± 0.0022, 80 % and 98 %; time trend; 0.0815, 0.0816, 0.0029, 0.0033; 400 samples, 0.0017; −0.034 ± 0.011; 0.111, 0.052, 0.055 (317-327); in-sample values 1.2031 and 1.1999 without a failed guard (347); 12 GB (349). Every path named in the README exists.
- `manifest.json`, `status.json`, `training_manifest.json` agree with the README apart from finding 11. `attempt_log.jsonl` is identical to `trials.jsonl`. sha256 of `corrections.json` is 20d946b2...

## 6. Not checked

- Test runs and full skim are not here; the full skim was only imitated (finding 4).
- No S was computed. For S I rely on the hashes and on the independent code of the third check. Training, edge search and the author's simulations with fits were read, not repeated.
- Times and memory: only from logs. The 2 hours in finding 4 are an estimate.
- Earlier tests in section 7 (interpolated constants, physical denominator, averages, "eight other table structures"): only against `trials.jsonl` and `log.md`.
- Origin of the line-shape numbers: I know it only from the author's log entry of 15:40 (finding 3). Literature and web references (no network).

## 7. What I made

This report and `toy/` (scripts and text outputs; the simulated pairs were deleted). One exception to "write only below `work/check4`": at 15:46 a small script that edited this report lay in `/tmp` (`check4_edit.py`) for a moment; it is deleted. Nothing else outside the folder was written or changed. The simulated samples come from the third check's `toy_make.py`, unchanged; `more_samples.sh` also runs its `shift_cause.py` unchanged, the other scripts repeat its definitions. The folder `sens/` next to it is not mine (made by the author at 15:40); I have not looked at its results.
New numbers that touch data, all without S and without a choice: slopes of the mean shift on the held-out pairs of all 46 runs, validation included, with the existing tables `runs/W_c6`, for one control also `runs/W_c5` and `runs/W_c4` (`rest_data.txt`, `rest_quality_data.txt`, `offset_only.txt`, `windows.txt`, `pull_test.txt`, `other_tables.txt`), and the frequencies of `tunepRelPt`. They should be recorded in `trials.jsonl` as probes.
