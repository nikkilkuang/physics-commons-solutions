# l1-trigger-anomaly 1.1: anomaly score = likelihood ratio of generic changes of the SM background to the background itself

Task **l1-trigger-anomaly, version 1.1** (Physics Commons problem PC-90365), task package commit `03a5f72af711f46968b79ba531d0efef6913be19`. Code commit `89e2fce316c0`
(`code/`, local git repository; later commits change only `code/README.md` and the scripts in `code/dev/`, so the training code at HEAD is the same). Submitted: **seed 1, fixed on 2026-12-30 08:24 UTC, before any candidate was trained** (`plan.md` section 4; only the pilot had been retrained). Tracks: `open`
(`submission/`) and `budget10k` (`submission_budget10k/`).

**No signal event and no test-background event was seen at any point** (none is in the container). Every number below is background-only: held-out train
background and generic perturbations of it. I cannot know the efficiencies on the test set (TPRs); section 8 gives my expectation and its reasons.

The work was done by an AI agent (Claude, Anthropic). The audits and reviews mentioned below were made by fresh instances of the same model that had not seen the work before; they are not independent reviewers.

## 1. Result in short

| measured on held-out background, efficiency at a background acceptance of 1e-5 | this method | density score (structureless noise as the only alternative) | pilot autoencoder, retrained |
|---|---|---|---|
| selection criterion J_LOGO: mean ln efficiency for generic changes that the score was *not* given; higher is better | **-2.81 / -2.84 / -2.88** (seeds 1 / 2 / 3) | -3.22 | -7.26 / -7.35 / -7.55 (3 seeds) |
| real SM events of a kind that was removed from the background before training: isolated e+mu | **26 %** | 6.6 % | 0 % |
| the same: three or more isolated leptons | **23 %** | 10 % | 0 % |
| the same: MET above 100 GeV | **29 %** | 30 % | 0.0067 % |
| the same: six or more jets (the pilot autoencoder is better) | **13 %** | 11 % | 25 % |
| the same: close lepton pairs (the weakest case) | **0.36 %** | 0.19 % | 0.17 % |

The last five rows are separate validation trainings with one network each (section 5); in the final models these SM events are part of the background. The synthetic classes still contain such topologies, so these rows show that what is learned
from synthetic events holds for real ones, not how the score reacts to a topology that it has never met. "Density score" is there the noise output of the same network, in the first row a network trained for that purpose alone; the dedicated network is the better one (its J is higher by 0.20 at 1e-5 and 0.03 at 1e-4).

- Three complete trainings of the submitted seed give the same ONNX files, bit for bit (section 7). One training with export takes 86 to 104 min with 4 threads (156 min once on an overloaded host, 121 min with AVX2 kernels on a busy one) and at most 12.8 GB.
- Expected milestone: at or above the line on A->4l. I do **not** expect a record, mainly because h+->tau nu probably falls below its line (section 8).
- The largest risk of the method was my own generator of synthetic events. It needed seven versions; section 6 lists what was wrong and how it was found. The last two corrections followed code audits of packages that were already finished or in training.

## 2. Method, and why it should keep unseen signals

At a background acceptance of 1e-5 an anomaly score keeps about 67 of the 6.7 M test-background events. Whatever the score is, it acts as a likelihood ratio q(x)/p(x) between some reference
q and the background density p, and q decides where those 67 events are spent. An autoencoder fixes q implicitly through its input coordinates and its architecture and
spends the budget on whatever is rare in those coordinates. I make q explicit, generic and derived from background alone:

> q = "a Standard Model event that was changed at the level of trigger objects".

1. **Synthetic classes** (`code/synth.py`), made from training background only, democratic in the visible object kinds {e, mu, jet}, with no mass, decay chain or process:
   ADD (A1, A2, A3: SM event + 1, 2, 3 objects with pT and eta from the pool of SM objects, pT times log-uniform [1/2, 2]); OVERLAY (O2, O3: 2 or 3 SM events merged); SWAP (S: object kinds re-drawn, at least one changes);
   SCRAMBLE (K: kinds and multiplicities kept, directions and pT re-drawn); and V, structureless noise (flat multiplicities, ln pT, eta, phi). Every synthetic event respects what any reconstructed event of
   the data set respects: MET is recomputed from transverse balance with the soft term of the base event; jets do not overlap objects of another origin; leptons are also stored as jets as in the data set
   (all but the last one); a lepton that is placed into an event carries the hadronic activity of a real prompt lepton (taken from Z candidates); close lepton pairs come with the jet built from both; thresholds, acceptance, capacity and
   the 23 GeV lepton filter hold. (V is looser: only its jets keep their distance from each other.) The data set does not store a jet within dR = 0.05 of the last lepton (slot order). 19 % of the SM events hide a jet in this way, mostly the
   one that contains a non-prompt lepton; each event is completed with this jet before it is changed (rate, pT and position measured on background), and the rule is applied to the changed event.
2. **Network**: a deep-sets classifier over leptons, jets, lepton pairs and jet pairs with 8 synthetic classes against background gives r_f(x) = q_f(x)/p(x). Its inputs are computed from the 57 values inside the
   ONNX graph: pT, |eta|, distances to the nearest jet and lepton, jet and lepton pT around a lepton, pair masses (for lepton pairs also the distance from the SM Z peak at 91 GeV), pair pT, transverse masses, angles relative to MET, |MET|, scalar and vector sums,
   multiplicities of all and of isolated leptons and of jets. A jet that is only the image of leptons (dR < 0.1 and pT < 1.2 x the summed pT of the leptons within 0.1) is removed first. Only *relative* azimuths enter, so the absolute azimuth of MET (nuisance, task section 6)
   cannot act on the score.
3. **Score**: log r_f averaged over 4 networks, then the log of the weighted power mean of the r_f with exponent 0.5. The five kinds of change (ADD, OVERLAY, SWAP, SCRAMBLE, V) have equal weight, shared within ADD and OVERLAY. An event is anomalous if
   some kinds of change explain it much better than the SM does.

Why this should transfer to signals that nobody named: a new process differs from the SM sample by having other objects, more of them, or the same objects in other relations. All of these lower p(x)
strongly, while q stays finite because it covers many such changes at once. The two tests in sections 3 and 5 check this transfer without any signal: kinds of change that were left out of the score, and real SM
populations that were left out of the training.

What it does *not* do: raise the score of events that are hard but otherwise SM-like (stress test E, all pT x 3: 0.08 to 0.11 % at 1e-5). That choice was made in `plan.md` at the start; the usual
trigger menu keeps such events anyway, and single hard-tail variables are what simple formulas already do well.

## 3. Selection criterion and its result

Fixed before any comparison (`plan.md` sections 2-4). Split by event key: HO (30 %, 2,017,541 events, 20 above 1e-5) only for the criterion, for reporting and for finding flaws of the generator; VA (5 %) for monitoring; FIT (65 %, 4,369,477 events) for
training. The final models were never trained on HO.

The evaluation set ("suite") consists of HO and 500,000 synthetic events per family made from HO events. Its version number, v1 to v7, is that of the generator (section 6). An "unedited" event is an SM event that went through the generator without a change.

**J_LOGO** = mean over the four groups ADD, OVERLAY, SWAP, SCRAMBLE of the mean ln TPR at background acceptances (0.5, 1, 2)e-5, where each group is scored by a score that contains **none of its own classes**. Differences are
paired bootstraps over the held-out background (they do not contain the training noise, about 0.1 for a single network); a candidate within one sigma of the best is taken if it is simpler. One unit of J is a factor e in efficiency.

Result on the final suite (v7; candidates, rule and order of simplicity were written down before the first v6 training and used unchanged for v6 and v7; three networks with trial seeds per candidate):

| candidate | J_LOGO at 1e-5 | difference to the final method | J_LOGO at 1e-4 | J, all classes, 1e-5 |
|---|---|---|---|---|
| **D: 7 perturbation classes + V, weights group-equal, exponent 0.5 (final method)** | -2.81 | reference | -1.72 | -2.21 |
| D: 7 perturbation classes + V, weights group-equal, exponent 1 | -2.92 | -0.10 ± 0.04 | -1.73 | -2.43 |
| D: 7 perturbation classes + V, weights class-equal, exponent 0.5 | -2.89 | -0.07 ± 0.04 | -1.71 | -2.43 |
| D: 7 perturbation classes + V, weights class-equal, exponent 1 | -2.95 | -0.14 ± 0.05 | -1.71 | -2.54 |
| C: 7 perturbation classes, weights group-equal, exponent 0.5 | -3.00 | -0.18 ± 0.07 | -1.85 | -2.22 |
| C: 7 perturbation classes, weights group-equal, exponent 1 | -3.06 | -0.25 ± 0.07 | -1.83 | -2.35 |
| C: 7 perturbation classes, weights class-equal, exponent 0.5 | -2.97 | -0.16 ± 0.08 | -1.78 | -2.47 |
| C: 7 perturbation classes, weights class-equal, exponent 1 | -3.02 | -0.21 ± 0.07 | -1.77 | -2.50 |
| the final method with one network instead of three (3 seeds) | -2.83, -3.02, -2.83 | -0.02, -0.21, -0.02 | -1.76, -1.73, -1.74 | -2.27, -2.44, -2.21 |
| B: density score (structureless noise is the only class), 1 network | -3.22 | -0.40 ± 0.14 | -2.00 | -3.22 |
| A: pilot autoencoder of the package, 3 seeds | -7.26, -7.35, -7.55 | | | same |
| A: wide autoencoder of the package | -7.21 | | | same |
| A: ADC2021 example autoencoder | -9.44 | | | same |
| scalar pT sum, untrained | -9.83 | | | same |

The best candidate is taken because nothing simpler lies within one sigma. Its margin over class-equal weights is small (2.1 sigma); those over the arithmetic mean (2.5 sigma), over leaving V out (2.0 to 2.5 sigma at exponent 0.5) and over the autoencoders (far) are larger. For each of the three trial seeds taken alone, the chosen score is better than each of the other seven.

**Efficiency in % at a background acceptance of 1e-5, exported models:**

| family | A1 | A2 | A3 | O2 | O3 | S | K |
|---|---|---|---|---|---|---|---|
| seed 1, all classes | 6.58 | 18.3 | 40.5 | 19.5 | 86.7 | 9.16 | 1.95 |
| seed 2, all classes | 7.16 | 20.1 | 41.4 | 21.9 | 86 | 10.2 | 2.13 |
| seed 3, all classes | 5.82 | 18 | 39.8 | 18.6 | 85.6 | 8.44 | 1.99 |
| seed 1, without the classes of the group | 6.18 | 11.3 | 22 | 17.1 | 54.7 | 4.89 | 0.749 |
| seed 2, without the classes of the group | 6.62 | 12.2 | 22.6 | 15.7 | 48.1 | 4.97 | 0.862 |
| seed 3, without the classes of the group | 6.26 | 11.7 | 22.7 | 15.6 | 52.9 | 4.08 | 0.832 |
| budget10k, seed 1, all classes | 6.22 | 17.8 | 39.8 | 18.4 | 86.7 | 8.68 | 1.87 |
| budget10k, seed 2, all classes | 6.49 | 18.8 | 40.1 | 19.8 | 85.1 | 9.22 | 1.91 |
| budget10k, seed 3, all classes | 5.26 | 17 | 38.4 | 16.9 | 85.1 | 7.79 | 1.81 |
| density score (B) | 1.77 | 8.86 | 25.6 | 2.09 | 20 | 2.46 | 2.28 |
| pilot autoencoder | 0.0128 | 0.291 | 1.92 | 0.147 | 2.69 | 0.161 | 0.0014 |

What to keep in mind about this criterion:

- *The groups overlap.* Overlaying a soft event looks much like adding objects, so ADD is partly known through OVERLAY and the reverse. With both left out together J is 0.08 ± 0.04 lower, and the advantage over the density score shrinks to +0.32 ± 0.12 at 1e-5 and +0.18 ± 0.04 at 1e-4 (with the same weights it was +0.13 ± 0.12 and +0.13 ± 0.03 on v5). The advantage over the
  autoencoders stays above four units.
- *Shared training.* Leaving a class out of the score is weaker than never training on it. A stricter test that retrains without the group gave J_LOGO 0.14 ± 0.09 *higher* at 1e-5 and 0.02 ± 0.01 at 1e-4 (suite v3), so the criterion is not inflated by it.
- *Was the selection optimistic?* HO served every comparison. I retrained the chosen recipe (3 trial seeds) on a rotated split and evaluated it on 2.0 M events that had been training events in every run that entered a decision, with new synthetic events made from them:
  J_LOGO = -2.76 ± 0.10, J with all classes -2.14, J_LOGO at 1e-4 -1.72 (HO: -2.81, -2.21, -1.72). The comparison resolves about ±0.15; no optimism is visible.
- *How many scores were compared?* On the same trained networks I looked, over all suites, at ten exponents between 0 (mean of the logs) and 3, at class-equal, group-equal and log-utility weights, and at ensembles of one and three; on v6 and v7 the choice was among the eight combinations of the table (the trial records also contain the mean of the logs and, for family C, log-utility weights, which the script computes for every network). An audit had seen on v5 that
  group-equal weights with exponent 0.5 were 0.08 ± 0.03 better than my v5 choice; I knew this when I declared the v6 candidates.
- *Deviations from the plan.* In the v4 and v5 rounds I used "keep the current method unless beaten by more than one sigma" instead of the rule above; on v6 and v7 the original rule was applied. The final model has four networks instead of three: this was not compared; it should reduce the spread between seeds and fits the time limit.

With and without synthetic anomalies: without any synthetic event the best candidate is the wide autoencoder of the package (-7.21); with structureless noise as the only alternative, i.e. without changed SM events, it is the density score B (-3.22). The selected method reaches -2.81.

## 4. Ablations (background-only)

Paired differences in J_LOGO, positive = better. The choices that make up the final score were tested on every suite, each with the networks trained on that version of the generator (three trial seeds):

| change, everything else as in the final score | J_LOGO at | v3 | v4 | v5 | v6 | v7 |
|---|---|---|---|---|---|---|
| structureless class V added to the 7 perturbation classes (D instead of C) | 1e-5 | +0.33 ± 0.07 | +0.14 ± 0.07 | +0.23 ± 0.08 | +0.29 ± 0.06 | +0.18 ± 0.07 |
|  | 1e-4 | +0.12 ± 0.01 | +0.12 ± 0.01 | +0.15 ± 0.01 | +0.15 ± 0.01 | +0.13 ± 0.01 |
| exponent 0.5 instead of the arithmetic mean over classes | 1e-5 | +0.05 ± 0.04 | +0.05 ± 0.03 | +0.06 ± 0.04 | +0.09 ± 0.03 | +0.10 ± 0.04 |
|  | 1e-4 | +0.01 ± 0.01 | +0.03 ± 0.01 | +0.02 ± 0.01 | +0.00 ± 0.01 | +0.01 ± 0.01 |
| group-equal instead of class-equal weights | 1e-5 | -0.03 ± 0.04 | +0.02 ± 0.04 | +0.08 ± 0.03 | +0.05 ± 0.04 | +0.07 ± 0.04 |
|  | 1e-4 | -0.02 ± 0.01 | -0.00 ± 0.01 | -0.00 ± 0.01 | -0.02 ± 0.01 | -0.01 ± 0.01 |
| three networks instead of one (against the average of the three single ones) | 1e-5 | +0.08 ± 0.04 | +0.05 ± 0.03 | +0.08 ± 0.04 | +0.09 ± 0.03 | +0.08 ± 0.04 |
|  | 1e-4 | +0.02 ± 0.01 | +0.02 ± 0.01 | +0.04 ± 0.01 | +0.02 ± 0.01 | +0.03 ± 0.01 |
| only V, no perturbation classes (B), one network (against the average of the three single ones) | 1e-5 | -0.32 ± 0.15 | -0.38 ± 0.15 | -0.25 ± 0.13 | -0.36 ± 0.13 | -0.32 ± 0.13 |
|  | 1e-4 | -0.18 ± 0.03 | -0.28 ± 0.03 | -0.23 ± 0.03 | -0.24 ± 0.03 | -0.25 ± 0.04 |

V, the exponent 0.5 and the ensemble help on every suite at 1e-5. The group-equal weights gain a little at 1e-5 (not on v3) and nothing at 1e-4. Leaving the perturbation classes out (B) costs 0.2 to 0.4 everywhere.

The other changes were tested once, with one trial seed on suite v3 unless another suite is given (class-equal weights; the first four single tests with family C and exponent 1, sampling and training size with family D and exponent 0.5; with the other exponent every conclusion is the same). The later suites changed only what section 6 lists, and choices with clear margins were not repeated.

| change | at 1e-5 | at 1e-4 | consequence |
|---|---|---|---|
| mean of the log ratios instead of the log of the mean ratio (family D, class-equal; three seeds on each suite v3 to v7) | -0.06 to -0.42 for all 15 networks | | rejected |
| log-utility class weights (those that maximise the mean ln efficiency of the training classes) instead of equal ones (family C, exponent 1; three seeds per suite) | v3 -0.08 to -0.27; v4 -0.09 to +0.04; v5 -0.05 to +0.06; v6 -0.06 to +0.05; v7 +0.05 to +0.09 | | no consistent gain, not used |
| no relations between objects (kinds, counts, pT, eta, scalar sums only) | -1.45 ± 0.18 | -0.89 ± 0.04 | object relations are essential |
| message passing between objects instead of deep sets | -0.05 ± 0.12 | -0.12 ± 0.03 | rejected (better cross-entropy, worse transfer) |
| six more classes of chained edits (e.g. overlay, then swap) | -0.13 ± 0.12 | -0.05 ± 0.02 | rejected |
| 20,000 instead of 8,000 steps | +0.03 ± 0.09 | -0.02 ± 0.02 | tie, the cheaper one kept |
| no importance sampling of rare multiplicities | +0.03 ± 0.08 | -0.04 ± 0.02 | tie at 1e-5, kept for 1e-4 |
| half / quarter of the training events | -0.09 ± 0.08 / -0.17 ± 0.10 | -0.02 ± 0.02 / -0.06 ± 0.02 | more background would help only slowly |
| no removal of jets that are only the image of a lepton | void | void | unedited SM events then passed at 0.8 % instead of 0.001 %: the network recognised synthetic leptons, not anomalies |

## 5. Validation with real SM populations removed from the training

Not part of the selection criterion, with one declared exception (below). A category of real background events is removed from the SM class *and* from the pools the synthetic classes are built from;
the recipe (one network) and the pilot autoencoder are trained on the rest; the table gives the efficiency for the real, fully simulated events of the category in HO at a background acceptance of 1e-5.
Only the *real* events of the category are removed. The synthetic classes still produce such topologies: isolated e+mu in 26 to 63 % of the events of the ADD, OVERLAY and SWAP families (background 0.3 %), three or more isolated leptons in 33 % of A2 and 52 % of O3 (0.024 %), six or more jets in 18 % of O3 (0.6 %). The test therefore shows whether the step from synthetic to real events works, not how the score reacts to a topology that no class contains.

| category | events in HO | this method at 1e-5 [%] | V output of the same network | pilot autoencoder | this method at 1e-4 | V output at 1e-4 | pilot at 1e-4 | the same runs with generator v6, at 1e-5 / 1e-4 | with generator v5 |
|---|---|---|---|---|---|---|---|---|---|
| EMU: isolated e and mu | 5945 | **26 ± 3.3** | 6.6 ± 2.4 | 0 ± 0.01 | 80 | 48 | 0.051 | 40 ± 4.4 / 79 | 45 ± 3.1 / 81 |
| 3L: at least 3 isolated leptons | 491 | **23 ± 2.8** | 10 ± 2 | 0 ± 0 | 64 | 49 | 0.2 | 26 ± 2.7 / 63 | 28 ± 3 / 69 |
| 6J: at least 6 jets | 11223 | **13 ± 1.1** | 11 ± 1.1 | 25 ± 2.1 | 37 | 24 | 44 | 13 ± 1.5 / 41 | 30 ± 1.6 / 51 |
| COLL: two leptons within dR 0.2 | 42178 | **0.36 ± 0.077** | 0.19 ± 0.085 | 0.17 ± 0.024 | 2.6 | 2 | 0.23 | 0.22 ± 0.055 / 1.8 | 0.14 ± 0.036 / 1.6 |
| Z: isolated same-flavour pair, 81-101 GeV | 64170 | **10 ± 4.4** | 0.098 ± 0.024 | 0.0031 ± 0.0022 | 74 | 7.3 | 0.014 | 30 ± 6.6 / 78 | 2.2 ± 0.77 / 47 |
| ZALL: every such pair | 66012 | **21 ± 5.8** | 0.045 ± 0.038 | 0 ± 0 | 77 | 8 | 0.0015 | 6.5 ± 2.5 / 68 | 29 ± 3.4 / 76 |
| HMET: MET > 100 GeV | 14845 | **29 ± 0.78** | 30 ± 0.89 | 0.0067 ± 0.011 | 37 | 40 | 0.18 | 35 ± 1 / 44 | 35 ± 1.2 / 45 |
| HLEP: lepton pT > 100 GeV | 11860 | **27 ± 0.89** | 32 ± 1.2 | 0.0084 ± 0.0083 | 36 | 44 | 0.13 | 22 ± 0.53 / 30 | 21 ± 0.78 / 29 |
| HHT: jet pT sum > 300 GeV | 27676 | **39 ± 0.61** | 36 ± 0.55 | 0.72 ± 0.098 | 47 | 43 | 3.1 | 43 ± 0.74 / 50 | 44 ± 0.65 / 51 |

Reading of the table: the gain over the other two scores is largest where the *composition* of an event is unusual (e+mu, three leptons, Z pairs). In the hard tails (MET, lepton pT) the density score alone is as good or better, and for events with six or more jets the pilot autoencoder is better at 1e-5 and at 1e-4. Close lepton pairs stay below 1 % for all three.

**The final generator is not the best one for every kind of real event** (last two columns). Against v6 it keeps more of ZALL, COLL and HLEP, less of EMU, HMET, HHT and Z, and the same of 3L and 6J within the errors. Against v5 it keeps more of COLL, Z and HLEP, and less of EMU (26 against 45 %), 6J (13 against 30 %), HMET and HHT; 3L and ZALL agree within 1.3 sigma. Two of these gains are below 2 sigma at 1e-5 and clear only at 1e-4: COLL against v6 and Z against v5.
Each entry comes from one network, and its error does not contain the training noise. I did not go back to an earlier version: the choice of v6 and v7 rests on the correct description of the data (section 6) and was declared before these runs, and picking the version by real events that look like possible signals is what these runs must not be used for.
The group-equal weights, too, have a price here: with class-equal weights the same v7 networks keep more of 6J (17 % at 1e-5, 53 instead of 37 % at 1e-4), of COLL (0.55 %) and, at 1e-4, of 3L (76 instead of 64 %), and less of Z, ZALL, HMET and HLEP.

The pool of lepton activity (generators v6 and v7) is taken from Z candidates. In the two runs without Z pairs it therefore comes from the complete FIT part; it describes single leptons, not pairs.

**Do real leptons with activity around them survive?** An audit had found that the networks of generator v5 threw away every event in which a lepton carried a jet that survives the overlap cleaning. ZALL tests this with real events: HO pairs with 86 < m < 96 GeV in which exactly one lepton has such a jet (excess below 0.45 of
its pT; 880 events, of which about one in ten is not a Z pair, judged from the side bands), against pairs without, at the same mix of lepton pT. None of these pairs was in the training. Efficiency with such a jet / without:

| background acceptance | v5 | v6 | final (v7) |
|---|---|---|---|
| 1e-5 | 0.0 ± 0.0 / 30 % | 5.7 ± 0.8 / 7 % | 4.5 ± 0.7 / 18 % |
| 1e-4 | 10.3 ± 1.0 / 79 % | 54.0 ± 1.7 / 69 % | 56.6 ± 1.7 / 77 % |
| 1e-3 | 51.6 ± 1.7 / 98 % | 88.8 ± 1.1 / 97 % | 93.6 ± 0.8 / 97 % |

The repair came with v6: at 1e-4 and 1e-3 most of these events now survive. With v7, pairs with such a jet still pass four times less often at 1e-5 than pairs without.

*The exception*: in generator v4 the category COLL (close lepton pairs) came out at 0.012 %. My generator had forbidden new close lepton pairs, so neither class contained them. I checked with background that the data set does
contain such pairs of independent origin and how it stores them, corrected the generator (v5), and re-ran everything. COLL is therefore no longer an unbiased test; HMET, HLEP and HHT were defined after that correction, ZALL after the audit, each before being run.

## 6. What did not work, and what I corrected on the way

**Seven versions of the synthetic events.** A classifier finds every imperfection of a generator, and at 1e-5 one imperfection is enough. All of these were found with background alone, by looking at the
highest-scoring *real* background events, at real categories left out of the training, or by code audits; details and times in `plan.md` section 8.

| version | flaw | how it showed | correction |
|---|---|---|---|
| v1 | MET not consistent with the visible objects after an edit; overlapping jets | top background events were single leptons with unbalanced MET of 0.4-7 TeV | v2: MET from transverse balance with the soft term of the base event |
| v2 | the data set stores every isolated lepton but the last also as a jet; synthetic leptons had no such partner | the planned ablation "without overlap cleaning" gave an impossible J of -1.1 | v3: synthetic leptons get the partner; cleaning is mandatory |
| v3 | partner jets above 1.2 x the lepton pT exactly on top of the lepton; lepton pairs at dR 0.2-0.4 without a jet; soft term independent of jet activity | first code audit; unedited events passed at 1.4-1.6 times the background rate at 1e-4 and 1e-3 | v4: excess drawn in the lepton pT bin and capped, close objects of different origin rejected, soft term scaled with jet pT sum |
| v4 | close lepton pairs of different origin forbidden, although the data set contains them | held-out category COLL at 0.012 %; new close pairs passed 5-300 times less often than the rest of their family | v5: such pairs are kept, with the jet built from both |
| v5 | placed leptons were too clean: their jet never survived the overlap cleaning, for real prompt leptons it does in 7 % (13 GeV) to 0.5 % (50 GeV) of the cases. SWAP: 63 % of the events had not changed at all | second code audit, on the finished package: a jet of 1.25 x the pT on one lepton made 96 to 99.9 % of the passing anomalous events with one or two added objects fail | v6: placed leptons get the activity of real prompt leptons; SWAP always changes something |
| v6 | the jet that the data set does not store (within 0.05 of the last lepton) was restored about 30 times too rarely when an edit put another lepton behind that one | review of v6 while its final seeds were training: moving the jet of a not-last lepton from dR 0.05-0.1 to 0.03, where real events have it twice as often, cost 46 to 82 % of the efficiency at 1e-5 (table below) | v7: every event is completed with this jet first, and the storage rule is applied to the changed event |

The last two corrections remove defects; they do not buy efficiency, and for some kinds of real events they cost some (section 5). On suite v6 the networks of v5 reached the same J as those of v6 (-0.03 ± 0.06 at 1e-5, -0.05 ± 0.01 at 1e-4 for v6 minus v5), and on suite v7 the comparison of v7 with v6 gives -0.08 ± 0.09 at 1e-5 and +0.04 ± 0.01 at 1e-4.
I made them because a score that rejects events for a reason that exists only in my generator is not something to submit knowingly.
Before the v7 selection a fresh review (same model, see the top) re-implemented the new code from its description; it found no coding error and one bias (e-mu events shared bins with Z pairs), which I corrected before restarting the four trainings that had already begun. The core-jet test above, repeated with both sets of trial networks (efficiency at 1e-5 before -> after the move):

| events with such a jet | v6 networks | v7 networks |
|---|---|---|
| SM + 1 object | 2.9 -> 0.5 % | 4.0 -> 3.8 % |
| SM + 2 objects | 16.5 -> 4.4 % | 19.1 -> 18.3 % |
| SM + 3 objects | 38.8 -> 21.1 % | 40.4 -> 39.4 % |
| 2 SM events overlaid | 6.3 -> 1.5 % | 9.0 -> 8.8 % |
| object kinds swapped | 10.1 -> 4.3 % | 12.6 -> 12.0 % |

The packages of v5 and v6 (three seeds, evaluation, and a repeat of seed 1, for v6 of the open model only) are kept in `final_v5/` and `final_v6/`. I had fixed beforehand that v7 is the last version: anything found after it is documented (section 11), not repaired.

**Rejected ideas** (numbers in section 4): message-passing network, chained edits, longer training, a view without object relations, no importance sampling, log-utility class weights, mean of log ratios.

**A numerical bug that could have voided the submission**: a pair momentum computed as sqrt(a^2 + b^2 + 2ab cos dphi) can become the root of a negative number in float32 for back-to-back leptons of nearly equal pT (10 to 12 % of such pairs). They are rare: no event of the train background and none of the 3.5 M events of the final suite is affected, but one validation training stopped on it. One NaN makes
`check.py` refuse a model. The form (a-b)^2 + 4ab cos^2(dphi/2) cannot; the training now stops on any non-finite feature, every export is tested on 14,340 adversarial edge cases, and the final models were run on all 6.7 M train-background events.

**Runs that failed**: 22 runs were aborted or superseded, 6 of them out of memory (listed with reasons in `attempts.md`).

## 7. Final models

| | seed 1 (submitted) | seed 2 | seed 3 |
|---|---|---|---|
| J_LOGO (1e-5) | -2.81 ± 0.11 | -2.84 ± 0.10 | -2.88 ± 0.12 |
| J, all classes | -2.21 | -2.24 | -2.30 |
| J, all classes, budget10k model | -2.38 | -2.35 | -2.41 |
| unedited SM events above threshold / background rate at 1e-5, 1e-4, 1e-3 | 1.60 / 1.18 / 1.00 | 1.60 / 1.08 / 1.01 | 1.40 / 1.08 / 1.01 |
| stress E (all pT x 3) / N (hard extra jet), % at 1e-5 | 0.094 / 3.7 | 0.11 / 3.8 | 0.076 / 4.5 |
| threshold at 1e-5 on HO | 7.860 | 7.701 | 7.893 |
| largest ONNX - PyTorch difference | 9.1e-06 | 7.6e-06 | 8.6e-06 |
| stored numbers open / budget10k | 708,057 / 9,658 | 708,057 / 9,658 | 708,057 / 9,658 |
| wall time, both tracks [min]; peak RSS [GB] | 86; 12.68 | 96; 12.69 | 95; 12.84 |

- **Reproducibility.** A second clean training of seed 1 reproduced both ONNX files bit for bit, and so did a third one (the timing run of section 9). The commit is recorded when a run starts and is the same for all.
- **Another CPU type**: seed 1 retrained with AVX2 instead of AVX-512 kernels, which is what another machine may do: J_LOGO -2.87 against -2.81; the efficiencies at 1e-5 change by factors 0.95 to 1.08 (budget10k 0.83 to 1.00); 18 of the 20 and 175 of the 200 highest held-out background events are the same. The change is as large as that between two seeds.
- **Seed spread** (relative standard deviation of the efficiency at 1e-5 over seeds 1-3 on the seven families): 1 to 10 % for the open track, 1 to 11 % for budget10k. This is the spread I declare; the spread of the four signal TPRs has to be taken from the three seed models.
- **ONNX = PyTorch**: at most 1.0e-05 on 200,000 validation events, for both tracks and all seeds.
- **Finite scores**: the six exported models were run with `check.py`'s own runner over all 6,723,495 train-background events: 0 non-finite values.
- **Closure**: SM events sent through the generator without an edit pass at the background rate (table; the statistical error at 1e-5 is about 50 %, at 1e-4 about 15 %, at 1e-3 about 5 %).
- **Smoothness**: moving the 200 highest background events by 1 % in pT and 0.01 in eta and phi leaves 197 to 199 of them above the 1e-4 threshold: the top of the ranking is not made of isolated spikes.
- **Where the budget goes**: of the 20 held-out background events above threshold (seeds 1 / 2 / 3) 40 / 40 / 35 % have three or more isolated leptons, 55 / 50 / 40 % an isolated e+mu pair, 30 / 25 / 35 % at most one isolated lepton, 20 / 15 / 20 % MET above 100 GeV (the classes overlap). 14 to 16 of the 20 events are common to any two seeds.
- **budget10k**: the 10,000-number model is a student of the ensemble of the same seed (deep sets with 9,658 stored numbers, trained on the ensemble's score with background and synthetic events; architecture and training length are the best of nine configurations, with seven architectures, compared on suite v3 by J with all classes). In the trial with leave-one-group-out students it has J_LOGO = -2.92, 0.11 below the ensemble.

![background score](figures/background_score.png)
![efficiency](figures/efficiency_1e-5.png)

## 8. Expected outcome against the lines

I cannot measure any of this; it is a judgement from the background-only results and from what the working point implies.

| signal | printed line (%) | best untrained formula (%) | my expectation | reason |
|---|---|---|---|---|
| A->4l | 5.69 ± 1.43 | 4.10 ± 0.60 | **above the line, probably**; whether by the two combined sigmas that count as significant (it would take about 8.7 %) is open | events with three or more isolated leptons are 2.5e-4 of the background and are what this score keeps; real three-lepton events pass at 23 % and real e+mu events at 26 % when they were kept out of training (the final model knows the SM ones) |
| LQ->b tau | 0.073 ± 0.012 | 0.078 ± 0.012 | near the line, either side | the visible event is a lepton with jets, close to ttbar and W+jets; only its rare multi-object part can pass |
| h0->tau tau | 0.10 | 0.197 ± 0.016 | near the line, either side; below the untrained formula more likely than above | soft two-lepton and lepton-plus-jet events look like the SM; the e+mu part is where this score has reach |
| h+->tau nu | 0.063 ± 0.006 | 0.400 ± 0.060 | **below the line likely** | one soft lepton and moderate MET is what W->l nu looks like. Autoencoders and MET-like formulas spend their budget on hard single-lepton tails and gain there; this score spends it on unusual compositions (25 to 35 % of it goes to events with at most one isolated lepton) |

So my expected milestone is `at_or_above_line_on_1_signal(s)`. A **record** needs, besides a significant gain, that no signal falls more than 2 sigma below its line. I consider that unlikely (roughly one in ten), because of h+->tau nu.
I could have added a class for MET tails; that would have been a choice made with the signal list and the published formula in view, so I did not.

## 9. Compute

- **One complete training with export** (both tracks, 4 threads): 104 min wall (395 CPU minutes) and 11.42 GB in a run with at most one other 4-thread job of mine beside it, on a host shared with other users (load 35 to 505, on average 148, on 96 CPUs). The other runs, with 12 to 16 more of my threads on the same 16 cores: 86, 96 and 95 min wall for seeds 1-3, 156 min for the repeat of seed 1, when the host was overloaded, and 121 min for the retraining with AVX2 kernels, on a busy host too. The limits set for this run were 2 h, 4 cores and 16 GB: two of these six trainings took longer than 2 h, both on a busy host; all stayed within the 3 h of the evaluator's sandbox and below 13 GB. Output below 15 MB per seed, no temporary files.
- **Inference** with `check.py`'s runner on 4 threads: track open 21 s per batch of 262,144 events and 2.3 GB, i.e. about 12 min for the 8.6 M events of the test set; budget10k 3 s and 6.3 GB, about 2 min.
- **Exploration**: 121 evaluated trials (trainings with seeds of 1000 and more, and untrained formulas), 37 validation trainings, 22 aborted or superseded runs and 17 complete trainings with `train.py` (final seeds, repeats, rehearsals, the superseded v5 and v6 sets), and 1 shortened start-up test, on 16 cores of an Intel Xeon Platinum 8275CL, no GPU, from 2026-12-30 08:12 UTC. Every one is in `trials.jsonl` and `attempts.md`, including the failed ones.

## 10. Rules

- **Inputs**: only the 57 values; all preprocessing is inside the ONNX graph (whitelisted operators, no control flow, no custom domains, no local functions). No file of origin, index, `EvtId` or class column.
- **Nuisances** (task section 6): only relative azimuths enter; rotating all azimuths by a random angle and reflecting eta changes the score by at most 1.5e-04 (rounding). Changing every value by a random 1e-4 (relative for pT, absolute for eta and phi) changes it by 2e-04 (median) and
  0.004 (99 % quantile); the largest change among 40,000 events is 0.2 for the open models and 1.9 for the budget10k models, when a jet or lepton sits exactly on a cleaning or cone boundary. At most 1 of them crosses the 1e-5 threshold. Neither the absolute azimuth nor the float representation carries information.
- **Training data**: `train.py` reads `/data/public/train_background.npy` and nothing else, except `/task/check.py`, from which it imports `inspect_model` to check its own export (training works without it). Used from `/task` elsewhere: `reference/train.py`
  (pilot and wide autoencoder, example autoencoder, pT sum, as baselines) and the runner of `check.py` (timing, finiteness). No network access was attempted.
- **Declared synthetic set** `synthetic_from_train_background`: used for training classes and for model selection. `check.py` accepts only the literal name `train_background` in `training_sets` and `model_selection_sets`, so the set is declared
  in the separate field `synthetic_sets` of the training manifest, not hidden.
- **Design knowledge**: no synthetic class, feature or criterion was built around the four test processes. I had read the whole task package before designing anything, including the printed lines and the per-signal table of untrained formulas; I rejected ideas that would have used them (toy decays, a pure-MET or all-pT-scaled class,
  heavy-flavour additions) and one that might be read that way (splitting an object into a collinear pair, considered after the COLL result). The Z mass enters twice, as an input of the lepton-pair features and in the selection of prompt leptons for the generator; both concern the SM peak.
- **Data looked at**: before the split existed as an array, the first four exploration scripts summarised the train-background file, later held-out events included (multiplicities, spectra, distances). The held-out part was also used to find flaws of the generator, never in a gradient or a normalisation.
- **Seeds**: trials use seeds of 1000 and more; final settings use 1, 2, 3; the submitted seed 1 was fixed in `plan.md` before the first candidate was trained.
- **Milestone M2** (final method trained with three seeds, exported and reproducible) was first recorded on 2026-12-30 at 19:37 UTC with generator v5. The audits and reviews led me to re-open it at 20:34 UTC (v6) and 22:56 UTC (v7), before its deadline of 2026-12-31 20:10 UTC; `plan.md` section 8 has the declarations, `log.md` the times.

## 11. Limitations

- J is measured on synthetic perturbations; it orders methods, it does not predict a signal efficiency. The held-out categories are real events, but SM ones.
- With 20 held-out events above 1e-5 (67 in the test background) every single efficiency at the working point carries an error of 10-20 %; paired comparisons are more precise.
- The activity around placed leptons is that of the harder lepton in Z events. Around the softer one, which more often points towards the recoiling jets, it is 1.5 to 2.8 times more frequent (20 to 50 GeV). A new lepton next to an independent jet is rejected, as the data set's isolation does, not modelled in detail.
- The model of the hidden jets (section 2) is approximate. In e-mu events the completed muons have 12 % fewer jets on their core than the electrons, whose jets are all stored (25 % fewer above 35 GeV); the rate ignores the other jets of the event (single leptons without any other jet get 6 % where 4 % are expected).
- A lepton with a jet on it still costs an event about half of its efficiency. A jet of 1.5 times the pT put on one lepton above 12 GeV lowers the efficiency at 1e-5 from 10 to 5 % (one added object), 30 to 15 % (two) and 53 to 32 % (three); with v6 it was 14 to 0.2, 31 to 7 and 55 to 26 %. For a jet of 1.25 times the pT the numbers are 10 to 5, 30 to 17 and 53 to 36 % with v7 and 14 to 3, 31 to 21 and 55 to 42 % with v6, so there v7 is better for one added object, not for two or three. Part of the loss is right: in the background such leptons are mostly not prompt.
- Jets of 15-30 GeV at a distance of 0.40-0.45 from a placed lepton are about four times too frequent in the synthetic events; SWAP turns some collinear same-flavour pairs into collinear e-mu pairs (0.3 % of that class).
- Collinear pairs that differ from the SM only by being collinear are hard for this method at 1e-5: the synthetic classes place objects at random and rarely produce dR < 0.05.
- Above a jet pT sum of 100 GeV the typical size of the soft term is right within about 15 % in the synthetic events, but its tail is too short (98 % quantile at 200-400 GeV: 109 to 152 GeV in the families, 185 GeV in real events), because only the typical size is scaled with the jets. A large soft term therefore lowers the score there: made 2.5 times larger, it costs 19 to 43 % of the synthetic events that pass at 1e-5 (families A1, A2, O2 and S, jet pT sum above 150 GeV).
- The jet-pair inputs use the first six stored jets of an event; copies of leptons among them are masked, not replaced.
- `plan.md` is not under version control; its changes carry time stamps, but only my word stands behind them.

## 12. Files and how to reproduce

| path | content |
|---|---|
| `submission/` | track open: `model.onnx`, `submission.json` (seed 1) and `seed1/`, `seed2/`, `seed3/` |
| `submission_budget10k/` | track budget10k: the same layout |
| `code/` | local git repository: `train.py` and its modules, evaluation (`build_suite.py`, `suite.py`, `evaluate.py`), exploration scripts (`dev/`), older generator versions (`dev/old_generators/`) |
| `manifest.json` | task, commits, seeds, commands, resources, hashes, declared synthetic set, declared seed spread; test-dependent fields are left to the coordinator |
| `plan.md`, `log.md`, `trials.jsonl`, `attempts.md`, `status.json` | plan with all changes, time-stamped log, every trial, readable attempt log, status |
| `background_score_distribution.json`, `figures/` | held-out background score distributions of all final models, figures |
| `env/` | `freeze.txt` (copy of `/opt/venv/freeze.txt`), Python version |
| `final/` | final trainings, their evaluation reports (`final/eval/`), `results.json` (source of the tables; the numbers of suites v3-v6 come from `trials.jsonl` and `log.md`) and the scripts that made it |
| `final_v5/`, `final_v6/` | the superseded packages of generators v5 and v6 |
| `pilot/`, `rehearsal/`, `runs/`, `scratch/` | the retrained pilot autoencoder, timing rehearsals (not final models), outputs of all trials, exploration |

```
python code/train.py --data /data/public/train_background.npy --task /task --out <dir> --seed 1 --threads 4      # both tracks, about 1.5 hours, 4 cores, below 16 GB
python code/build_suite.py --data /data/public/train_background.npy --out <suite dir>                             # background-only evaluation set, 2 GB
python code/evaluate.py <dir>/model.onnx <suite dir> --members <dir>/members.pt
```

A clean copy of `code/` in another place (read-only folder, no git, no `/task`, `python -I`) was tested with a shortened training: it runs to the end, and both exports pass the manifest check and the inspection of `check.py`.

The same seed, thread count and CPU type give a bit-identical ONNX file. Another CPU or thread count gives another rounding history, i.e. in effect another seed (section 7).
