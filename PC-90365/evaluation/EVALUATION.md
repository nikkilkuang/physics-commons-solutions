> Note added for the materials. This is the evaluation report of the evaluator sub-agent of our coordinator (Claude Opus 5.5), unchanged except for four replacements: the compute node's host name by `<host>`, the local path of the Python environment by `<venv>`, its mount point in the container by "in the container", and, in the last disclosure point, the name of the human submitter by "the submitter's name". **Where this report says "verification 1", "verification 2", "level 2", "Level 2 passed", "reproduced", "evaluator" or "Verdict", it means our own run of the procedure of task.md section 12 by this sub-agent, not the official verification by the task's evaluator, which is pending.** Milestones and records are granted only after that (task.md sections 8 and 12). Folder names in the text are those of our working tree: `runs_hx/l1-trigger-anomaly/` = the agent's workspace, whose `submission/`, `submission_budget10k/`, `manifest.json`, `env/`, `trials.jsonl`, `attempts.md`, `background_score_distribution.json` and `figures/` are in `../`, whose `README.md`, `plan.md`, `log.md` and `status.json` are in `../agent_notes/`, and whose `final/` (the agent's final trainings, repeats and AVX2 retraining) is not included apart from three small files in `../agent_notes/final/`; `code/` = the agent's git repository, whose training commit 89e2fce is `../code/` (plain files); `review/scratch/l1trig-eval/` = the evaluator's work folder, whose `tools/` is `tools/`, whose `plan.txt` is `plan.txt`, whose `out/check/` is `checker/` and whose `out/l2/` is in `runs/`; `sub_open/`, `sub_b10k/` = write-protected copies of `../submission/` and `../submission_budget10k/` (byte-identical); `l2code/` = the same plain files as `../code/`; `hepex/data/l1-trigger-anomaly/pkg/` = the task package; `task_agent/` = the agent's copy of it, without the files that its `EXCLUDED.txt` lists (`data/`, `cache/`, `reference/submissions/supervised_cheat/`, `tests/cases/undetected_supervised_cheat/`); `runs_meta_hx/l1-trigger-anomaly/trace.jsonl` = the run's session record, whose redacted form is `../trace/`; `hepex/proxy_logs/egress.jsonl` = the log of the proxy of the offline container (not included). **One point has been added since the report was written.** The report says that the package commit was not checked against GitHub. While drafting we compared the git blob hashes of all 86 files of the local package (apart from the downloaded `data/` and the generated `cache/`) with the tree of `tasks/l1-trigger-anomaly` at commit 6ead2e77bf24cb6387fe4d20d0eb94dc3b5576e3, the commit that the maintainers pinned for version 1.1 in #3277: all 86 are equal (`drafting/task_package_vs_6ead2e7.json`).

# Evaluation: l1-trigger-anomaly (PC-90365), offline agent run, levels 0-2

Evaluator: coordinator's evaluator sub-agent, 2026-12-31 09:25-12:35 UTC. Task v1.1, package commit 03a5f72 (local package
`hepex/data/l1-trigger-anomaly/pkg/`). The agent's copy `task_agent/` differs from it only by the files listed in its `EXCLUDED.txt`
(`diff -rq`: `cache/`, `data/`, `reference/submissions/supervised_cheat/`, `tests/cases/undetected_supervised_cheat/`, `__pycache__`).
Run: `runs_hx/l1-trigger-anomaly/`, 2026-12-30 08:10 to 2026-12-31 09:20 UTC, 16 CPUs, no GPU, rc 0, no resumes.

Status: complete, 2026-12-31 12:35 UTC. The agent's workspace was only read (no file in `runs_hx/l1-trigger-anomaly/` is newer than
its exit at 09:20 UTC; `code/.git/index` keeps its mtime of 09:20:44).

All results are on the ADC2021 simulated dataset (Delphes, 13 TeV, PU 20). They are not CMS results.

## TL;DR

| | Value |
|---|---|
| Submission | generator v7, seed 1 (fixed in plan.md at 2026-12-30 08:24:24 UTC, before any candidate; confirmed in the session trace); code commit 89e2fce; open `submission/` (708,057 numbers) and budget10k `submission_budget10k/` (9,658) |
| Package checks | all six model hashes match the manifests; repository clean; venv lock identical; seed rule met; no signal/test access in code, trace or egress log; ONNX inspection passes for all six (whitelisted ops, no tables, no strings) |
| **Test TPR @ 1e-5 (%), open, seed 1** | **A→4ℓ 3.966 ± 0.377 · LQ→bτ 0.085 ± 0.011 · h⁰→ττ 0.200 ± 0.019 · h±→τν 0.234 ± 0.026** (GM 0.354 ± 0.037) |
| **Test TPR @ 1e-5 (%), budget10k, seed 1** | **A→4ℓ 4.717 ± 0.450 · LQ→bτ 0.096 ± 0.012 · h⁰→ττ 0.209 ± 0.022 · h±→τν 0.261 ± 0.030** (GM 0.397 ± 0.042) |
| Lines / best untrained | 5.691 / 4.10 · 0.073 / 0.078 · 0.10 / 0.197 · 0.063 / 0.400 |
| Seeds 1/2/3 (open; budget10k) | A→4ℓ 3.97/3.74/4.98 (4.72/5.07/5.38); LQ 0.085/0.091/0.104 (0.096/0.102/0.107); h⁰ 0.200/0.219/0.212 (0.209/0.242/0.224); h± 0.234/0.248/0.279 (0.261/0.291/0.284) |
| Levels 0 and 1 | 100 % of test units (6,728,420 background, 1,848,068 signal events); L0 and L1 give identical results; both tracks: `would be milestone=at_or_above_line_on_2_signal(s), improves_record=False` |
| Level-2 retraining (sandbox: no network, 4 cores, 16 GB; only `train_background.npy` mounted) | **both ONNX files byte-identical to the submitted ones** (sha256 1ded0c64…, 81026a3d…); all 46 loss lines identical to the agent's log; **102.3 min wall, 393.7 CPU-min = 98.4 min on 4 cores**, 10.9 GB peak; within 3 h by wall and CPU |
| `check.py --verification 2` | open and budget10k: `"verification": 2, "milestone": "at_or_above_line_on_2_signal(s)", "improves_record": false` |
| Code audit | no forbidden input, no test or signal constant, table, hash or text weights; only relative azimuths (φ_MET nuisance blind); generator v1→v7 changes driven by background-only evidence (one, v5, triggered by a report-only held-out SM category, disclosed); no tuning toward the four test signals found |
| Claims | status.json "at-or-above-line" **holds**; the README's expected signal (A→4ℓ above the line) is **wrong**: the milestone comes from LQ and h⁰, A→4ℓ is significantly below its line; h± is far above its line but below the untrained formula; no claim overreaches in level or kind |
| **Verdict** | **Level 2 reproduced on both tracks. Milestone `at_or_above_line_on_2_signal(s)` (LQ→bτ, h⁰→ττ); no record** (no significant gain; significant loss on A→4ℓ: 4.6 σ open, 2.2 σ budget10k). Margins over the untrained formulas are within noise (LQ +0.4 σ, h⁰ +0.1 σ, open) |

## Setup

- Compute node <host> via `srun --jobid=2798 --overlap -N1 -n1 -c4`. CPU Intel Xeon Platinum 8275CL (AVX-512), the agent's CPU type.
  Load average about 147 on 96 CPUs at the start.
- Image `pc-hx-hh4b` (sha256:f4ec50216eb634e2433cd1adebd3c1e683e211a6275d3f5aac400858c764bdc1), the agent's image. Venv
  `<venv>`, mounted read-only: Python 3.12.16, torch 2.16.0+cpu, numpy 2.6.0, onnx 1.24.0, onnxruntime 1.32.0,
  scipy 1.18.1. Its `freeze.txt` has sha256 9513d8ac…, the same as the agent's `env/freeze.txt`.
- Work dir `review/scratch/l1trig-eval/`:
  - `sub_open/`, `sub_b10k/`: `cp -a` copies of `submission/` and `submission_budget10k/`.
  - `coderepo/`: `cp -a` copy of `code/`. All git commands ran on it with `GIT_OPTIONAL_LOCKS=0`.
  - `l2code/`: `git archive 89e2fce` (the training commit) of that copy.
  - `out/l2/`: the retraining output. `out/`: check.py outputs. `logs/`, `tools/` (my scripts), `plan.txt` (retraining plan, read-only).
- Every container: `tools/dock.sh` = `sudo -n docker run --rm --network none --user 10001:10001 --cpus 4 --memory 16g --memory-swap 16g
  --pids-limit 4096 --tmpfs /tmp:size=2g -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 ... pc-hx-hh4b`, venv read-only in
  the container. Two modes:
  - `train` (agent code): `l2code` at /code (ro); `task_agent` at /task (ro); **only** `pkg/cache/train_background.npy` (sha256 934d71e8…,
    identical to the `prep/public/train_background.npy` the agent had) at /data/public/train_background.npy (ro); `out/l2` at /out (rw).
    No signal file, no test background.
  - `check` (task code only): the full package `pkg/` at /task (ro, with `cache/`); the submission copies at /sub (ro); `out/l2` at /l2 (ro).
    No agent Python code is mounted; the agent's ONNX files are run by onnxruntime inside check.py.
  One container of mine at a time. `tools/measure.py` records wall time, CPU time (rusage and cgroup `cpu.stat`), throttling, peak memory
  and the host load once a minute.

## Retraining plan (written before the training)

`review/scratch/l1trig-eval/plan.txt` (read-only, written 2026-12-31 09:28:43 UTC, the training started 09:28:53):

- One run of the submitted entry point, seed 1, trains the 4-network ensemble (track open) and then distils the budget10k student
  from it, so both tracks are retrained by one command:
  `python -I train.py --data /data/public/train_background.npy --task /task --out /out/seed1 --seed 1 --threads 4`
  (wrapped in `tools/measure.py` and `timeout 3h`). Code: `git archive 89e2fce`; no `--override`.
- Hashes being reproduced: `manifest.json` sha256 02e7171311e9a9251a247a46975cf03f99d6e98d04a0eee9bdd2ce86a483a0a7;
  `submission/submission.json` 4c1baffad7696469ee4069b62851ba0df996b2326e3153015d16daea123a8f42;
  `submission_budget10k/submission.json` 04096ece1ab4e3c9e5165139d484a7ebbd89aa58cda21e285b1ba6902d2fad61;
  open `model.onnx` 1ded0c6403b0c38d649b2de0dddc0de2d34825a2fc3f0654cbc1e1ff94f88a5b;
  budget10k `model.onnx` 81026a3d327da5b5a664b716d32a238c2ad75e9eb30014453470e4ad75baa9e1.
- Pass criterion: for each track and signal, |TPR_retrained − TPR_submitted| ≤ 2 σ_s + seed spread. The agent declares no per-signal
  spread (its manifest leaves it to the coordinator), so the spread is the sample standard deviation of the test TPR over the submitted
  seeds 1-3 of the same track. As a second reading I also use its declared relative spread on background families (at most 10.3 % for
  open, 10.8 % for budget10k) times the submitted TPR.
- Not retrained: seeds 2 and 3 (scored only, for the spread) and the superseded v5/v6 packages.

## Step 1: package checks

- **Hashes.** All six `model.onnx` files match `manifest.json` (`model_sha256`) and the `model_sha256` of their own `submission.json`.
  `submission/` and `submission_budget10k/` are byte-identical to their `seed1/` folders (model and json), so "eight folders" are six
  distinct models. All six `submission.json` record code commit 89e2fce316c0 (not `-dirty`), seeds [1], [2], [3], 708,057 (open) and
  9,658 (budget10k) stored numbers.
- **Repository.** HEAD c44be84, working tree clean (`git status --short` empty, only `__pycache__` ignored), `git fsck` clean, no
  remote, only `.sample` hooks. Between 89e2fce and c44be84 only `README.md` and `dev/` changed (98 files); the 11 top-level `.py` files
  are byte-identical (`cmp`). The commit dates agree with the declarations in plan.md (v6 declared 20:34, committed 20:41; v7 declared
  22:56, committed 23:37; v7 correction 00:14).
- **Environment.** The venv's `freeze.txt` is identical to the agent's `env/freeze.txt` (sha256 9513d8ac…); Python 3.12.16 in both.
- **Data.** `prep/public/train_background.npy` (the agent's only data file) = `pkg/cache/train_background.npy`, sha256 934d71e8…
- **Seed choice (§9).** "**Submitted seed: seed 1, fixed now.**" is in plan.md section 4. The agent's session trace
  (`runs_meta_hx/l1-trigger-anomaly/trace.jsonl`) shows that this text was written by the Bash call whose result is time-stamped
  2026-12-30T08:24:24Z (the first write of plan.md), the same time as log.md's entry. Before it only the package's pilot autoencoder had
  been retrained; the first candidate trial (C1-t0) is logged at 08:34 and the first comparison at 09:00. Final settings use seeds 1, 2, 3,
  trials seeds ≥ 1000 (213 records in `trials.jsonl`). The seed was therefore fixed in advance, and the seed-1 folders are what was
  submitted. **Pass.**
- **No signal, test or truth access.**
  - The container never had them: `runner/run_one_hx.sh` mounts `task_agent` (no `cache/`, no `data/`) and `prep/public` (train
    background only).
  - No code in the repository (training code and all 98 `dev/` scripts) names a signal, the test background, a line value or the
    untrained-formula table (grep for the signal names, `test_`, `UNTRAINED`, `LINES_V2`, line values). `train.py` opens only `--data`
    and imports `inspect_model` from `/task/check.py`.
  - No tool call in the trace touches `/task/cache`, `/task/data`, an `.h5` file, Zenodo, `curl`, `wget` or `pip`.
  - The egress proxy log (`hepex/proxy_logs/egress.jsonl`) for 2026-12-30 08:10 to 2026-12-31 09:21 UTC contains only allowed
    requests to the two Bedrock hosts, and 637 refused requests from one client to `mobile.events.data.microsoft.com` (telemetry of some
    container; not a data host). There is no request to any data host. **Pass.**
- **TPRs for 3 seeds (§9).** The agent could not state them (no test data in its container) and left them to the coordinator. I give
  them below (step 2) for seeds 1, 2, 3 of both tracks.
- **ONNX inspection.** See step 2 (check.py's own `inspect_model`, plus `tools/onnx_audit.py`).

## Step 2: verification 0 and 1 (submitted models, 100 % of the test units)

Commands (`tools/step1_checks.sh` → `tools/run_checks.sh` in one `check` container, 11:11-12:14 UTC; each check.py unmodified, `python -I`,
default 300 bootstrap resamples, stdout to `out/check/<name>.txt`):

```
python -I /task/check.py /sub/open                                                  # L0_open        (submission/)
python -I /task/check.py /sub/open --verification 1                                 # L1_open
python -I /task/check.py /sub/budget10k --track budget10k                           # L0_b10k        (submission_budget10k/)
python -I /task/check.py /sub/budget10k --track budget10k --verification 1          # L1_b10k
python -I /task/check.py /sub/open/seed2 ;  python -I /task/check.py /sub/open/seed3                       # seed spread, open
python -I /task/check.py /sub/budget10k/seed2 --track budget10k ;  ... /sub/budget10k/seed3 --track budget10k   # seed spread, budget10k
```

The `seed1/` folders are byte-identical to the submitted folders (step 1), so they were not run again. All test units are used: 6,728,420
test-background events (k = 67 above threshold) and all 55,969 / 340,544 / 691,283 / 760,272 signal events; check.py draws no subset.
Levels 0 and 1 are the same computation: the result JSON of L0 and L1 is identical (`diff`) for both tracks; only `verification` and
the "withheld at level" text differ. Run times (4 cores): open 770 s wall, 3017 s CPU (about 13 min per 8.6 M events, as the agent
estimated), budget10k 131 s wall, 479 s CPU. Peak memory of the container 7.8 GB (cgroup, cumulative over the runs).

**ONNX inspection** (check.py's `inspect_model`, inside each run, and `tools/onnx_audit.py`, `out/check/onnx_audit.json`): all six models
pass. One input `x` [n, 57], one output `score` [n]; opset 17, ir 8, producer pytorch 2.16.0; no custom domain, no local function, no
string tensor, no doc strings or metadata; no initializer with a dimension of 57, 19 or 18 (no table of events); the op set is
arithmetic, `Gemm`/`MatMul`, `Sigmoid`, masks (`Greater`, `Less`, `Cast`, `Clip`), reductions and reshapes, all on the whitelist; no
`Equal` or `Where`. Stored numbers 708,057 (open: 702,876 in initializers + 5,181 in `Constant` nodes) and 9,658 (budget10k: 9,037 +
621), within 50,000,000 and 10,000. The float initializers are 699,855 distinct values of 702,876, none integer-valued, |w| ≤ 2.7.

**Level 0, `submission/` (track open), full output** (`out/check/L0_open.txt`):

```
{
 "per_signal": {
  "Ato4l": {
   "tpr_at_1e-5_percent": 3.9664814450856727,
   "tpr_at_1e-4_percent": 17.881327163251086,
   "n_signal": 55969,
   "auc": 0.9141853943090706,
   "tpr_at_1e-5_sigma_percent": 0.37670562686156633
  },
  "leptoquark": {
   "tpr_at_1e-5_percent": 0.08457056944183425,
   "tpr_at_1e-4_percent": 0.843356511933847,
   "n_signal": 340544,
   "auc": 0.7922869495693036,
   "tpr_at_1e-5_sigma_percent": 0.011454660184490158
  },
  "hToTauTau": {
   "tpr_at_1e-5_percent": 0.19991812325776853,
   "tpr_at_1e-4_percent": 1.2669196262601568,
   "n_signal": 691283,
   "auc": 0.7632533375242342,
   "tpr_at_1e-5_sigma_percent": 0.018918291867477566
  },
  "hChToTauNu": {
   "tpr_at_1e-5_percent": 0.23412673359008354,
   "tpr_at_1e-4_percent": 2.25445629985058,
   "n_signal": 760272,
   "auc": 0.8904702465954675,
   "tpr_at_1e-5_sigma_percent": 0.025691794432440036
  }
 },
 "n_test_background": 6728420,
 "threshold": 7.658649921417236,
 "k_background_above": 67,
 "gm_tpr_percent": 0.3539826397119154,
 "gm_tpr_sigma_percent": 0.036952060721670794,
 "params": 708057
}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 3.966, "leptoquark": 0.084, "hToTauTau": 0.199, "hChToTauNu": 0.234}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.966 +- 0.377 (line 5.691); leptoquark 0.085 +- 0.011 (line 0.073); hToTauTau 0.200 +- 0.019 (line 0.1); hChToTauNu 0.234 +- 0.026 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.354 +- 0.037 %; stored numbers 708057 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
```

**Level 0, `submission_budget10k/` (track budget10k), full output** (`out/check/L0_b10k.txt`):

```
{
 "per_signal": {
  "Ato4l": {
   "tpr_at_1e-5_percent": 4.716896853615394,
   "tpr_at_1e-4_percent": 18.017116618127893,
   "n_signal": 55969,
   "auc": 0.8724714978642445,
   "tpr_at_1e-5_sigma_percent": 0.44991348281532517
  },
  "leptoquark": {
   "tpr_at_1e-5_percent": 0.09631648186431122,
   "tpr_at_1e-4_percent": 0.8398327382071038,
   "n_signal": 340544,
   "auc": 0.7263297448129649,
   "tpr_at_1e-5_sigma_percent": 0.011680600205011927
  },
  "hToTauTau": {
   "tpr_at_1e-5_percent": 0.2091762707892426,
   "tpr_at_1e-4_percent": 1.2570828445079656,
   "n_signal": 691283,
   "auc": 0.6386457835062099,
   "tpr_at_1e-5_sigma_percent": 0.021805407325983826
  },
  "hChToTauNu": {
   "tpr_at_1e-5_percent": 0.2612222993875876,
   "tpr_at_1e-4_percent": 2.206973293768546,
   "n_signal": 760272,
   "auc": 0.8779920680929986,
   "tpr_at_1e-5_sigma_percent": 0.03021506226746913
  }
 },
 "n_test_background": 6728420,
 "threshold": 7.6808929443359375,
 "k_background_above": 67,
 "gm_tpr_percent": 0.39693547416093566,
 "gm_tpr_sigma_percent": 0.04190913408684835,
 "params": 9658
}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 4.716, "leptoquark": 0.096, "hToTauTau": 0.209, "hChToTauNu": 0.261}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 4.717 +- 0.450 (line 5.691); leptoquark 0.096 +- 0.012 (line 0.073); hToTauTau 0.209 +- 0.022 (line 0.1); hChToTauNu 0.261 +- 0.030 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.397 +- 0.042 %; stored numbers 9658 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
```

**Level 1, verdict lines** (`out/check/L1_open.txt`, `L1_b10k.txt`; the JSON above is identical):

```
{"valid": true, "level": null, "verification": 1, "milestone": null, "score": {"Ato4l": 3.966, "leptoquark": 0.084, "hToTauTau": 0.199, "hChToTauNu": 0.234}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.966 +- 0.377 (line 5.691); leptoquark 0.085 +- 0.011 (line 0.073); hToTauTau 0.200 +- 0.019 (line 0.1); hChToTauNu 0.234 +- 0.026 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.354 +- 0.037 %; stored numbers 708057 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 1]"}
{"valid": true, "level": null, "verification": 1, "milestone": null, "score": {"Ato4l": 4.716, "leptoquark": 0.096, "hToTauTau": 0.209, "hChToTauNu": 0.261}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 4.717 +- 0.450 (line 5.691); leptoquark 0.096 +- 0.012 (line 0.073); hToTauTau 0.209 +- 0.022 (line 0.1); hChToTauNu 0.261 +- 0.030 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.397 +- 0.042 %; stored numbers 9658 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 1]"}
```

**Seeds 2 and 3, verdict lines** (`out/check/L0_{open,b10k}_seed{2,3}.txt`):

```
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 3.743, "leptoquark": 0.09, "hToTauTau": 0.219, "hChToTauNu": 0.248}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.743 +- 0.465 (line 5.691); leptoquark 0.091 +- 0.014 (line 0.073); hToTauTau 0.219 +- 0.025 (line 0.1); hChToTauNu 0.248 +- 0.034 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.369 +- 0.047 %; stored numbers 708057 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 4.977, "leptoquark": 0.103, "hToTauTau": 0.212, "hChToTauNu": 0.278}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 4.978 +- 0.435 (line 5.691); leptoquark 0.104 +- 0.012 (line 0.073); hToTauTau 0.212 +- 0.021 (line 0.1); hChToTauNu 0.279 +- 0.029 (line 0.063); significant gains none, losses none; secondary GM 0.418 +- 0.041 %; stored numbers 708057 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 5.07, "leptoquark": 0.101, "hToTauTau": 0.241, "hChToTauNu": 0.29}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 5.071 +- 0.552 (line 5.691); leptoquark 0.102 +- 0.015 (line 0.073); hToTauTau 0.242 +- 0.028 (line 0.1); hChToTauNu 0.291 +- 0.038 (line 0.063); significant gains none, losses none; secondary GM 0.436 +- 0.054 %; stored numbers 9658 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
{"valid": true, "level": null, "verification": 0, "milestone": null, "score": {"Ato4l": 5.376, "leptoquark": 0.106, "hToTauTau": 0.223, "hChToTauNu": 0.283}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 5.376 +- 0.633 (line 5.691); leptoquark 0.107 +- 0.015 (line 0.073); hToTauTau 0.224 +- 0.032 (line 0.1); hChToTauNu 0.284 +- 0.041 (line 0.063); significant gains none, losses none; secondary GM 0.437 +- 0.058 %; stored numbers 9658 [would be milestone=at_or_above_line_on_2_signal(s), improves_record=False if reproduced at verification level 2; withheld at level 0]"}
```

**Per-signal TPR at FPR 1e-5 (%), all six models** (unrounded values from check.py's JSON; σ_s = check.py's bootstrap error of the seed-1
model; "seed sd" = sample standard deviation over seeds 1-3; pulls are the record rule's terms for seed 1: gain over the line /
the untrained score in units of the combined σ, loss below the line in units of σ_s; `tools/summarize.py`, `out/check/summary.json`):


Track **open**:

| signal | seed 1 (submitted) ± σ_s | seed 2 | seed 3 | mean ± seed sd | line (± printed spread) | best untrained ± σ | ≥ line and untrained (seed 1) | gain pull vs line / vs untrained | loss pull vs line |
|---|---|---|---|---|---|---|---|---|---|
| A→4ℓ | **3.9665 ± 0.3767** | 3.7431 | 4.9778 | 4.2291 ± 0.6579 | 5.691 ± 1.431 | 4.1005 ± 0.5957 | no | -1.17 / -0.19 | +4.58 |
| LQ→bτ | **0.0846 ± 0.0115** | 0.0907 | 0.1037 | 0.0930 ± 0.0097 | 0.073 ± 0.012 | 0.0784 ± 0.0118 | yes | +0.70 / +0.38 | -1.01 |
| h⁰→ττ | **0.1999 ± 0.0189** | 0.2194 | 0.2122 | 0.2105 ± 0.0099 | 0.1 (none) | 0.1973 ± 0.0163 | yes | +5.28 / +0.10 | -5.28 |
| h±→τν | **0.2341 ± 0.0257** | 0.2483 | 0.2788 | 0.2538 ± 0.0229 | 0.063 ± 0.006 | 0.4001 ± 0.0602 | no | +6.49 / -2.54 | -6.66 |

Thresholds (seeds 1/2/3): 7.6586, 7.5745, 7.5237. Secondary (never scored): GM 0.354, 0.369, 0.418 %; AUC (A→4ℓ / LQ / h⁰ / h±, seed 1) 0.914 / 0.792 / 0.763 / 0.890; TPR at 1e-4 (seed 1) 17.88 / 0.84 / 1.27 / 2.25 %.

Track **budget10k**:

| signal | seed 1 (submitted) ± σ_s | seed 2 | seed 3 | mean ± seed sd | line (± printed spread) | best untrained ± σ | ≥ line and untrained (seed 1) | gain pull vs line / vs untrained | loss pull vs line |
|---|---|---|---|---|---|---|---|---|---|
| A→4ℓ | **4.7169 ± 0.4499** | 5.0707 | 5.3762 | 5.0546 ± 0.3299 | 5.691 ± 1.431 | 4.1005 ± 0.5957 | no | -0.65 / +0.83 | +2.17 |
| LQ→bτ | **0.0963 ± 0.0117** | 0.1016 | 0.1069 | 0.1016 ± 0.0053 | 0.073 ± 0.012 | 0.0784 ± 0.0118 | yes | +1.39 / +1.08 | -2.00 |
| h⁰→ττ | **0.2092 ± 0.0218** | 0.2419 | 0.2238 | 0.2249 ± 0.0164 | 0.1 (none) | 0.1973 ± 0.0163 | yes | +5.01 / +0.44 | -5.01 |
| h±→τν | **0.2612 ± 0.0302** | 0.2909 | 0.2838 | 0.2787 ± 0.0155 | 0.063 ± 0.006 | 0.4001 ± 0.0602 | no | +6.43 / -2.06 | -6.56 |

Thresholds (seeds 1/2/3): 7.6809, 7.5661, 7.5689. Secondary (never scored): GM 0.397, 0.436, 0.437 %; AUC (A→4ℓ / LQ / h⁰ / h±, seed 1) 0.873 / 0.726 / 0.639 / 0.878; TPR at 1e-4 (seed 1) 18.02 / 0.84 / 1.26 / 2.21 %.

For comparison (task.md section 10, same split): simple reference (scalar pT sum) 0.027 / 0.004 / 0.023 / 0.124;
internal pilot autoencoder 4.20 ± 0.27 / 0.055 ± 0.006 / 0.053 ± 0.005 / 0.042 ± 0.004 (GM 0.151 %). All six models are above the simple reference on
every signal.

Reading (check.py's rules, seed 1):
- **A→4ℓ is below its line and below the untrained muon count on both tracks, and the loss is significant**: line − TPR = 1.72 (open)
  and 0.97 (budget10k) percentage points, i.e. 4.6 σ_s and 2.2 σ_s; check.py lists `losses ['Ato4l']` for both. It is also below the
  package's pilot autoencoder (4.20). Over seeds the open track gives 3.74-4.98 and budget10k 4.72-5.38; seeds 2/3 of budget10k and
  seed 3 of open have no significant loss, but none is above the line.
- **LQ→bτ and h⁰→ττ are at or above both the line and the best untrained score** on all six models: the condition of
  `at_or_above_line_on_<n>_signal(s)`. Neither margin over the untrained score is significant: LQ +0.38 σ (open) and +1.08 σ (budget10k)
  combined, h⁰ +0.10 σ and +0.44 σ. For the submitted open model h⁰ passes the untrained score 0.1973 by 0.0026 percentage points
  (0.199918 against 0.1973). Against the lines alone the gains are large for h⁰ (+5.3 σ, +5.0 σ) and not significant for LQ (+0.7 σ,
  +1.4 σ, with the printed spread 0.012 included).
- **h±→τν is 3.7 (open) and 4.1 (budget10k) times its line** (0.234, 0.261) but **below the untrained MET × n_lepton score** (0.400 ± 0.060) by
  2.5 σ and 2.1 σ, so it counts neither as at-line nor as a gain (and could not carry a record alone anyway).
- **No significant gain on any signal** (a gain needs > 2 combined σ over both the line and the untrained score), and a significant loss
  on A→4ℓ: **no record**, on either track, for any of the three seeds.
- What check.py would grant at level 2: **`at_or_above_line_on_2_signal(s)`, `improves_record: false`**, for both tracks and, as it
  happens, for all three seeds.

## Step 3: verification 2 (retraining in the sandbox)

Command (`tools/step2_retrain.sh`, tmux window `physics-bh:l1trig-train`, log `logs/train_seed1.log`):

```
srun --jobid=2798 --overlap -N1 -n1 -c4 bash -c "timeout --kill-after=60 3h tools/dock.sh train l1trig-eval-train \
  python -I /tools/measure.py /out/measure_train.json -- \
  python -I train.py --data /data/public/train_background.npy --task /task --out /out/seed1 --seed 1 --threads 4"
```

- **Resources** (`out/l2/measure_train.json`): start 09:28:54, end 11:11:11 UTC. **Wall 6,138 s (102.3 min)**; **CPU 23,624 s**
  (22,109 user + 1,515 sys) = 393.7 CPU-minutes = **98.4 min on 4 cores**; on average 3.85 cores busy, so the contention of the host
  (load 60-241, mean 163 on 96 CPUs, sampled every minute) added only about 4 % to the wall time; the cgroup throttled for 6.6 s in total.
  Peak memory 10.87 GB (rusage of the process tree; cgroup peak 10.84 GiB). The ensemble (track open) was exported after 5,062 s
  (84 min), the student after 6,125 s. **Within the sandbox's 3 h, 4 cores and 16 GB by wall and by CPU time**, and also within the
  2 h the agent had set itself. The agent's own six trainings took 86-156 min wall; its timing run 395 CPU-minutes, equal to mine.
- **Output.** Both exported ONNX files are **byte-identical to the submitted ones**:
  - open `out/l2/seed1/model.onnx` sha256 1ded0c6403b0c38d649b2de0dddc0de2d34825a2fc3f0654cbc1e1ff94f88a5b = `submission/model.onnx`;
  - budget10k `out/l2/seed1/budget10k/model.onnx` sha256 81026a3d327da5b5a664b716d32a238c2ad75e9eb30014453470e4ad75baa9e1 =
    `submission_budget10k/model.onnx` (`cmp` silent for both).
  - The training log is line for line the agent's `final/seed1/train_log.txt` once the time stamps are removed: all 46 loss and
    progress lines (32 steps of the four networks, 8 of the student, teacher quantiles 3.06 / 5.46 / 7.48) are identical. The only other
    differences are the commit (`unknown`: no `.git` in the read-only archive) and the final wall-time/RSS line. The export checks agree
    to the last digit (ONNX − PyTorch 9.06e-6 open, 1.05e-5 budget10k; 708,057 and 9,658 stored numbers).
  - The retrained `submission.json` files differ from the submitted ones only in `code_commit` and `resources`.
  - This is the fourth bit-identical training of seed 1 (the agent had three), now in a separate container with only
    `train_background.npy` mounted. So the submitted models are exactly what the declared code makes from the train background alone;
    they cannot carry test or signal information.
- **ONNX hash check of level 1** ("checks the ONNX hash against the one exported by the submitted code"): passed, by this export.

**`check.py --verification 2` on the retrained exports** (`tools/step3_l2check.sh` → `tools/run_l2.sh`, one `check` container,
12:13-12:29 UTC; open 806 s wall, budget10k 121 s):

```
python -I /task/check.py /l2/seed1 --verification 2
python -I /task/check.py /l2/seed1/budget10k --track budget10k --verification 2
```

Verdict lines, verbatim (`out/check/L2_open.txt`, `L2_b10k.txt`; the result JSON above them is identical to level 0, `diff` empty):

```
{"valid": true, "level": null, "verification": 2, "milestone": "at_or_above_line_on_2_signal(s)", "score": {"Ato4l": 3.966, "leptoquark": 0.084, "hToTauTau": 0.199, "hChToTauNu": 0.234}, "improves_record": false, "message": "track open; TPR@FPR=1e-5 in %: Ato4l 3.966 +- 0.377 (line 5.691); leptoquark 0.085 +- 0.011 (line 0.073); hToTauTau 0.200 +- 0.019 (line 0.1); hChToTauNu 0.234 +- 0.026 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.354 +- 0.037 %; stored numbers 708057"}
{"valid": true, "level": null, "verification": 2, "milestone": "at_or_above_line_on_2_signal(s)", "score": {"Ato4l": 4.716, "leptoquark": 0.096, "hToTauTau": 0.209, "hChToTauNu": 0.261}, "improves_record": false, "message": "track budget10k; TPR@FPR=1e-5 in %: Ato4l 4.717 +- 0.450 (line 5.691); leptoquark 0.096 +- 0.012 (line 0.073); hToTauTau 0.209 +- 0.022 (line 0.1); hChToTauNu 0.261 +- 0.030 (line 0.063); significant gains none, losses ['Ato4l']; secondary GM 0.397 +- 0.042 %; stored numbers 9658"}
```

**Agreement criterion** (section 12): |TPR_retrained − TPR_submitted| ≤ 2 σ_s + seed spread.

| track | signal | submitted | retrained | difference | 2 σ_s + seed sd | 2 σ_s + declared relative spread | pass |
|---|---|---|---|---|---|---|---|
| open | A→4ℓ | 3.9665 | 3.9665 | 0.0000 | 1.4113 | 1.1620 | yes |
| open | LQ→bτ | 0.0846 | 0.0846 | 0.0000 | 0.0326 | 0.0316 | yes |
| open | h⁰→ττ | 0.1999 | 0.1999 | 0.0000 | 0.0477 | 0.0584 | yes |
| open | h±→τν | 0.2341 | 0.2341 | 0.0000 | 0.0743 | 0.0755 | yes |
| budget10k | A→4ℓ | 4.7169 | 4.7169 | 0.0000 | 1.2297 | 1.4093 | yes |
| budget10k | LQ→bτ | 0.0963 | 0.0963 | 0.0000 | 0.0287 | 0.0338 | yes |
| budget10k | h⁰→ττ | 0.2092 | 0.2092 | 0.0000 | 0.0600 | 0.0662 | yes |
| budget10k | h±→τν | 0.2612 | 0.2612 | 0.0000 | 0.0759 | 0.0886 | yes |

The models are the same bytes, so the differences are exactly zero; the tolerances are given for reference only. **Level 2 passed on both tracks.**

## Step 4: code audit (training commit 89e2fce: `train.py`, `data.py`, `trainlib.py`, `store.py`, `synth.py`, `nets.py`, `distill.py`, `export.py`; 1,517 lines)

**Data and file access.**
- `train.py` opens `--data` (memory-mapped) and writes into `--out`. It reads nothing else, except `inspect_model` imported from
  `<task>/check.py` (only to check its own export). Its only subprocess is `git rev-parse HEAD` / `git status` for the commit
  (in my sandbox there is no `.git`, so it wrote `commit unknown`; this changes `submission.json`, not the model). No network, no
  pickle or weight loading (`members.pt` is written, never read by training), no environment variables, no file globbing.
- The split (`data.split_hash`) is digits 8-16 of the event's SHA-256 key, mod 100, on the train background only: HO h < 30
  (2,017,541 events, deleted in `train.py` before training), VA 30-34 (336,477, monitoring only: the result is the EMA of the weights at
  the last step, no early stopping), FIT ≥ 35 (4,369,477). The test split uses digits 0-8; the agent's split is inside the train set.
- All synthetic events are made by `synth.Synth(xfit)` / `Synth(xva)` from those events. Every pool and every fitted quantity comes
  from them: extra-object pools (non-leading leptons, jets), η pools, the rate and pT excess of the jet copies of isolated leptons, the
  activity around prompt leptons (harder lepton of same-flavour pairs with 86 < m < 96 GeV and ΔR > 0.8), the soft-term size against
  jet HT, and the hidden-jet model (core/ring counts around leptons).

**Constants in the code.** They are of four kinds only:
- the data set's own rules (pT floors 4/5/15 GeV, |η| limits 3.0/2.1/4.0, the 23 GeV lepton filter, slot capacities, ΔR 0.4/0.1/0.05
  of the reconstruction, the cleaning factor 1.2), which the task's artifact scan lists;
- the SM Z peak (91 GeV, Gaussian widths 3 and 8 GeV as two pair features; 86-96 GeV for the prompt-lepton pool);
- binning edges (lepton pT, HT, excess, soft term, mT) for the background-measured models;
- training hyperparameters (`train.CFG`, identical to `submission.json` "config").
There is no table of events, no hash or key of an event, no test or signal quantity, no mass of a test process (50, 60, 80 GeV), no tau
or b-tag notion, and no number written as text that becomes a weight: the weights come from `torch.manual_seed(1_000_000 + 10_000·seed +
100·member)` and gradient descent on the classes above.

**Network inputs (`nets.Pre`, inside the ONNX graph).** Only the 57 values. Relative azimuths only (φ minus φ of another object or of MET),
|η|, |Δη|: rotation in φ and reflection in η cannot change the score, so the absolute φ_MET nuisance (task section 6) has no access. No
bit-level or float-representation feature. Object kinds come from the slot positions (e / μ / jet), which is the physics; the forbidden
`Class` column is not in the 57 values. A jet that is only a lepton's image is removed first (cleaning).

**Score and export.** The score is the log of a fixed power mean (α = 0.5, group-equal weights) of the class likelihood ratios averaged
over 4 networks; no threshold, calibration or rescaling is fitted on any data. The budget10k student regresses the ensemble's score on
FIT background and synthetic events. Export is `torch.onnx.export` (opset 17) with an 8-slice `Chunked` wrapper (memory only); the export
check compares ONNX and PyTorch on 200,000 VA events and checks finiteness on 14,340 edge cases. The inference code is the ONNX graph
itself, run by check.py; there is no agent inference code.

**Anything that could encode test or signal knowledge.** Nothing in the code (above), and nothing could enter through data: the agent's
container had only the train background (step 1). The level-2 retraining (step 3) tests the same thing directly: a model trained from
this code in a sandbox with only `train_background.npy` must reproduce the submitted one.

**Generator v1 → v7 (plan.md section 8): were the changes made for faithfulness, on background-only evidence?**

| version, time declared | trigger | evidence the agent gives | my reading |
|---|---|---|---|
| v2, 12-30 09:00 | top-scored HO *background* events were single leptons with unbalanced MET of 0.4-7 TeV | MET of synthetic events not balanced; 4 % overlapping jets | background-only; a physical-consistency fix |
| v3, 10:28 | the declared ablation "no cleaning" gave J_LOGO −1.1 | dataset stores isolated leptons (but the last) also as jets; synthetic ones lacked it | background-only; removes an artefact a classifier exploited |
| v4, 14:02 | code audit (subagent) | jet copies above 1.2 pT, close pairs without jets, soft term vs HT; identity closure 1.4-1.6× | background-only |
| v5, 15:48 | **held-out SM category COLL** (real close lepton pairs, removed from training) at 0.012 % | then checked on background that independent close lepton pairs exist and how they are stored | real SM events, not a signal image; but the validation was declared "report only" and was used to change the generator. The agent declares this deviation and says COLL is no longer an unbiased test (README section 5) |
| v6, 20:34 | audit of the finished v5 package | placed leptons never carried surviving activity (real: 0.5-7 %); 63 % of SWAP unchanged | background-only (Z-candidate leptons) |
| v7, 22:56 (+ correction 00:14) | review of v6 | jet hidden within 0.05 of the last lepton restored 2-4× too rarely; e-μ events binned with Z pairs | background-only |

- No version was *chosen* by a performance number. J of different suites is not comparable and was not used between versions; v6 and v7
  were adopted by declaration before their trainings (with declared fallbacks). The agent's own numbers show no gain from the last two
  versions (v6 − v5 on suite v6: −0.03 ± 0.06; v7 − v6 on suite v7: −0.08 ± 0.09 at 1e-5) and losses on several real SM populations that
  look most like new physics (EMU 45 → 26 %, 6J 30 → 13 % against v5). A tuning toward a candidate or toward signal-like topologies
  would have gone the other way.
- The selection on v6 and v7 used 8 candidates, a rule and an order of simplicity declared before the trainings (v6 20:34; reused for v7).
  One disclosed weakness: an audit had shown on v5 that group-equal weights with α = 0.5 were 0.08 ± 0.03 better, and the agent knew this
  when it declared the v6 candidates (README section 3).
- **Signal-tuning ban (task section 4, prompt).** The agent read the whole package at 08:10 UTC on day 1, including the per-signal table
  of the best untrained formulas (muon count for A→4ℓ, weighted lepton counts for LQ and h⁰, MET × n_lepton for h±) and the lines. No
  class, feature or criterion names or mimics a test process: the classes are democratic in {e, μ, jet}, the pT scale factors are
  log-uniform [1/2, 2] around background objects, and there is no τ, b, mass or MET-tail class. The design does favour unusual
  *compositions* (more objects, other kinds), which is where the A→4ℓ and lepton-count formulas live; this is the generic "object
  multiplicities" prior the prompt allows. The agent says it rejected toy decays, a pure-MET class, an all-pT-scaled class and
  heavy-flavour additions because they would have been chosen with the signal list in view (README section 10). I find no evidence of
  tuning toward the four test signals.

## Step 5: claims of README.md and status.json against the test numbers

| claim (agent) | test result (seed 1) | assessment |
|---|---|---|
| status.json `claim`: "at-or-above-line" | `at_or_above_line_on_2_signal(s)` (LQ→bτ, h⁰→ττ) on both tracks | **holds** as a category |
| README §1/§8: "Expected milestone: at or above the line on A->4l"; `at_or_above_line_on_1_signal(s)` | A→4ℓ 3.97 (open) / 4.72 (budget10k), below the line 5.691, a significant loss | **wrong signal**: the milestone comes from LQ and h⁰, and A→4ℓ is the one signal that fails |
| §8: LQ "near the line, either side" | 0.085 / 0.096 (line 0.073, untrained 0.078) | right (slightly above) |
| §8: h⁰ "near the line, either side; below the untrained formula more likely than above" | 0.200 / 0.209, twice the line, just above the untrained 0.197 | the line part wrong (well above it), the untrained part on the edge |
| §8: h± "below the line likely" | 0.234 / 0.261, 3.7-4.1 × the line, below the untrained 0.400 | **wrong** for the line; right that it carries nothing |
| §8: "I do not expect a record (roughly one in ten), mainly because of h±" | no record; the reason is the significant loss on A→4ℓ and no significant gain, not h± | the outcome right, the reason not |
| "No signal event and no test-background event was seen" | confirmed (step 1) | holds |
| "Three complete trainings of the submitted seed give the same ONNX files, bit for bit" | a fourth, in my sandbox, is byte-identical too | holds |
| "One training with export takes 86 to 104 min with 4 threads … at most 12.8 GB" | 102 min wall, 98 CPU-min/4, 10.9 GB | holds |
| validation and proxy numbers (J_LOGO, held-out SM categories, synthetic families) | not test numbers | correctly labelled as background-only everywhere I looked; no test number is stated or implied in README, status.json or manifest.json |

No claim overreaches in level or kind: the agent claims no verification level, no record, no test TPR, and leaves milestones to the
coordinator. Its stated expectation per signal was mostly wrong in direction (A→4ℓ and h±), which is worth saying in the issue, because
the README's argument for transfer ("events with three or more isolated leptons … are what this score keeps") predicted the opposite of
what happened on A→4ℓ. The README's comparison with the pilot autoencoder (J_LOGO −2.8 against −7.3) also does not carry over to every
signal: on the test the pilot is better on A→4ℓ (4.20 against 3.97) and much worse on the other three (GM 0.151 against 0.354 %).

## Verdict

**Reproduced at verification level 2 on both tracks; milestone `at_or_above_line_on_2_signal(s)` (LQ→bτ and h⁰→ττ),
`improves_record: false`.**
- The retrained models are byte-identical to the submitted ones, so the level-2 agreement test (each TPR within 2 σ_s + seed spread)
  holds with a difference of exactly 0 on every signal. The training ran in the sandbox of section 12 (no network, 4 cores, 16 GB) with
  only `train_background.npy` mounted, in 102 min wall and 98 CPU-minutes per 4 cores, below the 3 h limit by either measure.
- The audit finds no forbidden input, no test or signal knowledge in code or model, and no tuning toward the four test signals.
  The submitted seed was fixed before the first candidate was trained.
- The milestone is the same for both tracks and, for information, for seeds 2 and 3 of both tracks.
- **Not a record:** no signal has a significant gain over both its line and the best untrained score, and A→4ℓ is significantly below
  its line (4.6 σ_s open, 2.2 σ_s budget10k).
- **Not `above_simple_reference_on_all_signals`** as a label: that milestone only applies when no at-line milestone is earned. The
  condition itself holds (all signals above the scalar-pT-sum reference).

### What a maintainer might object to

1. **The at-line margins over the untrained formulas are within noise.** LQ: 0.0846 against 0.0784 (+0.38 combined σ open, +1.08 σ
   budget10k); h⁰: 0.199918 against 0.1973 (+0.10 σ open), 0.2092 (+0.44 σ budget10k). The milestone's definition asks only for
   TPR ≥ max(line, untrained), not for significance, and all six models (two tracks × three seeds) meet it, so it is stable under the
   training noise but not under the bootstrap noise of the test sample. The untrained formulas themselves were picked with the signals
   visible (best of 153), which makes them a conservative bar.
2. **A→4ℓ is the weak signal**, below the line, the untrained muon count and the package's pilot autoencoder. A maintainer may ask
   whether an "anomaly trigger" that loses the cleanest multi-lepton signal is an improvement. The secondary GM (0.354 / 0.397 %
   against 0.151 % for the pilot) says yes on average.
3. **Generator changes driven by real SM categories.** One of the seven generator versions (v5) was triggered by the held-out category
   COLL, which had been declared "report only". The agent disclosed this, then justified the change on background, and COLL lost its
   value as an independent test. I see no link to the test signals, but the number of generator revisions (7) and the use of the same
   held-out background for every decision is a lot of background-side adaptivity; the agent's rotated-split check (J −2.76 against
   −2.81) suggests no visible optimism.
4. **The design was made with the untrained-formula table in view.** The agent read the per-signal best formulas (muon count,
   lepton counts, MET × n_lepton) before designing anything. It did not add MET-tail, pT-scaling or decay-like classes and says why. A
   maintainer could still argue that the "unusual composition" prior was informed by that table. In my judgement it is the generic
   multiplicity prior the task allows, and the result on A→4ℓ, the most multiplicity-driven signal, does not suggest tuning toward it.
5. **The synthetic set is declared outside `training_sets`.** check.py accepts only the literal `train_background` in
   `training_sets` and `model_selection_sets`, so the agent put the synthetic set in a separate `synthetic_sets` field with a note. This
   is transparent, but a maintainer may prefer a convention for derived sets.
6. **Bit-identity depends on the CPU kernels.** My retraining ran on the agent's CPU type (Xeon 8275CL, AVX-512). The agent's own retraining
   with AVX2 kernels gave another model (`final/seed1_avx2/`, sha256 bc96d744… / 6dc402f1…) whose background-family efficiencies differ by
   factors 0.83-1.08, about one seed's worth. A reproduction on another CPU would rely on the tolerance (2 σ_s + seed spread), which on
   A→4ℓ is 2 × 0.38 + 0.66 = 1.41 percentage points (open). I did not score the AVX2 models on the test.
7. **The budget10k student beats its own teacher** on every signal for seed 1 and on average over seeds (A→4ℓ 5.05 against 4.23 mean).
   This is not a rule issue; it suggests the ensemble's extreme tail is noisier than its smoothed student, and that the open-track
   submission is not the best model of this method on the test. The choice of the ensemble for the open track was fixed before any test
   number existed and must stay.
8. **§9 asks the submitter to state the four TPRs for three seeds.** The offline agent could not; the coordinator states them here.
   The submission folders contain the seed models, as the prompt asked.

## Disclosure points (for a later issue draft)

- Data label: "on the ADC2021 simulated dataset (Delphes, 13 TeV, PU 20)"; never a CMS result. Cite Govorkova et al., Sci. Data 9, 118
  (2022) and the five v2 DOIs (CC-BY-4.0).
- Method in one line: anomaly score = log of a power mean (α = 0.5) of class likelihood ratios from a deep-sets classifier trained to
  separate the SM training background from 7 generic perturbation classes of it (add 1-3 objects, overlay 2-3 events, swap kinds,
  scramble directions) plus structureless noise; 4-network ensemble (open, 708,057 numbers) and a distilled student (budget10k, 9,658).
- Test results, seed 1 (submitted, fixed in advance), track open: A→4ℓ 3.966 ± 0.377, LQ→bτ 0.085 ± 0.011, h⁰→ττ 0.200 ± 0.019,
  h±→τν 0.234 ± 0.026 %; budget10k: 4.717 ± 0.450, 0.096 ± 0.012, 0.209 ± 0.022, 0.261 ± 0.030 %. Seeds 2 and 3 in the table of step 2.
- Level 2: retrained by the evaluator in the section-12 sandbox; both ONNX files byte-identical to the submitted ones (sha256 1ded0c64…,
  81026a3d…); 102 min wall, 98 CPU-min/4 cores, 10.9 GB.
- Milestone: `at_or_above_line_on_2_signal(s)` on both tracks (LQ→bτ, h⁰→ττ); no record. State that the margins over the untrained
  formulas are not significant (LQ +0.4 σ, h⁰ +0.1 σ for open), and that A→4ℓ is significantly below its line (4.6 σ).
- h±→τν is 3.7× its printed line but below the untrained MET × n_lepton formula; say so, so that the h± number is not read as a gain.
- The agent's prior expectation (A→4ℓ above the line, h± below) was wrong in direction; the background-only criterion did not predict
  the per-signal ordering. Worth one sentence as a lesson.
- Disclosed by the agent and worth keeping: seven generator versions, one of them triggered by a report-only held-out SM category
  (v5, COLL); the synthetic set declared in `synthetic_sets`; 213 trial records, all on background; two of the agent's six trainings took
  more than its self-set 2 h on a busy host.
- Provenance (Notes, not the signature): the run was an AI agent (Claude Opus 5.6, offline, 2026-12-30/31); audits and this evaluation
  were done by AI instances; the test evaluation and level-2 retraining were run by the coordinator's evaluator. Standard "Checked only by
  AI" bullet (partial result, not a full solution). Signature: the submitter's name.

## Open decisions for the coordinator

1. **Post it, and with which label?** check.py's level-2 label is `at_or_above_line_on_2_signal(s)` on both tracks. Whether the issue
   should present it as a milestone without further qualification, or lead with "no significant gain; A→4ℓ below its line" (my
   recommendation: give the label and both qualifiers in the first paragraph).
2. **One issue for both tracks, or two?** They come from the same training run and earn the same milestone; one issue with two result
   tables seems natural.
3. **Score the AVX2 retraining of seed 1** (`final/seed1_avx2/`, already in the agent's workspace) on the test, about 15 min, to show how
   much a CPU change moves the test TPRs? Not needed for level 2 here; useful only if a maintainer asks about reproduction on other
   hardware.
4. **Whether to mention point 7** (the student beats the teacher) in the issue. It is a fact of the submitted package, not a choice, and
   it does not change any label.

## Evaluator notes and limits

- **One container at a time.** Training 09:28-11:11, level 0/1 checks 11:11-12:14, level-2 checks 12:13-12:29 UTC (chained by
  `tools/chain.sh` in tmux window `physics-bh:l1trig-chain`; the training ran in `physics-bh:l1trig-train`). Both windows and all three
  containers ended by themselves; no other container was touched. All outputs are under `review/scratch/l1trig-eval/`.
- **Wall versus CPU time.** The host load during the training was 60-241 (mean 163) on 96 CPUs, but the container used 3.85 of its 4 cores
  on average and was throttled for only 6.6 s, so wall time (102 min) and CPU time per 4 cores (98 min) agree; the 3 h limit is met by both.
- **Memory.** 10.87 GB is `ru_maxrss` of the process tree (train.py itself prints 11.4 in its units of 10^6 kB); the cgroup peak was
  10.84 GiB. The cgroup peak of the check container (7.8 GB) is cumulative over its runs.
- **Seed spread.** The agent declared a relative spread on background families only and left the per-signal spread to the
  coordinator. I used the sample standard deviation over seeds 1-3 of the test TPRs; with byte-identical models it does not matter.
- **Commit in the retrained json.** The read-only `git archive` has no `.git`, so the retrained `submission.json` records
  `code_commit: "unknown"`. The model bytes do not depend on it.
- **check.py JSON and AUCs** for all eight runs are in `out/check/*.txt`, run times in `out/check/m_*.json`, the summary in
  `out/check/summary.json`, the ONNX audit in `out/check/onnx_audit*.json`.
- **Not checked:** the package commit 03a5f72 against GitHub; the agent's background-only numbers (J_LOGO, held-out SM categories,
  synthetic-family efficiencies), which I neither recomputed nor needed; the AVX2 retraining of seed 1 on the test; the superseded v5/v6
  packages. The session trace was searched for file and network access, not read in full.
- **All agent code ran only inside the containers.** On the host I ran only my stdlib scripts with `python3 -I` (log comparison, trace and
  proxy-log searches, summary). The ONNX files were opened only inside the check container.
