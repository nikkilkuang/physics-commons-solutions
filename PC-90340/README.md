# PC-90340 (xenon1t-er-nr v1.1): a structured likelihood-ratio ER/NR score

Problem: [PC-90340 · Lower electronic-recoil leakage in released XENON1T-like simulated events (data track)](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90340).
Task package: xenon1t-er-nr v1.1, https://github.com/yuema137/physics-commons-tasks/tree/6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3/tasks/xenon1t-er-nr.

All numbers are on the released simulated XENON1T-like events of López-Fogliani, Perez and Ruiz de Austri (Zenodo 12103135), generated with the public XENON1T PaX simulator. They describe this simulation, not the XENON1T detector.

## Result

**Claim: partial result.** The submission is numerically below the scoring line, but the difference is within the task's threshold for a record. Under task.md section 9 it is a tie, and the record stays with pilot C.

| Quantity | Value |
|---|---|
| ER leakage at 50 % NR acceptance on the scored test events, seed 1 | **0.00306 ± 0.00058**: 31 of 10,142 scored ER leak (11,524 NR scored) |
| Seeds 2 and 3 | 0.00306 ± 0.00058 each, with the same 31 leaking ER events |
| Scoring line: the task's pilot C prediction file | 0.00365 ± 0.00063 (37 ER) |
| Paired Δ = L(record) − L(seed 1) | **+0.00059 ± 0.00055 = 1.08 σ**. A record needs more than 2 σ (task.md §9), so this is a tie, not a record |
| Pilot C retrained by us on the same machine | 0.00404 ± 0.00062 (41 ER); Δ = +0.00099 ± 0.00052 = 1.89 σ, still below 2 σ |
| Leaking ER per S1 bin (bins 0–9), seed 1 against the record file | 0, 1, 0, 2, 1, 3, 4, 3, 6, **11** against 0, 0, 0, 3, 1, 1, 3, 5, 7, **17**: bins 0–8 tie at 20 against 20 |
| Radiogenic-neutron (test_aux) acceptance at the same thresholds | 0.496 (1,787 events in the S1 window) |
| `check.py --verification 2`, after our level-2-style retraining and audit | `milestone: "below-simple-reference"` (below 0.00503), `improves_record: false`. Not `strong-target`, because 0.00306 > 0.0025 |

The verbatim checker lines are in `evaluation/checker/`. The full evaluation report is `evaluation/EVALUATION.md`.

## Who did what

- **The agent** found the method and wrote the code. It trained the three official models and built a validation proxy. The agent was Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in an offline container for 7.8 h.
  - It never had the test or test_aux events, or the answer key. Every number in `agent_notes/` is a validation proxy: out-of-fold scores on train + validation, on the task authors' five folds.
  - On that proxy it reports 0.00321 ± 0.00045 (48 of 14,980 ER) for each seed, 0.73 times its own pilot C reproduction.
  - It expected 0.00274 on the test set (68 % range 0.00227–0.00325). It claimed "below the scoring line, not a record".
- **We** did the following after the run (Claude Code agents with Claude Opus 5.5, supervised by the human submitter):
  - We made the test predictions with the submitted `predict.py`, on one file of the test and test_aux inputs with shuffled rows and opaque ids, in a container with no network and no labels.
  - We scored them with the task's unmodified `check.py`.
  - We retrained seed 1 from the submitted code, seed and training manifest in a sandbox like the task's level 2 (no network, 4 cores, 16 GB, 3 h limit).
  - We audited the inference and training code.

  **The official level-2 verification is done by the task's evaluator.** We ran our own version of it (seed 1 only, our own audit, no HMAC-drawn level-1 subset) and then set `--verification 2` ourselves, although `check.py` reserves that flag for the evaluator. This is not the official verification, which is pending.

Checks we ran:
- **Retraining.** The retrained `model.npz` is bit-identical to the submitted one (sha256 2984c7d2…), and so are all 29,636 test scores. Training took 128.9 s wall and 1.23 GB peak RAM on 4 cores. The training log shows the same losses and fit results as the agent's `submission/logs/train_seed_1.txt`; only the output path and the wall time differ.
- **Inference determinism.** We drew a 10 % subset (2,964 events), gave it a new row order and new opaque ids, and ran it with 1 thread. All its scores are bit-identical to the full run. The task draws its level-1 subset with an HMAC whose secret we do not hold, so we seeded our draw with SHA-256 of the code commit.
- **Audit.** We found no stored per-event table, no use of ids, row order or batch statistics, and no test or test_aux event in training or model selection. The training manifest is exactly the task's train + validation lists (40,538 events).
  - `train.py` opens the full `ER.npz`/`NR500.npz` of its data folder and then keeps the manifest events. Its docstring says otherwise. This is harmless with the public train + validation files used here. A retraining on the full converted files, which also hold the test events, would rely on the manifest filter alone. The agent reports that extra events leave the model bit-identical; we did not re-test that.
- We reran the task's checker on the shipped prediction files with another numpy version (2.2.6). It printed the same lines.
- While drafting, we compared the task files used for scoring with the files at commit 6ead2e7 on GitHub, by their git blob hashes: `task.md`, `check.py`, `metric.py`, `task_config.json`, `split.json`, `split_check.py`, `data_manifest.json`, `answer_key.csv` and `reference/record_predictions.csv` are identical. `EVALUATION.md` was written before this check and says that the commit was not re-checked.

## Method

From `agent_notes/README.md`, where the details and the ablation are. The score is a log-likelihood ratio, ln p(event | NR) − ln p(event | ER). It is built from calibrated steps rather than a black-box classifier:
1. **Position.** x-y comes from the S2 top hit pattern by maximum likelihood. The ring geometry of the PMT channels, the PMT gains and a radial light function are fitted on the training events, without labels.
2. **S1 photon number.** Photons are counted by maximum likelihood on the bottom pattern. This uses the expected light share of each PMT (two small networks in x, y and drift time) and a single-photon area spectrum.
3. **S2 charge correction.** One linear correction of ln S2 removes late and diffuse S2 light. Its coefficients agree between ER alone and NR alone.
4. **Densities.** p(ln S2 | photon number, drift time, x, y, class) has one yield curve per class, a shared detector map and two bounded Gaussians as the residual. It is fitted by penalised maximum likelihood to full convergence.
5. **S1-side term.** A 16-term logistic regression covers the S1 spectrum within a bin. task.md section 6 calls this the prior that any likelihood analysis uses (S1 area is an allowed input, section 4); in the agent's ablation the term changes the proxy leakage by 0 events.

The submitted score is 1 / (1 + exp(−ratio)). `model.npz` (0.2 MB) holds 41 arrays and 25,554 numbers: response weights and coefficients, no events. The agent's ablation attributes the largest gain to the position, followed by the photon number.

## Reproduce

Environment: Python 3.12.16 with `submission/environment/freeze.txt`. Training and prediction need PyTorch, `torch==2.16.0+cpu`, from the PyTorch index https://download.pytorch.org/whl/cpu. PyTorch is not in the task's reference lock. Set `export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4` (`train.py` and `predict.py` also set them from `--threads`, default 4).

```
# 0. Data (task.md section 3). Download ER.tar.xz, mDM500GeV.tar.xz and RN.tar.xz of Zenodo record 12103135,
#    check them against the task's data_manifest.json, extract, and convert with the task's reader:
python -I $TASK_DIR/reference/convert.py X/ER ER_all.hdf5 ER derived/ER.npz
python -I $TASK_DIR/reference/convert.py X/mDM500GeV WP_mDM500GeV_sig1045.hdf5 NR500 derived/NR500.npz
python -I $TASK_DIR/reference/convert.py X/RN RN_all.hdf5 RN derived/RN.npz
# 1. Public training files (train + validation only) and one test input file (test + test_aux, rows shuffled, opaque ids)
python -I evaluation/tools/prepare_xenon1t.py $TASK_DIR derived prep
# 2. Train seed 1 in a sandbox: no network, 4 cores, 16 GB, 3 h (ours took 129 s)
cd submission/code
python train.py --data ../../prep/public --manifest ../training_manifest.txt --seed 1 --out ../../model_seed_1
sha256sum ../../model_seed_1/model.npz       # 2984c7d2... as submitted and as retrained by us (same CPU type, 4 threads; elsewhere expect score changes up to about 3e-7)
# 3. Predict from the inputs alone (no labels in the sandbox), then map the opaque ids back
python predict.py --data ../../prep/predict/test_inputs.npz --model ../../model_seed_1 --out ../../pred.opaque.csv
cd ../..
python3 -I evaluation/tools/map_ids.py pred.opaque.csv prep/truth/test_id_map.csv pred_seed1.csv
# 4. Score with the task's checker
python -I $TASK_DIR/check.py pred_seed1.csv submission/training_manifest.txt --verification 0
```

`$TASK_DIR` is the task package at commit 6ead2e7, and `X` is the extraction folder. Our converted files have these sha256:
- `ER.npz` 8b2352d618b419a48ac8c90e749ebf356e5fb2dc6d03b5af8fbed2f5f2c982f0;
- `NR500.npz` 8af00d0dabfb4da91f5e3142eb3654edd486c4239162b5dfab3a9edcfc272a11;
- `RN.npz` 048842665de969eba05a95444f1413104697e96480cf0eef6d4bdc98204e5964.

Your `test_inputs.npz` gets new random opaque ids, but the score of each event does not depend on them.

**Without retraining:**

    python -I $TASK_DIR/check.py evaluation/predictions/pred_submitted_seed1.csv submission/training_manifest.txt --verification 0

This prints the JSON line under the first header of `evaluation/checker/check_submitted_v0.txt` (its line 2).

The sandbox scripts we used are in `evaluation/tools/` (`dock.sh` and `step*.sh`; Docker, no network, user 10001, `--cpus 4 --memory 16g --memory-swap 16g`). Before running them, set `EVAL`, `DATA`, `TASK_DIR` and `VENV`, which replace our local paths. `pc-hx-hh4b` is our local Python 3.12.16 image; the environment of `freeze.txt` is mounted from `VENV` at `/opt/venv`. The scripts expect under `EVAL`: `tools/` (= `evaluation/tools/`), `sub/` (a copy of `submission/`), `sub_l2/` (the same without `model/`), `out/agent/`, `out/scored/` and `task_copy/` (a writable copy of the task package); and under `DATA`: `derived/` and `prep/`. The agent's own commands, including the validation proxy (`cv.py`, `tools/evaluate_oof.py`), are in `agent_notes/README.md` under "Reproduce".

## Hashes (sha256)

| File | sha256 |
|---|---|
| `submission/model/seed_1/model.npz` (= our retrained model) | 2984c7d2b7d3ada0038a42b8d5f468ce504730fe9d8b02d42e9d762d2fcb5a43 |
| `submission/model/seed_2/model.npz` | 2f912ccc0a555110beed602101ddc127fa0205da32aa7a2adf788801eaedadd2 |
| `submission/model/seed_3/model.npz` | 2ce0e086f157d23605d48e065d270f5e62f388147f17f24e0f2019809c89eb25 |
| `submission/training_manifest.txt` (40,538 ids) | 73d33745b6dcfada38cfe1707c424cbd7accfbb0096ac62b50ca00009d2c46ed |
| `evaluation/predictions/pred_submitted_seed1.csv` (= `pred_retrained_seed1.csv`) | 6308e08b48013aaf8a2d67b5f6b3403485178b3ecb8241a0b00f2e54e961b31a |
| `evaluation/predictions/pred_submitted_seed2.csv` | 2ad6e293f1b516e523c966e3a7038111db8a459566320632503f1cf3b41e74e8 |
| `evaluation/predictions/pred_submitted_seed3.csv` | f563568304164af7ca12456d08017540a8a08548c13750cb39a32bbd64ba54bc |
| `evaluation/predictions/pilot_C_rerun_here.csv` | de52d5eeb7b761866de10b12ae79c2fff01aba6779761abe2584336c1054941a |

Code: commit d55b8349c1d4a2939936e9042452a1cd3a29d780, tree 2813f413ccf567981763d012c6c8d9c2d6682bb0 (see `submission/code_git.txt`).

## Files

| Path | Content |
|---|---|
| `submission/` | The agent's submission, unchanged, in the format of task.md section 11. It has `code/` (plain files of commit d55b834; the `.git` folder is replaced by `code_git.txt`), `model/seed_1..3`, `training_manifest.txt`, `environment/`, `resources.json`, `manifest.json`, `figures/` (the key figure per seed, on the validation proxy), `attempt_log.csv`/`.md` (446 entries), `logs/` and `val/` (out-of-fold proxy scores and mock-file predictions). |
| `evaluation/` | Our evaluation. `EVALUATION.md` is the report. `checker/` has the verbatim `check.py` output and `predictions/` the scored prediction files for test + test_aux (task event ids). `runs/` has the retraining log, time and memory measurements and the model hashes. `tools/` has the scripts, including `prepare_xenon1t.py`, which made the public files and the test input file. |
| `agent_notes/` | The agent's `README.md`, `plan.md`, `log.md`, `status.json` and `trials.jsonl`, unchanged, and the coordinator's note on log time stamps (`COORDINATOR_NOTE.md`). |
| `prompt.md` | The filled prompt that the agent received. |
| `task_agent_EXCLUDED.txt` | The `EXCLUDED.txt` of the task-package copy that the agent saw at `/task`: which files it did not get, and why. |
| `trace/` | The redacted session of the main agent in pc-trace/1, and its README. |
| `agent_notes/review_REPORT.md`, `agent_notes/review2_REPORT.md` | The reports of the agent's two reviewer subagents (`review/REPORT.md` and `review2/REPORT.md` in its README; the same model, not independent reviewers). Their working copies and scripts are not included. |

**Not included:**
- the agent's exploration scripts and outputs (`explore/`, `lib/`, `runs/` and caches of its workspace). They are summarised in `trials.jsonl` and `log.md`, and their commands are in the trace;
- the data and the converted `.npz` files (download them from Zenodo);
- our test input file, its opaque-id map, and the 10 % subset file;
- `out/scored/pilot_C_training_manifest.txt` of `EVALUATION.md`, which is byte-identical to `submission/training_manifest.txt`.

No test truth is added beyond what the task package publishes (`answer_key.csv`, `split.json` and `reference/record_predictions.csv` are public at commit 6ead2e7).

## Run details

| Item | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| Harness | Claude Code 2.1.358, autonomous, alone (two reviewer subagents of the same model) |
| Container | 16 CPU cores, 64 GB, no GPU, no network except the model API (through a logging proxy), WebFetch and WebSearch disabled. Data: train + validation only, read-only. Task package without the test-truth files (`task_agent_EXCLUDED.txt`) |
| Start / end (UTC) | 2026-12-29T00:53:19Z / 2026-12-29T08:42:19Z: 7.8 h of a 48 h budget. The agent stopped by itself, after it had judged that the record margin was out of reach; there were no resumes |
| API cost | 88.00 USD (Claude Code's own total for the session) |
| Compute of the run | 39 CPU hours in 8 hours on 16 cores (the agent's count) |
| Evaluation | 2026-12-29 09:17–09:30 UTC, on 4 cores per container run |
