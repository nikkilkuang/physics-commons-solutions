Report of the review sub-agent (package review of 07:43 UTC, 2026-12-29; same model as the author, so not independent), copied unchanged from the session transcript.

The headline numbers are right, and I found no bug or rule break in the code at HEAD (d55b834), including the changes since 0601c68. Nothing below changes the claim. Correct findings 1-6 before hand-in. Put corrections to code comments (finding 12) in README.md, not in a commit, because the official runs and all documents cite d55b834.

FINDINGS, most serious first

1. /workspace/README.md:90-91, "The gain is everywhere". Misleading.
   - Only halves of S1, drift time and radius were tested, and only in 1-AUC.
   - In the task's metric the last S1 bin (50.8-70 PE), which holds 21 of the 48 leaks, shows no visible gain. Pilot C leaks 22/23/21 there (difference to seed 0: 1 +- 3.4).
   - In bins 1-9 it is 27 against 41/46/43. The package's own output shows this (/workspace/explore/out/gain_where.txt:2).
   - Correction: "1-AUC is 12-28 % lower in every S1 bin. At 50 % acceptance the gain comes from S1 below 51 PE; the last bin shows none."

2. /workspace/README.md:95-96 and /workspace/log.md:44, no correction needed "anywhere". Too strong where it matters.
   - The fitted densities predict 37.1 leaks, but 48 are seen (/workspace/explore/out/pit2_v3b.txt:7-9; my own integration agrees).
   - The excess sits at drift time above 450 us (17 against 9.0) and S1 above 50.8 PE (21 against 12.2). Everywhere else it is 19 against 19.3.
   - Each region has P of about 0.01 before counting the regions examined, so this is a hint, not proof.
   - README.md:134-135 gives the totals but not the location.
   - Correction: limit the claim to the bulk and name the two regions.

3. /workspace/submission/attempt_log.md:3 and /workspace/README.md:176, "every configuration tried". Not true.
   - The earlier review scored 15 variants of the chain on the proxy (45-53 leaks, /workspace/review/out/chain_var.txt) and the alternative optimum (50 leaks, multistart.txt).
   - None is in trials.jsonl, although README.md:132-133 quotes the 50.
   - I add one more: the final method plus S2-top photon counting, 48 leaks.
   - Correction: log them or restrict the sentence. A learning-curve study was also started in /workspace/explore at 07:37. If it is logged, regenerate the counts 318/228 wherever they appear.

4. /workspace/log.md:24, S2-top photon counting "not significant, dropped". Wrong.
   - The only saved output says +1.09 +- 0.32, or 3.4 sigma (/workspace/explore/out/s2circ.txt:10). On all events I get 7.3 sigma.
   - README.md:109-111 ("added nothing measurable") is still right, because the S2 correction already covers the effect. Then 0.7 sigma remain, and the class log-loss changes by 0.000004 +- 0.000016. Nothing in the package shows that.
   - Correction: mark the log entry and cite /workspace/review2/out/topcount.txt.

5. /workspace/README.md:174, column "score" is the log likelihood ratio, also "for the references". Wrong for the references.
   - The pilot C files hold probabilities (0.00005 to 0.999). The band file holds minus the corrected log10(S2/S1) (-3.78 to -0.38).
   - Correction: say so.

6. /workspace/README.md:31, upper end 0.0032. It should be 0.0033.
   - /workspace/explore/make_readme.py:11 rounds an already rounded 0.00325. The exact value is 0.003254, and log.md:49 has 0.0033.
   - In line 32, "48 %" is too precise; my simulation gives 51 %. Write "about half".

7. /workspace/README.md:120-123, "62 % ... is recombination and energy spread". This is a remainder.
   - /workspace/explore/noise_budget.py:30 takes 1 minus the other terms, so all unmodelled noise is in it.
   - The electron-gain term is left out, although it is as large as the remaining area noise (1.6 %). Removing it as well takes the leakage ratio from 0.93 to 0.82.
   - Correction: "the remaining 62 % (recombination, energy spread and anything not modelled)", and list the gain term.

8. /workspace/README.md:59-60, lower rows "differ by less than their errors". Wrong for line 73: 61 against 48, 2.4 sigma paired (my refit).
   - Line 73 is also mislabelled. /workspace/explore/ablation2.py:16 removes the position only from the densities and the S1-side term. Photon number and diffuse share still use it.
   - Correction: exempt the row and relabel it to match.

9. /workspace/README.md:21-23. The three seeds leak the same 48 events, so they are not independent confirmations. Say so.

10. Seeds in /workspace/trials.jsonl.
   - Entries 3, 4, 5 and 138 (pilots A, B, C and M1) used seed 0, against the ">= 1000" rule. README.md:25 discloses only pilot C.
   - Entries 307-312 score the official seed-1 file but are logged as seed 1000 (/workspace/explore/add_pilotC.py:19).
   - Entries 265-268 say "pipeline v2" but used v3 features (label hard-coded in /workspace/explore/lab2.py:48).
   - Correction: disclose the seeds and add notes.

11. /workspace/log.md, superseded entries without a mark. Mark each one.
   - Line 31 "unique optimum" is withdrawn only in line 39.
   - Line 44 says "at most ~1e-5"; the measured value is 2.4e-7.
   - The noise budget in line 12 is replaced in line 42.
   - Line 39 lists review findings 1-7 and 9, but not 8. The review's report is not kept, so "all fixed" (README.md:130) cannot be checked.

12. Comments in /workspace/submission/code that are not true.
   - train.py:5 and README.md:12-13 there say training reads only the manifest events. erllr/io.py:66 loads the whole files and then selects. That is harmless here, but with files containing test events it would conflict with the level-2 audit (/task/task.md:207). Tell the coordinator.
   - erllr/density.py:187 says the term "does not move the bin thresholds". They move by +0.9 (first bin) to -0.8 (last bin).
   - README.md:7 there says "about 2 min". The official runs took 160-235 s.

13. Small items.
   - /workspace/plan.md:14 and 16 are unticked. Line 20 promises a selection-bias estimate that README.md:143 does not give.
   - /workspace/status.json mixes 0.00534/0.00427 with 0.00535/0.00428.
   - README.md:30 "Milestone M2" is undefined. The task's own milestone below-simple-reference (< 0.00503), which the expected result would meet, is not mentioned.
   - README.md gives no ratio to the band (0.60, 3.95 sigma in manifest.json).
   - /workspace/submission/environment/freeze.txt pins torch 2.16.0+cpu, which to my knowledge needs the PyTorch CPU index. Name it.

CHECKED AND RIGHT
With my own code I reproduced these numbers, on which README, manifest, status and proxy_results agree: 14,980 ER and 17,372 NR; 48 leaks and 0.00321 +- 0.00045 per seed; pilot C 63/69/64; band 80; ratios 0.76/0.70/0.75 at 2.5/3.5/2.8 sigma; averaged ratio 0.73 +- 0.06; 1-AUC 16.43/19.34/23.81. The seed-to-seed change, NR acceptances, joint fit with pilot C and the counts in all three figures are also right. The coefficients of the six S2 observables agree between ER and NR (chi2 10.7 for 6), though the saved evidence tests other observables. One training from a clean clone (seed 1000) took 174 s and 1.14 GB and is bit-identical to the package's rehearsal. predict.py reproduces the three mock files byte for byte and handles a single event, reversed rows, other ids and NaN. Training manifest, hashes, commit, package versions and entry counts are consistent.

NOT CHECKED
The official out-of-fold scores cannot be regenerated, because the fold models were not kept and a rerun is forbidden. They match trial seed 1000 within the seed scatter (median change 0.003). I also could not check any test-set number, retraining on a really different processor, the citations, or whether the evaluator has PyTorch. log.md changed at 07:33 during my check (time markers added), and I read the new version. My scripts and outputs are in /workspace/review2.
