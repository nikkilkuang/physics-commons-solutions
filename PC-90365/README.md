# PC-90365 (l1-trigger-anomaly v1.1): an anomaly score from likelihood ratios of generic changes of the SM background, on the ADC2021 simulated dataset

Problem: [PC-90365 · Level-1 trigger anomaly detection on the ADC2021 benchmark at a 1e-5 background rate (data track)](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90365).
Task package: l1-trigger-anomaly v1.1, https://github.com/yuema137/physics-commons-tasks/tree/6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3/tasks/l1-trigger-anomaly, the commit that the maintainers pinned for version 1.1. The run's prompt and the agent's files name commit 03a5f72af711f46968b79ba531d0efef6913be19; our local copy of the package at that commit equals the tree at 6ead2e7 file by file (git blob hashes of all 86 files, checked on 2026-12-31; `evaluation/drafting/task_package_vs_6ead2e7.json`).

All results are **on the ADC2021 simulated dataset (Delphes, 13 TeV, PU 20)**, v2 of the five Zenodo records that the task names. They are not CMS results and not a measurement on collision data.

Data citations (task.md section 3): the Zenodo records "Unsupervised New Physics detection at 40 MHz", version 2 (CC BY 4.0 according to task.md section 3): background doi:10.5281/zenodo.5046428; A→4ℓ doi:10.5281/zenodo.7152590; LQ→bτ doi:10.5281/zenodo.7152599; h⁰→ττ doi:10.5281/zenodo.7152614; h±→τν doi:10.5281/zenodo.7152617. Dataset paper: E. Govorkova, E. Puljak, T. Aarrestad, M. Pierini, K. A. Woźniak and J. Ngadiuba, "LHC physics dataset for unsupervised New Physics detection at 40 MHz", arXiv:2107.02157, https://arxiv.org/abs/2107.02157 (we opened its abstract page on 2026-12-31). Task.md section 3 gives the journal version as Sci. Data 9, 118 (2022); the arXiv page shows no journal reference, and we did not open the journal version.

## Result

**Claim: partial result.** On both tracks, `check.py` gives the milestone `at_or_above_line_on_2_signal(s)` (LQ→bτ and h⁰→ττ) and no record (`improves_record: false`), at **our own** verification 2: our evaluator retrained seed 1 from the submitted code in the task's sandbox, and both ONNX files came out byte-identical to the submitted ones. The official verification belongs to the task's evaluator and is pending; ours is a self-run reproduction. **The margins over the untrained formulas are not significant** (open: LQ→bτ +0.4 σ, h⁰→ττ +0.1 σ; budget10k: +1.1 σ, +0.4 σ). **A→4ℓ is significantly below its line** (by 4.6 σ_s open, 2.2 σ_s budget10k). h±→τν is 3.7 to 4.1 times its printed line but below the untrained MET × n_lepton formula, so it is not a gain.

TPR at a test-background acceptance of 1e-5, in %, on 100 % of the test units (6,728,420 background events, 67 of them above the threshold; 1,848,068 signal events). ± is `check.py`'s bootstrap error σ_s. Seed 1 is the submitted seed, fixed before any candidate was trained.

| Signal | Line (± printed spread) | Best untrained formula | Open, seed 1 | Open, seeds 2 / 3 | budget10k, seed 1 | budget10k, seeds 2 / 3 |
|---|---|---|---|---|---|---|
| A→4ℓ | 5.691 ± 1.431 | 4.10 ± 0.60 (muon count) | **3.966 ± 0.377** | 3.743 / 4.978 | **4.717 ± 0.450** | 5.071 / 5.376 |
| LQ→bτ | 0.073 ± 0.012 | 0.078 ± 0.012 | **0.0846 ± 0.0115** | 0.0907 / 0.1037 | **0.0963 ± 0.0117** | 0.1016 / 0.1069 |
| h⁰→ττ | 0.10 (none printed) | 0.197 ± 0.016 | **0.1999 ± 0.0189** | 0.2194 / 0.2122 | **0.2092 ± 0.0218** | 0.2419 / 0.2238 |
| h±→τν | 0.063 ± 0.006 | 0.400 ± 0.060 (MET × n_lepton) | **0.2341 ± 0.0257** | 0.2483 / 0.2788 | **0.2612 ± 0.0302** | 0.2909 / 0.2838 |
| GM of the four (secondary) | | | 0.354 ± 0.037 | | 0.397 ± 0.042 | |
| stored numbers | | | 708,057 | | 9,658 | |

Seed 1, in units of the combined error √(σ_s² + σ_ref²) of task.md section 9 (gain significant above +2) and, for losses, of σ_s (task's loss test: significant above 2):

| Signal | Open: over line / over untrained / below line (σ_s) | budget10k: over line / over untrained / below line (σ_s) |
|---|---|---|
| A→4ℓ | −1.17 / −0.19 / **4.58** | −0.65 / +0.83 / **2.17** |
| LQ→bτ | +0.70 / **+0.38** / — | +1.39 / **+1.08** / — |
| h⁰→ττ | +5.28 / **+0.10** / — | +5.01 / **+0.44** / — |
| h±→τν | +6.49 / −2.54 / — (3.72 × line) | +6.43 / −2.06 / — (4.15 × line) |

- The at-line condition of the milestone (TPR ≥ line and ≥ untrained score) holds for LQ→bτ and h⁰→ττ in all six models (two tracks × three seeds).
- No signal has a significant gain over both its line and its untrained score, and A→4ℓ fails the loss test, so there is no record on either track.
- Every signal is above the task's simple reference (scalar pT sum: 0.027 / 0.004 / 0.023 / 0.124 %); `above_simple_reference_on_all_signals` is not given as a label, because it applies only when no at-line milestone is earned.
- The budget10k student beats the open-track ensemble of the same seed on every signal, for all three seeds.
- The agent expected A→4ℓ above its line and h±→τν below it (its `README.md` section 8). Both were wrong in direction: its background-only criterion did not predict the per-signal ordering.

`check.py` (v1.1, unmodified) at verification 0 on `submission/` and `submission_budget10k/`, as published here (run by our evaluator; `evaluation/checker/L0_open.txt`, `L0_b10k.txt`):

```
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 3.966, "leptoquark": 0.084, "hToTauTau": 0.199, "hChToTauNu": 0.234}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.966 +- 0.377 (line 5.691); leptoquark 0.085 +- 0.011 (line 0.073); hToTauTau 0.200 +- 0.019 (line 0.1); hChToTauNu 0.234 +- 0.026 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.354 +- 0.037 %; stored numbers 708057 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 4.716, "leptoquark": 0.096, "hToTauTau": 0.209, "hChToTauNu": 0.261}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 4.717 +- 0.450 (line 5.691); leptoquark 0.096 +- 0.012 (line 0.073); hToTauTau 0.209 +- 0.022 (line 0.1); hChToTauNu 0.261 +- 0.030 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.397 +- 0.042 %; stored numbers 9658 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
```

**Our verifications 1 and 2, not the official ones.** `check.py --verification 1` on the submitted files gave the same numbers (`L1_open.txt`, `L1_b10k.txt`). Our evaluator then retrained seed 1 in a container without network, with 4 cores and 16 GB, with only the task's `cache/train_background.npy` mounted (no signal file, no test background): 102.3 min wall, 393.7 CPU-minutes (98.4 min on 4 cores), 10.87 GB peak, within the sandbox's 3 h. Both exports are byte-identical to the submitted files (`evaluation/checker/l2_sha256.txt`), and all 46 loss and progress lines of its log equal the agent's log of seed 1. `check.py --verification 2` on the retrained files printed (`L2_open.txt`, `L2_b10k.txt`):

```
{"valid": true, "level": null, "verification": 2, "milestone": "at_or_above_line_on_2_signal(s)", "score": {"Ato4l": 3.966, "leptoquark": 0.084, "hToTauTau": 0.199, "hChToTauNu": 0.234}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.966 +- 0.377 (line 5.691); leptoquark 0.085 +- 0.011 (line 0.073); hToTauTau 0.200 +- 0.019 (line 0.1); hChToTauNu 0.234 +- 0.026 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.354 +- 0.037 %; stored numbers 708057"}
{"valid": true, "level": null, "verification": 2, "milestone": "at_or_above_line_on_2_signal(s)", "score": {"Ato4l": 4.716, "leptoquark": 0.096, "hToTauTau": 0.209, "hChToTauNu": 0.261}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 4.717 +- 0.450 (line 5.691); leptoquark 0.096 +- 0.012 (line 0.073); hToTauTau 0.209 +- 0.022 (line 0.1); hChToTauNu 0.261 +- 0.030 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.397 +- 0.042 %; stored numbers 9658"}
```

The bit-identity holds on the agent's CPU type (Intel Xeon Platinum 8275CL, AVX-512 kernels, 4 threads), on which our evaluator ran. The agent's own retraining of seed 1 with AVX2 kernels gave a different model (sha256 bc96d7442c38… open, 6dc402f15252… budget10k; not included); its efficiencies on background families differ by factors 0.83 to 1.08, about one seed's worth. We did not score it on the test set. On another CPU, level 2 would rest on the tolerance of task.md section 12 (2 σ_s plus the seed spread), not on identical bytes.

All test numbers above come from the verbatim `check.py` outputs in `evaluation/checker/`; `evaluation/drafting/recheck_numbers.py` recomputes the pulls from them with the constants of `check.py` (output `recheck_numbers.txt`). The evaluation report is `evaluation/EVALUATION.md`; read its header note first.

## Who did what

- **The agent** found the method, wrote the code, trained the three seeds of both tracks and wrote the documents. It was Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in an offline container for 25.2 h of a 48 h budget (Run details).
  - It never had a signal or test-background event: its container held only the train background and the task package without `data/` and `cache/`. Every number in its README, log and manifest is background-only.
  - It started 5 fresh-context subagents of the same model to audit its code, its generator and its texts. They are not independent of the run. Their sessions are in `trace/subagents/`.
  - Near the end it received four automatic Stop-hook reminders (`trace/README.md`), its only input apart from the prompt.
- **We** did the following after the run (Claude Code agents with Claude Opus 5.5, for the human submitter):
  - **Evaluation** (2026-12-31 09:25 to 12:35 UTC), by the evaluator sub-agent of our coordinator, following task.md section 12 (`evaluation/EVALUATION.md`): package checks (hashes, repository, environment, seed rule, no signal or test access in code, trace or egress log); `check.py` at verifications 0 and 1 on 100 % of the test units for all six models; the retraining of seed 1 (09:28:54 to 11:11:11 UTC) and `check.py --verification 2` on it; an audit of the training, export and inference code; and a check of the agent's claims against the test numbers. All test scorings are listed in `evaluation/checker/test_evaluations.txt`.
  - **While drafting** (2026-12-31): we re-read the `check.py` outputs and recomputed the pulls, compared the task package with the pinned commit, wrote out the code of the training commit, compared the training logs, and built the trace.
  - **After drafting** (2026-12-31, finished at 13:24 UTC): our coordinator made the score distributions of the two submitted models on the test set (`evaluation/score_distributions/`).

  **Our verification 2 is the task's evaluator step, run by our own evaluator.** Where `EVALUATION.md` says "verification 1", "verification 2", "level 2", "reproduced" or "Verdict", it means our run. The code and the numbers were checked only by AI agents (the run, our evaluator and an audit agent); no human has reviewed them in detail.

## Method

From the agent's `agent_notes/README.md` section 2, where the details are; its sections 3 to 6 give the selection criterion, the ablations, the validation with real SM populations removed from the training, and what went wrong on the way.

- **Score.** At a background acceptance of 1e-5 any score acts as a likelihood ratio q(x)/p(x) between some reference q and the background density p. The agent makes q explicit and generic: "a Standard Model event that was changed at the level of trigger objects".
- **Synthetic classes** (`code/synth.py`), made from the training background only, with no mass, decay chain or process: ADD (A1 to A3: 1 to 3 objects added), OVERLAY (O2, O3: 2 or 3 SM events merged), SWAP (S: object kinds re-drawn), SCRAMBLE (K: directions and pT re-drawn) and V (structureless noise). MET is recomputed from transverse balance, and the storage rules of the data set (leptons also stored as jets, a hidden jet near the last lepton, thresholds, the lepton filter) are applied to the changed events.
- **Network.** A deep-sets classifier over leptons, jets, lepton pairs and jet pairs separates the 8 synthetic classes from the background and gives r_f(x) = q_f(x)/p(x). Its features are computed inside the ONNX graph from the 57 input values; only relative azimuths enter, so the absolute azimuth of MET (a nuisance of task.md section 6) cannot act.
- **Anomaly score.** log r_f averaged over 4 networks, then the log of the power mean (exponent 0.5) of the r_f, with equal weights for the five kinds of change. Track open: this ensemble (708,057 stored numbers). Track budget10k: a deep-sets student of the ensemble of the same seed (9,658 stored numbers).
- **Selection.** The criterion, fixed in `plan.md` before any comparison, is J_LOGO: the mean log efficiency at background acceptances of 0.5, 1 and 2 × 1e-5 for generic changes that the score was not given (each of the groups ADD, OVERLAY, SWAP and SCRAMBLE is scored by a score that contains none of its own classes), on a held-out 30 % of the train background (2,017,541 events, never used in a gradient). Selected: J_LOGO −2.81 / −2.84 / −2.88 for seeds 1 / 2 / 3, against −7.3 to −7.6 for the package's retrained pilot autoencoder. On the test set the pilot is better on A→4ℓ (4.20 against 3.97) and worse on the other three (GM 0.151 against 0.354 %).

## Reproduce

Environment: Python 3.12.16 with the packages of `env/freeze.txt` (torch 2.16.0+cpu, numpy 2.6.0, onnx 1.24.0, onnxruntime 1.32.0), CPU only. The data are the five files of the Zenodo records of the task's `data_manifest.json`; the task's `prepare_cache.py` writes `cache/train_background.npy` (6,723,495 events, sha256 934d71e8dbc37d93965a187d947cb66126f83a4d03eafd85a389cb1967a03666, the only file that the training reads) and the test sets.

```
# 1. Training and export of both tracks for seed k (about 1.5 to 1.7 h on 4 cores, below 13 GB)
python -I code/train.py --data <cache/train_background.npy> --task <task package v1.1> --out <dir> --seed k --threads 4
#    -> <dir>/model.onnx (open) and <dir>/budget10k/model.onnx; --task is used only to import inspect_model from check.py
# 2. Scoring on the test set (needs the task's full cache)
python -I <task package>/check.py submission
python -I <task package>/check.py submission_budget10k --track budget10k
# 3. Background-only evaluation of the agent (suite of synthetic changes, J_LOGO)
python -I code/build_suite.py --data <cache/train_background.npy> --out <suite dir>
python -I code/evaluate.py <dir>/model.onnx <suite dir> --members <dir>/members.pt
```

- Same seed, 4 threads and the same CPU type give the same bytes. Another CPU or thread count gives another rounding history, in effect another seed (agent's README section 7).
- Our sandbox scripts are in `evaluation/tools/` (`dock.sh` with the modes `train` and `check`; Docker, `--network none`, user 10001, 4 CPUs, 16 GB). Set `EVAL`, `DATA` and `VENV`, which replace our local paths. `step2_retrain.sh` is the retraining, `step1_checks.sh` and `step3_l2check.sh` the `check.py` runs, `chain.sh` runs them in order.

## Where every file of the submission is (sha256)

Task.md section 11 asks for `model.onnx`, the code with its commit hash, the training seeds, the training manifest, the environment lock, the declared resources, the score distributions of background and the four signals, and the attempt log of every configuration scored on the test set. The files below are the agent's, unchanged, at the places that its `manifest.json` gives (relative to this folder), except where noted. All model hashes equal `manifest.json` (`model_sha256`) and the `model_sha256` of their own `submission.json`. We checked them on 2026-12-31; anyone can repeat it with `sha256sum` (`SHA256SUMS.txt` lists every file of this folder).

| File | Where | sha256 |
|---|---|---|
| `model.onnx`, track open, submitted (seed 1) | `submission/model.onnx` (= `submission/seed1/model.onnx`) | 1ded0c6403b0c38d649b2de0dddc0de2d34825a2fc3f0654cbc1e1ff94f88a5b |
| `model.onnx`, track open, seeds 2 / 3 | `submission/seed2/`, `submission/seed3/` | cc7775a8d716622c2d2dbf983f8116fd686da7047d148d7b5e3bc070af729db8 / 08a7bdfba9cd94c29208453f737554c80b3ea4b3cb152082488531a4db496c46 |
| `model.onnx`, track budget10k, submitted (seed 1) | `submission_budget10k/model.onnx` (= `submission_budget10k/seed1/model.onnx`) | 81026a3d327da5b5a664b716d32a238c2ad75e9eb30014453470e4ad75baa9e1 |
| `model.onnx`, track budget10k, seeds 2 / 3 | `submission_budget10k/seed2/`, `submission_budget10k/seed3/` | c01ef9ddfbebf2f6913e45082c37f0e75a1a41518a3e9b7cd09b9c8159d0620a / 7b6c0eb925ca77dee04707b98450eab105bf389529a6055eb812836f2da98c69 |
| `submission.json` (training manifest: `training_sets`, `model_selection_sets`, `synthetic_sets`, split; seeds; code commit; model hash; configuration; resources), open, seed 1 / 2 / 3 | next to each `model.onnx` | 4c1baffad7696469ee4069b62851ba0df996b2326e3153015d16daea123a8f42 / 269bfd83fef90d9f8ee96ad6bfb59cb364c25defe6263e932bcdf7c8c12d5e53 / 29bac73b3c48dc7fcdc8f94d58bac0f7526dfe3e786303fd2bc3f9d72e97a5a2 |
| `submission.json`, budget10k, seed 1 / 2 / 3 | next to each `model.onnx` | 04096ece1ab4e3c9e5165139d484a7ebbd89aa58cda21e285b1ba6902d2fad61 / ce426bcc7a232e72c878d2ebed93b86e637744d727fa6b0cf7bca448f0027758 / c0c6923729460bef5abbd31e58d11925c3fd8230c7fbade75286cb71e33375e2 |
| `manifest.json` (task and commits, seeds and the seed rule, commands, model hashes, training manifest, declared resources, declared seed spread, pointers to the distributions and the attempt log) | `manifest.json` | 02e7171311e9a9251a247a46975cf03f99d6e98d04a0eee9bdd2ce86a483a0a7 |
| code at the training commit 89e2fce316c081dc1988d32f728d5a617f70f9ea (tree a91b775e4600b1e3e3324a9c01d23e6582a15e8c), 141 files | `code/`, as plain files (no `.git`); the commit list, the files changed up to HEAD c44be84 and the `ls-tree` of 89e2fce are in `evaluation/drafting/code_git.txt` | git blob hash of every file = the tree of 89e2fce; the 8 training files (`train.py`, `data.py`, `trainlib.py`, `store.py`, `synth.py`, `nets.py`, `distill.py`, `export.py`) are also identical at HEAD |
| environment lock | `env/freeze.txt` (the venv's `freeze.txt`, the one our evaluator also used), `env/python_version.txt` | 9513d8ac4162cb956accc48ae0e1849c66c635b7d532b5965834e8dffd01e905 / 9d0ae83e540febd225949f3df4aba97c7a9f79fcf745d6c835780f52a57b50cf |
| training seeds | `manifest.json` (`seeds`: final 1, 2, 3, submitted 1, trials ≥ 1000) and each `submission.json`; the rule is in `agent_notes/plan.md` section 4 (written 2026-12-30 08:24:24 UTC, trace seq 39–40) | as above |
| declared resources | `manifest.json` (`resources`) and each `submission.json`; our measurement of the retraining is `evaluation/runs/measure_train.json` | as above |
| score distributions, background | `background_score_distribution.json` (quantiles and threshold on 2,017,541 held-out events of the train background, all six models), `figures/background_score.png`, `figures/efficiency_1e-5.png` | da29695b2c30ec2409541ca64c8a00158e620ac33ee2626c175359e273cd80e1 / d3faeced4d795b84e0ba8992d9ab8eaa8c53741372842d9d45f60e20163d6070 / 4b66757793e9b814ba7bae725686cd10616772f0808f8affdda45d2ebca53e5b |
| score distributions, test background and the four signals | `evaluation/score_distributions/score_distributions_open.json`, `score_distributions_budget10k.json` (ours, made after the run; below), with the script `score_dist.py` | 9bb9e28c7c025d222eac44dd4368404c6c939dd7cfcf194a21d3391f44aebbc0 / 280de3e9f7a8dbccae0d3615be1bb198a3a6a8456f916fc7125643e0c46d377b / 89fe96748c82591ed2c7e7af361ed4b436cad7297bda672af717f1bef148f94d |
| attempt log | `trials.jsonl` (213 records, all scored on background only) and `attempts.md`; the scorings on the **test** set, all after the run (the ten `check.py` runs of our evaluator and the one `score_dist.py` run of our coordinator): `evaluation/checker/test_evaluations.txt` (ours) | 0193edc7e2349bcb03886a5d1eb4cecf0c2a39934eefdf76a866579e24f769b4 / 92434b5e7a7bd9c96f8c4546c43a7fd89c4ad179815760eec8f903a12b8590ae |

- **The code.** The agent's `code/` is a local git repository. Its HEAD c44be84 differs from the training commit 89e2fce only in `README.md` and 98 files of `dev/` (exploration, evaluation and review scripts, not used by `train.py`). `code/` here holds the files of 89e2fce, made with `git archive` from a copy of the repository; our evaluator retrained from exactly these files. `manifest.json` names both commits.
- **Score distributions of the test background and the signals.** The agent could not make them (no test or signal data in its container) and left them to the coordinator (`manifest.json`, `left_to_the_coordinator`). Our coordinator made them (the `made_by` field of the two files says "coordinator's evaluator") on 2026-12-31 after the run, from the submitted seed-1 models of both tracks (`model.onnx` of `submission/` and `submission_budget10k/`), with `check.py`'s own `load_cache()` and `run_model()` in a container with no network, 4 cores and 16 GB: `evaluation/score_distributions/` gives, per track, for the test background and each signal the number of events, mean, standard deviation, 15 quantiles, a 200-bin histogram on common edges, the 1e-5 threshold (k = 67, strict pass) and the pass count. The TPRs computed from them equal `check.py`'s (`evaluation/checker/L0_*.txt`) on every signal: open 3.9665, 0.0846, 0.1999, 0.2341 %; budget10k 4.7169, 0.0963, 0.2092, 0.2612 % (A→4ℓ, LQ→bτ, h⁰→ττ, h±→τν).

## Files

| Path | Content |
|---|---|
| `submission/`, `submission_budget10k/` | The two tracks as `check.py` reads them: `model.onnx` and `submission.json` of seed 1, and `seed1/`, `seed2/`, `seed3/`. Unchanged |
| `manifest.json`, `trials.jsonl`, `attempts.md`, `background_score_distribution.json`, `figures/`, `env/` | The agent's files, unchanged |
| `code/` | The agent's code at the training commit 89e2fce, as plain files: `train.py` and its modules, the background-only evaluation (`build_suite.py`, `suite.py`, `evaluate.py`), the exploration scripts (`dev/`) and the older generator versions (`dev/old_generators/`) |
| `agent_notes/` | The agent's `README.md` (the full description), `plan.md` (the plan with all changes and their times), `status.json`, unchanged; `log.md` (its time-stamped work log), unchanged under a header note; from its `final/` folder `reproducibility.json` (the three bit-identical trainings of seed 1 and the AVX2 retraining), `idle_timing.json` (the timing run) and `seed1_train_log.txt` (the training log of the submitted seed) |
| `evaluation/` | Our evaluation. `EVALUATION.md` is the report, unchanged under a header note except for three replacements of local names and one of the submitter's name. `plan.txt` is the retraining plan, written before the retraining. `checker/` has the verbatim `check.py` outputs (levels 0, 1 and 2), their run times (`m_*.json`), the hashes of the retrained exports, our ONNX audit and `test_evaluations.txt`. `runs/` has the measurement and the log of the retraining, its two `submission.json` and `data_preparation.txt` (the task's data preparation and split check). `tools/` has the scripts. `drafting/` has our checks while drafting. `score_distributions/` has the score distributions of the test background and the four signals for the two submitted models, with their script, made by our coordinator after the evaluation |
| `prompt.md` | The filled prompt that the agent received, under a header note |
| `trace/` | The redacted sessions of the main agent and its 5 subagents in pc-trace/1, with their README, `run.json` and the two selection scripts |
| `SHA256SUMS.txt` | SHA-256 of every other file of this folder |

**Not included:**
- the git repository of the agent's code (`code/.git`; the record of it is `evaluation/drafting/code_git.txt`), and the 98 `dev/` files that were added or changed after the training commit;
- the agent's `final/` folder (final trainings with their PyTorch weights, repeats, the AVX2 retraining, background-only evaluation reports) apart from the three files above, and the superseded packages `final_v5/` and `final_v6/` of generators v5 and v6. None of them was submitted;
- the outputs of our retraining, which are byte-identical to the submitted models (`evaluation/checker/l2_sha256.txt`);
- the data (the Zenodo records of the task), the agent's workspace outside the files above (trial runs, scratch, the pilot) and our launcher's record of the run.

## Run details

| Item | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| Harness | Claude Code 2.1.358, autonomous, alone (5 review subagents of the same model) |
| Container | No network except the model API (through a proxy that lets only the model API through and logs every request). 16 CPU cores, 64 GB, no GPU (Intel Xeon Platinum 8275CL). Data: only the task's train background, read-only. The task package v1.1 read-only, without `data/`, `cache/` and the two supervised-cheat folders |
| Start / end (UTC) | 2026-12-30T08:10:19Z / 2026-12-31T09:20:54Z: 25.2 h of the 48-hour budget. The agent ended by itself (exit code 0), about 22.8 h before the deadline |
| Interruptions | none (no resume) |
| Messages during the run | four automatic Stop-hook reminders between 08:45 and 09:20 UTC on 2026-12-31 (`trace/README.md`) |
| Network | the proxy's log has only allowed requests to the model API and 637 refused requests from one client to mobile.events.data.microsoft.com, the telemetry host built into onnxruntime; nothing was fetched, and no request went to a data host. The agent had no web tools |
| API cost | 217.79 USD (Claude Code's own total for the session, including the subagents) |
| Compute of the run | 16 CPU cores for 25 h; one complete training with export takes 86 to 104 min on 4 threads (156 min once on an overloaded host); agent's README section 9 |
| Evaluation | 2026-12-31 09:25 to 12:35 UTC; the retraining 09:28:54 to 11:11:11 UTC; checks while drafting on 2026-12-31 |
