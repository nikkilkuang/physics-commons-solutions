# belle2-flavour-tagging v1.3 (PC-90883): flavour of the other B meson with a physics-steered transformer

This is a solution of problem PC-90883 of Physics Commons. The work was done by an AI agent (Claude), alone; "I" in this text means the agent.

**Summary.** A transformer that is told the physics of every pair and every triple of particles tags the flavour with ε = 0.48694 on the validation file (mean of 6 seeds; scatter 0.00025). The public TFlaT, trained here with 7 seeds as the matched reference, reaches 0.43183. The gain is +12.76%. Every seed is one network, trained with fewer events than each reference network; there is no teacher and no averaging. The validation file also served to choose the settings, and the test file was never available here. The final word is therefore with the evaluation of the test file and the retraining with new seeds by the coordinator.

| Validation file | ε, seed by seed | mean | scatter (standard deviation) |
|---|---|---|---|
| **This method** | 0.48695 (seed 1), 0.48686 (seed 2), 0.48669 (seed 3), 0.48725 (seed 1301), 0.48665 (seed 1302), 0.48721 (seed 1303) | **0.48694** | 0.00025 |
| Matched reference: public TFlaT, trained here with seeds 1, 2, 3, 4, 5, 6, 7 | 0.43311, 0.43055, 0.43213, 0.43122, 0.43282, 0.43179, 0.43115 | 0.43183 | 0.00093 |
| Published validation values of TFlaT, seeds 1, 2, 3 | 0.43218, 0.43173, 0.43178 | 0.43190 | 0.00025 |

The scatter is the standard deviation between networks trained with different seeds. The finite number of events adds an error of 0.0007 to each ε; it is largely common to both methods, which are compared on the same events.

**Words used in this text.** ε is the score of the task, the effective tagging efficiency: 0 means that nothing is known about the flavour, 1 that it is certain in every event. TFlaT is the public transformer tagger that the task takes as its reference; the *matched reference* is this program with its own public settings, trained here. The output qr of an event goes from −1 (surely B̄⁰) to +1 (surely B⁰). C is the calibration error of section 7 of the task (0 is perfect). k is one number per network with which the output is rescaled (section 1). A *pass* or *epoch* is one run over all training events. *Lepton-like* and *kaon-like* are two of the task's classes of events: lepton-like events have a track with an electron or muon identification above 0.9 (about half of all events), kaon-like events have no such track, but one with a kaon identification above 0.9. The *coordinator* is the person who evaluates the test file after me.

**Gain over the matched reference: +12.76% (one-sided 95% lower bound +12.53%).** L3 asks for a gain of at least 10% at one-sided 95%, with all conditions of section 9 of the task; on the validation file this is fulfilled (d = 0.0119 against the required 0.0010; conditions: all passed). The gain over the median of my TFlaT seeds (0.43179) is +12.8%, the gain over the mean of the published ones +12.7%.
The official test is the one on the test file and with the evaluator's own retraining. In the terms of the task, a gain of +12.76% is worth as much as 13% more collision data, or a statistical error of a CP asymmetry that is 5.8% smaller.

![Every seed of both methods on the validation file, with the thresholds of L3 and L4](figures/seeds.png)

All results are on the public FlavorClass simulated dataset. This is not a result of the Belle II collaboration and not a measurement.

Expected level: **L3. The gain on the validation file is well above the threshold, and the seeds scatter little**. L4 (+30%, ε of about 0.56) looks out of reach for this method (section 6).

Contents: [1 Method](#1-the-method) · [2 How to run it](#2-how-to-run-it) · [3 Results](#3-results-on-the-validation-file) · [4 Ablation](#4-ablation-where-the-gain-comes-from) · [5 What did not work](#5-what-did-not-work) ·
[6 Why not L4](#6-why-30-l4-looks-out-of-reach) · [7 Rules](#7-the-rules-as-i-applied-them) · [8 Compute and files](#8-compute-and-files) · [9 Left to the coordinator](#9-left-to-the-coordinator) · [Appendix: inputs](#appendix-what-the-network-sees)

## 1. The method

One network per seed, trained on the public training file only. Like TFlaT it is a transformer over the particles of one event. Unlike TFlaT it is told the physics of every *pair* and every *triple* of
particles. And when all charges are flipped, its output changes its sign and nothing else.

**From the file to the answer:** 395 columns → tokens (the event, tracks, clusters, π⁰ and K_S candidates; 192 numbers each) and a state for every pair of tokens (96 numbers) → six times: attention between the tokens, steered by the pair states, and between these layers an update of the pair states over a third token →
a weight for every track → logit z = Σ charge × weight, over the tracks → qr = tanh(k·z/2). There are 8 attention heads and 4,134,343 trainable parameters.

**The parts** (what each of them brings: section 4):

1. **Vertex information in absolute form.** The file gives dx, dy, dz of each track only relative to the leading track. The point of closest approach **r**ᵢ of a track satisfies **r**ᵢ · **t**ᵢ = 0
   (**t**ᵢ: transverse direction), so the absolute position of the leading track follows from any second track with another direction. This gives the transverse impact parameters of all tracks (in 2.3% of the events, mostly those with one track, there is no such second track; a flag tells the network). Their resolution is 15 µm ⊕ 21 µm · 1/(pβ sin^1.5 θ) with
   pixel hits. From them follow the vertices of pairs of tracks, their distance to the beam spot, and the flight from a robust vertex of the event. It is a rearrangement of the 395 allowed inputs; nothing is added.
2. **Pair states.** For every pair of tokens: invariant masses under seven mass hypotheses, resolved in 4 MeV steps near known resonances, angles, momenta, the product of the two charges and the two-track vertex. A wide
   gated layer turns them into a state of 96 numbers. The states steer the attention, travel with the messages, and are updated from layer to layer with products over a third particle (triangle updates), so that the network can put decays such as D → Kππ together.
3. **Three-body masses** (Kππ, πππ, KKπ, pKπ, and the D*–D mass difference) as a gated input to the pair states.
4. **Candidates as tokens:** up to six π⁰ → γγ and three K_S → π⁺π⁻ per event, with their momenta rescaled to the known mass.
5. **Exact charge symmetry.** The network sees charges only as products of two charges and as the size of the total charge, which do not change when all charges are flipped, and its output is Σ qᵢ·wᵢ over the tracks. So qr(event) = −qr(event with the ten charge columns flipped) holds exactly, and every training event teaches both flavours. For ε this is no better than training with charge-flipped copies of the events (section 4); its merit is that B⁰ and B̄⁰ are treated exactly alike.
6. **A second task on the same events ("hidden tracks").** In half of the training events the identification or the charge of some tracks is hidden, and the network must predict it from the rest of the event. This needs the decay structure.
   It runs along in the same training pass: no second network, no pre-training, no extra events. A hidden identification cannot be read off the other inputs. Hidden charges can partly be worked out, because the size of the total charge stays visible and a K_S candidate shows that its two tracks have opposite charges. This concerns only the additional task, not the flavour; a trial in which the total charge was removed from the events with hidden charges gave the same ε (0.4702 against 0.4702).
7. **Training recipe:** Muon (an optimiser, not the particle), constant learning rate for 60 passes over the training file, then a cosine decay over 4 passes. In the trials a cosine decay over 24 passes was no better than one over 8 (0.4658 against 0.4655 for a smaller network), while a long constant phase with a short decay kept improving (0.4683, 0.4718, 0.4724 after 11, 27 and 35 passes; for the full method with smaller pair states 0.4836 after 27 and 0.4847 after 43 passes).

Known ideas used here: a transformer whose attention is steered by features of the pairs of particles (Particle Transformer, arXiv:2202.08772), updates of pair states over a third member (AlphaFold 2, Nature 596, 583 (2021)) and the optimiser Muon (K. Jordan and others, 2024). The references are from memory; there was no network access to look them up.

No teacher, no average of networks or of weights, and no epoch chosen with the validation file: the weights are those after the last step. The only number fitted on the validation file is the scale k of the logit for each network, qr = tanh(k·z/2).

**Constants in the code.** They are textbook values, or were measured on the input columns of the public training file (without its labels), or were set by hand after looking at that file. `derivation/constants.py` repeats the measurements in half a minute.

| Constant | Value | Origin |
|---|---|---|
| Particle masses; masses of known resonances around which pairs and triples are resolved finely (η, ρ, K*, K*(1430), φ, Λ, D, D*, D_s, Λ_c, J/ψ, ψ(2S)) | lists in `code/data.py` and `code/model.py` | PDG |
| Boost of the CMS along z; energy of a B in the CMS | 0.2730; 5.29 GeV | nominal beams of SuperKEKB: 7.007 and 4.0 GeV, crossing angle 83 mrad |
| Boost along x and y, tilt of the axes | 0.0411, 0.0001; 0.00575 | fit to `ptTracksRoe` in events with two tracks: 0.0411, 0.0001; 0.0058 |
| Beam spot across the beam | (19, −8) µm | crossing points of pairs of tracks: (19.1 ± 0.5, −7.5 ± 0.4) µm |
| Resolution of the impact parameter | 15 µm ⊕ 21 µm · s with pixel hits, 15 ⊕ 75 without; s = 1/(pβ sin^1.5 θ) | core width of the distance to the beam spot. The 15 µm were set by hand: the fit gives 33 µm for tracks with pixel hits, but this contains the flight of the B and D mesons, which is signal here. The numbers only scale the inputs |
| Event vertex: spread around the beam spot; loss of weight for distant tracks | 35 µm; beyond about 3 resolutions | chosen by hand |
| Choice of the π⁰ and K_S candidates | π⁰: 0.115–0.150 GeV, at most the six with the largest momentum. K_S: two tracks of opposite charge, 10 MeV around the K_S mass, vertex more than 0.5 mm from the beam spot, cosine of the pointing angle above 0.5, tracks closer than 1 cm to each other, at most the three closest to the K_S mass | chosen by hand from the mass spectra |

The beam spot and the resolution are those of this simulation. For collision data they would have to be measured for each period of data taking, as the experiment does anyway. No outside events, weights or model outputs are used.

## 2. How to run it

Run all commands inside the folder `submission/`. The folder `code/` of the working directory, next to it, holds programs of the trials with the same names; they are not the method and must not be used for training or prediction.

```bash
# environment: Python 3.11.18 with the packages of environment_lock.txt (this is the /opt/venv of the container; to build it elsewhere: pip install -r environment_lock.txt --extra-index-url https://download.pytorch.org/whl/cu126 , not tried here, there is no network),
# one NVIDIA GPU with 40 GB (the training uses up to 27 GB), about 30 GB of host memory (reading the training file takes 19 GB) and 8 cores for the reading; the training itself uses one core.
# The training also needs a C compiler (gcc), with which torch.compile builds a small helper library, and a home folder and /tmp that can be written.
# predictions for any parquet file with the 395 input columns (label and index columns are not read)
python predict.py --data <file.parquet> --seed <k> --out predictions_seed<k>.parquet          # a GPU is used if there is one (1,000,000 events: a few minutes); --device cpu works too (about 25 minutes with 10 threads)
python reference/predict_reference.py --data <file.parquet> --seed <k> --out reference_seed<k>.parquet
# everything the coordinator needs for the test file in one go: predictions, hashes, check
./run_on_test.sh <TFlaT_test_samples.parquet> <task package>
# training of one seed (any whole number from 1 to 2147483647) from the two public files; no network connection; continues after an interruption
python code/fit_seed.py --train TFlaT_training_samples.parquet --val TFlaT_validation_samples.parquet --seed <k> --out networks/seed<k>
# the same without the 160 identification columns
python code/fit_seed.py ... --no-id
# training of the matched reference with one of its seeds again, with the unchanged runner of the task package (it needs all three public files, and downloads the public TFlaT code if it is not there)
python <task package>/reference/run_tflat.py --data <folder with the three files> --work <folder> --out <folder> --prefix reference --seeds <k> --budget 636579840
# artefact checks of a trained network
python code/tests.py --data TFlaT_validation_samples.parquet --network networks/seed<k>/net.pt
```

A list of all files and network addresses that the two programs touch was recorded in small runs from a bare copy of the code in an almost empty environment. The training reads its code, `config.json` and the two data files, and writes the output folder and compiler caches;
the prediction reads its code, the network of the seed and the given file. Neither contacts a network address.

The last step of a training, which fits the scale k, starts at k = 1 and fails for a network that is far too sure of itself (k below about 0.4). This happened once, in the learning curve, to a network that had memorised a sixteenth of the training events. The final networks are far from it (k between 0.833 and 0.843).

**For the rerun check of the task:**

- A repeated prediction on a GPU gives exactly the same numbers. A CPU agrees with it within the limits of the task: among all 1,000,001 validation events the largest change of qr is 0.005, the rms 0.00001 (limits 0.02 and 0.001; network of seed 1). The choice of the π⁰ and K_S candidates is the only sharp decision that is made on the GPU. `predict.py` makes it with 64-bit numbers, so that every computer finds the same candidates. With the 32-bit numbers of the training, a CPU and a GPU chose different ones in 6 of 7,000,001 events, and one of these changed by 0.03, more than the task allows.
- TFlaT repeats itself less exactly, also on a GPU of the same type: rms up to 0.0003, largest change 0.011 (all validation events, all seven seeds; `reference/predict_reference.py` against the predictions written at the end of the training). This is within the limits.
- Keep the input columns in 64 bits, as in the public files. The network uses the logarithm of identification probabilities very close to 1, and 32-bit numbers cannot hold these: qr then changes by 0.03 (rms), in single events completely, and ε falls by about 0.001 (204,800 validation events, seed 1). `predict.py` prints a warning.
- An event with infinite or absurdly large inputs gets qr = 0 and a warning. The training and the validation file contain no such event.

## 3. Results on the validation file

Every finished network with the final settings is listed. Two runs with these settings that were stopped early (seeds 1301 and 1303, repeated from the beginning) are described in section 7.

Two remarks for a fair reading. The settings of the method were chosen on this file, with 73 trial trainings (57 finished, 16 stopped early; three of them ended after the freeze and played no part in the choice). TFlaT has the settings of its authors; only its best epoch is chosen on this file. This can make the result of my method on this file look better than it is. I expect less than 0.001: equal networks with different seeds scatter by 0.00025 on this file, so the best of 70 equal ones would be only about 0.0006 too good, while the method is ahead by about 0.05. The test file decides.
And the output of the method is rescaled with one number per network, k ≈ 0.84, fitted on this file, as the task recommends (its section 9); TFlaT is used as published (the same rescaling would change its ε by +0.0001). Without the rescaling ε is 0.48654, but the calibration error C is then 0.0353, against 0.0205 for TFlaT, and the condition of section 9 on C would fail. So the rescaling is needed for L3.

| Network | ε | log loss | AUC | C | ε lepton-like / kaon-like / other | ε 1-3 / 4-6 / 7+ tracks | training events | hours |
|---|---|---|---|---|---|---|---|---|
| submission seed 1 | 0.48695 | 0.38557 | 0.90164 | 0.0040 | 0.590 / 0.513 / 0.277 | 0.476 / 0.512 / 0.430 | 626.8 M | 10.3 |
| submission seed 2 | 0.48686 | 0.38568 | 0.90161 | 0.0048 | 0.590 / 0.512 / 0.277 | 0.477 / 0.511 / 0.429 | 626.8 M | 10.3 |
| submission seed 3 | 0.48669 | 0.38565 | 0.90158 | 0.0039 | 0.590 / 0.512 / 0.277 | 0.475 / 0.512 / 0.429 | 626.8 M | 10.3 |
| submission seed 1301 | 0.48725 | 0.38540 | 0.90175 | 0.0045 | 0.590 / 0.513 / 0.278 | 0.477 / 0.512 / 0.431 | 626.8 M | 10.3 |
| submission seed 1302 | 0.48665 | 0.38586 | 0.90153 | 0.0046 | 0.590 / 0.512 / 0.276 | 0.476 / 0.511 / 0.430 | 636.6 M | 10.4 |
| submission seed 1303 | 0.48721 | 0.38536 | 0.90180 | 0.0048 | 0.590 / 0.513 / 0.277 | 0.476 / 0.512 / 0.431 | 626.8 M | 10.3 |
| without the 160 identification columns, seed 1 | 0.34895 | 0.47778 | 0.83976 | 0.0048 | 0.459 / 0.282 / 0.209 | 0.392 / 0.372 / 0.227 | 626.8 M | 10.3 |
| reference seed 1 | 0.43311 | 0.42472 | 0.87996 | 0.0215 | 0.537 / 0.461 / 0.221 | 0.432 / 0.456 / 0.369 | 773.8 M | 11.8 |
| reference seed 2 | 0.43055 | 0.42698 | 0.87886 | 0.0253 | 0.534 / 0.459 / 0.218 | 0.430 / 0.453 / 0.366 | 734.6 M | 19.9 |
| reference seed 3 | 0.43213 | 0.42571 | 0.87959 | 0.0229 | 0.536 / 0.460 / 0.219 | 0.432 / 0.454 / 0.368 | 852.2 M | 21.6 |
| reference seed 4 | 0.43122 | 0.42616 | 0.87907 | 0.0188 | 0.535 / 0.460 / 0.219 | 0.431 / 0.454 / 0.367 | 881.6 M | 22.8 |
| reference seed 5 | 0.43282 | 0.42517 | 0.87981 | 0.0170 | 0.537 / 0.460 / 0.221 | 0.433 / 0.455 / 0.369 | 813.0 M | 21.9 |
| reference seed 6 | 0.43179 | 0.42556 | 0.87942 | 0.0170 | 0.536 / 0.459 / 0.219 | 0.431 / 0.454 / 0.370 | 705.2 M | 18.9 |
| reference seed 7 | 0.43115 | 0.42643 | 0.87903 | 0.0207 | 0.535 / 0.459 / 0.218 | 0.431 / 0.453 / 0.367 | 891.4 M | 21.9 |

Mean ε of the submission: 0.48694, standard deviation between the 6 seeds 0.00025 (0.05%).

Mean ε of the reference: 0.43183, standard deviation between the 7 seeds 0.00093 (0.22%).

Gain: +12.76%.

**Trainings of the matched reference.** Each was ended by the early stopping of the public code (20 epochs without a better validation loss), and the weights with the best validation loss are used. Losses of every epoch: `reference/networks/seed<k>/curves.csv`.
Seed 1 ran alone on a GPU. The others ran two at a time, and each of them therefore took much longer.

| Seed of the matched reference | epochs | training events | best epoch (step) | validation loss there | ε | hours |
|---|---|---|---|---|---|---|
| 1 | 79 | 773.8 M | 59 (1,128,729) | 0.42469 | 0.43311 | 11.8 |
| 2 | 75 | 734.6 M | 55 (1,052,205) | 0.42700 | 0.43055 | 19.9 |
| 3 | 87 | 852.2 M | 67 (1,281,777) | 0.42573 | 0.43213 | 21.6 |
| 4 | 90 | 881.6 M | 70 (1,339,170) | 0.42612 | 0.43122 | 22.8 |
| 5 | 83 | 813.0 M | 63 (1,205,253) | 0.42518 | 0.43282 | 21.9 |
| 6 | 72 | 705.2 M | 52 (994,812) | 0.42556 | 0.43179 | 18.9 |
| 7 | 91 | 891.4 M | 71 (1,358,301) | 0.42645 | 0.43115 | 21.9 |

Statistical test and conditions of section 9, computed with the functions of the pinned `check.py` on the validation file. The matched reference also stands in for the standard reference, whose published predictions are for the test events; so the check of the one against the other says nothing here.

Gain G = +12.76%, one-sided 95% lower bound +12.53%. L3 test: d = 0.01193, t·σ = 0.00100: passed.

A minus sign is better for log loss, C, abs(Δw) and abs(μ), a plus sign for AUC and ε. A condition fails if a quantity gets worse by more than the tolerance, and this is significant, or by more than the hard limit in any case.

| Quantity | change against the reference | tolerance | hard limit | |
|---|---|---|---|---|
| log loss | −0.0402 | 0.0000 | 0.0043 | ok |
| AUC | +0.0223 | 0.0010 | 0.0020 | ok |
| calibration error C | −0.0160 | 0.0000 | 0.0100 | ok |
| abs(Δw), bin 1 | −0.0130 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 2 | −0.0280 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 3 | −0.0232 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 4 | −0.0155 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 5 | −0.0166 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 6 | −0.0075 | 0.0100 | 0.0200 | ok |
| abs(Δw), bin 7 | −0.0020 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 1 | −0.0087 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 2 | −0.0042 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 3 | −0.0097 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 4 | −0.0074 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 5 | −0.0117 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 6 | −0.0144 | 0.0100 | 0.0200 | ok |
| abs(μ), bin 7 | −0.0069 | 0.0100 | 0.0200 | ok |
| ε, lepton-like | +0.0545 | 0.0054 | 0.0107 | ok |
| ε, kaon-like | +0.0530 | 0.0046 | 0.0092 | ok |
| ε, other | +0.0580 | 0.0022 | 0.0044 | ok |
| ε, 1-3 tracks | +0.0449 | 0.0043 | 0.0086 | ok |
| ε, 4-6 tracks | +0.0573 | 0.0045 | 0.0091 | ok |
| ε, 7+ tracks | +0.0620 | 0.0037 | 0.0074 | ok |

Δw is the fraction of wrong tags for true B⁰ minus that for true B̄⁰, and μ the asymmetry between B⁰ and B̄⁰ in the share of events that fall into the bin. The seven bins of abs(qr) have the inner edges 0.1, 0.25, 0.45, 0.6, 0.725 and 0.875.

`validation/` holds the predictions and the metrics of every seed (`metrics_seed<k>.json`) and the full metric vector of task.md section 7.3 for all seeds of both methods (`check_report.json`, written by `check.py` with the validation file as the truth; its entries `score` and `milestone` therefore refer to the validation file and are not a score); `networks/seed<k>/curves.csv` the training and validation curves.

![Learning curves](figures/curves.png)

The curves show the loss before the rescaling with k; the table above shows it after the rescaling. One training of the reference (seed 4) improved only slowly between epochs 10 and 25 and then caught up; its ε is like that of the others.

![Calibration: dilution against the mean of abs(qr) in the seven bins](figures/calibration.png)

**Is the gain spread evenly?** No. Among the six classes of the task the gain is smallest for lepton-like events (10.2%) and largest for events that are neither lepton-like nor kaon-like (26.5%). In the groups of the table below, which the task does not ask for, it lies between 9.7% (up to 3 clusters) and 18.3% (7 or more clusters) and grows with the number of clusters. It is about the same with and without data of the pixel detector (12.9% and 12.3%), although the method uses impact parameters. The errors come from the finite number of events; for all validation events together the gain has a statistical error of 0.1 percentage points.

| Validation events | share | ε, this method | ε, TFlaT | gain |
|---|---|---|---|---|
| all events | 100% | 0.4869 | 0.4318 | +12.8 ± 0.1% |
| pixel detector on | 81% | 0.4922 | 0.4361 | +12.9 ± 0.1% |
| pixel detector off | 19% | 0.4646 | 0.4135 | +12.3 ± 0.2% |
| no K_S candidate in the file | 44% | 0.5024 | 0.4506 | +11.5 ± 0.1% |
| one | 25% | 0.5061 | 0.4470 | +13.2 ± 0.2% |
| two or more | 31% | 0.4494 | 0.3928 | +14.4 ± 0.2% |
| total charge of the tracks 0 | 51% | 0.5458 | 0.4885 | +11.7 ± 0.1% |
| ±1 | 39% | 0.4430 | 0.3888 | +13.9 ± 0.2% |
| ±2 or more | 9% | 0.3513 | 0.3043 | +15.5 ± 0.5% |
| up to 3 clusters | 40% | 0.6164 | 0.5618 | +9.7 ± 0.1% |
| 4 to 6 | 37% | 0.4512 | 0.3926 | +14.9 ± 0.2% |
| 7 or more | 23% | 0.3251 | 0.2747 | +18.3 ± 0.3% |

**Without the 160 identification columns** (task.md section 6; seed 1, same program with `--no-id`): ε = 0.34895. For comparison I also trained TFlaT without these columns, with the same early stopping (seed 1601, a trial and not a part of the matched reference): ε = 0.29821. So without the 160 identification columns the gain is +17.0% (energy over momentum and the shower shape of the tracks remain among the inputs). That is more than with them (+12.76%), so the gain does not hinge on the identification columns. A likely reason: masses and vertices also tell something about what the particles are, and this counts more when the identification is missing.

**Artefact checks** (`code/tests.py`, run on every submitted network): all checks passed for all 7 networks (2,000 validation events each). The output for an event is the same alone and in a large batch (largest change of qr 2e-06, rounding) or with the events in another order (5e-07), and it does not depend on the order of the clusters (5e-06).
Without the label and index columns, qr changes by exactly 0. With the ten charge columns flipped, qr changes its sign exactly. In the additional training task a hidden identification cannot be read off the other inputs; hidden charges can partly be worked out (section 1).

**No column gives the flavour away** (`analysis/single_column.py`, all validation events). Taken alone, the charges of the tracks are related to the flavour, as physics demands (AUC 0.610 for the leading track, 0.459 to 0.503 for the others; 0.5 means no relation). All other input columns lie between 0.4919 and 0.5041. Nine of them deviate from 0.5 by more than five statistical errors (0.0006):

- *Energy over momentum and electron probability in the calorimeter (tracks 1 to 3), electron identification and cluster shape (track 1).* This is physics: matter absorbs negative kaons and antiprotons more strongly than their antiparticles, so the shower says a little about the charge (mean E/p 0.417 for K⁻ and 0.359 for K⁺, 0.762 for antiprotons and 0.196 for protons; `analysis/eop_check.py`). For the cluster shape the relation has opposite signs for the two charges, as it must if it comes from the charge (`analysis/other_columns_check.py`).
- *Number of strip hits (track 4, AUC 0.5038).* Tracks of opposite charge bend in opposite directions and cross the detector layers differently, so this number depends on charge, momentum and angle. At fixed charge a small part of the relation is left that has the same sign for both charges (+0.0029 ± 0.0003 in the AUC, 2.3 million training tracks). It vanishes when momentum and polar angle are fixed as well (−0.0001 ± 0.0003; `analysis/strip_hits_check.py`).

The method cannot use any of this as a shortcut around the charges, because its output changes sign exactly when they are flipped.

**Duplicates.** No event is in both files: no leading-track momentum occurs twice (bit for bit, mirror images included), neither within the training file nor between the two files. There is also no sign of events that were simulated twice: in a sample of 30,000 validation events, compared with half of the training file, the nearest training event is no closer than for
the same event rotated about the beam axis. So memorised training events cannot noticeably raise the validation result.

**What these numbers do not show.** Everything here is simulation. One B of every event decays invisibly, so all detected particles belong to the other B or to background; next to a real signal decay, particles can end up on the wrong side. And the method uses finer details than TFlaT:
invariant masses to a few MeV, impact parameters to tens of micrometres, small differences of identification likelihoods. Where the simulation describes these better than they are in collision data, a part of the gain would be lost. Only a calibration on collision data, with decays of known flavour, can tell how much.

**How sensitive is the gain to such differences?** A test with 204,800 validation events (`analysis/robust.py`): the measurements of the same events are made worse in the input columns, and both trained networks (seed 1302 of this method, seed 1 of TFlaT, neither trained again) get the same worse events.

| Change | ε, this method | ε, TFlaT | gain |
|---|---|---|---|
| none | 0.4878 | 0.4317 | +13.0% |
| track momenta: extra error of 0.3% (resolution about 20% worse) | 0.4875 (−0.1%) | 0.4317 (+0.0%) | +12.9% |
| impact parameters: resolution 20% worse | 0.4746 (−2.7%) | 0.4235 (−1.9%) | +12.1% |
| identification: all log-likelihood ratios 20% smaller (another calibration) | 0.4875 (−0.1%) | 0.4326 (+0.2%) | +12.7% |
| identification: 3% of the tracks have the values of another track with similar momentum and direction | 0.4753 (−2.6%) | 0.4199 (−2.7%) | +13.2% |
| cluster energies: extra error of 2% | 0.4874 (−0.1%) | 0.4317 (+0.0%) | +12.9% |
| 2% of the tracks and 5% of the clusters lost | 0.4717 (−3.3%) | 0.4201 (−2.7%) | +12.3% |
| all of these together | 0.4466 (−8.5%) | 0.4006 (−7.2%) | +11.5% |

Without a change the gain is 13.0 ± 0.3% on these events; on all validation events the same two networks give +12.4%. Each single change leaves a gain of 12 to 13%, and all of them together 11.5 ± 0.3%. This method loses somewhat more than TFlaT, above all where the impact parameters get worse (2.7% of ε against 1.9%) or particles are lost (3.3% against 2.7%), probably because it relies more on vertices and complete decays. Momenta, photon energies and another calibration of the identification hardly matter. So most of the gain survives these changes. Other differences between simulation and collision data, for example backgrounds and tails of the measurements, are not tested here.

## 4. Ablation: where the gain comes from

Each variant was trained with the final program from scratch, all with 16 instead of 64 passes over the training file (12.8 at the constant rate and 3.2 of decay, except where the schedule itself is changed). The full method and four variants with small effects were trained with two seeds, the others with one. Learning rate and weight decay are those of the final method in every run. Nothing was tuned for the variants, not even for AdamW or the plain transformers, so a variant with its own best settings might lose less.

| Variant (16 passes over the training file) | seeds | ε of each seed | difference of the mean | log loss | AUC | parameters | hours |
|---|---|---|---|---|---|---|---|
| the full method | 1401, 1412 | 0.4847, 0.4850 |  | 0.3871 | 0.9008 | 4.13 M | 2.6 |
| without any pair features and pair states | 1408 | 0.4286 | −0.0563 | 0.4269 | 0.8780 | 2.91 M | 0.5 |
| without vertex fits and resolutions, and each track with its distance from the leading track only, as the file gives it | 1417 | 0.4695 | −0.0153 | 0.3976 | 0.8948 | 4.13 M | 2.6 |
| without vertex fits and resolutions (no event vertex, no two-track vertices, no impact parameter in units of its resolution; each track keeps its distance from the beam axis) | 1402 | 0.4757 | −0.0091 | 0.3934 | 0.8973 | 4.13 M | 2.6 |
| without triangle updates of the pair states | 1406 | 0.4778 | −0.0071 | 0.3921 | 0.8981 | 3.45 M | 1.5 |
| cosine decay over the whole training | 1410 | 0.4789 | −0.0060 | 0.3915 | 0.8985 | 4.13 M | 2.6 |
| without the hidden-track task | 1403 | 0.4793 | −0.0056 | 0.3913 | 0.8987 | 4.12 M | 2.5 |
| without the exact charge symmetry (instead: charge-flipped copies in the training, and the prediction averaged over the event and its flipped copy) and without the hidden-track task | 1404 | 0.4793 | −0.0056 | 0.3912 | 0.8987 | 4.08 M | 2.8 |
| identification as the probabilities of the file instead of logarithms of likelihood ratios | 1415, 1419 | 0.4820, 0.4817 | −0.0030 | 0.3892 | 0.8997 | 4.13 M | 2.6 |
| AdamW instead of Muon | 1409, 1418 | 0.4820, 0.4821 | −0.0028 | 0.3891 | 0.8997 | 4.13 M | 2.5 |
| without three-body masses | 1407, 1420 | 0.4828, 0.4833 | −0.0018 | 0.3884 | 0.9001 | 4.12 M | 2.1 |
| without π⁰ and K_S candidates as tokens | 1405, 1421 | 0.4831, 0.4830 | −0.0018 | 0.3883 | 0.9002 | 4.13 M | 1.7 |
| *several parts at once:* | | | | | | | |
| both: AdamW and a cosine decay over the whole training, that is the method without my recipe | 1416 | 0.4802 | −0.0047 | 0.3906 | 0.8990 | 4.13 M | 2.6 |
| only the recipe (Muon, constant rate, short decay) on a plain transformer over the same particles | 1413 | 0.4218 | −0.0630 | 0.4318 | 0.8750 | 2.85 M | 0.3 |
| none of these: a plain transformer over the same particles, AdamW, cosine | 1411 | 0.4182 | −0.0666 | 0.4341 | 0.8735 | 2.85 M | 0.3 |
| the same plain transformer, larger (256 instead of 192 numbers per token, 8 instead of 6 layers) | 1414 | 0.4178 | −0.0671 | 0.4347 | 0.8733 | 6.61 M | 0.5 |

![Loss in eps when one part of the method is taken away](figures/ablation.png)

What the table says:

- **The description of pairs carries the gain.** Without it, and without everything that is built on it, ε falls by 0.0563 to 0.4286, about the level of the fully trained TFlaT (0.43183).
- **Four other parts bring 0.006 to 0.009 each:** the vertex fits and resolutions (0.0091), the triangle updates (0.0071), the schedule with a long constant rate and a short decay (0.0060, compared with a cosine decay) and the hidden-track task (0.0056).
- **The absolute impact parameters bring 0.0062.** If they are taken away together with the vertex fits, so that each track has only its distance from the leading track, as the file gives it, ε falls by another 0.0062 to 0.4695. All vertex information together is therefore worth 0.0153, the largest part after the description of pairs. It is computed from columns that TFlaT gets as well.
- **Four parts bring 0.002 to 0.003 each:** Muon instead of AdamW (0.0028), the identification as likelihood ratios instead of probabilities (0.0030), three-body masses (0.0018) and the candidates (0.0018). Runs that differ only in the seed scatter by 0.0002 (from 5 pairs). All four variants were trained twice, and the gains are 8 to 14 times the error of the difference: small, but real.
- **The exact charge symmetry brings nothing measurable.** Without it and without the hidden-track task ε is 0.4793, without the hidden-track task alone 0.4793. Charge-flipped copies of the events in the training, and the average over the event and its flipped copy in the prediction, do the same. The exact symmetry stays in the method because it treats B⁰ and B̄⁰ exactly alike, which is easy to check.
- **Size alone does not help.** The plain transformer with 6.6 million parameters is no better than the one with 2.9 million. (Both still get the likelihood ratios, the distance of each track from the beam axis and sums over the event as inputs, so they are not TFlaT.)
- **Without my recipe**, that is with AdamW and a cosine decay, the method reaches 0.4802, +11.2% over the fully trained TFlaT.

The single losses must not be added up. Without pair states there are no triangle updates, no three-body masses and no vertices of two tracks either, so the 0.0563 contains these parts as well.

**What the network has learned** (`analysis/votes.py`). The output is by construction a sum over the tracks, charge times weight, so the vote of every track can be read off. The line is the median, the band holds two thirds of the tracks.

![Vote of electrons, muons, kaons, pions and protons against their momentum](figures/votes.png)

Fast electrons and muons vote with their charge, up to 4.0 in the logit, which are odds of 54 to 1: they come directly from the B. Below about 0.8 GeV they vote against it: these come from the decay of the charm quark. Kaons vote with their charge (0.5 to 2.0). The slowest pions vote against it
(−0.4), because they come from D* decays, and the fastest with it. This is what textbooks say about flavour tagging; nothing of it was put in by hand. The width of the bands shows how much the rest of the event changes the weight of a particle.

**A physics case to look at** (`analysis/mass_peaks.py`, validation file). In b → c → s decays the charge of the kaon tells the flavour, and it does so more reliably when the kaon comes from a D meson whose decay products are all seen. The figure shows how well the kaon charge
predicts the flavour as a function of the mass of the kaon and one or two pions, and what the two methods make of it.

![Mean of kaon charge times flavour against the mass of the combination: truth, this method, TFlaT](figures/mass_peaks.png)

For D⁰ → K⁻π⁺ both follow the truth (typical distance 0.8 statistical errors for this method, 0.8 for TFlaT): TFlaT also learns the mass of two particles. For D⁺ → K⁻π⁺π⁺ the truth is 0.812 ± 0.005 on the peak (1.860–1.870 GeV); this method gives
0.788, TFlaT only 0.743 (typical distance over all bins 1.5 and 3.4 statistical errors). So TFlaT follows this three-body peak only partly. This method comes closer to the truth, but stays slightly below it.

## 5. What did not work

All on the validation file, one seed each, compared with the same network without the change; where more than one thing was changed at once, the table says so. "Averaged" means a running average of the weights at a constant learning rate, used to compare short trials at the same pass.

| Tried | Result | Conclusion |
|---|---|---|
| Cosine decay over the whole training, 24 instead of 8 passes | 0.4658 against 0.4655 | in long decays the network memorises single training events; a long constant phase and a short decay give 0.4702 (16 passes), 0.4724 (35) |
| 8 passes on the hidden-track task alone before the labels (with hidden momenta as well) | 0.4650 against 0.4655 | no gain over running it along with the labels |
| Hidden momenta as a further task | 0.4654 against 0.4655 | no gain |
| The true flavour shown as an input in part of the events (without flavour loss there) | 0.4642 against 0.4655 | worse |
| Distance of clusters to the entry points of the tracks in the calorimeter (helix in the magnetic field) | excess of clusters near tracks only 10-15% | dropped before a training |
| Random boosts and rotations, averaged at prediction | −0.001 to 0.000 | the network uses the frame for real information (which part of the detector) |
| Triangle updates without the photons | 0.4556 against 0.4586 after 3 passes | the photons matter |
| Soft targets from the network's own averaged weights in the decay | 0.4670 against 0.4683 | worse |
| Sharpness-aware steps in the decay | 0.4682 against 0.4683 | no gain for twice the events |
| Stronger hiding in the decay (0.4 instead of 0.2 of the tracks, in 75% instead of 50% of the events, and the task weighted 0.5 instead of 0.2); no hiding in the decay | 0.4666; 0.4674 against 0.4683 | the same rate throughout is best |
| More dropout (0.2 instead of 0.1) in the decay | 0.4657 against 0.4683 | worse |
| Less dropout (0.05; none) in the decay | 0.4717; 0.4704 against 0.4718 | no gain; worse |
| Charge times the sum of all charges as an input | 0.4702 against 0.4702 | no effect |
| Running averages of the weights | 0.4661 against 0.4663 at the end | the decay does the same |
| Weight decay 0.3 instead of 0.05: with hidden tracks; without them | 0.4686 against 0.4724; 0.4632 against 0.4600 | worse with hidden tracks, which already hold down the memorising; better only without them |
| Stronger hiding from the start (0.4 instead of 0.2 of the tracks, and the task weighted 0.5 instead of 0.2) | 0.4685 against 0.4702 | worse |
| Learning rate 0.0006 or 0.002 instead of 0.001 | 0.4692 against 0.4702; 0.002 was stopped after 10 passes (averaged weights 0.4601 against 0.4644) | 0.001 stays |
| A reduced copy of every event learns from the network's own output for the complete event (both passes count) | 0.4545 against 0.4610 (averaged weights, pass 7) | half of the passes without label cost more than the cleaner targets bring |
| Tracks and clusters lost at random in the training | 0.4502 against 0.4514 (averaged weights, pass 4) | worse |
| Longer running averages | 0.4698 against 0.4701 | no effect |
| Three-track vertices as an explicit input | not trained | the network already predicts their charge asymmetries (0.371 against a true 0.381 in the strongest class); what it misses is worth 0.0001 |
| Half or all of the loss replaced by the squared error of p in the decay (this is what ε measures) | 0.4683; 0.4676 against 0.4683 | no gain |
| Three-body masses a second time in the middle of the network | 0.4683 against 0.4680 (averaged, pass 5) | no effect |
| Pair states updated only after every second layer | 0.4552 against 0.4565 (averaged, pass 3) | gives away the gain of the larger pair states |
| Pair states of 128 instead of 96 numbers (and wider triangle and three-body channels, 96 and 48 instead of 64 and 32) | 0.4597 against 0.4589 (averaged, pass 3) | small gain for 20% more time; a wide first layer brings the same (0.4599) for less, so the size stays at 96 |
| Tokens of 256 instead of 192 numbers | 0.4746 against 0.4740 (averaged, pass 8) | small gain, 8% slower; not used |
| Decay over 5 instead of 3 passes (full method, smaller pair states, after 24 passes) | 0.4834 against 0.4836 | no gain; the final method uses 4 |
| Output averaged over random dropout patterns at prediction | 0.4801 (1 pattern), 0.4823 (2), about 0.484 for many, against 0.4836 for one pass without dropout | at most +0.001 for many passes per event; not used |

## 6. Why +30% (L4) looks out of reach

Is there information in the inputs that the network does not use?
These questions were asked with trained networks (diagnosis only, nothing of it is used by the submission; programs in `analysis/explore/`). All answers but the last come from networks of the trials, not from the final ones:

| Question | Answer |
|---|---|
| Do 187 physics features (recoil masses, vertices, D and D* candidates, ...) improve the output of the network, when boosted trees combine them with it? | by 0.0001 in ε |
| Does the network miss the charge of three-track vertices? | its predicted asymmetry in the strongest class is 0.371, the true one 0.381; worth 0.0001 |
| Does the mass of the rest of the event (missing particles) say more? | only 3% of the events are complete enough for it; less than 0.001 expected (estimated from the training file, without a network) |
| Would an explicit search for complete decays B → D(*)X help? | it finds 0.4% of the events, and there it is worse than the network |
| D decays to four and more particles (no exact mass is given to the network)? | the network predicts their asymmetries correctly; at most 0.0002 is missed |
| Does the network use exact masses as fingerprints of training events? | hardly: noise of half the detector resolution on the momenta and impact points lowers ε by 0.0046 on training events and by 0.0033 on validation events; the gap between the two shrinks only from 0.0337 to 0.0324 (final network of seed 1, 1,024,000 training events) |

How far could the same inputs carry the method? Some estimates:

- **More training data.** The method was also trained with a part of the training events, from scratch, one seed each (ε on the validation file; bold: the best number of passes). The row with all events is the mean of the two runs of the ablation (16 passes) and of the 6 final networks (64 passes). The learning rate falls in the last 20% of the steps in the runs with up to 16 passes, in the last 12.5% with 32 and in the last 6% with 64:

  | Training events | 2 passes | 4 passes | 8 passes | 16 passes | 32 passes | 64 passes |
  |---|---|---|---|---|---|---|
  | 1/16 (0.6 million) | 0.4122 | **0.4268** | 0.4211 | 0.3729 | – | – |
  | 1/8 (1.2 million) | – | 0.4423 | **0.4453** | 0.4186 | – | – |
  | 1/4 (2.5 million) | – | 0.4556 | **0.4608** | 0.4515 | – | – |
  | 1/2 (4.9 million) | – | – | 0.4716 | **0.4728** | 0.4672 | 0.4582 |
  | all (9.8 million) | – | – | – | 0.4849 | – | **0.4869** |

  The fewer the events, the sooner the network memorises them: with half of them 64 passes are far too many, with an eighth of them already 16. With all events 64 passes are still better than 16. With the best number of passes, each doubling of the data raises ε by 0.018, 0.015, 0.012, 0.014. A fit ε = A − B·N^−c through these points gives about 0.497 for twice as many simulated events and 0.52 for ten times as many (0.514 to 0.526 if the smallest sample is left out or the last point is moved by 0.001). So more simulated data would help this method, but even ten times as many events would not bring +30%. The method also needs less data than TFlaT: with an eighth of the training events it reaches 0.445, more than TFlaT with all of them (0.432).

  ![Learning curve: ε against the number of training events](figures/learning.png)

- **A rough estimate for a network of this size.** The network of seed 1 has ε = 0.521 on a million of its own training events and 0.487 on the validation events. The first number is too high, because the network has memorised a part of these events. With more data it would probably fall, while the second would rise, and with unlimited data both would meet in between, that is below 0.521. The fit above ends higher, at 0.58. The two estimates do not agree, which shows how uncertain such an extrapolation is.
- **A larger network.** With 9.5 instead of 4.1 million parameters (256 instead of 192 numbers per token, 8 instead of 6 layers, pair states of 128 instead of 96 numbers) and the same 16 passes, ε is 0.4862 instead of 0.4849 (one seed; seed-to-seed noise as in the ablation), for 1.8 times the training time. So size alone gives little.
- **Unlimited networks.** The average output of the 6 final networks reaches ε = 0.4936; extrapolated to very many networks this gives about 0.495. (Diagnosis only: the method uses one network.) It also shows that the gain has nothing to do with averaging: the average of all 7 TFlaT networks reaches 0.4416, far below a single network of this method.

What +30% would mean for the events themselves:

| Events | share | ε, this method | ε, TFlaT | gain | part of the total ε |
|---|---|---|---|---|---|
| lepton-like | 49% | 0.590 | 0.536 | +10% | 0.291 |
| kaon-like | 24% | 0.513 | 0.460 | +12% | 0.121 |
| other (neither) | 27% | 0.277 | 0.219 | +26% | 0.075 |

For ε = 0.561, with the first two classes as they are, the other events would have to rise from 0.28 to 0.55: they would have to be tagged about as well as lepton-like events (0.59).

So ten times the simulated events (about 0.52) and very many networks (about 0.495) both stay far below the 0.561 that +30% needs. For unlimited data the fit gives 0.58 (0.56 to 0.75 in other fits), so it does not exclude +30%, but that would take thousands of times as many events. More capacity in the pair states and a longer constant phase still helped, in small steps. With trial networks I found no simple physics feature that is left unused. This does not prove that the inputs are exhausted: another kind of network may find more.
A part of the limit lies in the events themselves (lost particles, neutral kaons, wrong-sign kaons and leptons from cascades); how large this part is, these tests cannot say.

## 7. The rules, as I applied them

- **Networks:** one per seed. No teacher, no averaging of networks or of weights, no parallel branches. Running averages of the weights were only looked at in trials; the final program does not contain them.
- **Training budget:** 626,786,304 training events per seed (64 passes of 4,782 steps of 2,048 events), every step counted; for seed 1302 up to 636,579,840, because the steps after its last checkpoint before the machine failure are counted as well. The published reference trainings have processed 715 to 793 million events each, my own at least 705 million, so they are a valid matched reference without longer training. The machine failure of 2026-12-28 also interrupted reference seed 1. It continued from its last complete epoch, 77 of 79; the steps lost there, less than one epoch and long after its best epoch, are not in its number.
- **Is it only a recipe?** No. The recipe (optimiser and schedule) is a part of the method, so the ablation tests it alone, with 16 passes for every run: a plain transformer over the same particles reaches ε = 0.4182 without the recipe and 0.4218 with it, the full method 0.4849. The recipe brings 5% of this difference; the rest comes from what the network is told about the event and how it is built. The other way round, the full method without the recipe (AdamW and a cosine decay) reaches 0.4802, still 11.2% above the matched reference. Nor is it more training: with 16 passes (157 million training events, 22% of the shortest reference training) the full method is already 12.3% above the matched reference; the 64 passes of the final networks raise ε only by another 0.0021.
- **Data:** weights are fitted on the training file only. The validation file served to choose between trials, for the learning curves, for the scale k, and for diagnoses (among them boosted trees, fitted on a part of it to look for unused information) and speed tests. Nothing of the diagnoses is in a submitted network; the only number in it that comes from the validation file is k. No other file was used.
- **Inputs:** the 395 allowed columns. The prediction program does not read the label and index columns, and each event is predicted on its own (checked by `code/tests.py`).
- **Seeds:** all trials have seeds of 1000 or more and are listed in `trials.jsonl`, also those that were stopped or crashed. Not listed are tests of the programs: short trainings on small extracts of the training file, the built-in test of the TFlaT runner (`--smoke`: two epochs on 4,096 events of each file), and a few steps on validation events with random labels to measure times. Some of these tests had seeds below 1000. They only served to test the programs, and none of their networks was kept. The run without the identification columns has seed 1. Final seeds: 1, 2, 3, 1301, 1302, 1303; these are all seeds that were ever started with the final settings, and all of them are submitted. Why seeds 1301 to 1303 belong to the list: seed 1301 was started on 2026-12-28 at 19:14 as a trial of full length with exactly the final settings, before the method was frozen, in the program of the trials; seed 1302 followed at 19:29 in the final program. The machine failure stopped both. Seed 1302 was continued from its last complete pass. Seed 1301 had done 9 of 64 passes (ε 0.468 on the validation file; seed 1302 had 0.468 at the same point). I first continued it from its state after 8 passes under the seed number 1303, and stopped this by hand after five minutes, before any evaluation, to give the GPU to the final program. To leave no gap, 1301 and 1303 were trained again from the beginning with the final program. Seed 1301 also served as a rehearsal of the evaluator's retraining: it ran in a bare copy of the submitted code, in an almost empty environment.
- **Seeds of the matched reference:** 1, 2, 3, 4, 5, 6, 7, all submitted. More than three, because the task checks a retrained reference seed against the scatter of both groups together. The new method scatters less than TFlaT, so with three reference seeds this check, with its second try, would refuse an honest claim by chance in about 17% of cases, with seven in about 7% (`analysis/verification_sim.py`, with the scatter found here). The number was fixed before seeds 4 to 7 were started.
- **Test file:** not available to me, never evaluated. The published predictions of the standard reference for the test events were not used. One of these files was opened once by `check.py`, in a rehearsal of the packaging after the freeze (2026-12-28, 22:14 UTC); the checker stopped because the number of events did not fit, and no value was shown, stored or used.

## 8. Compute and files

| | This method | TFlaT (matched reference) |
|---|---|---|
| Networks per seed | 1 | 1 |
| Training events per seed (all steps; for reference seed 1 without those lost in the machine failure, section 7) | 626,786,304; seed 1302: 636,579,840 (with up to one pass lost in the machine failure) | 773,810,688 / 734,630,400 / 852,171,264 / 881,556,480 / 812,990,976 / 705,245,184 / 891,351,552 |
| Trainable parameters | 4,134,343 (4,120,929 of them used for a prediction, 16.5 MB) | 2,301,131 |
| Parameters that are not trained (this method: knots of the mass embedding) | 1,946 | 1,610 |
| Training time per seed on one A100 (40 GB) | 10.3 h | 11.8 / 19.9 / 21.6 / 22.8 / 21.9 / 18.9 / 21.9 h |
| Largest GPU memory in the training | 27 GB | about 3 GB |
| Multiply-accumulates per event (mean / full event with 10 tracks and 20 clusters) | 147 million / 960 million (32-bit numbers, padding skipped, counted with `torch.utils.flop_counter`; the full event is built from two events) | 24 million / 74 million (task package) |
| Time per event, one at a time on a GPU, from the 395 inputs to qr | median 34.6 ms, 99% of the events below 54.0 ms (mean of 5 runs of 10,000 events; standard deviation between the runs 2.8 and 6.2 ms) | not measured |
| Events per second in batches (one GPU, 12 CPU processes) | 9,398 ± 96 | not measured |

The times are those of the network of seed 1 on one A100 with PyTorch 2.14.1+cu126 and Python 3.11.18, in batches of events of equal length (60,000 pairs of tokens per batch), and include making the features from the 395 inputs, which are already in memory. They were measured while the other GPUs and the CPU were busy with trainings.

The price of the gain: the network computes about 6 times as much as TFlaT for an average event and 13 times as much for a full one, mostly in the pair states and the sums over a third particle. One training takes 10.3 h. The published TFlaT trainings took 9.1 to 10.1 h; mine took 11.8 h alone on a GPU (seed 1), while the CPU was busy with trials. The new network can be trained in about the same time because it is better adapted to the GPU (packed events, 16-bit arithmetic, compiled code).

Data: "The FlavorClass dataset: Transforming flavor tagging at Belle II" (Schwenker, Herzberg, Humair, Frey), doi:10.5281/zenodo.19632131, CC BY 4.0. Reference code: TFlaT, github.com/BenjaminSchwenker/tflat, commit e11fa07 (MIT).

GPU time of the whole project (NVIDIA A100, 40 GB): final seeds 62 h, matched reference 78 h, the two runs without identification columns (this method and TFlaT) 21 h, ablation 43 h, learning curve 14 h, larger network 5 h, trials and cost figures 42 h; in all 266 GPU hours. `trials.jsonl` has 162 records: the trials, the final seeds and the run without identification columns, the runs of the ablation and of the learning curve, the larger network, the trainings of TFlaT (matched reference, with three looks at seed 1 on the way, and one without identification columns), and further six speed tests, nine diagnoses with trained networks, repeated evaluations of the final networks, and 13 starts that gave no network.

**Versions of the programs** (git repository in the working folder `final/`; `submission/COMMIT.txt` names the commit of every trained seed): the method was frozen in commit ac44800 on 2026-12-28 at 21:32 UTC. The submitted code is commit 952ed9c: its training files are identical to the frozen ones, and only `predict.py` was changed after the freeze. An event with infinite or absurd inputs now gets qr = 0 instead of stopping the program, inputs stored in 32 bits cause a warning, and the π⁰ and K_S candidates are chosen with 64-bit numbers (section 2; on the validation file this changes qr by 0.000008 (rms) and by 0.005 at most, and ε by less than 0.00001).

| Folder or file | Content |
|---|---|
| `submission/predict.py`, `submission/code/` | prediction and training programs of the method, artefact checks, cost figures |
| `submission/networks/seed<k>/` | network, curves, summary and log of every seed |
| `submission/networks_without_identification/` | the run without the 160 identification columns |
| `submission/validation/` | predictions and metric reports for the validation file |
| `submission/reference/` | matched reference: networks, curves, validation predictions, adapted runner, prediction program; `without_identification/`: TFlaT trained without the 160 columns |
| `submission/derivation/` | how the detector constants were measured on the training file |
| `submission/analysis/` | the programs behind the figures, tables and checks of this README (to be read; their paths point to the working folder) |
| `submission/manifest.json`, `statement.txt`, `environment_lock.txt`, `run_on_test.sh` | what the task asks for; the script makes the test predictions |
| `submission/final_code.bundle` | the git repository of the method with all its commits (`git clone final_code.bundle`) |
| `trials.jsonl`, `log.md` (both also in `submission/`), `plan.md`, `status.json` | all trials, the time-stamped work log, plan, status |
| `/workspace/code/` (not part of the submission) | programs of the trials, and the analysis and packaging scripts named in this text (`votes.py`, `mass_peaks.py`, `single_column.py`, `assemble.py`, ...) |

**The adapted reference runner.** `reference/code/run_tflat.py` is `/task/reference/run_tflat.py` with four changes: the test file is never opened (all prediction files are for the validation file), the public code is copied from the local
folder with the pinned commit instead of downloaded, `check.py` is found through a path variable, and the count of test evaluations is 0. The lines of the first three are marked `ADAPTED`, that of the last is not. Network, loss, optimiser, batches, early stopping and seeds are unchanged; `run_tflat_original.py` is the original for comparison.

## 9. Left to the coordinator

- The predictions of all networks for the test file (`run_on_test.sh`), the count of test evaluations (`test_evaluations` in `manifest.json` is 0 now: none by me), the score and the level.
- What to expect: the three published TFlaT networks score 0.9966 times their validation ε on the test file (0.43044 against 0.43190). The same ratio gives about **0.4853** for the mean ε of this method on the test file; the statistical error from the finite number of test events is about 0.0007, common to all networks.
- The retraining: this method with a new seed, TFlaT with one of its submitted seeds (commands in section 2). One training of the method takes about 10.3 hours on one A100 (40 GB), about the same as one of TFlaT. If the retrained TFlaT seed falls outside the limit of the task even after the second try, this can be chance (in about 7% of cases, section 7).
- The signature: `statement.txt` holds the text of `statement_draft.md`; the name after `Signed:` is missing on purpose, and `check.py` refuses the folder until it is there.
- The ε without the identification columns in `manifest.json` is that of the validation file. `NO_ID=1 ./run_on_test.sh ...` also gives it for the test file.

## Appendix: what the network sees
Everything is computed from the 395 allowed columns of the same event (`code/features.py`, `code/data.py`). The features do not change when an event is rotated about the beam axis or mirrored, with three exceptions: the lab
angles and momenta (they say in which part of the detector a particle went), the position of the beam spot, and the boost of the CMS, which is not exactly parallel to the axis. The network uses them: rotating an event by 1 rad changes qr by 0.11 (rms), mirroring it by 0.02 (2,000 events, seed 1303). Charges enter only as products of two charges and as the size of the total charge.

| Object | Features |
|---|---|
| Tracks (up to 10) | momentum, direction and energy in the CMS (with the mass expected from the identification, with the pion and with the kaon mass) and in the lab; the five global identification probabilities; 13 log-likelihood ratios to the pion (global e, μ, K, p; per detector K: CDC, TOP, ARICH; e: TOP, ARICH, ECL; μ: TOP, ARICH, KLM), each in a wide and a narrow scale; flags for missing detectors; pixel and strip hits; impact parameter to the beam spot in cm and in units of its resolution; z; distance to the robust event vertex across the track, in the transverse plane and along z, and the weight of the track in that vertex; E/p and shower shape |
| Clusters (up to 20) | energy and direction in the CMS and in the lab, E1/E9, E9/E21, lateral moment |
| π⁰ → γγ candidates (up to 6) | mass 0.115–0.150 GeV, momentum rescaled to the π⁰ mass, energy balance, shower shapes of the photons |
| K_S → π⁺π⁻ candidates (up to 3) | mass within 10 MeV, vertex more than 0.5 mm from the beam spot, momentum rescaled to the K_S mass, pointing, distance of the two tracks |
| Event | numbers of tracks, clusters and K_S, size of the total charge, whether the pixel detector was on, sum of the lab pT of all tracks but the leading one (a column of the file), visible and missing energy and momentum in the CMS, missing mass squared, number of tracks at and away from the event vertex, its distance to the beam spot and its resolution |
| Pairs | invariant masses for (ππ, Kπ, πK, KK, pπ, πp, ee) as piecewise-linear functions with 4 MeV steps near known resonances; angle, relative and total momentum, momentum ratio; product of the charges; shared daughters; for two tracks: distance of closest approach in cm and in units of its resolution, paths to the crossing point, distance of the crossing point from the beam spot, pointing, flight distance along and across the momentum of the pair from the event vertex, with significances |
| Triples | peak functions of the masses of (Kππ, πππ, KKπ, pKπ) at known resonances in three widths, and of m(Kππ) − m(Kπ) at the D*⁺ − D⁰ mass difference |

Event vertex: an adaptive fit with straight tracks. Each track is measured across its direction in the transverse plane and along z; tracks more than about three resolutions away lose their weight; the transverse position is constrained to the beam spot within 35 µm.
