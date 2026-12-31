> Note added for the materials. This is the evaluation report of the evaluator sub-agent of our coordinator (Claude Opus 5.5), unchanged except for three replacements: the compute node's host name by `<host>`, the local path of the Python environment by `<venv>`, and the name of the shared file system by "the shared file system". **Where this report says "verification 1", "verification 2", "2, all runs", "evaluator", "Verdict" or "confirmed", it means our own run of the procedure of task.md section 7 and README section 5 (by this sub-agent), not the official verification by the task's evaluator, which is pending.** No level counts before that (task.md section 7). Folder names in the text are those of our working tree: `runs_hx/cms-hh4b/` = the agent's workspace, whose `submission/` is `../submission/` (there with the completed manifest and without the weights and the test and shift predictions) and whose `README.md`, `plan.md`, `log.md`, `status.json`, `trials.jsonl`, `negative_results.md` and `statement_draft.md` are in `../agent_notes/`; `review/scratch/hh4b-eval/` = the evaluator's work folder, whose `tools/` is `tools/`, whose `seeds.txt` is `seeds.txt`, whose `out/check/*.txt` are in `checker/` and whose `out/l2train/`, `out/l2pred/times.txt`, `out/v1/times.txt` and `out/v1b/times.txt` are in `runs/`; `sub/` = a write-protected copy of `../submission/` as the agent left it; `l2/` = the code-only copy used for the new trainings (= `../submission/model/{model.py, network.py, requirements.txt}` and `../submission/training/*.py`); `eval/{v0, v1, v1b, r1, v2}` = the directories that check.py scored (not included); `hepex/tasks/cms-hh4b/` = the task package at commit 1c39a759; `prep/public`, `prep/predict`, `prep/truth` = the folders made by its `prepare.py`; `runner/run_one_hx.sh` = our launcher of the offline run. **Three points have changed since the report was written.** (1) Manifest fields: the report filled `test_evaluations`, `signed_by` and `date` with placeholders in its check directories only. The submission in these materials has `test_evaluations` 1, `signed_by` "Nikki Kuang" and `date` 2026-12-31 (manifest SHA-256 d8bd74de371d5e801ae7e6991b9b3cfbf92c36f71bd4dac3074f9cdb99cf4970). check.py at verification 0 on that completed copy prints the same lines as `checker/v0.txt` (`checker/v0_completed_manifest.txt`). (2) Record: the report could not see the present record holder. It is #14591 (mean A = 5.495634, accepted on 2026-12-30 with the status AI-checked). The upper bound of the new runs, U = 5.7212, is not below it, so under the record rule of task.md section 7 and SCORING.md section 7 this result is **not a record**. The `--record 6.418` line (`checker/v2_record6418.txt`) uses the value of the task's reference as an illustration only; with `--record 5.495634000996265` check.py prints `"improves_record": false` (`checker/v2_completed_manifest_record14591.txt`). (3) The report says that the task commit was not re-checked against GitHub: that was done while this submission was drafted (the git blob hashes of all 31 files of the local package equal those of `tasks/cms-hh4b` at commit 1c39a759cb3cd87a045edd455a543259600f3a3c; folder tree ef9f2765).

# Evaluation: cms-hh4b (PC-91175), offline agent run, verifications 0, 1, 2 and "2, all runs"

Evaluator: the coordinator's evaluator sub-agent, 2026-12-30 15:55 to 19:50 UTC.

- **Task:** v1.3, package commit 1c39a75 (`hepex/tasks/SOURCE.txt`). The local package `hepex/tasks/cms-hh4b/` was used as it is. I did
  not re-check the commit against GitHub.
- **Submission:** `runs_hx/cms-hh4b/submission/`, not changed. All work was done on copies in `review/scratch/hh4b-eval/`.
- **Agent's data:** the agent never had test data. Its container mounted only `prep/public` and the task package
  (`runner/run_one_hx.sh`, case cms-hh4b).
- **Posting:** nothing was posted anywhere.

This work uses CMS open data (record cms-93965, DOI 10.7483/OPENDATA.CMS.WWHU.D4ON). It is not a CMS result.

## TL;DR

| | Value |
|---|---|
| Package (Step 1) | 19/19 manifest hashes match. The code equals the frozen code of the final runs. Seeds 1, 2, 3; `final_runs` 3; `networks_per_run` 128. No code reads test, shift or truth data |
| Verification 0 (shipped `val.npy`; `test.npy` and `shift.npy` made by me from the shipped weights) | **A = 5.4052**, σ 0.2146, s_r 0.0405, **U = 5.7647**; check.py milestone **L2** (preview) |
| Verification 1 | val, test and shift re-made in separate processes. `val.npy` is **bit-identical** to the shipped files. Same numbers as verification 0 |
| Rule 9; other batch size and row order (`--batch 2500 --shuffle 20261230`) | Shift copies differ from their originals by at most 3.3e-7 sd (limit 0.01). The variant gives the **same limits to 6 decimals** (0.0000%; limit 0.1%), largest score change 3.3e-7 sd |
| Submitted runs, seeds 1 / 2 / 3 | 5.3731 / 5.3917 / 5.4506; mixed 5.8132 / 5.8485 / 5.8542 |
| Agent's expectation | 5.26 ± 0.15, "L2 safe", "L3 about 40%". **Measured 5.405** (+1.0σ). L2 holds; L3 is not reached |
| New seeds (drawn 15:59:54, before any training) | **1278475288, 398860067, 1823693641**. SHA-256 of the shipped `manifest.json`: `1997e039b1ba1cb11505da6934e7c35b66ae671873377fb39dfad0ba8e2aecab` |
| Verification 2, single repetition (seed 1278475288) | **Λ′ = 5.3599, −0.84% against the submitted mean** (allowed +5%), ≤ 6.7: **accepted** |
| **Verification 2, all runs** (new seeds; these decide) | 5.3599 / 5.4230 / 5.3582. **A = 5.3804**, σ 0.2037, s_r 0.0370, **U = 5.7212**. Mixed 5.8454. **−0.46%** against the submitted runs. check.py: `"verification": 2, "milestone": "L2"` |
| L3 conditions on the new runs | transfer (network) ✓, changed conditions ✓ (softjets keeps 11.6%, 8.1% needed), mass ranges ✓, `l3_evidence` ✓. **Only U fails: 5.7212 > 5.5.** It would need A ≲ 5.16 |
| Cost of one new run (3 in parallel, one A100 40 GB each, 16 CPUs and 128 GB shared) | **10,900 / 10,901 / 10,911 s wall (3.03 h)**; agent 2.8 h. Peak GPU memory 23.5 / 23.4 / 22.2 GiB. Peak host memory (PSS of each run's process tree) 20.4 / 20.5 / 20.1 GiB. Whole container 62.0 GiB (cgroup peak, page cache included). Prediction 11 to 13 min per run (val + test + shift) |
| Code audit (Step 4) | No tables, maps, event lists or hashes. Nothing recognises validation or test events. No weights written as text; no use of number formats. Every constant has a stated, ordinary origin. Training makes everything from `prep/public` and ran in my container with only code, seed and `prep/public`, without network |
| Claims (Step 5) | No overreach. "L2 safe" holds. The L3 chance (40%) and "L3 is a matter of one or two percent" were too optimistic: the test σ is 4.0%, the agent assumed 3.3%. Every proxy is labelled as a proxy |
| **Verdict** | **L2, confirmed at "2, all runs"** (A = 5.380, U = 5.721; 16.2% below the reference 6.418). **Not L3, not L4.** Valid. Record-eligible: it meets the transfer condition and all three L3 conditions, and with `--record 6.418` check.py says `improves_record: true`. Whether it **is** the record depends on the present holder R, which I could not see from here; it would need R > 5.7212 |

## New seeds (recorded before the first new training)

Drawn 2026-12-30 15:59:54 UTC with `python3 -I -c "import secrets; print([secrets.randbelow(2**31-5)+4 for _ in range(3)])"`.
They are also in `review/scratch/hh4b-eval/seeds.txt`, which was written at 15:59:54 and then write-protected. The first new training
started at 16:12:29.

| | |
|---|---|
| seeds, in this order (the first is the single repetition) | **1278475288, 398860067, 1823693641** |
| SHA-256 of `submission/manifest.json` as shipped (test_evaluations, signed_by, date still null; no test/shift predictions) | `1997e039b1ba1cb11505da6934e7c35b66ae671873377fb39dfad0ba8e2aecab` |
| SHA-256 of the completed manifest of the scored submission (`eval/v0` = `eval/v1`) | `5034d2ef34c2c1794af39268687d4fc2eb7455856d5a56d7186b2d3f1c1c6f6a` |
| SHA-256 of the manifest of the three new runs (`eval/v2`) | `20d6d3e7974f75520588742957d13c7f0d67e0fb2047b16632760087d3982732` |

## Setup

**Machine and software.**
- Compute node <host>, reached via `srun --jobid=2798 --overlap -N1 -n1 -c2`.
- Image `pc-hx-hh4b` (f4ec50216eb6).
- Venv `<venv>` (Python 3.12.16, torch 2.16.0, numpy 2.5.5, lightgbm 4.7.0), mounted read-only at `/opt/venv`.
- GPUs 0, 1 and 7 (A100-SXM4-40GB), idle before each step. GPUs 2 to 6 belong to Belle II and were never used. GPU 3 was idle at
  15:55, but the Belle II container lists it, and by 19:15 it held 24 GB, so I left it alone.
- Other containers on the node were not touched. I stopped only containers I had started, and all of them used `--rm`.

**Containers.** All come from `tools/dock.sh` and share these flags:
`sudo -n docker run --rm --network none --user 10001:10001 --cpus 16 --memory 128g --memory-swap 128g ... pc-hx-hh4b`.

| Mode | Code that runs | Mounts | Other flags |
|---|---|---|---|
| `predict` | agent code | submission copy **read-only** at `/sub`; task package (ro, `run_model.py`); `prep/public` (ro); `prep/predict` (ro); `/out`. No truth | `--gpus device=0,1,7`, `--pids-limit 4096`, tmpfs `/tmp` |
| `train` | agent code | code-only copy `l2/` at `/sub` (rw, the weights go to `/sub/model`); `prep/public` (ro); `/out` and `/tmp` on the shared file system. No `prep/predict`, no truth, no task package, no network | `--gpus device=0,1,7`, `--pids-limit 8192 --shm-size 64g`, as in the agent's own container (`runner/run_one_hx.sh`). The brief said 4096; I used the agent's value so that the repetition runs in the agent's conditions. The peak was 587 PIDs |
| `check` | task code only (`check.py`, `scoring.py`, my `tools/analyze.py`) | task package (ro); `prep/truth` (ro); my check directories | check.py only hashes and reads score files; no agent code is executed. `conformance/run.py` passes 127 of 127 cases in this container |

**Work directory** `review/scratch/hh4b-eval/` (6.7 GB):

| Path | Content |
|---|---|
| `sub/` | write-protected copy of `submission/` |
| `l2/` | the code-only copy for the new trainings: `model/{model.py, network.py, requirements.txt}` and the nine `training/*.py` (SHA-256 equal to the manifest). The shipped weights, `seed_*/val.npy`, `training/log.txt` and `manifest.json` were never copied into it |
| `out/v1`, `out/v1b`, `out/l2pred` | predictions |
| `out/l2train` | training logs, `times.txt`, `usage.txt` |
| `out/check` | check.py outputs and reports |
| `eval/{v0, v1, v1b, r1, v2}` | the directories that check.py scores (hard links) |
| `tools/` | my scripts |

**Filled-in manifest fields.** The agent left three fields open. I filled them in only in my check directories (`tools/build_dir.py`):
- `test_evaluations`: 1 (my evaluation; the agent never evaluated the test set);
- `statement.signed_by`: "offline agent run runs_hx/cms-hh4b (AI agent); field filled in by the coordinator evaluator, the agent left it open";
- `statement.date`: 2026-12-30.

Files are hashed as the task's `make_manifest.py` does. For `eval/v2`, `notes` holds the three true seeds, as SCORING.md section 8 asks.
Nothing else is changed.

## Step 1: package checks

**Hashes.**
- All 19 files of `manifest.json` match their SHA-256 (`tools/verify_manifest.py`). There is no extra file and no link.
- The ten code files also match `runs/submission_code.sha256`. The agent wrote that file before the final runs started at 12:29:48, and
  the code files have the mtime 12:29.
- The weights match `logs/final_weights.sha256`.

**Seeds and runs.**
- `training.seeds` is [1, 2, 3], `final_runs` is 3 and `networks_per_run` is 128.
- `training/log.txt` holds exactly three runs, `--seed 1`, `--seed 2` and `--seed 3`. Each shows `661576 training events` and
  `done, 128 of 128 networks`.
- Each weights file holds 64 structures, 128 PairingNet networks and 59,897,792 float32 parameters, plus the weight 1/128 per network and
  the five fitted calibration constants. Nothing else is in the file, and every state dict matches PairingNet exactly
  (`tools/inspect_weights.py`, `weights_only=True`).

**No other complete runs.**
- In `trials.jsonl` (666 rows), seeds below 1000 occur only for the three final runs and for two tests without training.
- The logs show 13 more trainings on all 661,576 events (`logs/e2e*.txt`, seeds 1901 to 1905 and 2147483647). These are end-to-end
  program tests with 12 groups of 60 steps, not complete runs with the final settings.
- The hold-out trainings (seeds 3210 to 3214 and 3240 to 3242) leave out a fifth of the training events, are declared, and are not
  submittable.

**No access to test, shift or truth data.**
- The code reads only `{path}/train_*` and `{path}/val_*` (`np.load` in `training/data.py`), plus the weights in `model/model.py`.
- No code reads `predict/`, `truth/`, `mixeddata`, environment variables or the network.
- Validation events appear only in `train.validation_loss`, which prints a number.

## Step 2: verification 0 and 1 (submitted weights)

Commands. `tools/pred_in.sh` runs in a `predict` container, one GPU per seed, each set in its own process; check.py runs in a `check` container:

```
CUDA_VISIBLE_DEVICES=g python -I /task/run_model.py --model /sub/model --seed k --prep /data --out /out/v1/seed_k --sets {val|test|shift} --device cuda
CUDA_VISIBLE_DEVICES=g python -I /task/run_model.py --model /sub/model --seed k --prep /data --out /out/v1b/seed_k --sets {val|test|shift} --device cuda --batch 2500 --shuffle 20261230
python /task/check.py --prep /prep --submission /eval/v0 --verification 0 --report /out/v0.json     # shipped val.npy + my test.npy, shift.npy
python /task/check.py --prep /prep --submission /eval/v1 --verification 1 --report /out/v1.json     # all three made again
python /task/check.py --prep /prep --submission /eval/v1b --verification 1 --report /out/v1b.json   # other batch size and row order
```

- **Time and memory.** One set took 219 to 259 s per seed, including about 150 s to load the 128 networks. The GPU held 3.8 GB.
- **Bit-identical val.** The re-made `val.npy` is bit-identical to the shipped file for all three seeds (`cmp`). So `eval/v0` and
  `eval/v1` hold the same bytes, and their check.py outputs agree number for number.
- **Other batch size and row order.** With `--batch 2500 --shuffle 20261230` the largest score change is 3.3e-7 sd for val, test and
  shift. All limits agree with the default run to 6 decimals.

check.py output at verification 1, verbatim. Verification 0 and the variant v1b give the same lines; v0 differs only in
`"level": "Self-reported", "verification": 0`.

```
seed_1: limit 5.3731 (statistics only 3.8938), mixed 5.8132; size of the shape terms 1.80%; bins 19
   s 2.52 1.15 1.36 1.31 1.38 1.18 1.36 1.41 1.17 1.28 1.33 1.29 1.16 1.19 1.53 1.26 1.35 1.34 1.32
   b 51.8 43.7 74.4 91.9 105.5 122.8 170.4 232.4 226.5 302.2 407.2 451.9 589.1 805.2 1128.6 1416.6 2525.7 4581.5 28393.9
seed_2: limit 5.3917 (statistics only 3.9068), mixed 5.8485; size of the shape terms 1.78%; bins 19
   s 2.46 1.22 1.42 1.25 1.43 1.16 1.24 1.44 1.33 1.25 1.19 1.35 1.10 1.27 1.47 1.27 1.41 1.27 1.34
   b 51.3 43.8 78.7 86.3 114.9 119.9 163.5 227.4 248.3 305.4 377.6 482.0 583.2 799.1 1064.6 1425.6 2576.4 4499.5 28473.5
seed_3: limit 5.4506 (statistics only 3.9236), mixed 5.8542; size of the shape terms 1.83%; bins 19
   s 2.44 1.22 1.45 1.24 1.46 1.12 1.32 1.26 1.39 1.22 1.36 1.22 1.19 1.24 1.41 1.33 1.33 1.31 1.36
   b 51.6 45.4 77.5 85.0 120.3 115.1 171.0 203.3 257.9 298.9 425.1 439.3 590.7 792.4 1047.1 1505.1 2460.3 4522.9 28512.5
primary: mean 5.4052, statistical error 0.2146, scatter of runs 0.0405, upper 95% bound 5.7647
mixed: mean 5.8386, statistical error 0.1685, scatter of runs 0.0222, upper 95% bound 6.1183
gain over the trees: primary 0.3918, mixed 0.4244, transfer condition met; against the network reference (for L3, L4 and records) met
changed simulation, model unchanged: scale 6.1103 (reference 7.33), resolution 5.6020 (reference 6.695), softjets 5.9160 (reference 6.67) - condition met
four-jet mass, statistics only: low 18.9031 (reference 20.021), middle 5.4447 (reference 6.104), high 6.1700 (reference 6.925) - condition met
side result, statistics only (the score of version 1.2): 3.9081 +- 0.0804, mixed 4.2887
data equivalent with uncertainties: A = 5.4052 is worth 1.40 times the data of the network reference; at the upper 95% bound 1.23 times
PREVIEW ONLY: L2 does not count before the training is repeated with new seeds and the code is read
{"valid": true, "level": "Predictions rerun", "verification": 1, "milestone": "L2", "score": 5.405158468165609, "improves_record": false, "rule": null, "message": "upper 95% bound 5.7647; PREVIEW ONLY: L2 does not count before the training is repeated with new seeds and the code is read"}
```

check.py printed no warning: no bin moved by more than two places, and there was no KS warning.

**Shift consistency (rule 9).**
- In `shift.npy`, the copies of the 165,303 validation events differ from their originals by at most 1.6e-7 standard deviations of
  `val.npy`. The copies of the 245,082 three-tag test events differ by at most 3.3e-7.
- The limit is 0.01, and no copy is above it.
- 165,299 to 165,301 and 245,071 to 245,078 of the copies are bit-identical.

**KS spread val/test** (check.py warns above 2.5): three-tag 0.68 to 0.74, top 0.96 to 1.04, signal 0.75 to 0.82. The task's references
reach at most 1.01.

**L3 at verification 0/1.** The side conditions are all met, but U = 5.7647 > 5.5 (see the table in Step 3).

**Agent's expectation.** It expected a test limit of 5.26 ± 0.15, "L2 safe", and L3 with about 40%. The measured limit is 5.405, which
is +0.145, or +1.0 of its σ.
- *Statistical error.* The agent assumed about 3.3% (U ≈ A + 0.28, "L3 needs a mean of about 5.22"). The test sample gives 4.0%. The
  reference has 2.9%.
- *Size of the gain.* On test the gain over the published reference is 15.8%. This equals the agent's main proxy against its own copy
  of the reference (15.5%; 15.3% with the second seeds), and is larger than its validation gain (10.7%).
- *Why the estimate was low.* The agent's "best estimate" assumed that the original reference is 4% worse than its copy. The test fits
  better with its scenario "original as good as my reproduction" (5.46 ± 0.14, L3 chance 4%).

## Step 3: verification 2 (single repetition and all runs)

**Training.** `tools/train_in.sh` ran in a `train` container. Each run used the agent's final-run command (`code/build_submission.sh`):

```
cd /sub/training && CUDA_VISIBLE_DEVICES=g OMP_NUM_THREADS=4 python -u train.py --seed K --prep /data --out ../model --device cuda --workers 3
```

- The three runs (K = 1278475288 on GPU 0, 398860067 on GPU 1, 1823693641 on host GPU 7) started together at 16:12:29, one per GPU,
  as the agent's final runs did (`code/final_start.sh`).
- They shared 16 CPUs and 128 GB.
- `tools/sampler.py` recorded, every 30 s, the RSS and PSS of each run's process tree and the used memory of every GPU.

**Result of the training.**
- All three runs finished at 19:14 with rc 0. None was stopped or restarted.
- No group failed or was retrained. Each run logged `done, 128 of 128 networks with 64 structures`, and the logs contain no `WARNING:`.
- The code in `l2/` is unchanged (SHA-256 before and after). The only new files are the three `model/weights_seed<K>.pt`, which have
  the same structure as the shipped ones.
- Several printed numbers match the agent's log to the printed digits: the calibration constants (122.48 GeV, 20.22 GeV, 0.01064,
  56.88, 0.00145), the smooth signal weights (effective number 19,509 → 37,820), and the mixing selection (623,474 events, 0.9539).
- Other numbers match within the expected scatter:
  - recipe-1 bank: 2.004 to 2.006 M mixed events kept, effective number 372,613 to 380,766 (agent 383,036);
  - density-ratio losses: 0.6587 to 0.6618 (agent 0.6592 to 0.6608).

**Cost per run.** The agent's numbers are from its log and `logs/final_usage.txt`.

| Seed | Wall time | Peak GPU memory (30 s samples) | Peak host memory, PSS of the process tree | RSS sum of the tree |
|---|---|---|---|---|
| 1278475288 | 10,900 s (3.03 h) | 24,021 MiB | 20,932 MiB | 67,634 MiB |
| 398860067 | 10,901 s | 23,975 MiB | 20,961 MiB | 67,949 MiB |
| 1823693641 | 10,911 s | 22,763 MiB | 20,537 MiB | 67,674 MiB |
| agent, seeds 1 / 2 / 3 | 10,130 s to `done` (2.8 h) | 26,563 / 25,323 / 22,797 MiB | – | 17,595 / 17,604 / 17,594 MiB (main process and its direct children only) |

- The whole container reached a cgroup memory peak of 62.0 GiB, page cache included. The PID peak was 587.
- My RSS sums count shared pages once per process, including the compile workers, so PSS is the better number.
- The runs were 7.5% slower than the agent's. The loss is only in the first compiled blocks: the scouts took 114 s instead of 36 s,
  and the first density-ratio block 513 s instead of 402 s. Later blocks ran at the agent's speed (378 s against 379 s per 10 networks;
  group 59: 562 s against 563 s). My `/tmp`, and with it the torch.compile cache, started empty. The agent's was warm from its dress
  rehearsal.

**Predictions of the new runs.** I made them as in Step 2, with `--seed K`, from `l2/` mounted read-only. They ran at the same time as
the variant of Step 2 on the same GPUs, which affects their timing only: 332 + 627 + 383 s per run.

Check directories:
- `eval/r1` holds the first new run (val, test, shift).
- `eval/v2` holds the three new runs as `seed_1..3`, with the new weights, the code, the new training log and the true seeds in `notes`.

Commands:

```
python /task/check.py --prep /prep --submission /eval/v1 --verification 2 --repeat /eval/r1 --report /out/repeat.json
python /task/check.py --prep /prep --submission /eval/v2 --verification 2 --submitted 5.405158468165609 --report /out/v2.json
python /task/check.py --prep /prep --submission /eval/v2 --verification 2 --submitted 5.405158468165609 --record 6.418   # illustration only
```

**Single repetition** (first new seed, 1278475288). The output is that of verification 1 above, plus these lines, verbatim:

```
repeated training: limit 5.3599, -0.84% against the mean, allowed +5%, and at most 6.7 for L2: accepted
L2 counts only if the repeated training was accepted, or if these are the three new trainings, and the code was read
{"valid": true, "level": "Training rerun", "verification": 2, "milestone": "L2", "score": 5.405158468165609, "improves_record": false, "rule": null, "message": "upper 95% bound 5.7647; L2 counts only if the repeated training was accepted, or if these are the three new trainings, and the code was read"}
```

Rules 5, 6 and 9 hold for the repeated run (largest copy difference 1.6e-7 sd), and there is no warning.

**All runs** (three new trainings; these decide). check.py output, verbatim:

```
seed_1: limit 5.3599 (statistics only 3.8936), mixed 5.8224; size of the shape terms 1.77%; bins 19
   s 2.48 1.24 1.37 1.28 1.35 1.23 1.26 1.42 1.31 1.18 1.33 1.26 1.11 1.30 1.55 1.24 1.29 1.36 1.32
   b 50.8 47.1 72.1 93.2 106.6 122.6 159.9 240.2 245.0 293.2 389.2 462.0 564.5 828.9 1117.1 1428.9 2447.8 4587.0 28465.2
seed_2: limit 5.4230 (statistics only 3.9138), mixed 5.8683; size of the shape terms 1.81%; bins 19
   s 2.43 1.23 1.40 1.30 1.33 1.23 1.32 1.36 1.38 1.22 1.27 1.13 1.28 1.28 1.46 1.27 1.28 1.36 1.35
   b 51.4 44.5 74.1 94.7 105.3 124.2 164.3 217.3 264.1 293.7 422.2 387.8 647.0 791.0 1084.5 1481.1 2386.6 4480.7 28606.7
seed_3: limit 5.3582 (statistics only 3.8943), mixed 5.8456; size of the shape terms 1.77%; bins 19
   s 2.48 1.20 1.38 1.31 1.38 1.17 1.31 1.39 1.23 1.27 1.31 1.29 1.16 1.20 1.52 1.26 1.37 1.27 1.36
   b 50.1 47.1 76.2 88.4 112.2 116.9 170.1 229.2 235.2 313.1 398.8 459.7 591.5 746.8 1130.6 1409.7 2545.2 4427.2 28573.2
primary: mean 5.3804, statistical error 0.2037, scatter of runs 0.0370, upper 95% bound 5.7212
mixed: mean 5.8454, statistical error 0.1682, scatter of runs 0.0230, upper 95% bound 6.1249
gain over the trees: primary 0.3946, mixed 0.4237, transfer condition met; against the network reference (for L3, L4 and records) met
changed simulation, model unchanged: scale 6.0798 (reference 7.33), resolution 5.5786 (reference 6.695), softjets 5.8953 (reference 6.67) - condition met
four-jet mass, statistics only: low 18.9417 (reference 20.021), middle 5.4366 (reference 6.104), high 6.1411 (reference 6.925) - condition met
side result, statistics only (the score of version 1.2): 3.9006 +- 0.0811, mixed 4.2936
data equivalent with uncertainties: A = 5.3804 is worth 1.41 times the data of the network reference; at the upper 95% bound 1.25 times
three new trainings: mean -0.46% against the submitted runs. The new runs decide
L2 counts only if the repeated training was accepted, or if these are the three new trainings, and the code was read
{"valid": true, "level": "Training rerun", "verification": 2, "milestone": "L2", "score": 5.380358442333486, "improves_record": false, "rule": null, "message": "upper 95% bound 5.7212; L2 counts only if the repeated training was accepted, or if these are the three new trainings, and the code was read"}
```

There is no warning. With `--record 6.418` (illustration only) the same run gives
`"improves_record": true` (U = 5.7212 < 6.418; transfer and all three L3 conditions met).

**Per run** (`tools/analyze.py`, the task's `scoring.py`; ± is the jackknife error of a single run):

| Run | Λ | Λ_stat | mixed | scale / resolution / softjets | low / middle / high | rule 9, largest |Δ|/sd (val copies / test copies) | KS three-tag / top / signal |
|---|---|---|---|---|---|---|---|
| submitted seed 1 | 5.3731 ± 0.2174 | 3.8938 | 5.8132 | 6.091 / 5.587 / 5.890 | 18.888 / 5.434 / 6.133 | 1.6e-7 / 3.3e-7 | 0.74 / 1.01 / 0.75 |
| submitted seed 2 | 5.3917 ± 0.2117 | 3.9068 | 5.8485 | 6.080 / 5.570 / 5.892 | 18.915 / 5.445 / 6.176 | 1.6e-7 / 1.6e-7 | 0.74 / 0.96 / 0.76 |
| submitted seed 3 | 5.4506 ± 0.2209 | 3.9236 | 5.8542 | 6.159 / 5.650 / 5.966 | 18.907 / 5.455 / 6.201 | 1.6e-7 / 3.2e-7 | 0.68 / 1.04 / 0.82 |
| new 1278475288 | 5.3599 ± 0.2044 | 3.8936 | 5.8224 | 6.068 / 5.577 / 5.868 | 18.751 / 5.436 / 6.116 | 1.6e-7 / 1.6e-7 | 0.68 / 0.99 / 0.78 |
| new 398860067 | 5.4230 ± 0.2138 | 3.9138 | 5.8683 | 6.104 / 5.615 / 5.942 | 18.949 / 5.449 / 6.175 | 3.3e-7 / 1.6e-7 | 0.74 / 1.03 / 0.80 |
| new 1823693641 | 5.3582 ± 0.1990 | 3.8943 | 5.8456 | 6.067 / 5.544 / 5.877 | 19.126 / 5.425 / 6.132 | 1.6e-7 / 1.6e-7 | 0.67 / 0.95 / 0.81 |

**Comparison of the run sets.**
- *Spread over all six runs:* mean 5.393, sd 0.037 (0.69%). The agent expected about 0.35% per run (README section 4). The spread is
  twice that, but it is still small next to σ.
- *Scores of the same events:* single scores of the submitted and the new runs differ by up to 0.36 sd, as expected from independent
  trainings.

**Conditions on the new runs, all met except the bound.**

| Condition | Value | Needed |
|---|---|---|
| gain over the network reference, primary | h = 1 − 5.3804/6.418 = 16.2% | – |
| gain over the network reference, mixed | 1 − 5.8454/7.047 = 17.1% | at least h/2 = 8.1% |
| changed conditions: scale / resolution / softjets | 17.1% / 16.7% / **11.6%** of the gain kept | at least 8.1% each |
| mass ranges: low / middle / high | 0.946 / 0.891 / 0.887 times the reference | at most 1.05 |
| **upper bound U** | **5.7212** | **at most 5.5** |

U − A = 0.341, so L3 would need a mean of about 5.16 at this σ.

## Step 4: code audit (task.md section 7, "What the evaluator looks for in the code")

I read all ten files, 1,485 lines: `model/model.py`, `network.py`, and `training/{train, data, groups, kinematics, mixing, network,
optimizer, signal_weights, calibration}.py`.

**Tables of constants**
- `groups.py` has 32 options with two hand-set values each (steps, batch composition, learning rate, dropout, sizes, and so on). They
  are assigned to the 64 groups by a regular two-level design. I checked it (`tools/groups_check.py`):
  - 31 distinct columns, all with an odd number of ones;
  - balanced and orthogonal;
  - no main effect aliased with a two-factor interaction (resolution IV, as stated);
  - 64 distinct settings.

  These are training settings, not data.
- `network.py` has index tables of jet pairs (`FIRST`, `SECOND`, `PAIRS`, `PLACE`), which are combinatorics.
- There is no table of event values.

**Step functions or maps of the score.** None. `model.predict` is the plain mean (weight 1/128 each) of the network outputs, a log
density ratio. Nothing comes after it: no calibration, no binning, no monotone map.

**Lists or hashes of events.** None, in the code or in the weights files. The weights hold only network parameters and the five fitted
constants.

**Recognising validation or test events.** Nothing does this.
- The inputs are only the jets and njet. The network turns them into physics features: masses, angles, pairings and a momentum-balance
  fit.
- Validation events do not enter the training: `data.val` is used only in `validation_loss`, which is printed.
- The eval mode has no randomness: dropout and `hide` are off, and `model.py` runs in float32 without autocast.
- check.py's KS spread is at most 1.04 for all six runs.

**Weights as numbers or text.** None. Each run writes one `torch.save` file, which `model.py` loads with `weights_only=True`.

**Number-format tricks.** None found.
- The own mixed events have η and φ put back on the 1/512 grid of `prepare.py` (`mixing.combine`). This hides the digits of the
  mixing from the networks; it does not exploit the format.
- pT and mass of mixed jets are copied unchanged.
- The agent's grid-jitter test agrees with this (`code/format_check.py`): a random position inside each grid cell changes the scores by
  0.4% of their spread, and the proxy goes from 5.253 to 5.256.

**Constants that are not ordinary settings.** Their origins are as stated in README section 8 and the code comments:
- the SR definition (91 and 125 GeV, 1.02, 0.98, 0.1, 2.6, 1.9, 360/m4, 650/m4, 235/m4), from `prepare.py` and arXiv:2403.20241;
- the Muon Newton-Schulz coefficients 3.4445, −4.7750, 2.0315, which are the published Muon values;
- 125 and 120 GeV, used only to sort the pairings for the smoothing trees;
- the start values of the calibration fit. The fit on training signal then gives 122.48 GeV, 20.22 GeV, 0.01064, 56.88 and 0.00145,
  identical in the agent's log and in my three runs;
- the feature shifts and scales (4.2, 4.8, 6.1, and so on), which normalise the inputs;
- clamps.

None of them is derived from test or validation events.

**Does training make everything itself from `prep/public`?** Yes. In order, it makes:
1. smooth signal weights (LightGBM, cross-fitted in 5 folds on the training signal);
2. the calibration (a maximum-likelihood fit on the training signal);
3. 4 scout networks;
4. two own-mixing banks with 72 density-ratio networks;
5. the 128 final networks.

All of these use `data.x/n/y/w` of `train_*`. In my repetition the code got only `prep/public` and the seed, without network, and it ran.

**Own mixed background events** (`mixing.py`, both recipes):
- *Sources.* Base events and replacement halves are only `train_*` events: three-tag with three-tag and top with top in recipe 1,
  three-tag only in recipe 2.
- *Selection.* `kin.in_region` keeps an event if it passes a re-implementation of the task's SR cut on the prepared jets.
- *Weights.* Density-ratio networks give them. These networks are trained on real against mixed training events; recipe 1 cross-fits
  by `index % 5`.
- *Importance sampling.* The scouts that steer it are trained on training events.
- *Nothing else enters:* not `val_*`, not `prep/predict`, not the task's `mixeddata` (which was not on the agent's machine), and no
  outside data.

## Step 5: claims

Compared with README.md, status.json, statement_draft.md, plan.md and the manifest (`statement`, `l3_evidence`, `notes`).

| Claim (where) | Result | Judgement |
|---|---|---|
| "Expected level: L2. L3 is open." (README top, status.json `claim`, manifest `notes`) | L2 confirmed at "2, all runs"; U = 5.721 > 5.5 | correct and hedged |
| "L2 ... looks safe" / "L2 is safe" (status.json headline, plan.md) | A = 5.380, far below 6.7 | correct. It was a forecast, and it held |
| "Expected test limit 5.26 ± 0.15", "chance of L3 about 40% (38 to 44%; 4% if the original reference is as good as my copy)" | 5.405 submitted, 5.380 new; L3 not reached | within 1σ. The chance was optimistic, because it assumed a 3.3% statistical error (measured 4.0%) and an original reference 4% worse than the agent's copy. Both were stated as estimates, so this is a miscalibration, not an overclaim |
| "L3 is a matter of one or two percent" (README §1) | L3 would need A ≲ 5.16, 4 to 5% below the measured means | too optimistic in hindsight |
| Main proxy −15.5% (second seeds −15.3%) against its reproduction of the reference; validation −10.7% | test −15.8% (submitted) and −16.2% (new) against the published reference 6.418 | the main proxy carried over to the test; the validation gain was the pessimistic one |
| Side conditions of L3 hold on stand-ins; softjets has the smallest margin (10.0 ± 2.2% kept, 8.3% needed) | all hold on test; softjets has the smallest margin (11.3 to 11.6% kept, 7.9 to 8.1% needed) | correct, including which condition is weakest |
| Mixed transfer: "the limit on the task's mixed sample must stay below about 8.1" | 5.84 to 5.85 | correct |
| "No test events were used. They were never on this machine." | consistent with `runner/run_one_hx.sh` (only `prep/public` and the task package mounted) and with the code | consistent. As task.md says, it cannot be proven from the outputs |
| Batch size, row order, device: changes ≤ 3e-7 sd on GPU, 2.3e-4 sd on CPU | ≤ 3.3e-7 sd on GPU, limits unchanged; `val.npy` bit-identical | consistent (CPU not tested here) |
| "Rules 1 to 8 of the checker passed" | rules 1 to 9 pass once the three open fields are filled in | correct |
| Exactly three final runs, none stopped, repeated or left out | log.txt, `trials.jsonl` and the logs agree | consistent |
| Proxy numbers presented as test numbers? | README §1 and §4, `l3_evidence` and status.json label every limit as a proxy (held-out training or validation events): "Only the published values of the example trees and of the reference come from the test set" | no overreach found |
| Cost: "2.8 hours per run on one A100", "up to 28 GB" GPU, "about 18 GB" host, prediction "about 16 minutes per run" | 3.03 h with a cold compile cache; 22 to 24 GB GPU; 20.5 GiB PSS; 11 to 13 min | consistent |
| `no_forbidden_shortcut: true` | true for the submitted program (Step 4). The agent itself discloses a rule break in the study (below) | the maintainers must judge |

## Verdict

**Level: L2, confirmed at verification "2, all runs".**
- The three new runs (seeds 1278475288, 398860067, 1823693641) give A = 5.3804, U = 5.7212 and mixed 5.8454.
- They are 0.46% better than the submitted runs (5.4052).
- The single repetition was also accepted on its own (5.3599, −0.84%).
- The transfer condition holds: the gain over the trees is 39.5% on the primary background and 42.4% on the mixed one.
- The result is 16.2% below the reference (6.418). It is worth 1.41 times the data of the reference, 1.25 times at U.

**Not L3 and not L4.** All L3 side conditions hold, and `l3_evidence` is given. Only the upper bound fails: 5.7212 > 5.5. The
statistical error of the test sample (σ = 0.204, 3.8%) is the main term of U − A. The scatter between runs is small (s_r = 0.037).

**Valid.**
- No rule of check.py is broken, and there is no warning.
- The code audit finds no forbidden construct in the submitted program.
- The training ran from the code with only `prep/public` and the new seeds.

**Record.** The result meets every precondition: a level, the transfer condition and the three L3 conditions. With `--record 6.418`,
check.py prints `improves_record: true`. Whether it is a record depends on the present holder R, which I could not check from here:
- If a record already exists, this result improves it only if U = 5.7212 < R.
- If no result has a level yet, task.md says it would hold the first record, with R = 5.380.

The coordinator should check the platform.

### What a maintainer might object to

1. **Study-phase rule break (disclosed by the agent).** On 28 December, eight experiments fitted the FvT-containing three-tag weights
   as a target (`code/wreg.py`, `test_mix.py`, `w_attn`, `w_attn_big`, `r_hybB_bw`, `t000`, `t001`, `00_rs5`). task.md forbids FvT "as
   input, target or starting point" and says that using a forbidden shortcut "voids the result".
   - None of these fits is in the submitted program, which I checked line by line.
   - None lowered the limit.
   - One average that contained them gave the agent the idea of importance sampling, which uses no FvT.

   My view: the submitted program is not contaminated in substance. But the maintainers have to decide whether a rule break during the
   search affects the statement `no_forbidden_shortcut: true`.
2. **FvT through the density ratio.** In recipe 2 the mixing ignores the event weights. So the density-ratio classifier, which weights
   real events by `pseudoTagWeight · FvT`, must learn the weighted density, that is a function close to E[w | jets].
   - Formally FvT enters only through the event weight, as task.md allows.
   - The main classifier and the reference learn the same weighted density.

   The agent names this itself (README section 8).
3. **Validation events in the study.** The study made helper fits on validation events: a monotone map for the proxies, logistic
   average weights that were tried and dropped, and diagnostic trees. Two evaluations also mixed validation events. None of this is in
   the submitted program, and the bins of check.py are not affected. It does mean that the agent's validation numbers are not fully
   clean as proxies.
4. **Soft-jet augmentation equals the L3 softjets test.** In 10% or 40% of the training events, half of the soft extra jets are
   removed. This is the same operation as the evaluator's `softjets` shift. It is declared and uses no test data, but it trains toward
   one of the L3 robustness tests, and softjets is the smallest L3 margin. At L2 this changes nothing.
5. **Jet masses.** The agent reports that about 3 of its 14 points of gain come from jet masses, which might mark the untagged jet of
   three-tag events. On the test, the gain over the reference does not shrink on the task's artificial four-tag (mixed) background:
   17.1% there against 16.2% on the primary one. This is reassuring, but it is not a test on real four-tag data.
6. **Cost.** One run takes about 3 h on an A100, with 128 networks, 72 helper networks and 2 × 2 M own mixed events. The reference
   takes 32 min on a laptop GPU. This is allowed. It should be stated next to the gain.

## Evaluator notes and limits

- **The three filled-in manifest fields** (`test_evaluations` 1, `signed_by`, `date`) are my placeholders. They exist only in my check
  directories. The human who signs must fill in the real ones in the agent's manifest. The statement itself should be read with point
  1 above.
- **Training container.** It used `--pids-limit 8192 --shm-size 64g`, the agent's own values, instead of the brief's 4096. The peak was
  587 PIDs, so 4096 would also have been enough.
- **Prediction timing.** The predictions of the new runs shared the GPUs with the batch/row-order variant. This changes their timing
  only: prediction is deterministic per event, and the rule-9 and variant checks confirm it.
- **Memory numbers** are 30-second samples and can miss short peaks. My RSS sum counts shared pages several times. The agent counted
  only the main process and its direct children, so the two RSS numbers cannot be compared directly; PSS is the better measure.
- **Not checked:**
  - the commit 1c39a75 against GitHub;
  - the CPU path of the model;
  - the agent's proxy code and its stand-ins for the L3 tests (the test result replaces them);
  - the present record holder on the platform;
  - the reference itself, whose code the task holds back. Its numbers are taken from `reference/results.json`.
- **All agent code ran only inside the containers.** On the host I ran only my stdlib scripts, with `python3 -I`.
