# Plan and checklist

Target: L3 (gain in eps of at least +10% over the matched reference at one-sided 95%, with all section-9 conditions), L4 if possible. Otherwise the best honest result with a full account.

**Fixed constraints**
- One network per seed (M = 1) and at most 715,040,256 training events per seed (the smallest budget of the published reference runs), so the published runs are a valid matched reference. A charge-conjugated copy of an event counts as an event processed. No averaging of networks or weights.
- Fit on the training file only, choose on the validation file only. Trials use seeds >= 1000; the final method and the reference seeds 1, 2, 3.
- No use of `/task/reference/standard/predictions_seed*.parquet` (predictions for test events) for anything.

**Why the public model can be beaten (hypotheses to test)**
1. Pair physics: invariant masses at detector resolution (D0, D+, K_S, pi0 ...), opening angles -> which tracks belong to the charm decay.
2. Vertexing: absolute impact parameters and two-track distances of closest approach can be derived from dx/dy/dz differences.
3. Particle identification as log-likelihood ratios instead of raw probabilities.
4. Symmetries: rotation invariance, charge conjugation (CP) -> effectively more data; the reference overfits after ~55 epochs.
5. A larger network, once 1-4 have removed the data limit.

## Checklist
- [x] Adapted TFlaT runner without test-file access; smoke test
- [x] Reference seed 1 trained to early stopping (21:40; 79 epochs, eps 0.43311)
- [x] Feature pipeline, GPU data store, fast training loop
- [x] First comparison: plain / no pairs / no vertex / full (8 epochs, full data)
- [x] M1 (by 2026-12-28 21:12): eps 0.4331 with the best weights of seed 1, evaluated at 20:09
- [x] Learning curve in the number of training events (what limits the result?)
- [x] Architecture and size scan; regularisation; learning rate; batch size
- [x] Multi-body (D -> K pi pi ...) features, pair states with triangle updates, candidates as tokens
- [x] Full-length runs for at least two seeds (M2 by 2026-12-29 21:12: at least +10% on validation): reached 2026-12-29 07:57 (+12.4%, seeds 1, 2, 3, 1302)
- [x] Freeze the method (2026-12-28 21:32, commit ac44800)
- [x] Reference seeds 2 to 7 (all finished, the last one on 2026-12-30 at 14:45)
- [x] Independent review of the frozen code (no leakage)
- [x] Final seeds 1, 2, 3, 1301, 1302, 1303; run without the 160 identification columns; ablation
- [x] submission/, README.md, statement_draft.md, manifest, curves, figure of D against <r> (final build 2026-12-30 17:27, last change of texts 17:50 or earlier, see `git log` in submission/; the pinned check.py accepts the folder once it is signed)

## Decisions (state 2026-12-28 22:15)
- **Method frozen at 21:32** (git commit ac44800 in `/workspace/final`; 3fad210 and 952ed9c change only predict.py: robust against infinite inputs, warning for 32-bit inputs, candidates chosen with 64-bit numbers): d 192, 6 layers, 8 heads, pair states 96, wide first pair layer 192;
  64 passes over the training file (60 at the constant rate, 4 of decay), 626.8M training events per seed (allowed: 715.0M). One network per seed, no teacher, no averages.
- **Independent review (subagent) finished 21:57: no leakage, no forbidden input, no bug that changes a prediction.** Its 12 points on packaging, documents and seeds are being worked in (log 21:58 to 22:15).
- **Submission seeds: 1, 2, 3, 1301, 1302, 1303** = every seed ever started with the final settings. 1301 (F1) and 1303 (F1b) were given up after the machine failure and are repeated from the beginning with the final program.
- **Matched reference: seeds 1 to 7** (decided before 4 to 7 were started). Reason: the check of a retrained reference seed uses the scatter of both groups together; mine scatters less, so with 3 reference seeds an honest claim fails that check in 15% of cases, with 7 in about 8%.
- Rehearsal of the evaluator's retraining: seed 1301 in an isolated copy of the code (`code/isolated_training.sh`).

## Timetable
| When (UTC) | GPU 0 | GPU 1 | GPU 2 | GPU 3 | GPU 4 |
|---|---|---|---|---|---|
| now | reference 2, 3 | final 1302 | final 1 | final 2 | final 3 |
| 12-29 06:30-08:30 | | then final 1303 | then cost figures, reference 4, 5 | then run without identification columns | then final 1301 (isolated) |
| 12-29 evening | about 19:30: TFlaT without identification columns (trial 1601, for comparison), 11 h | 16:50: reference 6, 7 | reference 4, 5 | 18:30: ablation | 18:30: ablation |
| 12-30 morning | from 06:15: ablation u13, then learning curve | reference 6, 7 (until about 14:00) | reference 4 (until about 08:15), then learning curve | ablation u14, then learning curve | ablation u12, u15, then learning curve; all until about 12:00 |
| 12-30 afternoon | packaging, README, statement, second review of the whole folder | | | | |
| until 12-31 09:12 | buffer | | | | |

## After a failure of the machine
`bash code/restart.sh` (once nothing runs any more): interrupted jobs go back to the head of the queue of their GPU, all workers and the scripts of the reference start again, every training continues from its last checkpoint. Then: log entry with times, lost steps, and the affected seeds (statement!).

## State at the end (2026-12-30)
All trainings, checks and documents are finished; nothing runs any more. No further seed with the final settings may be started, and `final/` and the networks in `submission/` must not be changed.

Left to the coordinator (README.md, section 9, and `submission/run_on_test.sh`):
1. Name of the submitter in the last line of `submission/statement.txt`.
2. `./run_on_test.sh <test file> <task package>`: test predictions of all networks and of the matched reference, hashes, score.
3. The number of test evaluations in `manifest.json` (`test_evaluations`, now 0).
4. Retraining of the method with a new seed (about 10.3 hours on one A100) and of one submitted TFlaT seed.
