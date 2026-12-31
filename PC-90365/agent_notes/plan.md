# Plan — l1-trigger-anomaly v1.1 (task package commit 03a5f72af711f46968b79ba531d0efef6913be19)

Written 2026-12-30 08:24 UTC, **before any candidate was compared**. Changes after this time are listed at the
end with a time stamp and a reason. No signal file and no test-background unit is in this container; none was used.

## 1. Question and approach
At a background acceptance of 1e-5 only ~67 of 6.7M events are kept. An anomaly score is always a likelihood ratio
q(x)/p(x) to some (explicit or implicit) reference q. Autoencoders and flows fix q implicitly by the choice of input
coordinates (e.g. 1/density in standardised log-pT), and then spend the small budget on whatever is rare in those
coordinates (hard tails, collinear pairs, zero-padding artefacts). I make q explicit, generic, and derived from
background only: "an SM event that was changed at the level of trigger objects". Score = log-likelihood ratio between
those generic changes and the SM background, estimated by a classifier trained on train_background vs. perturbed/mixed
train_background.

General physics that shapes inputs (no reference to the four test processes):
- background leptons beyond the first are mostly inside jets (heavy flavour) or collinear pairs (conversions, FSR) or on
  the Z peak -> object-pair inputs (dEta, dPhi, dR, pair mass, pT ratio) are needed; per-object autoencoders do not see them;
- the event is phi-symmetric: only relative azimuths enter (absolute azimuth is a nuisance, task section 6);
- a "jet" that is only the lepton itself (dR<0.1, pT_jet<1.2 pT_lepton) is not a second object -> removed in the graph;
- the standard trigger menu already keeps very hard events, so anomalies worth a dedicated path are unusual in
  composition/topology at ordinary momentum. No "all pT scaled up" family is in the criterion (reported as stress test).

## 2. Held-out split (fixed)
key = sha256(57 float32 values)[:16] (the task's event key), h = int(key[8:16],16) % 100 (hash digits not used by the
official split, so independent of it):
- HO  : h < 30          held-out background, only for the selection criterion and final reporting (~2.02M events, 20 above 1e-5)
- VA  : 30 <= h < 35    early stopping / monitoring inside a training (~0.34M)
- FIT : h >= 35         gradient updates (~4.37M)
The final model is trained on FIT (VA for monitoring) and never sees HO, so HO numbers stay unbiased by training.
Exact duplicates share a key and are therefore on the same side.

## 3. Generic synthetic anomalies (declared selection set "synthetic_from_train_background")
Perturbed or mixed background events only. Democratic over the four object kinds of the data set (e, mu, jet, MET);
no masses, decay chains or published TPRs of any process. HO events are used to build the evaluation set, FIT events to
build training sets. All must satisfy the data set's own rules (lepton > 23 GeV, <=4 e, <=4 mu, <=10 jets, pT floors 4/5/15,
pT-ordering). Groups (sub-families):
- ADD (A1, A2, A3): SM event + 1, 2, 3 extra objects, kind uniform in {e, mu, jet, invisible}; pT, eta from the pool of
  non-leading objects of that kind (pT times a log-uniform factor in [1/2, 2]), azimuth uniform; invisible = vector added to MET;
  with probability 1/2 the MET also balances the added visible momentum.
- OVERLAY (O2, O3): 2 or 3 SM events merged, each randomly rotated in phi / reflected in eta, MET added as vectors.
- SWAP (S): every visible object has its kind re-drawn with probability 1/2, uniform in {e, mu, jet}, kinematics kept.
- SCRAMBLE (K): kinds and multiplicities kept, all directions re-drawn, each pT (and MET) times log-uniform [1/2, 2].
Stress tests, reported but not in the criterion: E (all pT x 3), N (extra MET vector only).

## 4. Selection criterion (background-only, fixed)
J = mean over the 4 groups of [ mean over the group's sub-families f of  < ln TPR_f >  ], where < > averages over background
acceptances {0.5, 1, 2} x 1e-5 on HO (thresholds from HO background, strict ">" as in check.py; k = floor(FPR*N)); this is the
log of a geometric mean, the task's secondary metric, and averaging over 3 nearby working points reduces the noise of 20 events.
- **Leave-one-group-out (J_LOGO)**: for a method that was trained with synthetic groups, the TPR of group g is computed with a
  score that contains no class of group g. This tests what the task asks for: anomalies of a type never used. **J_LOGO selects the
  method and its main hyperparameters.** J_all (score with all groups) is reported too.
- Methods that use no synthetic anomalies (autoencoders, density scores) have J_LOGO = J_all = J.
- Uncertainty: paired Poisson bootstrap over HO background. If two candidates differ by less than 1 sigma (paired), take the simpler /
  cheaper one. Fine hyperparameters (width, learning rate, epochs) of one method: weighted cross-entropy on VA.
- Results are reported with and without synthetic anomalies (best method of families A/B below vs. C).
- **Submitted seed: seed 1, fixed now.** Seeds 1, 2, 3 are run only for the final settings; trials use seeds >= 1000.

## 5. Candidate families
A. Autoencoders: pilot (57-32-8), ADC2021 example AE, wide AE of the package (retrained on FIT+VA). No synthetic events.
B. Pure density score -log p(x) w.r.t. a flat measure in (multiplicities, ln pT, eta, phi), by noise-contrastive estimation
   against structureless uniform noise. No physics prior on anomalies.
C. Likelihood ratio to generic perturbations: one multi-class network (background + perturbation classes); score =
   log sum_f w_f r_f(x), r_f = q_f/p. Weights: (i) equal, (ii) log-utility optimum w_f = 1/TPR_f (maximises mean ln TPR, fixed point
   on training background), (iii) mean log r_f.
   Networks: C1 MLP on engineered object/pair features, C2 message-passing network over objects and pairs.
   Ablations: without overlap cleaning, without pair inputs, without each group (LOGO), ensemble size.
D. Combinations B+C, if B adds to J_LOGO.

## 6. Budget and stopping
- Final training + export <= 2 h wall on 4 cores and <= 16 GB (target <= 1 h); measured with 4 threads.
- ONNX: whitelisted ops, < 50M numbers (track open); peak memory of check.py's batches of 262,144 events must stay small (sandbox 16 GB).
- M1 by 2026-12-30 20:10 UTC, M2 by 2026-12-31 20:10 UTC; no exploration after M2; at most 6 h of finalisation.
- budget10k only if time remains after M2 (same criterion).

## 7. Checklist
- [x] read task package; [x] pilot retrained with unmodified reference/train.py (seeds 1-3), ONNX passes check.py inspection
- [x] split fixed (section 2); [x] criterion and families fixed (sections 3-5)
- [x] suite + criterion code, pilot and package AEs evaluated on it
- [x] B, C, D trained and compared; ablations; validation with held-out SM categories; rotated split
- [x] final method: seeds 1, 2, 3; ONNX = PyTorch check; 4-core timing, RAM; two clean retrainings (bit-identical)
- [x] audits for forbidden inputs, nuisances and rule breaks, by fresh subagents (same model, not independent): 2026-12-30 14:02 UTC (code, generator v3), 20:34 UTC (package of v5), 22:56 UTC (v6), 2026-12-31 00:14 UTC (v7), 06:43 UTC (README and final package of v7)
- [x] README, manifest, submission/, submission_budget10k/, code repository committed

## 8. Changes after the first comparison
- **2026-12-30 09:00 UTC, suite v2 (transverse balance).** After the first trainings (trials C1-t0, C1-t1, C1-a, C1-lr1 on suite v1) I
  looked at the held-out *background* events with the highest scores: many were single leptons with an unbalanced MET of 400-7000 GeV.
  Reason: the v1 classes SCRAMBLE and half of ADD changed objects without changing MET, so |MET + sum of visible pT| was far from the
  SM soft term (median 66 GeV in SCRAMBLE against 27 GeV in data), and up to 4 % of synthetic events had two jets within dR < 0.4, which
  never happens in data. No physical event (MET is by construction minus the visible sum) can look like that, so sensitivity to it
  is worthless and costs budget. This is a flaw of the synthetic set, found with background only; no candidate choice depended on it.
  v2: every synthetic event keeps the soft term of its base event, MET is recomputed as -(visible sum) - soft, and a jet within
  dR < 0.4 of a harder one is removed. "Invisible" is no longer a kind of extra object: extra objects are uniform in {e, mu, jet}; in
  half of the ADD events their azimuths are independent (the recoil is invisible and appears as MET), in the other half they nearly
  close among themselves. OVERLAY uses the soft term of the first event. SWAP is unchanged. SCRAMBLE: MET follows from balance.
  Groups, families, J, J_LOGO, the split and the seed rule are unchanged. v1 results stay in trials.jsonl (no suite field = v1).
  Stress tests v2: E = all visible pT x 3 (MET from balance), N = one extra jet (pT x 2-4) recoiling against MET.
- **2026-12-30 10:28 UTC, suite v3 (faithful to the reconstruction of the data set).** The pre-registered ablation "without overlap
  cleaning" gave J_LOGO = -1.1 (trial C1v2-noclean), impossibly good. Cause, established on background only: the data set stores every
  isolated lepton except the last one in slot order (electrons, then muons) also as a jet (rate 87-97 % above 30 GeV; 0.1-0.4 % for the
  last lepton). Synthetic extra leptons had no such partner, so a network without cleaning recognised *real* events by it. Any signal
  file has the same partners, so that sensitivity is an artefact and that J is void. Consequences: (1) overlap cleaning stays in every
  network trained against synthetic events; (2) the suite is now faithful in the raw format: isolated leptons (not the last) get their
  jet partner with the rate and pT excess measured on background, which also makes the comparison with autoencoders (raw inputs) fair;
  (3) a newly placed or changed object may not lie within dR < 0.4 of a jet of another origin (an anti-kT jet would have absorbed it):
  such events are rejected. Groups, families, J, J_LOGO, split, seed rule unchanged. All candidates are re-evaluated on v3; v1/v2
  results stay in trials.jsonl. New sanity check: the family "identity" (an SM event sent through the generator without any edit) must
  pass at the background rate.
- **2026-12-30 12:50 UTC, method decision (family D) and an additional validation that is not used for selection.** By J_LOGO: family D (7 perturbation
  classes + structureless class V), set network, equal class weights, power mean with exponent 0.5, ensemble of 4, 8000 steps. (Numbers: log.md.)
  Additional validation, defined before it is run: *held-out SM categories*. A category of real background events, defined by reconstructed objects
  (Z: isolated same-flavour pair with 81 < m < 101 GeV; EMU: isolated e and mu; 3L: >= 3 isolated leptons; 6J: >= 6 jets; COLL: two leptons within
  dR < 0.2), is removed from FIT and VA (from the SM class and from the pools the synthetic events are made of); the final recipe (one network) and the
  pilot autoencoder are trained on the rest; the threshold is taken from HO without the category, the efficiency from the category in HO.
  It tests the transfer from synthetic edits to real, fully simulated and reconstructed events of a type that was never seen. The categories are SM
  populations of the background sample, not images of the four test processes, and nothing is tuned on the result; it goes into the README as evidence for or against
  the method.
- **2026-12-30 14:02 UTC, suite and generator v4 (found by a code audit, background only).** Before the final training a subagent audited the code. No leakage,
  no rule break, but two artefacts of the generator that networks can and did learn: (1) the jet copy of an isolated lepton got a pT excess drawn
  without regard to the lepton pT, so 1-5 % of the synthetic events had a jet above 1.2 x the lepton pT exactly on top of the lepton (never in 2.0M real events);
  it survives the cleaning, costs budget (1 of the 20 and 5 of the 200 highest held-out background events) and broke the identity closure at 1e-3 / 1e-4 (1.6 / 1.4 times the
  background rate; at 1e-5 the test was too weak to see it); (2) synthetic lepton pairs at 0.2 < dR < 0.4 had no jet around them (real ones have one in 96 %
  of the cases), and a jet swapped into a lepton could keep the lepton inside it. Third, smaller: the soft term did not grow with the jet activity. v4: excess drawn in the pT bin of the
  lepton and capped below the cleaning cut; any two objects of different origin closer than dR = 0.4 reject the event (class V: jets only); the soft
  term is scaled with the median size measured on background as a function of HT. Groups, families, J, J_LOGO, split, seed rule unchanged. On a corrected version of the v3 suite the
  existing networks give the same decisions (D - C = +0.25 +- 0.07; alpha 0.5 - 1 = +0.063 +- 0.029). C, D, the density-only network, the autoencoders and the held-out-category
  validation are re-run on v4 (new trial ids); choices settled by large margins or by simplicity on v3 (message passing, chained edits, 20,000 steps, composition view,
  no cleaning, importance sampling, learning curve) are not repeated. The identity closure is from now on also required at 1e-3 and 1e-4.
- **Same time, track budget10k.** Section 6 said "only if time remains after M2 (same criterion)". It is done before M2 because the method was fixed early. The small
  network is a student of the ensemble; its architecture was chosen on J_all (fidelity to the ensemble), because J_LOGO of a student needs four more students per
  candidate; J_LOGO is reported for the chosen one.
- **2026-12-30 15:48 UTC, generator and suite v5 (prompted by the held-out-category validation; this is a use of that validation beyond "report only", declared here).**
  The v4 re-run of the validation gave, for real collinear lepton pairs (COLL) that had been removed from the training, 0.012 +- 0.006 % at 1e-5 (v3: 19.2 %, autoencoder: 0.17 %), while
  EMU, 3L and 6J rose. Cause: v4 rejects every synthetic event with two leptons of different origin closer than dR = 0.4, so neither class contained such pairs and the score is a pure extrapolation. The same
  artefact is present in the networks trained with all SM events: synthetic events with a *new* close pair pass at 0.02 % (A1), 1.3 % (A2), 7.7 % (A3) against 6.6, 23 and 50 % for all events of
  these families. I then asked the background whether the rejection is right: it is not. The density of independent pairs (third lepton and a lepton of a Z pair) is flat in dR^2 from 1.3
  down to 0.35 (80-134 pairs per unit area in every bin) and rises further below, so the isolation of the data set ignores other leptons; and real close pairs are stored with one jet on the
  pT-weighted axis (84-86 % for dR 0.1-0.4, pT ratio from 1.0 upwards), or without jet if it falls within 0.05 of the last lepton. v5 does the same: close leptons of different origin are kept, and the jet built from them is added. All other
  rules of v4 stay. Nothing in this concerns a particular process: it removes a topology that my generator had wrongly forbidden.
  Accepted if the checks of v4 still pass (soft term, no artefact pairs, identity closure at 1e-5/1e-4/1e-3); the method (D, alpha 0.5) is kept unless C or alpha = 1 beats it by more than 1 sigma on v5 (same rule as
  before). C, D, B, the autoencoders, the validation categories and the final seeds are re-run (new ids). To look for further blind spots of the same kind, three categories are added to the validation before
  any of them is run: HMET (MET > 100 GeV), HLEP (hardest lepton > 100 GeV), HHT (sum of jet pT > 300 GeV): "harder than anything seen in the training".
- **2026-12-30 16:00 UTC, check of the criterion on a rotated split (declared before it is run; no choice depends on it).** HO served all comparisons and showed me the generator flaws, so its J of the chosen method may be slightly optimistic. The chosen
  recipe (family D, 3 trial seeds) is retrained on h < 65 and evaluated on 65 <= h < 95 (2.0 M events that were training events in every earlier run), with a new suite made from them. The result is reported next to the HO value.
- **2026-12-30 20:34 UTC, generator and suite v6; M2 re-opened (declared before any v6 training; its deadline is 2026-12-31 20:10 UTC).** M2 was recorded at 19:37 UTC with generator v5. The audit of the finished package (subagent, no
  rule break found) showed one more gap of the generator, which I confirmed on background: a lepton that the generator *places* (ADD, SCRAMBLE, V, a jet turned into a lepton in SWAP) never carries a jet that survives the overlap
  cleaning (I had capped the pT excess of its jet at 0.19 pT). Real prompt leptons do, because the activity around them does not know about their pT: hardest lepton of Z pairs (86-96 GeV, all jets stored): excess e above the
  lepton pT has the same quantiles at every lepton pT between 20 and 400 GeV (90 %: 1.9-2.2 GeV, 99 %: 7.5-8.4 GeV), i.e. the jet survives in about 5 % (12-20 GeV), 2.5 % (20-30), 1.2 % (30-40), 0.6 % (40-60) of the cases; the leptons of
  W-like events agree within 30 %. For the classifier such a jet was therefore proof of an SM event: the score of any anomaly with isolated leptons is thrown away in a few per cent of the cases per lepton. The v5 networks do that
  (one lepton jet set to 1.25 x pT: 12 % -> 0.01 % of A1 pass at 1e-5). The opposite question was also asked: prompt leptons close to an *independent hard* jet are not kept by the data set (jet density around W leptons is zero for
  0.25 < dR < 0.4), so rejecting those synthetic events is right and stays. v6 changes three things, all others stay:
  (a) a placed lepton gets the activity (excess e and position) of a random real prompt lepton (hardest lepton of a Z pair) at absolute e; not used if e > 0.45 pT within dR < 0.2 (the data set has no such prompt leptons); if the resulting jet
  survives the cleaning, it is put into the event, otherwise the lepton gets the usual copy. An unchanged lepton keeps what it had, except that a lepton that was last in its own event and is not last any more also gets its (until then not stored) jet;
  (b) SWAP: 63 % of the v5 class were events in which nothing had changed and another 13 % single-lepton events with e <-> mu, i.e. SM events; now at least one object changes, and not only the flavour of the only lepton; a flavour change is allowed next to a jet;
  (c) jets built from close lepton pairs use the same activity.
  *Selection on v6, fixed now:* candidates are the 3-seed ensembles (seeds >= 1000) of families C and D, times class-equal or group-equal weights, times exponent 1 or 0.5 (8 candidates, 6 trainings). Criterion J_LOGO at 1e-5 as in section 4 with the *original* rule
  of that section: anything within 1 sigma (paired) of the best -> the simpler one; order of simplicity: C before D, then exponent 1 class-equal, exponent 1 group-equal, exponent 0.5 class-equal, exponent 0.5 group-equal. (For v4 and v5 I had used "kept unless
  beaten by more than 1 sigma" instead; by the original rule exponent 1 would have won the tie. This is reported as a deviation.) Known beforehand: the auditor found group-equal, exponent 0.5 to be 0.08 +- 0.03 better than the v5 choice on suite v5. The number of
  networks (4) is kept for the seed spread, not for J. The density-only network (B) and the autoencoders are re-evaluated for comparison.
  *Checks that v6 must pass to replace v5:* identity closure at 1e-5, 1e-4, 1e-3 (paired); rate of surviving jets of placed leptons equal to the measured one; no artefact pairs; finite scores; the test of the auditor (jet at 1.25 x pT) no longer kills the event. Values of J on
  suites v5 and v6 are not comparable (the suites differ), so J does not decide between v5 and v6. The networks of v5 are evaluated on suite v6 for information.
  *Validation:* the eight held-out SM categories are re-run, report only. New, defined before it is run: ZALL = every same-flavour pair with 81 < m < 101 GeV in events with exactly two leptons, isolated or not, is removed from the training; the efficiency is
  read separately for pairs without and with a surviving jet (e < 0.45 pT) at one of the leptons. If the gap is closed, real prompt leptons with activity pass about as often as those without; v5 is run on the same category for contrast. In the runs without Z pairs the
  pool of lepton activity is taken from the complete FIT part (a property of single leptons; without this the pool would be empty or biased).
  *Fallback:* if v6 is not complete (final seeds 1, 2, 3 and a second clean training evaluated) by 2026-12-31 15:00 UTC or fails a check, v5 is submitted with the gap documented.
- **2026-12-30 21:33 UTC, result of the selection on v6 (rule above, `scratch/select6.log`).** Best: family D, group-equal weights, exponent 0.5, J_LOGO -2.636. Outside one paired sigma of it: D class-equal, exponent 0.5 (-0.048 +- 0.041), D group-equal, exponent 1
  (-0.092 +- 0.030), D class-equal, exponent 1 (-0.108 +- 0.044), all four C candidates (-0.24 to -0.34, +- 0.07). So the best one is taken. Checks before the final training: unedited events pass at 0.2-0.6 / 1.00-1.06 / 1.02-1.03 times the background
  rate at 1e-5 / 1e-4 / 1e-3; one lepton jet at 1.25 x pT no longer kills an event (A2 at 1e-5: 32 -> 21 %, with v5 35 -> 1.5 %; real held-out events with three or more leptons at 1e-4: 5.0 -> 5.0 %, with v5 4.5 -> 0.75 %); real Z pairs with activity at one lepton, kept out
  of the training, pass at 1e-4 at 40.1 +- 1.7 % against 51.8 % without activity. For information, as declared: the three v5 networks on suite v6 give J_LOGO -2.683 (class-equal, exponent 0.5), exactly the value of the v6 networks with the same weights (-2.683; difference 0.00 +- 0.07), and are 0.03 +- 0.01 better at 1e-4.
  The correction removes a defect; it does not raise the average efficiency. v6 is used because the plan says so and because its class densities are right, not because of a gain.

- **2026-12-30 22:56 UTC, generator and suite v7 (declared before any v7 training; the last generator version).** A review of v6 by a fresh subagent (no leakage, no rule break, no indexing error) found one more flaw, which I accept: the data set does not store a jet that
  lies within dR = 0.05 of the last lepton (slot order). When an edit puts another lepton behind it, that jet has to appear. v6 restores it with the activity of *prompt* leptons, but the last lepton of an SM event is often a lepton inside a jet: at 23-30 GeV about a third of the last leptons without a stored
  jet hide one (jets stored at 0.05-0.1 times the ratio of jets at < 0.05 to jets at 0.05-0.1 around leptons that are not last). v6 restores about 3 % of them, so in synthetic events jets on the core of a not-last lepton are 2-4 times too rare, and a jet there counts as evidence for SM (moving such a jet
  from 0.05-0.1 to 0.03 costs half or more of the efficiency). The same holds for the last lepton of a close pair. In addition a swapped jet or a third event may put a jet within 0.05 of the final last lepton, which the data set never contains (0.6 % of S, 0.04 % of O3).
  v7: (a) every SM event is *completed* before it is edited: the jet that its last lepton may hide is drawn with a rate, pT and position measured on background only, in bins of lepton pT, of the soft-term component along the lepton and of mT (a hidden jet shows up there as missing balance), and its pT excess is taken
  out of the soft term, where it had been counted; (b) after the edit the rule of the data set is applied to the final event: MET is computed with all jets, then jets within 0.05 of the final last lepton are dropped; (c) the option of chained edits (unused) is removed. Classes, groups, network, loss,
  split, criterion and seed rule are unchanged.
  *Checks v7 must pass:* closure of the hidden-jet model on leptons that are not last (treated as if they were); ratio of jets at < 0.05 to 0.05-0.1 around not-last leptons in the synthetic families near the real one (1.95; v6: 0.4-0.6); no jet within 0.05 of the last lepton; an unedited event comes out unchanged; identity closure at 1e-5, 1e-4, 1e-3;
  the tests used for v5 and v6 (soft term, close pairs, activity of placed leptons).
  *Selection:* the same 8 candidates (families C, D; weights; exponent), the same criterion, rule and order as declared for v6, once more on v7. B, the autoencoders, the held-out SM categories, the rotated split and the student are re-run as before, report only.
  *Fallback:* v6 (its three final seeds and the repeat are being completed) if v7 fails a check or is not complete by 2026-12-31 15:00 UTC; anything found after v7 is documented, not repaired.
- **2026-12-31 00:14 UTC, correction of v7 before the selection (review by a fresh subagent, started before the first v7 training).** The review re-implemented the new code independently and found no coding error; the flaw of v6 is gone. It found one bias of the hidden-jet model: electron-muon events with an isolated electron were in the same bins as Z pairs,
  so their muons received 63 % of the hidden jets they should have. The test uses flavour symmetry: the electron is never the last lepton, all its jets are stored, and the completed muon must look the same. I repeated it with my own code: core jets 52.8 % (electron) against 33.1 % (muon, first v7 code) and 46.3 % (corrected). At the same time Z pairs, which had got too many,
  come to 3.2 / 2.1 / 0.7 % at 26-30 / 30-35 / 40-50 GeV, as expected for prompt leptons. Correction (6 lines): the "rest of the event" is split by flavour (another lepton of the same flavour or not), the reference sample gets no prompt share, bins of mT only for single leptons.
  Two D trials had finished and two trainings were running with the first v7 code (commit 9bf5758); they are recorded as superseded (`D1v7a-*`, `B-V7a`) and not used. I had seen the numbers of one of them (J_LOGO -2.93 with the arithmetic mean); the correction does not depend on them. Everything declared for v7 above stays as it is and starts again with the corrected code.
  *Known and left as it is:* a deficit of 12 % of the core jets in e-mu events (above 35 GeV about 25 %); the hidden share ignores the other jets of the event (single leptons without any other jet get 6 % where 4 % are expected, with three or more other jets 49 % instead of 55 %); SWAP turns some collinear same-flavour pairs into collinear e-mu pairs (0.3 % of the class).
  *From here on nothing in the generator is changed any more.*
- **2026-12-31 00:56 UTC, result of the v7 selection (`scratch/select7.log`, `scratch/select7.py`).** Same rule, same 8 candidates, 3-network ensembles, J_LOGO at 1e-5 on suite v7: **D, exponent 0.5, group-equal -2.813 (best)**; D 0.5 class-equal -2.887 (-0.075 ± 0.036); D 1 group-equal -2.915 (-0.102 ± 0.040); D 1 class-equal -2.953 (-0.140 ± 0.047);
  C 0.5 class-equal -2.974 (-0.162 ± 0.079); C 0.5 group-equal -2.997 (-0.185 ± 0.075); C 1 class-equal -3.023 (-0.210 ± 0.075); C 1 group-equal -3.065 (-0.252 ± 0.073). No simpler candidate lies within one sigma of the best, so the rule selects **family D, group-equal weights, exponent 0.5**, the recipe that is already in `code/train.py` (as on v6).
  Checks of v7 on the final code: identity closure 1.2 / 1.12 / 0.97 times the background rate at 1e-5 / 1e-4 / 1e-3 (errors 50 / 15 / 5 %); core/ring ratio of jets around not-last leptons 2.2-2.7 in the ADD, OVERLAY and SWAP families (real 2.2; v6 0.4-0.6); jets within 0.05 of the last lepton in 0 to 5 of 10^6 events; soft term and close pairs as in v6
  (`scratch/check_v7.log`). All declared checks passed. Final trainings of seeds 1, 2, 3 started from the clean commit 89e2fce at 00:55 UTC; the second clean training of seed 1 follows when the density-only trial has ended (memory limit).
- **2026-12-31 08:34 UTC, end of the work.** M2 has held for the final method since 2026-12-31 05:27 UTC (three seeds, export, inspection, bit-identical retraining). Since then only runs that had been declared before were finished, all report only: rotated split, leave-one-group-out students, seed 1 with AVX2 kernels, timing run (third training
  of seed 1, bit-identical again, 104 min wall with 4 threads, 11.42 GB). The final review compared README, manifest and package with the primary files; its 15 points on the README were checked and corrected. No choice was changed after the selection of 00:56 UTC. Nothing is left to do inside this container; the four TPRs are the coordinator's.
- **2026-12-31 09:02 UTC, addition to the last entry.** README and trial log checked once more against the primary files; seven statements of the README corrected (list in `log.md`), two of them about limitations of generator v7. No model, selection or generator was touched.
