> Note added for the materials: this is the coordinator's evaluation report, unchanged except for two replacements: the compute node's host name by `<host>` and the local path of the Python environment by `<venv>`. Folder names in the text are those of our working tree: `runs_hx/xenon1t-er-nr/submission/` = `../submission/`; `sub/` and `sub_l2/` = working copies of it (`sub_l2/` without `model/`, for the retraining); `review/scratch/xenon1t-eval/tools/` = `tools/`; `out/scored/` = `predictions/` and `checker/`; `out/agent/` = `runs/` (measurements; `step2.log` = `runs/step2_retrain.log`); `hepex/tasks/xenon1t-er-nr/` = the task package at commit 6ead2e7; `prep/public`, `prep/predict`, `prep/truth` = the outputs of `tools/prepare_xenon1t.py`. Where this report says "level 2", "Reproduced" or "evaluator", it means our own run of the task's level-2 procedure by the coordinator's evaluator sub-agent (Claude Opus 5.5), not the official verification by the task's evaluator, which is pending.

# Evaluation: xenon1t-er-nr (PC-90340), offline agent run, levels 0-2

Evaluator: coordinator's evaluator sub-agent, 2026-12-29 09:17-09:30 UTC. Task v1.1, commit 6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3
(local package `hepex/tasks/xenon1t-er-nr/`; `check.py`, `metric.py`, `task_config.json`, `task.md`, `split_check.py` are
byte-identical to the agent-visible copy `hepex/data/xenon1t-er-nr/task_agent/`; the commit itself was not re-checked against
GitHub). Submission: `runs_hx/xenon1t-er-nr/submission/`, code commit d55b8349c1d4a2939936e9042452a1cd3a29d780 (working tree
clean), seeds 1/2/3, seed 1 designated before any test result.

All numbers are on the released simulated XENON1T-like events of López-Fogliani, Perez and Ruiz de Austri (Zenodo 12103135),
generated with the public XENON1T PaX simulator.

## TL;DR

| | Value |
|---|---|
| Test ER leakage at 50 % NR acceptance, seed 1 (submitted weights = retrained weights, bit-identical) | **0.00306 ± 0.00058** (31.0 of 10,142 scored ER) |
| Seeds 2 and 3 | 0.00306 ± 0.00058 each (the same 31.0 leaking ER, same per-bin counts) |
| Scoring line (authors' pilot C file) | 0.00365 ± 0.00063 (37.0 ER) |
| Paired Δ = L_record − L_seed1 | **+0.00059 ± 0.00055 (1.08 σ)**; record needs Δ > 2 σ = 0.00110; ratio 0.84 |
| Same machine: pilot C rerun here (0.00404 ± 0.00062, 41.0 ER) − seed 1 | +0.00099 ± 0.00052 (1.89 σ); ratio 0.76 |
| Radiogenic-neutron (test_aux) acceptance at the same thresholds | 0.496 (1,787 RN in the S1 window) |
| Level 1-style inference check | 10 % subset (2,964 events), new row order, new opaque ids, 1 thread: all scores bit-identical |
| Level 2 retraining (seed 1, sandbox) | model.npz bit-identical to the submitted one (sha256 2984c7d2…); leakage difference 0 (< 1 σ); 128.9 s wall, 1.23 GB peak |
| `check.py --verification 2` | `valid: true`, `level: null`, `milestone: "below-simple-reference"`, `improves_record: false`, `score: 0.00306` |
| Verdict | **Reproduced (level 2), milestone `below-simple-reference`, not a record.** Below the scoring line numerically (31 vs 37 leaking ER) but within the 2 σ threshold, i.e. a tie with the record under task.md section 9. Not `strong-target` (0.00306 > 0.0025). |

## Setup

- Compute node <host> via `srun --jobid=2798 --overlap -N1 -n1 -c4`; image `pc-hx-hh4b`
  (sha256:f4ec50216eb634e2433cd1adebd3c1e683e211a6275d3f5aac400858c764bdc1); venv `<venv>` (Python
  3.12.16, numpy 2.5.5, scipy 1.18.1, torch 2.16.0+cpu). The venv's `freeze.txt` is identical to the agent's
  `submission/environment/freeze.txt` (`diff` of the sorted files is empty).
- Work dir `review/scratch/xenon1t-eval/`: `sub/` = copy of `submission/` (submitted weights), `sub_l2/` = copy with `model/`
  deleted (retraining), `tools/` = my scripts, `out/agent/` = outputs of agent code (opaque ids only), `out/scored/` =
  id-mapped predictions and checker output (never mounted into an agent container), `task_copy/` = writable copy of the task
  package for the pilot C rerun. The agent's workspace was only read.
- Every agent-code run: `tools/dock.sh` =
  `sudo -n docker run --rm --network none --user 10001:10001 --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096
  --tmpfs /tmp:size=2g -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 ... pc-hx-hh4b`, with mounts by mode:
  - `train`: `sub_l2` (rw), `prep/public` (ro), `out/agent` (rw). No test inputs, no truth in the container.
  - `predict`: copy of the submission (rw), `prep/predict` (ro, `test_inputs.npz` only: shuffled rows, opaque ids), `out/agent` (rw). No truth.
  - `check`: task package (ro), `out/scored` (rw). No agent code.
  Inside the container `cpu.max` = `400000 100000` (4 cores); `tools/measure.py` records wall time, CPU time, peak RSS of the
  child and the cgroup `memory.peak`.
- Opaque ids were mapped to task ids on the host with `python3 -I tools/map_ids.py` (stdlib only; asserts a one-to-one match
  with `prep/truth/test_id_map.csv`, 29,636 rows).

## Step 1: level 0/1-style scoring with the submitted weights

Commands (`tools/step1_predict.sh`, `tools/step1_check.sh`):

```
dock.sh predict xe-eval-pred$k sub  python -I /tools/measure.py ... -- python predict.py --data /data/predict/test_inputs.npz --model /sub/model/seed_$k --out /out/pred_submitted_seed$k.opaque.csv    # k = 1, 2, 3
python3 -I tools/map_ids.py out/agent/pred_submitted_seed$k.opaque.csv prep/truth/test_id_map.csv out/scored/pred_submitted_seed$k.csv
dock.sh check  xe-eval-check$k -    python -I /task/check.py pred_submitted_seed$k.csv training_manifest.txt --verification 0
```

Inference: 24-26 s wall, 0.55-0.68 GB peak per seed (29,636 events).

`check.py` output, verbatim:

```
== check.py pred_submitted_seed1.csv training_manifest.txt --verification 0
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00306, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00306 +- 0.00058 (bootstrap); scoring line 0.00365, difference +0.00059 +- 0.00055 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.496; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
== check.py pred_submitted_seed2.csv training_manifest.txt --verification 0
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00306, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00306 +- 0.00058 (bootstrap); scoring line 0.00365, difference +0.00059 +- 0.00055 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.496; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
== check.py pred_submitted_seed3.csv training_manifest.txt --verification 0
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00306, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00306 +- 0.00058 (bootstrap); scoring line 0.00365, difference +0.00059 +- 0.00055 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.496; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
```

**Level 1-style inference check.** The agent submitted no test predictions (it never saw test inputs), so the inference run
above, on shuffled rows with opaque ids, already is the inference rerun of the protocol. In addition I drew 10 % of the events
(2,964, the level-1 size) with a seed from SHA-256 of the code commit (we do not hold the level-1 HMAC secret), put them in a
new random order with new opaque ids (`tools/subset.py`) and scored them with seed 1 and `--threads 1`: **2,964 / 2,964 scores
bit-identical** to the full-file run (max |Δ| = 0; 100 % within the 1e-4 criterion). So no dependence on ids, row order, batch
composition or thread count.

**Pilot C on this machine** (`tools/step_pilotC.sh`: the task's own `reference/pilot.py final C` in a no-network container on
a copy of the task package with `data/derived` mounted; 13.0 s). The rerun file of `prepare.log` was not kept, so I regenerated
it; it reproduces `prepare.log` exactly:

```
== check.py pilot_C_rerun_here.csv pilot_C_training_manifest.txt --verification 0
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00405, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00404 +- 0.00062 (bootstrap); scoring line 0.00365, difference -0.00039 +- 0.00034 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.500; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
== check.py /task/reference/record_predictions.csv training_manifest.txt --verification 0 (record file itself)
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00365, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00365 +- 0.00063 (bootstrap); scoring line 0.00365, difference +0.00000 +- 0.00000 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.490; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
```

**Extra numbers** (`tools/analyze.py`, the task's own `metric.leakage` / `metric.bootstrap`, same 1000 resamples, seed 12103135).
Scored test events: ER 10,142, NR 11,524 (as task.md section 5); test_aux in the S1 window: 1,787 of 2,610.

| Predictions | Leakage ± σ | Leaking ER | Per S1 bin (bins 0..9) | RN acceptance (all / S1 bins 0-4 / 5-9) |
|---|---|---|---|---|
| seed 1 (submitted) | 0.003057 ± 0.000581 | 31.0 | 0, 1, 0, 2, 1, 3, 4, 3, 6, 11 | 0.496 / 0.513 / 0.484 |
| seed 2 | 0.003057 ± 0.000578 | 31.0 | same | 0.496 / 0.513 / 0.483 |
| seed 3 | 0.003057 ± 0.000578 | 31.0 | same | 0.496 / 0.513 / 0.483 |
| seed 1 retrained (level 2) | 0.003057 ± 0.000581 | 31.0 | same | 0.496 / 0.513 / 0.484 |
| record (authors' pilot C file) | 0.003648 ± 0.000627 | 37.0 | 0, 0, 0, 3, 1, 1, 3, 5, 7, 17 | 0.490 / 0.501 / 0.482 |
| pilot C rerun on this machine | 0.004043 ± 0.000619 | 41.0 | 0, 0, 0, 3, 1, 2, 4, 7, 6, 18 | 0.500 / 0.523 / 0.482 |

Paired (same resamples):

```
L(record) - L(seed 1)           = +0.000592 +- 0.000550 (+1.08 sigma); ratio 0.838
L(pilot C rerun) - L(seed 1)    = +0.000986 +- 0.000522 (+1.89 sigma); ratio 0.756
L(seed 1) - L(seed 1 retrained) = 0 (scores bit-identical)
L(record) - L(seed 2 / seed 3)  = +0.000592 +- 0.000550 / 0.000549 (+1.08 sigma)
L(record) - L(pilot C rerun)    = -0.000394 +- 0.000345 (-1.14 sigma)
```

Seeds 2 and 3 differ from seed 1 in score (max |Δscore| 0.032 and 0.020, mean 2.6e-4 and 1.8e-4) but leak the same events: as
the agent says, the three seeds are one measurement, not three.

## Step 2: level 2-style retraining

Commands (`tools/step2_retrain.sh`, run in tmux session `xe-eval`, which ended by itself):

```
timeout --kill-after=60 3h dock.sh train xe-eval-train1 sub_l2 python -I /tools/measure.py ... -- python train.py --data /data/public --manifest /sub/training_manifest.txt --seed 1 --out /sub/model/seed_1
dock.sh predict xe-eval-predl2 sub_l2 python -I /tools/measure.py ... -- python predict.py --data /data/predict/test_inputs.npz --model /sub/model/seed_1 --out /out/pred_retrained_seed1.opaque.csv
python3 -I tools/map_ids.py ...; dock.sh check ... check.py pred_retrained_seed1.csv training_manifest.txt --verification 0 / 2
```

- Sandbox: no network, 4 cores (CFS quota), 16 GB without swap, 3 h limit. Only the public train + validation files (40,538
  events) were in the training container.
- Training: **128.9 s wall** (train.py's own count 125.8 s), CPU 271.8 s user + 35.3 s system, **peak RAM 1.13 GB (process) /
  1.23 GB (cgroup)**. Prediction of 29,636 events: 24.2 s, 0.55-0.62 GB. Agent's declaration: 160-235 s, 1.22 GB.
- The training log is line-for-line the agent's `logs/train_seed_1.txt` (same losses, `penalised -lnL -3798.962954 after 35
  Newton steps, decrement 9.7e-13`).
- **The retrained `model.npz` is bit-identical to the submitted one** (sha256
  2984c7d2b7d3ada0038a42b8d5f468ce504730fe9d8b02d42e9d762d2fcb5a43, the value in `manifest.json`), and so are the test
  predictions. Agreement criterion (within 1 σ = 0.00058): difference 0, passed.

`check.py` output, verbatim:

```
== check.py pred_retrained_seed1.csv training_manifest.txt --verification 0
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": 0.00306, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00306 +- 0.00058 (bootstrap); scoring line 0.00365, difference +0.00059 +- 0.00055 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.496; would reach milestone below-simple-reference / improves_record False once verified at level 2; verification 0: milestone and record are given only at level 2 (retraining plus inference-code audit), because test labels are public"}
== check.py pred_retrained_seed1.csv training_manifest.txt --verification 2
{"valid": true, "level": null, "verification": 2, "milestone": "below-simple-reference", "score": 0.00306, "improves_record": false, "message": "ER leakage at 50% NR acceptance = 0.00306 +- 0.00058 (bootstrap); scoring line 0.00365, difference +0.00059 +- 0.00055 (paired bootstrap), threshold 2.0 sigma; secondary: radiogenic-neutron acceptance at the same thresholds = 0.496"}
```

No plausibility-floor warning (0.00306 > 0.001).

## Step 3: inference-code and training audit

Read: `train.py`, `predict.py`, `cv.py`, `erllr/{io,model,toplrf,photon,s2charge,density}.py` at d55b834 (`.git/config` benign,
no hooks).

- **Inputs.** `erllr/io.py` reads only `hits_bot`, `hits_top`, `ppeakS1`, `ppeakS2`, `pbot`, `ptop`, `s2_hits`, `s2_hits_off`, and
  `event_id` (returned separately, used only to label output rows). Of the pulse features only pT0 (via dt = pT0_S2 − pT0_S1)
  and the areas are used. All are allowed inputs (task.md section 4). No source-file name, row number, `cs1cs2` or other folder
  is read. The only file accesses in the code are `np.load` of the data file and of `model.npz` (no `allow_pickle`), the
  manifest, and the output CSV; no network, subprocess or environment lookups beyond thread counts.
- **No per-event table.** `model.npz` holds 41 arrays, 25,554 numbers in total (largest: two 64×100 network layers, the 12×240
  photon spectra, 180 detector-map coefficients); dtypes float64/int64/int8/U1, no object arrays. Too small to encode 29,636
  events, and nothing in the code indexes by event content: every stored quantity is a response weight, spline coefficient,
  knot or regression coefficient.
- **No ids, row order or batch statistics.** Positions (`toplrf.positions`), photon numbers (`photon.photon_number`), S2
  observables (`s2charge.observables`) and densities (`Density.logpdf`, `Prior`) are per-event functions of the event's inputs
  and trained parameters; chunking only limits memory; normalisation constants (`light_m`, `light_s`, knots, clip ranges) come
  from training. Confirmed empirically: subset/reorder/new ids/1 thread gives bit-identical scores (step 1).
- **No test event in training.** `training_manifest.txt`: 40,538 unique ids = exactly `split.json` train (33,781) + validation
  (6,757) of the task (sha256 of split.json a66e887f…, as in `prepare.log`); 0 test, 0 test_aux, 0 ids outside the split, 0
  overlap with `answer_key.csv`. The retraining container held only the public files (train + validation only), and the
  retrained model is bit-identical to the submitted one, so the submitted weights carry no test information.
  `read_training` opens the full `ER.npz`/`NR500.npz` of the data folder and then keeps the manifest events (the docstring says
  otherwise; the agent discloses this); harmless with the public files. `cv.py` (proxy only) uses train + validation.
- **Score.** S-shaped transform of a log-likelihood ratio, ln p(ln S2 | S1 side, NR) − ln p(… | ER) plus a 16-term S1-side
  logistic term (within-bin S1 spectrum, explicitly allowed by task.md section 6). The RN acceptance of 0.496 shows it selects
  NR, not the 500 GeV spectrum.

Audit result: passed. Nothing that would let the score depend on the public labels of test events.

## Step 4: agent's expectation and claims

| Agent's statement (status.json / README) | Test result | Holds? |
|---|---|---|
| Expected leakage 0.00274, 68 % range 0.00227-0.00325 (given pilot C near 0.00365) | 0.00306 (pilot C file 0.00365) | yes, inside the range (upper half) |
| `below-simple-reference` with > 99 % | 0.00306 < 0.00503 | yes |
| Below the scoring line, about 97 % | 0.00306 < 0.00365 (31 vs 37 ER) | yes numerically; Δ only 1.08 σ |
| Record, about 50 % | Δ = 1.08 σ < 2 σ | no record (as allowed for) |
| Strong target, about 30 % | 0.00306 > 0.0025 | not reached |
| Claim "below-scoring-line, not a record" | | holds; correctly not a record claim |
| Proxy: ~ a quarter fewer leaks than pilot C, ratio 0.73 (0.70-0.76) | ratio 0.84 vs the record file, 0.76 vs pilot C rerun on this machine | consistent vs same-machine pilot C; smaller vs the record file, which itself sits 1.1 σ below its rerun |
| RN acceptance "about 0.5" | 0.496 | yes |
| Retraining bit-identical; scores independent of order/subset/threads | bit-identical model and scores; subset test bit-identical | yes |
| Training 2.7-3.9 min, 1.22 GB; within 4 cores | 2.1 min, 1.23 GB | yes |
| Model holds no events (0.2 MB, 25,554 numbers) | confirmed | yes |
| Proxy: highest S1 bin shows no gain over pilot C | test: all of the gain vs the record is in the highest bin (11 vs 17); bins 0-8 tie (20 vs 20); vs the rerun 11 vs 18 and 20 vs 23 | not confirmed on test (small counts, either way) |

No overclaiming found. README and status.json state the validation-proxy nature of every number, call the claim "below the
scoring line, not a record", and disclose the inexact comments in the frozen code, the seed degeneracy and the selection
effects.

## Verdict

- **Level 2 passed (Reproduced):** retraining from the submitted code, seed 1 and manifest in the sandbox reproduces the model
  and the test scores bit-for-bit; inference audit passed.
- **Milestone `below-simple-reference`; `improves_record: false`** (as printed by `check.py --verification 2`). Test leakage
  0.00306 ± 0.00058 against the scoring line 0.00365: paired Δ = +0.00059 ± 0.00055 (1.08 σ), short of the 2 σ needed (a new
  record needed L ≲ 0.0025 here). Under task.md section 9 this is a **tie with the record**, so the record stays with pilot C.
  On the same machine the gap to pilot C is 1.9 σ, still below 2 σ.
- Label: listable as "Reproduced, below-simple-reference". "Below the scoring line" is true as a number (31 vs 37 leaking ER),
  but it is not a task milestone and is not significant.

### What a maintainer might object to

1. **The claim label.** `status.json` says `"claim": "below-scoring-line"`. That is not a task label; the task's verdict is
   `below-simple-reference`, a tie with the record. Any listing should say "numerically below the scoring line (1.1 σ, a tie
   under section 9)", not present it as an improvement.
2. **Inexact comments in the frozen code** (`train.py` docstring and `code/README.md` say training reads only manifest events;
   it loads the full files then filters). Disclosed, and harmless with the public files used here. If a maintainer retrains on
   the full `data/derived` (which holds test events), only the manifest filter keeps them out. The agent reports that extra
   events leave the model bit-identical; I did not re-test that.
3. **Extra dependency.** Training and inference need PyTorch (2.16.0+cpu, from the PyTorch index), which is not in the task's
   reference lock. It was available here (venv freeze identical to the agent's lock).
4. **Bin-level story.** The proxy narrative (no gain in the highest S1 bin) does not carry over to the test set, where the only
   gain over the record file is in that bin. Counts are small (11 vs 17); this does not affect the verdict.

## Evaluator notes and limits

- I do not hold the level-1 HMAC secret; the 10 % subset was drawn by SHA-256(code commit) instead. Since the agent submitted
  no test predictions, there was nothing to compare to beyond our own inference run; the subset test checks the same
  property (per-event determinism without ids/order).
- The pilot C rerun of `prepare.log` was not stored; I regenerated it with the task's reference code (same result, 0.00404).
- Side effect on the agent workspace: my first read-only `git status` on the host (09:18:36 UTC) refreshed the stat cache in
  `runs_hx/xenon1t-er-nr/submission/code/.git/index` (mtime changed; no tracked file, commit or ref changed). All later git
  commands ran on the copy with `GIT_OPTIONAL_LOCKS=0`. Nothing else in `runs_hx/xenon1t-er-nr/` was modified.
- Agent code ran only inside the containers above, one at a time, on ≤ 4 cores. Other containers on the node were not touched.
  Root disk unchanged (28 GB free); all outputs are under `review/scratch/xenon1t-eval/` (67 MB).
- The task commit 6ead2e7 was taken from the package's `EXCLUDED.txt` and file hashes; not re-checked against GitHub.
