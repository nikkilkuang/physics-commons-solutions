# What did not work, and all hold-out trainings

This file completes section 7 of `README.md`. The words *run*, *hold-out training*, *trial*, *base setting*, *main proxy* and *low-noise comparison* are explained there.

**How to read the tables.** Every row is a change of the limit in percent against the base setting with its 10,000 steps (README, section 5), unless the note names another comparison. Positive is worse. Each trial had five trainings (one per held-out fifth) with 4 networks each. The values are calculated for averages of 40 networks with the law of section 3 of the README. The errors are about 0.6% in the low-noise comparison and about 0.8% on the main proxy, unless given. A change below about 1% is therefore not significant in a single row. "–" means: not measured.

## 1. With the final optimizer (Muon)

**Training settings**

| Idea | Low-noise | Main proxy | Note |
|---|---|---|---|
| Learning rate 0.03 instead of 0.01 | +1.2 | +2.1 | |
| Learning rate 0.003 | −0.3 | +0.4 | |
| Dropout 0.1 instead of 0.2, first seed | −1.6 | +0.3 | |
| Dropout 0.1, second seed | −0.3 | +0.5 | |
| Width 128 instead of 96 | −0.4 | +0.8 | |
| 20,000 steps instead of 10,000 | −0.5 | 0.0 | |
| 5,000 steps | −0.2 | +0.9 | |
| 2,500 steps | +1.3 | +2.4 | |
| 1,000 steps | +5.5 | +6.0 | |
| More weight on the events that decide the limit | +3.2 | +3.0 | |
| Bounded loss: errors count with the density ratio, but no more than at a ratio of 50 | +2.7 | +3.7 | |
| The same with the limit at a ratio of 100, only in the second half of the training | +1 | +2 | |
| 50% own mixed events in the background weight instead of 80% | +0.4 | +1.3 | |
| 0.5 million different mixed events instead of 2 million | −0.2 | 0.0 | |
| 1 million | −0.5 | +1.1 | |
| Half of the real background events | – | +0.6 ± 0.7 | learning curve |

**Structure and inputs of the networks**

| Idea | Low-noise | Main proxy | Note |
|---|---|---|---|
| Attention only, without explicit Higgs candidates, first seed | −0.4 | +0.7 | |
| The same, second seed | −0.3 | +2.8 | |
| Signal density as a sum over the three pairings | −0.3 | +0.3 | used in half of the final groups, as one of the 31 options |
| Attention inside each of the three pairings | – | 0.0 ± 0.5 | five trials with the settings of five others; added to the average of 26 trials: −0.2 ± 0.2 and −0.1 ± 0.1 |
| The same with 5,000 steps | 0.0 | +1.3 | |
| The same with 1,000 steps | +3.8 | +4.6 | |
| Separate tokens for jets, jet pairs and pairings, 1,000 steps | +5.3 | +6.1 | base with 1,000 steps: +5.5 and +6.0 |
| Pair network without attention | +3.6 | +5.5 | |
| Plain network on physical quantities of the best pairing | +15 | +14 | |
| Every network sees a random 85% of the inputs | −0.3 | +0.9 | |
| 70% of the inputs | −0.5 | +0.4 | |
| Half of the inputs | +3.6 | +3.6 | |
| 50% to 70% of the inputs, 20,000 steps | – | +0.7 ± 0.7 | average of 16 networks against an average of 24 settings; added to it: 0.0 ± 0.1 |

**More signal events by other means**

| Idea | Low-noise | Main proxy | Note |
|---|---|---|---|
| New random decay angles for 80% of the signal events | +0.5 | +3.0 | |
| Mirror images of the Higgs decays as additional signal events | – | not trained | the images are nearly exact (trees separate them with an area under the curve of 0.51 to 0.53), but 85% to 92% of the networks' noise is the same for an event and its image: at most 0.2% to gain |
| New detector response for all signal events, first model (`drafts/new_signal/`), in all networks | +0.3 ± 0.6 | +0.2 ± 0.8 | averages of 40 networks; single networks were 2.5% better |
| New decay angles and new detector response, first model | – | +2.4 ± 0.8 | small networks could still separate these events from the real ones |
| New detector response, second model with a fitted jet-mass distribution (`runs/ns20`), one trial | +0.2 ± 0.4 | +0.5 ± 0.9 | |
| New decay angles, third model with the momentum balance inside the draw of the true momenta (`runs/ns23`), four trials | +0.3 ± 0.4 | +0.5 ± 0.7 | single networks were 2% better |
| New production, decay angles and detector response, fourth model with the falling spectrum of the pair (`runs/ns26`), learned density ratio, two trials | +0.7 ± 0.5 | +1.1 ± 0.8 | noise of the finite sample 2.0% instead of 2.4% |
| The same without density ratio (`runs/ns27`), four trials | +1.6 ± 0.7 | +1.9 ± 0.8 | noise 1.8% |
| Half of the networks with original events, half with the third or fourth model | −0.3 to +0.6 | 0.0 to +1.0 | errors 0.3 to 0.5 |
| Far extra jets exchanged between signal events with the same recoil (`runs/sw1`) | +2.8 ± 0.5 | +2.2 ± 0.7 | clearly worse, although trees can hardly tell these events from real ones: the networks use relations between the far jets and the Higgs candidates |
| New candidates and exchanged far jets together (`runs/sw2`) | +4.3 ± 0.7 | +4.0 ± 1.0 | |
| The same with 20,000 steps, two trials | – | – | stopped by me halfway, after the two trials above had finished |
| Simpler version of the fourth model (`runs/ns28`), four trials | – | not trained | stopped by me before the networks were trained, because the other versions had shown no gain |
| The third and fourth model with only a quarter of the signal events in the training | −2.8 to −3.0 ± 0.8 | – | here the new events help, because the noise is much larger |
| Probability of an event for a Higgs pair from the fourth model, as a correction of the score | – | 0.0 ± 0.1 | residual test, `code/resid4.py` |
| The same with one candidate exchanged for another jet | – | 0.0 ± 0.1 | residual test, `code/resid5.py` |
| Start values from a network that knows the background, then 5,000 steps | −0.1 | +0.7 | 5,000 steps from random start values: −0.2 and +0.9 |
| The same, then 2,500 steps | +0.1 | +1.3 | from random start values: +1.3 and +2.4 |
| The same, then 1,000 steps | +1.2 | +2.6 | from random start values: +5.5 and +6.0 |
| Start values from a network trained on signal-like events made from background, then 2,500 steps on the real signal | +1.0 | +1.8 | the same comparison values; good start values save steps, but the limit after many steps does not get lower |
| The same, then 1,000 steps | +2.7 | +2.9 | |
| The same, then 500 steps | +3.4 | +4.6 | |
| That network alone, without any real signal event in its training | +10 | +11 | still 6% better than the reference |
| Two-part score: background and signal both learned against artificial events | – | +37 | |
| Top events as a second training target | – | +1.5 ± 0.9 | as partner of the others 0.0 ± 0.1 |

**Averages**

| Idea | Low-noise | Main proxy | Note |
|---|---|---|---|
| 16 different settings instead of equal networks (used) | −1.1 ± 0.5 | −0.5 ± 0.8 | |
| 4 settings instead of 64, many networks each | – | +0.8 ± 0.2 | |
| 8 settings | – | +0.5 ± 0.2 | |
| 16 settings | – | +0.2 ± 0.2 | |
| 32 settings | – | 0.0 ± 0.4 | |
| 64 settings with 256 networks instead of the first 26 with 104 | 0.0 | 0.0 | |
| Every option fixed at its better value, chosen on one half of the events and read on the other | – | −0.1 to 0.0 | |
| Every network draws from its own random 70% of the events | +0.1 ± 0.3 | +0.3 ± 0.3 | averages of 128 networks each; used in half of the final groups, as one of the 31 options |
| Any other of the 32 options of the study, one value against the other | at most 0.4 ± 0.4 | at most 0.8 ± 0.5 | averages of 128 networks each (`code/half_design.py`, `half_design_eb.py`). The most significant one is the sum over the three pairings: −0.5 ± 0.2 on the main proxy (2.8 standard errors), but 0.0 ± 0.3 in the low-noise comparison |
| Trials weighted by how steep their outputs are, or without the 8 or 16 most overfitted ones | −0.1 to +0.1 | 0.0 to +0.4 | average of 61 trials. Two of the weightings came from a logistic fit on validation events (README, section 8) |
| Fitted weights for 24 trials instead of their plain mean | – | 0.0 | |
| Settings that looked best in the unfinished study, first test | −1.0 | +1.0 | −2.6 was predicted |
| The same, second test | −0.9 | +0.6 | |
| 30 more options varied at random on top of the 32 of the study, nine pairs of trials | +1.3 ± 0.5 | +2.7 ± 0.8 | averages of the old and the new trials together: 0.0 ± 0.4 and +0.5 ± 0.4 |
| Students: targets from teacher networks that have not seen the event | +0.2 | +0.4 | as partners about −0.3 |
| Boosted trees on 193 physical quantities (LightGBM, XGBoost) as partners | 0.0 to +1.8 | – | alone 9 to 12 worse |
| Lower score for events with a large uncertainty of the last layer, two strengths | +0.1, +0.5 | −0.3, −0.5 | errors 0.2 to 0.4 |
| Average over small changes of the jets at prediction time | – | 0.0 ± 0.1 | for an average of 8 networks; −0.9 ± 0.2 for one network |
| Average over 8 random dropout masks at prediction time, instead of one pass without dropout | – | +0.10 ± 0.19 | for averages of 32 networks; with skipped layers and hidden tokens as in training −0.06 ± 0.28 |
| Average of 8 or 16 networks with networks from AdamW, dropout 0.1, 20,000 steps or stronger fitting | – | 0 to −0.5 | errors 0.3 to 0.6; negative weights for the partner: +0.5 to +7.9 |
| The full average of 64 settings with 10% to 50% other networks: AdamW; new signal events; exchanged far jets; trees (`code/partners.py`) | – | +0.4 to +1.1; +0.2 to +0.5; +0.3 to +1.1; +0.4 to +2.1 | equal networks as partners: +0.2 to +0.5, so this average has a slightly lucky value |

## 2. With the earlier optimizer (AdamW)

"(4)" marks averages of 4 networks, "(2)" averages of 2. These rows were not repeated for averages of 40. All rows without two values are means of both measures.

| Idea | Change |
|---|---|
| Exchange of masses, momenta and other jets between signal events | +4.9 ± 1.2 |
| The same with a learned density ratio | +2.7 ± 0.8 |
| The same only at the start of the training, or as a second target (4) | +1 to +2 |
| Exchange of halves between signal events, with a learned density ratio | +1.0 ± 0.9 |
| Signal-like events made from background events, as a second target (4) | +1.5 |
| Random changes of all jets by 3%, small network (2) | +0.2 ± 1.0 |
| The same by 6% (2) | +5.5 ± 1.2 |
| Explicit hypotheses for radiated jets (4) | +0.6 |
| Jet-energy correction learned inside the network (4) | +0.2 ± 0.4 |
| Bounded least-squares loss (4) | +1.1 |
| Sharpness-aware training, radius 0.05 (4) | 0 |
| The same, radius 0.1 (4) | +0.8 |
| 6,000 steps, low-noise / main proxy | +1.0 / +1.3 |
| 95% mixed events | −0.1 |
| Width 128, low-noise / main proxy | +0.7 / +0.7 |
| Average of density ratios instead of mean output | +0.4 |
| Median instead of mean output | +0.6 |
| Weights of the three-tag events replaced by a smooth fit (2) | −0.2 (5.694 against 5.705), not significant. **Not allowed:** these weights contain the CMS output `FvT`, and the fit has it as its target (README, section 8). Nothing of this is in the final program |
| The same fit as a factor of the density ratio | no better than plain classification; not allowed for the same reason |
| Extrapolation to more signal events, from networks trained on half of the signal | +0.5 ± 0.2 or worse |
| Trees on the score and 60 observables | no gain (area under the curve 0.674 against 0.675) |

## 3. Why exchanged signal halves fail

In a signal event, the momentum balance ties the two Higgs candidates together. If one of them lost energy in the detector, its mass is too low and its momentum is too small against its partner. After an exchange this relation is broken. I tested it with networks that had never seen the events: with exchanged halves in place of the real signal events, the limit was 20 to 26% worse, in several versions of the exchange (`code/sighalf.py`, `code/sighalf2.py`). A density ratio would have to correct this large difference.

## 4. All hold-out trainings of the final program and its earlier versions

Each of these trainings left out one fifth of the training events, to measure the program on it. None is submitted. The three submitted runs (seeds 1, 2, 3) are the only trainings with all training events and the final settings.

| Seeds | Program | Held out | Outcome |
|---|---|---|---|
| 3000, 3001 | AdamW version | fifths 0, 1 | finished |
| 3002, 3003 | AdamW version | fifths 2, 3 | lost when the machine was interrupted |
| 3100 | second AdamW version | fifth 0 | failed, not enough GPU memory |
| 3101 | second AdamW version | fifth 1 | finished |
| 3102 | second AdamW version | fifth 2 | stopped by me shortly after its start, because Muon had proved better; 3103 and 3104 were planned but not started |
| 3300 to 3304 | first Muon version with half of the background events, 8 networks | fifths 0 to 4 | finished (learning curve) |
| 3200 | 64 settings, first version | fifth 0 | stopped by me after 3 of 64 groups because it was too slow |
| 3210 to 3214 | 64 settings with 128 networks, first recipe of mixed events for all (`runs/next8_a`) | fifths 0 to 4 | finished: 5.360 on the main proxy |
| 3222 | the same | fifth 2 | finished (second seed) |
| 3230 to 3234 | the same with 256 networks (`runs/next9_a`) | fifths 0 to 4 | finished: 5.381, not better than 128 networks |
| 3230 | the same, plus 256 networks on new signal events (`runs/next11`), second half only | fifth 0 | stopped by me during its preparation, before any final network was trained: its density ratio for the new events had turned out to add as much noise as it removes error |
| 3210 to 3214 | **final program** (`runs/next13`): the 32 groups with the second recipe of mixed events; the 32 other groups are those of `runs/next8_a` with the same seeds | fifths 0 to 4 | finished: 5.354 on the main proxy |
| 3240 to 3242 | **final program** in one piece | fifths 0 to 2 | finished: 5.654, 5.358, 5.306 on the held-out fifths (first seeds: 5.633, 5.355, 5.273) |
| 3242 | final program, preparation only | fifth 2 | finished before the training of the same seed above: constants, mixed events and density ratios for the test of the mixing (README, section 8); no network for the score was trained |

Short technical tests with a few small networks (seeds from 1900) are listed in `trials.jsonl` and `log.md`.
