# ER/NR discrimination on released simulated XENON1T-like events: a structured likelihood ratio

Task `xenon1t-er-nr`, version **1.1** (Physics Commons problem PC-90340), task commit
`6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3`. Code commit `d55b8349c1d4a2939936e9042452a1cd3a29d780` (local git repository in `submission/code/`).

All results are on the released simulated XENON1T-like events of López-Fogliani, Perez and Ruiz de Austri (Zenodo 12103135,
arXiv:2406.10372), generated with the public XENON1T PaX simulator. They say nothing about the XENON1T detector.

## Result

**No test event was available or evaluated.** Every number here is a validation proxy: out-of-fold scores on train + validation,
scored with the task's own metric on the task authors' five folds (14,980 scored ER and 17,372 scored NR events). Leakages are
rounded up to five decimals, as the task does.

| Method | Proxy leakage | Leaking ER | Ratio to pilot C, seeds 0 / 1000 / 1001 | Paired Δ in σ, same order |
|---|---|---|---|---|
| Lifetime-corrected log10(S2/S1) band | 0.00535 ± 0.00064 | 80 | | |
| Pilot C reproduction, seed 0 | 0.00421 ± 0.00054 | 63 | | |
| Pilot C reproduction, seed 1000 | 0.00461 ± 0.00056 | 69 | | |
| Pilot C reproduction, seed 1001 | 0.00428 ± 0.00054 | 64 | | |
| **This method, official seed 1** | **0.00321 ± 0.00045** | **48** | 0.76 / 0.70 / 0.75 | 2.5 / 3.5 / 2.8 |
| **This method, official seed 2** | **0.00321 ± 0.00045** | **48** | 0.76 / 0.70 / 0.75 | 2.5 / 3.5 / 2.8 |
| **This method, official seed 3** | **0.00321 ± 0.00045** | **48** | 0.76 / 0.70 / 0.75 | 2.5 / 3.5 / 2.8 |

My reproductions agree with the authors' numbers on the same folds (band 0.00534, pilot C 0.00441). Seed 0 is the authors' own seed; I
used it only to reproduce their pilots. My own trials all have seeds of 1000 or more.

- **About a quarter fewer ER events leak than with the scoring-line model** (pilot C) on the same folds. The ratio is 0.73 at 50 % NR
  acceptance and 0.73 ± 0.06 averaged over acceptances of 40 to 60 %. The paired difference is 0.0010 to 0.0014, each ± 0.0004.
  Against the band the ratio is 0.60 (4.0σ).
- **The three seeds leak the same 48 events.** The method has almost no run-to-run scatter, so the three rows are one measurement, not
  three confirmations.
- **The internal goal of this work is not met.** It asked for a ratio to pilot C of at most 0.67 on this proxy.
- **Expected on the test set:** a leakage of about 0.0027 (68 % range 0.0023 to 0.0033), if pilot C has its published 0.00365 there. That
  would pass the task's milestone `below-simple-reference` (< 0.00503) and, with about 97 % chance, the scoring line. The chance to
  pass the 2σ record criterion is about 50 %, and about 30 % to reach the strong target (< 0.0025). **The claim is "below the scoring
  line", not a record.**
- **More work on these data is unlikely to help much** (see "Why it stops here").

## Method

The score is a log likelihood ratio, ln p(event | NR) − ln p(event | ER), built from calibrated steps instead of a black-box
classifier. The detector response is learned from the training events themselves, without labels. Labels are used in steps 4 and 5
and in the regression that sets the coefficients of step 3.

1. **Position** (`erllr/toplrf.py`). x-y by maximum likelihood from the S2 top pattern. The release gives no PMT coordinates, but the
   channels run around rings of 36, 30, 24, 18, 12, 6 and 1 PMTs. Ring radii, PMT gains and one radial light function are fitted.
2. **S1 photon number** (`erllr/photon.py`). Photons are counted on the bottom pattern by maximum likelihood, using the expected light
   share of each PMT (two small networks in x, y and drift time) and the area spectrum of single photons. The top array enters by
   area with weight 0.85, because its S1 pattern is not released.
3. **S2 charge correction** (`erllr/s2charge.py`). Some S2 light arrives late or is spread over the whole array, most likely from
   after-pulses and stray electrons. Its share is measured in each event and removed with one linear correction of ln S2. The
   coefficients agree between ER alone and NR alone, so this is a detector effect, not class information.
4. **Densities** (`erllr/density.py`). p(ln S2 | photon number, drift time, x, y, class): one yield curve per class, one detector map
   shared by both, and a residual of two bounded Gaussians per class. Penalised maximum likelihood, run to full convergence.
5. **S1-side term.** ln p(N, position | NR) − ln p(N, position | ER) from a logistic regression with 16 terms. It uses the slope of the
   spectra inside an S1 bin, which task.md section 6 describes as the prior any likelihood analysis uses.

The submitted score is 1 / (1 + exp(−ratio)). The model file (0.2 MB) holds response weights and coefficients, no events.

## Ablation

Authors' folds, trial seed 1000, final code. The difference to the final method is paired: same events, same resamples. In the lower
part only two rows differ in the leakage count by about 2σ: without position, and without the mismatch rule. The within-bin 1 − AUC and
the class log-loss are far less noisy and are the columns to compare.

| Configuration | Proxy leakage | Leaking ER | Difference to final | Within-bin 1 − AUC (×10³) | Class log-loss |
|---|---|---|---|---|---|
| *For comparison: band* | 0.00535 | 80 | | 23.81 | |
| *For comparison: pilot C, mean of three seeds* | 0.00437 | 65 | | 19.34 | |
| S1 area, S2 area and drift time only | 0.00468 ± 0.00058 | 70 | +22 ± 7 | 20.56 |  |
| + position, smooth detector map | 0.00394 ± 0.00052 | 59 | +11 ± 6 | 18.80 |  |
| + local map, predicted light collection | 0.00394 ± 0.00054 | 59 | +11 ± 6 | 18.27 |  |
| + rule for mismatched S2 peaks | 0.00348 ± 0.00051 | 52 | +4 ± 5 | 17.79 |  |
| + S1 photon number | 0.00314 ± 0.00046 | 47 | −1 ± 3 | 16.99 |  |
| + S2 charge correction | 0.00321 ± 0.00046 | 48 | 0 ± 3 | 16.75 |  |
| + S1-side term = final method | 0.00321 ± 0.00045 | 48 |  | 16.43 | 0.1549 |
| Final without position in the densities (photon counting still uses it) | 0.00408 ± 0.00051 | 61 | +13 ± 5 | 18.94 | 0.1663 |
| Final without local map and predicted light | 0.00328 ± 0.00046 | 49 | +1 ± 3 | 16.89 | 0.1570 |
| Final without the rule for mismatched S2 peaks | 0.00361 ± 0.00048 | 54 | +6 ± 3 | 16.90 | 0.1595 |
| Final without photon number (S1 area instead) | 0.00334 ± 0.00047 | 50 | +2 ± 4 | 17.29 | 0.1594 |
| Final without S2 charge correction | 0.00314 ± 0.00044 | 47 | −1 ± 2 | 16.68 | 0.1562 |
| Final without S1-side term | 0.00321 ± 0.00046 | 48 | 0 ± 3 | 16.75 |  |

- **Position** is the largest single gain, followed by the **photon number**. The local map, the S2 correction and the S1-side term
  are small; removing any one of them changes the leakage count by at most one event.
- **The rule for mismatched S2 peaks is a repair, not a gain over pilot C.** In 9 scored ER events and 1 scored NR event the listed S2 peak
  is a small pulse, while the top pattern shows a normal S2. The method then takes the S2 area from the pattern. Without this rule
  6 more ER events leak. Pilot C already keeps all 9 below threshold.

## Checks

- **Pilot C knows nothing this score lacks.** In a joint fit, the ratio gets a weight of 0.99 ± 0.04 and pilot C's score 0.01 ± 0.04. Blending the two does not
  lower the leakage and is not used.
- **The gain is broad, but the highest S1 bin shows little of it in the leakage.** Within-bin 1 − AUC is 12 to 28 % lower than for pilot C
  in every S1 bin, and 13 to 20 % lower in both halves of drift time and radius and in both official splits. Below 51 PE the leaking events
  drop from 43 to 27. In the highest bin (50.8–70 PE), which holds 21 of the 48 leaks, they do not: pilot C leaks 22 / 23 / 21. Averaged over
  acceptances of 40 to 60 % the ratio is 0.65 below 51 PE and 0.88 in the highest bin.
- **It selects NR, not the WIMP spectrum.** NR acceptance is 0.50 in the lower and 0.50 in the upper half of the S1 bins, and 0.50 for
  NR reweighted to the ER spectrum. It falls with drift time, from 0.56 (below 150 µs) to 0.44 (above 450 µs), because deep events
  lose more electrons. The radiogenic neutrons should therefore be accepted at about 0.5.
- **Calibration.** In the bulk the ratio needs no correction in drift time, photon number and radius: 16 extra terms fit no better than
  chance and worsen the held-out log-loss. Another 63 fits restricted to events near the
  thresholds, where the leakage is decided, find nothing to correct (smallest p-value 0.09; the held-out log-loss gets worse in 59 of
  them and hardly better in the rest). The far tail is less certain. The fitted densities predict 37 leaking events and 48 are seen. The
  excess sits at drift times above 450 µs (17 against 9) and in the highest S1 bin (21 against 12). Each has a chance probability of about 1 %, before
  counting the regions I looked at: a hint of a tail that the densities miss, not a proof.
- **No leakage between folds.** Replacing all held-out events by garbage before the training gives bit-identical models and scores in each of the five folds.
  With randomly permuted labels the chain leaks 0.48 ± 0.03 (25 permutations, one fold), as it must when no other label information gets in.
- **No hidden batches.** Residuals are flat against event number and row order (diagnostic only, never an input).
- **Per-event scores.** On a mock file of validation events (classes mixed, rows shuffled, opaque ids), two runs, two row orders, a 30 %
  subset and one instead of four threads give identical scores for all three models (largest difference 2.5e-17, rounding).
- **Retraining.** Two trainings from a clean clone are bit-identical. With other processor instructions and three threads the scores
  move by at most 3 × 10⁻⁷. Between seeds the ratio changes by 0.003 (median) and 0.026 (99 %). Events in the data files that are not in
  the manifest have no influence: with the same manifest, files with and without additional events give bit-identical models (all 41 arrays).

## What did not work

The attempt log has 446 entries, 334 of them with a proxy leakage. 17 of these were scored by review sub-agents.

- **S1 pulse shape.** No usable ER/NR difference at fixed S1 in this simulation (squared separation 0.0002 ± 0.0013).
- **More inputs.** Boosted trees that start from the ratio and see all waveforms and patterns found only the late light that became step 3.
  Another 19 S1 observables and a search for stray electrons as light clusters added nothing measurable. Photon counting on the S2 top
  pattern helps on its own, but nothing is left of it after step 3.
- **Other density models.** Mixture-density networks were worse (0.0035 to 0.0083). About 90 variants of the structured density (residual
  shapes, priors, local maps, three-dimensional structure, free widths at high S1 and long drift time, maps per class) leak 46 to 51 events, flat within noise.
- **A better light response.** One top-array response per PMT ring describes the patterns clearly better (misfit 2.8 % instead of 4.6 %) and
  separates the classes no better.
- **The S2 top fraction** improves the likelihood of ln S2, but only because it depends on the size of the S2 itself. Excluded as circular.
- **Finding the leaking events.** The ER events in the extreme low tail of S2 look ordinary: none of 54 observables, alone or combined,
  marks them. A first test seemed to find them, but a stricter control showed that it had only rediscovered their small S2. They are not damaged
  events either: ranked in 97 observables against ordinary events of the same size, drift time and radius, none of the 48 has unusually many
  extreme values.

### Why it stops here

- **Most of the ER band is irreducible.** 21 % of its variance is the Poisson noise of the S1 photons, 14 % the random loss of electrons and
  2 % the spread of the electron gain. The remaining 62 % is recombination and energy spread, plus anything I have not modelled. None of
  this leaves a usable trace in the released data. (Shares from the fitted densities, assuming 28 PE per electron.)
- **No sign of a hidden detector effect in the remaining 62 %.** Recombination happens before the electrons drift, so its spread must not depend
  on where the event is. At fixed light-corrected photon number the remainder is flat in radius and azimuth (χ² 8.4 for 7 and 4.8 for 6 cells)
  and does not grow with drift time (χ² 10.9 for 6). The drift-time part of the variance is 0.65 ± 0.15 (ER) and 0.94 ± 0.08 (NR) times the random
  loss of electrons.
- **One part could be reduced in principle:** the area noise of the S1 photons. Photon counting has brought it from 4.1 % to 1.6 %. Removing the rest
  completely would lower the leakage by about 7 %, which is still not enough for a record margin on this proxy.
- **The released data do not contain that part.** I let a free function of the area and the expected light of every bottom PMT, the S1
  waveform and the top share learn a better photon number, with the spread of S2 as the target. On held-out events they explain
  −0.016 ± 0.005, −0.019 ± 0.027 and −0.008 ± 0.003 % of its variance, that is, nothing. A separate weight for every PMT (−0.003 ± 0.003 %) and
  boosted trees on all raw S1 data (−0.133 ± 0.043 %, with a shuffled target −0.124 ± 0.041 %) find nothing either.
- **A neural network on all raw data finds nothing more.** Started from the final ratio, it changes the held-out class log-loss by
  +0.0001 ± 0.0001, which is no improvement. It can find such information where it is missing: started from the ratio
  without steps 2 and 3 (S1 and S2 areas instead of photon number and corrected charge), it recovers 41 % of the difference of 0.0057 to
  the final method. With permuted raw data it recovers nothing.
- **Near the thresholds nothing is left either.** The log-loss of all events is dominated by events far from the cut. Fitted only to events near the
  thresholds, ridge regression and boosted trees on 182 raw observables do not improve the final ratio in any of three ranges. In the two
  wider ranges the same test finds an artificial observable with a class separation of 0.3 (at 2.5 and 4.4σ). Such an observable would
  lower the leakage by 6 %; the step from 0.73 to 0.67 needs 8 %.
- **More events would not help either.** Trained on half of the events, the method leaks 48 events as well and its within-bin 1 − AUC is only
  1.2 % higher. If this cost falls as 1/n, an unlimited number of events would lower 1 − AUC by about 1 %.

## Problems found on the way

- **Unconverged fit.** The first two versions of the density fit stopped before convergence. An exact comparison after a rewrite exposed
  it. The final fit converges fully; the leakage hardly changed (49 to 48 events).
- **Two reviews by sub-agents** (the same model, so not independent; `review/REPORT.md` and `review2/REPORT.md`). Neither found a rule
  break, and both reproduced the proxy with their own calculation. The first read the code. Its findings were fixed before the official
  runs, among them a half-bin shift in the photon spectra, a solver that could stop silently, and a crash on invalid inputs. The second
  checked the finished package. It found overstated sentences in this README, now corrected, and inexact comments in the frozen code.
- **Inexact comments in the frozen code.** The code has not been touched since the official runs, so these remain:
  - `train.py` and `code/README.md` say that training reads only the events of the manifest. It opens the complete `ER.npz` and
    `NR500.npz` of the data folder and then keeps only the manifest events. **For the retraining, please use the public files, which hold
    no test events.** (Additional events would not change the model, see "Retraining" above.)
  - `density.py` says that the S1-side term does not move the bin thresholds. It moves them by up to 1.0 in the log ratio. The metric
    sets the threshold of each bin separately, so this has no effect on the leakage.
  - `code/README.md` gives about 2 minutes for one training. The official runs took 2.7 to 3.9 minutes.
- **A wrong claim of mine.** I had written that the density fit has a single optimum. The review showed that distant starts reach others with
  a slightly better fit to the training events (50 instead of 48 leaking events, no better on held-out events). The fixed start is kept.
- **A misleading estimate.** The leakage integrated over the fitted densities depends on the assumed tail shape by about 15 % and lies below the
  count (37 against 48 events). It is in the log but not used for any claim.
- **Guessed times.** The first log entries carried guessed times. They were corrected from the session record and are marked in the log.

## Selection effects

Settings were chosen by held-out likelihood, class log-loss and convergence, not by the leakage count. The 85 variants of the converged
density leak 46 to 50 events with a median of 48, so the chosen one (48) is not a lucky pick. The form of the S1-side term did have the
lowest count of seven when it was chosen; it also has the lowest class log-loss of the seven. On two other fold
assignments the final code leaks 49 and 49 events, against 58 to 68 for pilot C. These are the same events in other folds, and the
likelihood scans used them too, so this shows stability and is no independent confirmation. A few constants, such as the weight 0.85,
were chosen on the events that also give the proxy, so a small optimistic bias cannot be excluded.

## Reproduce

```
cd submission/code
python train.py   --data /data/public --manifest ../training_manifest.txt --seed 1 --out MODEL_DIR
python predict.py --data FILE.npz --model MODEL_DIR --out predictions.csv
python cv.py      --data /data/public --manifest ../training_manifest.txt --seed 1 --out oof.csv
python tools/evaluate_oof.py --data /data/public --task /task --scores oof.csv --reference ../val/oof_reference_pilot_C_seed_0.csv
```

| Measured on 4 pinned cores, no GPU | Wall time | Peak RAM |
|---|---|---|
| Training, one seed (slowest of three) | 235 s | 1.22 GB |
| Prediction, 6,757 events | 14 s | 0.39 GB |
| Prediction, 21,329 events | 26 s | 0.54 GB |

The three trainings took 160, 235, 161 s; the machine is shared, so times vary.

Python 3.12.16, packages in `submission/environment/freeze.txt`. PyTorch is needed for training and for prediction. The lock names the CPU
build `torch 2.16.0+cpu`, which to my knowledge comes from PyTorch's own index (download.pytorch.org/whl/cpu), not from PyPI.

**Compute used in total:** 39 CPU hours in 8 hours on 16 cores, no GPU.

## Files in `submission/`

| Path | Content |
|---|---|
| `code/` | git repository: `train.py`, `predict.py`, `cv.py`, package `erllr`, `tools/` |
| `model/seed_1`, `seed_2`, `seed_3` | trained parameters of the three official runs |
| `training_manifest.txt` | the 40,538 event ids used for training and model selection |
| `val/` | out-of-fold scores per seed (column `score` is the log likelihood ratio, `predict.py` writes its logistic function; same order) and for the references (pilot C: probability; band: minus the corrected log10(S2/S1)), `proxy_results.json`, predictions of each seed on the mock file (its events were used in training, so they test `predict.py`, not the performance) |
| `figures/` | key figure per seed: score distributions in each S1 bin (out-of-fold) |
| `attempt_log.csv`, `attempt_log.md` | every configuration tried, including those scored by the review sub-agents |
| `environment/`, `resources.json`, `manifest.json` | environment lock, resources, submission manifest |
| `logs/` | output of the official runs |

## Data and citations

- Data: A. D. Perez, Zenodo record 12103135, DOI [10.5281/zenodo.12103135](https://doi.org/10.5281/zenodo.12103135), licence CC-BY-4.0. Used as
  released, through the task's `reference/convert.py`; no events were generated.
- Paper: D. E. López-Fogliani, A. D. Perez, R. Ruiz de Austri, "Insights into Dark Matter Direct Detection Experiments: Decision Trees
  versus Deep Learning", [arXiv:2406.10372](https://arxiv.org/abs/2406.10372).
- Simulator: PaX, https://github.com/XENON1T/pax.

## Left to the coordinator

Predictions for test and test_aux, the test leakage, the neutron acceptance and every field that depends on them. All three seeds are
submitted. If a single prediction file is needed, please use seed 1; I fixed this before any test result existed.
