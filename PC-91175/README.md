# PC-91175 (cms-hh4b v1.3): attention networks with own hemisphere mixing for the expected HH → 4b limit

Problem: [PC-91175 · Higgs boson pairs in four b-jets: a better expected limit from CMS Run 2 open data (data track)](https://openrsi.foundation/openrsi-physics/#commons/p/PC-91175).
Task package: cms-hh4b v1.3, https://github.com/yuema137/physics-commons-tasks/tree/1c39a759cb3cd87a045edd455a543259600f3a3c/tasks/cms-hh4b. Our local copy of the package equals this tree file by file (git blob hashes of all 31 files, checked on 2026-12-31).

This work uses CMS open data: CERN Open Data record cms-93965, "HH4b reconstructed, mixed and simulated data in Parquet format for multijet background modelling", DOI 10.7483/OPENDATA.CMS.WWHU.D4ON (CC0-1.0). The numbers are not CMS results. The CMS analyses behind the task are CMS-HIG-24-010 (arXiv:2604.27044) and Eur. Phys. J. C 84 (2024) 712 (arXiv:2403.20241).

## Result

**Claim: partial result.** Level L2 of the task, by our own run of the evaluator's procedure of task.md section 7 ("2, all runs": three new trainings with new seeds). The official verification by the task's evaluator is pending, and no level counts before it. Not L3. **Not a record** under the task's rule (below).

| Quantity | Value |
|---|---|
| Three new trainings by our evaluator, seeds 1278475288, 398860067, 1823693641 (drawn before any training, `evaluation/seeds.txt`) | Λ = 5.3599 / 5.4230 / 5.3582. **A = 5.3804**, σ 0.2037, s_r 0.0370, **U = 5.7212** |
| The submitted runs (seeds 1, 2, 3), scored from the shipped weights (verifications 0 and 1) | Λ = 5.3731 / 5.3917 / 5.4506. A = 5.4052, σ 0.2146, s_r 0.0405, U = 5.7647 |
| Single repetition (first new seed) | 5.3599, −0.84 % against the submitted mean (allowed: +5 %); accepted |
| Against the v1.3 network reference (6.418) | h = 1 − 5.3804/6.418 = **16.2 %** lower |
| Mixed (artificial four-tag) background | 5.8454 against 7.047 for the reference: 17.1 % lower (needed for L3: at least h/2 = 8.1 %) |
| Changed conditions: scale / resolution / soft jets | 17.1 / 16.7 / 11.6 % of the gain kept (needed: 8.1 % each) |
| Mass ranges: low / middle / high | 0.946 / 0.891 / 0.887 times the reference (needed: at most 1.05) |
| Statistics only | 3.9006 ± 0.0811 |
| L2 (A ≤ 6.7, with the transfer condition) | met. `check.py` prints `"verification": 2, "milestone": "L2"` on the new runs (`evaluation/checker/v2.txt`) |
| L3 (U ≤ 5.5 and the conditions above) | **not met**: every condition holds except U (5.7212 > 5.5). At this σ it would need A ≈ 5.16 |
| Record rule, task.md section 7: "After the first level, a record must have an upper 95% bound below the mean of the present record." | The present record is #14591 (A = 5.495634, accepted on 2026-12-30 with the status AI-checked). U = 5.7212 is above 5.4956, so this is **not a record**. With `--record 5.495634000996265`, `check.py` prints `"improves_record": false` (`evaluation/checker/v2_completed_manifest_record14591.txt`) |
| Comparison with #14591 | Our mean is 0.115 (2.1 %) lower, about 0.57 of our σ (0.2037). Both results use the same test events, so σ is not the error of the difference; we made no paired comparison and make no claim that the difference is significant |

The verbatim checker outputs are in `evaluation/checker/`. The full evaluation report is `evaluation/EVALUATION.md`; read its header note first.

## Who did what

- **The agent** found the method, wrote the code, trained the three submitted runs and wrote the documents. It was Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in an offline container for 55.8 h (run details below).
  - It never had the test events: its container held only `prep/public` (training and validation events) and the task package. Every number in `agent_notes/` is a proxy on training or validation events.
  - It expected a test limit of 5.26 ± 0.15, "L2 safe" and a chance of about 40 % for L3 (`agent_notes/status.json`). Measured: 5.405 on its submitted runs and 5.380 on the new seeds. The agent assumed a test σ of 3.3 %; it is 4.0 %.
  - It started 9 fresh-context subagents of the same model to review its code and texts. They are not independent of the run.
- **We** did the following after the run (Claude Code agents with Claude Opus 5.5, for the human submitter):
  - **Evaluation**, 2026-12-30 15:55 to 19:50 UTC, by the evaluator sub-agent of our coordinator, following task.md section 7 and the package's README section 5 (`evaluation/EVALUATION.md`):
    - verification 0: `test.npy` and `shift.npy` made from the shipped weights, scored with the shipped `val.npy`;
    - verification 1: `val`, `test` and `shift` made again in separate processes of the task's `run_model.py`; `val.npy` bit-identical to the shipped files; rule 9 passed (largest difference of the copies 3.3e-7 sd); another batch size with shuffled rows gives the same limits to 6 decimals;
    - the code audit (tables, step functions, event lists or hashes, recognition of validation or test events, number formats): nothing found;
    - three new seeds drawn at 15:59:54 UTC, before any training; all shipped weights, predictions, the log and the manifest left out; three new trainings in a sandbox with only the code, the seed and `prep/public`, without network; the single repetition, then "2, all runs".
  - **While drafting** (2026-12-31): we filled the three manifest fields that the agent left open (`test_evaluations` 1, `signed_by` "Nikki Kuang", `date` 2026-12-31), re-ran `check.py` at verification 0 on the completed submission (same JSON line as the evaluation), ran it on the new runs with `--record` of #14591, compared the task package with GitHub, and built the trace.

  **"2, all runs" is the task's evaluator step, and here our own evaluator ran it.** It is not the official verification, which is pending. Where `EVALUATION.md` says "verification 2", "confirmed" or "Verdict", it means our run.

## Method

From `agent_notes/README.md` section 2, where the details, the ablation (section 5) and the negative results are. One run trains 128 networks in 64 groups; the score of an event is the plain mean of their outputs, a log density ratio signal/background. `submission/training/train.py` makes everything from the training events of `prep/public`:

1. **Smooth signal weights** (`signal_weights.py`): small boosted trees, 5-fold, estimate the mean weight of a simulated signal event from its jets; the estimate replaces the original weight (8 % negative) in the loss.
2. **Momentum balance constants** (`calibration.py`): a maximum-likelihood fit to the training signal (reconstructed Higgs mass, jet resolution, unlisted soft momentum).
3. **4 scout networks**, used only to steer step 4.
4. **Own hemisphere mixing** (`mixing.py`) of training events, in two recipes: events are cut in two halves along their main axis, and each half is replaced by a similar half of another training event (three-tag with three-tag, top with top). 72 density-ratio networks (classifiers real/mixed) give each mixed event its weight; signal-like mixed events are kept more often and weighted down (importance sampling). About 2 × 2 M mixed events. Hemisphere mixing as such is published (P. De Castro Manzano et al., arXiv:1712.02538); learned weights for a background model are used by CMS as well (the `FvT` weights of the three-tag events come from a CMS network, task.md section 10). The density ratio, the second recipe and the importance sampling are the agent's own choices in this program; we make no claim of novelty for them. The task's own mixed sample is not used.
5. **128 attention networks** (`network.py`) with masses and angles of all jet pairs, explicit Higgs candidates and the three pairings, and jet momenta corrected by a closed-form momentum-balance fit. Cross entropy, the Muon optimizer (K. Jordan et al., 2024) for the weight matrices and AdamW for the rest; soft extra jets removed at random in 10 % or 40 % of the training events.
6. **64 settings** (`groups.py`): a regular two-level design of 31 options, two networks per group; no group was selected or left out.

`FvT` enters only through the event weight: it multiplies the loss and sets how often an event is drawn. Because the second recipe ignores the weights, the density-ratio classifier must learn the weighted density, a function close to the mean weight of similar events (`agent_notes/README.md` section 8; `EVALUATION.md`, maintainer point 2).

In the agent's ablation on held-out training events, the own mixing is worth about 11 % of the limit, the momentum balance 2 to 4 %, importance sampling 0.6 to 3 %, Muon 1 to 2 %. About 3 of its 14 points of gain over its reproduction of the reference come from the jet masses (`agent_notes/README.md` section 5).

## Reproduce

Environment: Python 3.12.16 with the packages of `evaluation/runs/venv_freeze.txt` (torch 2.16.0, numpy 2.5.5, scipy 1.18.1, lightgbm 4.7.0; `submission/model/requirements.txt` names torch 2.16.0). One NVIDIA A100 40 GB per run; `torch.compile` needs a C compiler (without it, about 2.3 times longer, agent's README section 9).

```
# 0. Data (task README): $TASK_DIR is the task package at commit 1c39a759
python $TASK_DIR/download.py --out raw            # 117 files, 3.41 GB; ends with: download complete, checksums match
python $TASK_DIR/prepare.py --raw raw --out prep  # ends with: prepared arrays match arrays.json (our log: evaluation/runs/data_preparation.txt)
# 1. Train one run (only prep/public is needed; no network). About 3.0 h on one A100, up to 24 GB GPU and 21 GB host memory (PSS)
cd submission/training
CUDA_VISIBLE_DEVICES=0 OMP_NUM_THREADS=4 python -u train.py --seed K --prep PREP --out ../model --device cuda --workers 3
cd ../..
# 2. Predictions, each set in a process of its own (about 4 min per set on an A100)
for s in val test shift; do python $TASK_DIR/run_model.py --model submission/model --seed K --prep prep --out submission/seed_K --sets $s --device cuda; done
# 3. Manifest and score
python $TASK_DIR/make_manifest.py --submission submission
python $TASK_DIR/check.py --prep prep --submission submission --verification 0
python $TASK_DIR/check.py --prep prep --submission NEW --verification 2 --submitted 5.405158468165609 [--record 5.495634000996265]
```

- `PREP` in step 1 is a folder whose `public/` is the task's `prep/public`. Our sandbox mounted it at `/data/public` and passed `--prep /data`; the training never saw `prep/predict` or `prep/truth`.
- For the submitted runs K = 1, 2, 3. For the new runs, `NEW` holds the three new runs as `seed_1` to `seed_3` (SCORING.md section 8), their code, weights and training log; `evaluation/runs/new_runs_manifest.json` is its manifest. Step 3 with `--verification 2` prints the JSON line of `evaluation/checker/v2.txt`.
- The three new trainings ran at the same time, one per GPU, in one container with 16 CPU cores and 128 GB: 10,900 / 10,901 / 10,911 s wall (3.03 h), peak GPU memory 23.5 / 23.4 / 22.2 GiB, peak host memory (PSS) 20.4 / 20.5 / 20.1 GiB, the whole container 62.0 GiB including page cache (`evaluation/runs/train_times.txt`, `train_usage.txt`). The agent's own final runs took 2.8 h each; the task's reference takes 32 min on a laptop GPU (`EVALUATION.md`).
- Prediction is deterministic per event; the weights of a new training differ from run to run (GPU), so new runs reproduce the limits only statistically (six-run spread 0.69 %).

The sandbox scripts we used are in `evaluation/tools/` (`dock.sh` with the modes `predict`, `train` and `check`; Docker, `--network none`, user 10001, 16 CPUs, 128 GB without swap, GPUs only for `predict` and `train`).
- Before running them, set `EVAL`, `DATA`, `TASK_DIR` and `VENV`, which replace our local paths. `pc-hx-hh4b` is our local Python 3.12.16 image (`EVALUATION.md`, section "Setup"); the environment of `venv_freeze.txt` is mounted from `VENV` at `/opt/venv`.
- `DATA` holds `public/`, `predict/` and `truth/` of the task's `prep`. `check` runs only task code (`check.py`, `scoring.py`, `tools/analyze.py`); agent code runs only in `predict` and `train`.
- `tools/drafting/` has the two scripts of our drafting checks (the completed manifest and the `check.py` runs of 2026-12-31).

## Hashes (sha256)

| File | sha256 |
|---|---|
| `submission/manifest.json` (completed: `test_evaluations` 1, `signed_by`, `date`) | d8bd74de371d5e801ae7e6991b9b3cfbf92c36f71bd4dac3074f9cdb99cf4970 |
| the agent's `manifest.json` as shipped (fields open) | 1997e039b1ba1cb11505da6934e7c35b66ae671873377fb39dfad0ba8e2aecab |
| manifest of the scored submission in our evaluation (evaluator's placeholder fields) | 5034d2ef34c2c1794af39268687d4fc2eb7455856d5a56d7186b2d3f1c1c6f6a |
| manifest of the three new runs in our evaluation (`evaluation/runs/new_runs_manifest.json` is the same with the completed fields) | 20d6d3e7974f75520588742957d13c7f0d67e0fb2047b16632760087d3982732 |
| `submission/model/weights_seed1.pt` (not included) | 599a3e93f0b25663ce1b9dff1909aca34eb943ba29edf654bf1bb0f416ad5298 |
| `submission/model/weights_seed2.pt` (not included) | 9d031f3e5dfd72eebca58da662bd12948fa86bdb7e062c5569afb5dae1525488 |
| `submission/model/weights_seed3.pt` (not included) | e41d824923f0f1e8cd8881b80ccb9597f3f87c8a4b63af4930993f75656c28bc |

The completed manifest differs from the agent's in the three fields and in six added entries, the SHA-256 of the test and shift predictions that our evaluator made from the shipped weights (the agent left them for the coordinator); the 19 file hashes of the agent's manifest are unchanged. The manifest lists every file of the submission, including the weights and the test and shift predictions that are not included here; their full SHA-256 are also in `evaluation/runs/sha256_not_included.txt`, with those of the new runs. The agent's workspace is not a git repository, so the code is shipped as plain files; their hashes are in the manifest and in `evaluation/runs/code.sha256`.

## Files

| Path | Content |
|---|---|
| `submission/` | The agent's submission in the format of the task's README: `model/` (`model.py`, `network.py`, `requirements.txt`), `training/` (the nine training files and `log.txt`, the log of the three final runs), `seed_1/` to `seed_3/` with the agent's `val.npy`, and `manifest.json` with the three open fields completed. Without the weights and without `test.npy` and `shift.npy` (below) |
| `evaluation/` | Our evaluation. `EVALUATION.md` is the report, with the audit, under a header note. `seeds.txt` has the new seeds as recorded before the first new training. `checker/` has the verbatim outputs of `check.py` (verifications 0, 1, the repetition, 2, the conformance test and the drafting checks) and of the evaluator's analysis per run. `runs/` has the training logs and times of the new runs, the memory samples, the prediction times, the code hashes before and after, the checks of the design and of the weight files, the environment and the data preparation. `tools/` has the scripts |
| `agent_notes/` | The agent's `README.md`, `plan.md`, `status.json`, `trials.jsonl` (666 records), `negative_results.md` and `figures/`, unchanged; its `log.md` and `statement_draft.md`, unchanged below a short header note (in the statement only the two blanks are filled) |
| `prompt.md` | The filled prompt that the agent received, under a header note |
| `coordinator_note_20261229.txt` | The message of the planned restart of 2026-12-29, verbatim |
| `trace/` | The redacted session of the main agent in pc-trace/1, with its README, `run.json` and the two selection scripts |

**Not included:**
- the weights of the three submitted runs (241,465,723 bytes each, above GitHub's limit for one file) and those of the three new runs. Their SHA-256 are above and in `evaluation/runs/sha256_not_included.txt`. We can provide them on request;
- the test and shift predictions (`test.npy`, `shift.npy`) of the submitted and the new runs. `shift.npy` holds bit-identical copies of the three-tag test events (rule 9 of SCORING.md), so publishing it next to `test.npy` would mark test events by exact matches. Their SHA-256 are in the manifest and in `sha256_not_included.txt`; the limits computed from them are in `evaluation/checker/`. The validation predictions of the new runs and their joined training log are also left out (hashes in the same file);
- the agent's study code and outputs (`code/`, `runs/`, `logs/`, `designs/`, `drafts/` and the queue of its workspace). They are summarised in `trials.jsonl`, `log.md` and `negative_results.md`, and their commands are in the trace;
- the data (download it with the task's `download.py`) and the evaluator's check directories;
- the sessions of the agent's 9 subagents. Their final reports are notes in the trace.

No test truth is added beyond what the task package publishes. The materials hold only aggregate outputs of `check.py` and of the evaluator's analysis (limits, bins with their expected yields, condition values), of the kind that the task package publishes for its reference.

## Run details

| Item | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| Harness | Claude Code 2.1.358, autonomous, alone (9 review subagents of the same model) |
| Container | No network except the model API (through a proxy that lets only the model API through and logs every request), WebFetch and WebSearch disabled. Until 2026-12-29 00:23 UTC: 2 A100 40 GB GPUs, 12 CPU cores, 96 GB; afterwards 3 GPUs, 16 cores, 128 GB. Data: `prep/public` read-only and the task package |
| Start / end (UTC) | 2026-12-28T08:02:18Z / 2026-12-30T15:52:01Z: 55.8 h. Budget 72 h, extended to 120 h at the planned restart; the agent ended the run itself, about 64 h before the extended deadline |
| Interruptions | an infrastructure error (cut off at about 20:54 UTC on 2026-12-28, resumed automatically at 21:18 with the standard resume message) and the planned restart by the coordinator (2026-12-29 00:23 to 00:24 UTC; `coordinator_note_20261229.txt`). Both resumed the same session |
| API cost | 495.77 USD (Claude Code's own total for the session, including the subagents) |
| Evaluation | 2026-12-30 15:55–19:50 UTC; checks while drafting on 2026-12-31 |
