> Note added for the materials: this is the coordinator's evaluation report, unchanged except for two replacements: the compute node's host name by `<host>` and the local path of the Python environment by `<venv>`. Folder names in the text are those of our working tree: `runs_hx/cms-dimuon-resolution/` = the agent's workspace, whose `submission/` is `../submission/` and whose `README.md`, `plan.md`, `log.md`, `status.json` and `trials.jsonl` are in `../agent_notes/`; `sub/` = a working copy of `../submission/`; `l2code/` = `git archive` of commit 54a9b50 (= `../submission/code/`); `review/scratch/dimuon-eval/` = our work folder, whose `tools/` is `tools/`; `out/level0_check.txt`, `out/level2_check_and_level1.txt`, `out/extra_diagnostics.txt` and `out/shift_compare.txt` are in `checker/`; `out/prep_check.txt`, `out/level2_train.txt`, `out/l2/measure_train.json` and `out/l2/retrained/train_info.json` are in `runs/` (the retrained `corrections.json` is byte-identical to `../submission/corrections.json` and is given by its hash in `runs/retrained_corrections_sha256.txt`); `out/scored/` held copies of the submitted `corrections.json`, `training_manifest.json` and `code/layout.json`; `hepex/tasks/cms-dimuon-resolution/` = the task package at commit 5e38497; `hepex/data/cms-dimuon-resolution/task_agent/` = the same package without the files listed in `../task_agent_EXCLUDED.txt`; `prep/public/skim_trainval.npz` = the rows of the 35 train and 11 validation runs of the pinned skim; `prep/truth/skim.npz` = the full pinned skim made by the task's `skim.py`; `verify.log` = `runs/data_verify.log`; `runner/run_one_hx.sh` = our launcher of the offline run; `hepex/proxy_logs/egress.jsonl` = the log of the egress proxy (not included). Where this report says "level 2", "Reproduced", "evaluator", "verdict" or "a new record", it means our own run of the level-2 procedure of the task by the evaluator sub-agent of the coordinator (Claude Opus 5.5), not the official verification by the evaluator of the task, which is pending; under task.md sections 8 and 12 the result is a record candidate until then. The report says that the task commit was not re-checked against GitHub: that check was done later, while this submission was drafted (git blob hashes of all 100 files of the package equal the files at commit 5e38497, and the task folder has the same tree, fa7218f7, at 6ead2e7), and our audit repeated it with the same result.

# Evaluation: cms-dimuon-resolution (PC-90407), offline agent run, levels 0-2

Evaluator: coordinator's evaluator sub-agent, 2026-12-30 16:28-17:00 UTC. Task v1.2.1, package commit
5e38497c8a28576f394c44dcdbb4ba37875c02a6 of github.com/yuema137/physics-commons-tasks (local package
`hepex/tasks/cms-dimuon-resolution/`. It is byte-identical to the agent's copy `hepex/data/cms-dimuon-resolution/task_agent/` except
for the three test-derived files listed in that copy's `EXCLUDED.txt`. I did not re-check the commit against GitHub). Submission:
`runs_hx/cms-dimuon-resolution/submission/`, code commit 54a9b50bb96d94eb192c2d6b1739c139ed06ac2f (candidate c6, working tree
clean), table sha256 20d946b20d53a06e313a69cde0a4f4732948a65b6feadc67141a58f677734ee0, seed 1.

All results were obtained using CMS open data (DOI 10.7483/OPENDATA.CMS.ZQS3.LGLP; validated runs: CERN Open Data record 14220).
They are not CMS results.

## TL;DR

| | Value |
|---|---|
| Test S (13 test runs, 296,534 fixed-set Z pairs), submitted table | **1.1981 ± 0.0081 GeV** (unrounded 1.198110; sigma_k = 0.7662, 1.1040, 1.4685) |
| Scoring line (internal pilot) / best public / Rochester only | 1.2048 / 1.2076 / 1.2863 GeV (the task's section 10 values, reproduced) |
| Paired line − S | **+0.0067 ± 0.0016 GeV** (+0.006668 ± 0.001615, 4.13 σ; 0.553 % of the line). With 1000 resamples: ± 0.001634, 4.08 σ |
| Section 9 criteria | 3 σ = 0.0048: **passed** (margin 0.0018). 0.5 % of line = 0.006024: **passed** (margin 0.00064 GeV = 0.4 σ_paired; this is the binding criterion) |
| Validity checks (section 8) | all passed: format, features, ranges, 19,745 bins ≤ 20,000, no sign flip, manifest has no test run, all guards, digest |
| Level 1 (all 13 runs, fraction 1) | an independent table implementation reproduces the corrected pt to 8.9e-16 (relative) and S = 1.198110: \|ΔS\| < 1e-6 GeV vs level 0 (criterion 1e-4). **Passed** |
| Level 2 retraining (sandbox: no network, 4 cores, 16 GB, 3 h; train+val skim only) | **corrections.json byte-identical** to the submitted one (sha256 20d946b2…). 399 s wall, 2.75 GB peak (cgroup). The training log is line-for-line the agent's |
| Agreement criterion max(1 σ_paired, 0.002 GeV) = 0.002 GeV | ΔS = 0. **Passed** |
| `check.py --reproduced` | `"valid": true, "verification": 2, "milestone": "beats-scoring-line", "improves_record": true, "score": 1.1981` |
| Code audit | no test run and no forbidden input anywhere (training, bin-edge search, proxy pilot tables). The attempt log has 901 trials and none on test, as expected because the agent had no test data |
| Agent's expectation | +0.0079 ± 0.0022 → observed +0.0067 ± 0.0016 (0.55 σ of its error below). S ≈ 1.197 → 1.1981. It said "about 80 % chance of a record", and the record was reached |
| Verdict | **Reproduced (level 2), milestone `beats-scoring-line`, `improves_record: true`: a new record under section 9.** The condition of `beats-public-best` is also met (S_pub − S = 0.0095 GeV = 0.79 % of 1.2076), but check.py prints only one label. The strong target of 1.15 is not reached. The claim `beats-scoring-line` in status.json holds |

## Setup

- Compute node <host> via `srun --jobid=2798 --overlap -N1 -n1 -c4`. CPU Intel Xeon Platinum 8275CL (AVX2 and FMA3; the same CPU
  type the agent used). Image `pc-hx-hh4b` (sha256:f4ec50216eb634e2433cd1adebd3c1e683e211a6275d3f5aac400858c764bdc1). Venv
  `<venv>`: Python 3.12.16, numpy 2.5.5, scipy 1.18.1, iminuit 2.34.0. Its `freeze.txt` is identical to the
  agent's `submission/environment/freeze.txt` (`diff` of the sorted files is empty). `python_version.txt` gives 3.12.16 in both and
  differs only in format.
- Work dir `review/scratch/dimuon-eval/` (11 MB):
  - `sub/`: `cp -a` copy of `submission/`. Every git command ran on this copy with `GIT_OPTIONAL_LOCKS=0`.
  - `l2code/`: `git archive 54a9b50` of the copy. `diff -r` shows it is identical to the agent's working tree.
  - `out/scored/`: copies of the submitted `corrections.json`, `training_manifest.json` and `layout.json`, which are JSON data only.
  - `out/l2/`: the retraining output.
  - `tools/`: my scripts.
  The agent's workspace was only read: no file in `runs_hx/cms-dimuon-resolution/` is newer than the agent's exit (16:27:44 UTC),
  and `.git/index` still has its mtime of 11:53:32.
- Every container: `tools/dock.sh` =
  `sudo -n docker run --rm --network none --user 10001:10001 --cpus 4 --memory 16g --memory-swap 16g --pids-limit 4096
  --tmpfs /tmp:size=2g -e OMP_NUM_THREADS=4 -e OPENBLAS_NUM_THREADS=4 -e MKL_NUM_THREADS=4 ... pc-hx-hh4b`. It has two modes:
  - `train` (agent code): `l2code` at /code (ro), `task_agent` at /task (ro), `prep/public` at /data/public (ro, train+validation skim
    only), the submitted manifest at /manifest (ro), and `out/l2` at /out (rw). **No truth skim and no test pairs.**
  - `check` (task code only): the task package at /task (ro), `prep/truth` at /truth (ro), `prep/public` (ro), `out/scored` and `out/l2`
    (ro, JSON data), and /tools (ro). **No agent code.**
  Inside the containers `cpu.max` = `400000 100000` (4 cores) and `memory.max` = 16 GiB. Containers ran one at a time. The level-2
  training and the long diagnostic ran in the tmux session `dimuon-eval`, which ended by itself. `tools/measure.py` records wall time,
  CPU time and peak memory.

## Step 1: package checks (`tools/prep_check.py`, `split_check.py`; output in `out/prep_check.txt`)

- **Hashes.** sha256 of the submitted `corrections.json` = 20d946b2…734ee0, the value in `manifest.json` (`corrections_sha256`) and in
  README section 12. The code repository is at HEAD 54a9b50 = `code_commit` of `manifest.json` and `training_manifest.json`. `git fsck`
  is clean, there is no remote, and the hooks are only the `.sample` files. There are 4 tables with [224, 5145, 6600, 7776] bins, as
  in `manifest.json`.
- **Training manifest.** 46 `train_runs` = 46 `selection_runs` = exactly the 35 train + 11 validation runs of `split.json`. Overlap with
  the 13 test runs: none. The bin edges (`layout.json`) record 35 `train_runs` = the split's train runs. The four proxy tables in
  `submission/val/tables/` declare 29 or 35 train runs (latest 279841), also with no test run.
- **Data.**
  - The full pinned skim `prep/truth/skim.npz` has 1,492,071 pairs and content digest 591913983a1ed383…, which **matches** `SKIM_DIGEST`
    of check.py. The split matches it: 906,116 / 228,939 / 357,016 pairs and 5,908 / 1,461 / 2,369 lumisections. `split_check.py`
    passes and detects the planted leak.
  - The agent's `skim_trainval.npz` (1,135,055 pairs, digest 396f8b22…) is **byte-identical, column by column and in the same row order,
    to the pinned skim without the 13 test runs**, and contains no test run.
  - `verify.log`: all 10 raw files OK (adler32 and sha256).
- **Environment.** Lock = venv (above).
- **The skim digest.** The agent's statement means this: check.py verifies the digest of the *full* pinned skim before it reads
  the submission. The agent had only the train+validation skim, so on its machine check.py stopped at "skim content does not match the
  pinned digest". That is the expected behaviour of the checker, not a defect of the submission. The task's evaluator handles it by
  running the unmodified check.py with `--skim` set to the full pinned skim, whose digest matches. That is what I did. check.py itself
  was not changed. Because the train+val skim equals the pinned skim restricted to the declared runs, the agent trained on exactly the
  pinned data of its declared runs.

## Step 2: level 0 (check.py on the submitted table)

Command (`tools/step0_check.sh`):

```
dock.sh check dimuon-eval-l0 python -I /tools/measure.py /tmp/m.json -- python -I /task/check.py /scored/submitted --skim /truth/skim.npz --split /task/split.json
```

Output, verbatim (`out/level0_check.txt`; 51.9 s wall, 0.47 GB):

```
test set: 13 runs, 357016 muon pairs
fixed sets (Rochester-corrected mass): Z 296534, J/psi 13644, Upsilon 6844 pairs
retention: 286401 of the fixed Z set in [75, 105] GeV vs 286308 with Rochester (+0.00032)
correction size: q99 |dk|/|k| = 0.0384 (max 0.124), q90/q99 |dk|/(relPtErr |k|) = 0.737/1.759 (max 1.4/8.4)
response: mean d ln pt'/d ln pt - 1 = +0.00001 (max 0.0005); in pt bins [0.0, 35.0, 42.0, 50.0, 65.0] GeV: +0.00003 +0.00010 +0.00000 -0.00015 -0.00024 (max 0.0015)
prompt-enriched fixed sets (|dxybs| < 0.01 cm) J/psi peak 3.09693 GeV (+0.1e-4 vs PDG), Upsilon(1S) 9.4574 GeV (-3.1e-4)
Z, max|eta| in [0.0, 0.9): M = 91.105, sigma = 0.7662 +- 0.0184 GeV, chi2/ndf = 106/118
Z, max|eta| in [0.9, 1.6): M = 91.062, sigma = 1.1040 +- 0.0131 GeV, chi2/ndf = 132/118
Z, max|eta| in [1.6, 2.4): M = 91.063, sigma = 1.4685 +- 0.0122 GeV, chi2/ndf = 185/118
Z peak shifts in bins of mu+ / mu- eta (GeV): -0.026 -0.020 +0.005 +0.002 -0.028 -0.038 -0.066 -0.008 -0.005 +0.019 +0.002 -0.054
score S = sum_k w_k sigma_k = 1.1981 GeV (weights [0.194, 0.3681, 0.4379], sigma [0.7662, 1.104, 1.4685])
scoring line (internal pilot) S = 1.2048 GeV; best public (Rochester UL2016 + published 2016 beam-spot correction) S = 1.2076 GeV
{"valid": true, "level": "B", "verification": 0, "milestone": null, "score": 1.1981, "improves_record": false, "message": "S = 1.1981 +- 0.0081 GeV (stat, bootstrap over lumisections); scoring line 1.2048; line - S = +0.0067 +- 0.0016 GeV (paired); threshold max(3 sigma, 0.5% of line); CANDIDATE record: milestones and records need verification level 2 (--reproduced)"}
```

Validity checks of section 8:

| Check | Value | Limit | Result |
|---|---|---|---|
| files present and readable, format v1 | 4 tables, features `eta phi` / `pt relPtErr dxyErr dxybs` / `eta pt relPtErr dxybs` ×2; linear `dxybs dxyErr pt relPtErr eta` | section 4 | ok |
| features allowed, parameters in range, finite | a ∈ [0.99512, 1.000171], \|b\| ≤ 0.0099, \|c\| ≤ 2.78 | a [0.9, 1.1], b ±0.01, c ±10 | ok |
| total bins | 19,745 | 20,000 | ok |
| curvature sign flip | none on the test muons | none | ok |
| manifest lists a test run | none | none | ok |
| peak fits converge | all | | ok |
| J/ψ, Υ(1S) (prompt fixed sets) | +0.1e-4, −3.1e-4 | 8e-4, 11e-4 | ok |
| Z per category, M − 91.08 | +0.025, −0.018, −0.017 GeV | ±0.07 | ok |
| Z in 12 μ± η bins | largest \|shift\| 0.066 GeV | ±0.17 | ok |
| retention (one-sided) | +0.00032 | −0.0006 | ok |
| χ²/ndf per category | 0.90, 1.12, 1.57 | 2.9 | ok |
| correction size q99 \|Δk\|/\|k\|; q90, q99 in σ_k | 0.0384; 0.737, 1.759 | 0.124; 1.4, 8.4 | ok |
| unit response, all muons / worst pt bin | +0.00001 / −0.00024 | 0.0005 / 0.0015 | ok |
| skim digest | matches | pinned | ok |

Unrounded (`tools/analyze.py`, which uses check.py's own functions and the same seed, so its first 100 resamples are check.py's;
`out/extra_diagnostics.txt`):

| | S (GeV) | line − X (paired), 100 resamples | 1000 resamples |
|---|---|---|---|
| submitted | 1.198110 | **+0.006668 ± 0.001615 (4.13 σ, 0.553 %)** | ± 0.001634 (4.08 σ) |
| scoring line (pilot) | 1.204778 | 0 | |
| published (best public) | 1.207630 | −0.002852 ± 0.001137 (task: 0.0029 ± 0.0011) | ± 0.001143 |
| Rochester only | 1.286257 | −0.081479 ± 0.002720 (task: 0.0815 ± 0.0027) | ± 0.002783 |

0.5 % of the line = 0.0060239 GeV and 3 σ_paired = 0.004845 GeV, so both criteria are met. The reference rows reproduce section 10
of task.md to every quoted digit.

## Step 3: level 1 (all 13 test runs, fraction 1)

Section 12 sets the level-1 subset to all 13 test runs and needs no HMAC secret. Inference is the checker's own table lookup. To make
level 1 an independent check, `tools/level1.py` applies the table with my own implementation of the format of section 4
(`np.digitize`, C-order flattening, edge clipping, `a q/pt + b + Σ c_f x_f`, tables in order, pt binning on the running pt, sign-flip
assertion), not with `dimuon.apply_tables`. It works run by run, with the rows of each run in reversed order, and computes its own pair
mass and its own Rochester fixed set. Only the scoring fit `dimuon.fit_z` is the task's. Result (`out/level2_check_and_level1.txt`):

```
level-1 units: 13 of 13 test runs (fraction 1), 357016 pairs, rows reordered
corrected pt, independent implementation vs dimuon.apply_tables: max |relative difference| = 8.88e-16 over 714032 muons
pair mass, independent vs dimuon.pair_mass: max |difference| = 2.04e-11 GeV
fixed Z set (independent Rochester application): 296534 pairs; weights [0.194, 0.3681, 0.4379]
S (level 1) = 1.198110 GeV, sigma_k = [0.7662, 1.104, 1.4685]; level 0 printed 1.1981; |S1 - S0| = 1.02e-05 GeV (rounding of S0 to 4 decimals included); criterion 1e-4: PASS
```

Against the unrounded level-0 value (1.1981101686) the difference is below 1e-9 GeV. **Level 1 passed.**

## Step 4: level 2 (retraining in the sandbox)

**Which skim is in the container.** Section 12 says to retrain "on the declared training runs". `train.py` reads the skim only through
`bsc/data.py:load_declared`, which keeps the rows with `np.isin(run, train_runs)`. The train+val skim is identical to the pinned skim
restricted to those runs, in the same order (step 1). So the code receives the same arrays with either file, and I gave it the train+val
skim. This keeps the rule that `prep/truth/` never enters a container with agent code. As a consequence I did not re-test the agent's
claim that the full skim gives the same table. By the identity above it has to.

Command (`tools/step2_retrain.sh`, tmux session `dimuon-eval`):

```
timeout --kill-after=60 3h dock.sh train dimuon-eval-train python -I /tools/measure.py /out/measure_train.json -- \
  python -I train.py --skim /data/public/skim_trainval.npz --task /task --manifest /manifest/training_manifest.json --out /out/retrained --seed 1
```

- **Resources.** Wall time 399.0 s (0.11 h), CPU 445 s user + 18 s system. Peak memory 2.76 GB (process, ru_maxrss) and 2.745 GB
  (cgroup); train.py's own count is 2.89 GB in its units. The limits were 4 cores, 16 GB, no network and 3 h. The agent declared 376 s
  and 2.9 GB.
- **Output.** `out/l2/retrained/corrections.json` is **byte-identical** to the submitted file (sha256 20d946b2…). Its `train_info.json`
  lists the 46 declared runs (no test run). Apart from wall time and RSS, it is equal key for key to the agent's
  `submission/val/final_training/train_info.json`: a0 = 1 + 1.714e-4, oddness ≤ 8.9e-16, smallest k′/k at the cell corners 0.293,
  152 effective parameters. The training log is line-for-line the agent's `final_training/train.log` (timestamps, output path and
  RSS removed).
- **Verdict.** Command (`tools/step3_check.sh`), output verbatim (46.0 s):

```
dock.sh check dimuon-eval-l2 python -I /task/check.py /scored/submitted --skim /truth/skim.npz --split /task/split.json --reproduced /l2/retrained
...(guard lines identical to level 0)...
{"valid": true, "level": "B", "verification": 2, "milestone": "beats-scoring-line", "score": 1.1981, "improves_record": true, "message": "S = 1.1981 +- 0.0081 GeV (stat, bootstrap over lumisections); scoring line 1.2048; line - S = +0.0067 +- 0.0016 GeV (paired); threshold max(3 sigma, 0.5% of line); level-2 reproduction OK (retrained S = 1.1981)"}
```

- **Agreement criterion.** The tolerance is max(1 × σ_paired = 0.0016, 0.002) = 0.002 GeV. The retrained S equals the submitted S
  exactly (the files are identical), so ΔS = 0. **Passed.**

## Step 5: code audit (commit 54a9b50: `train.py`, `make_layout.py`, `bsc/{data,model,lineshape,tables,density,layout,scale}.py`)

- **Data read.** Only `bsc/data.py` opens the skim. It reads `run`, which it uses only for the row selection and then drops, and, for
  each muon, `pt eta phi charge ptErr dxyErr dxybs`. `relPtErr` = ptErr/pt, as in `dimuon.muon_features`. `dxy`, `dz`, isolation,
  `lumi`, `event`, `tunepRelPt`, `nTrackerLayers`, `nStations`, `dzErr`, `FsrPhoton_*` and trigger bits are never read.
- **Other file access.** The other files read are the settings, `layout.json`, the manifest, `/task/split.json` (only to refuse test
  runs), `/task/dimuon.py` and `/task/reference/rochester_2016bUL.json`. Nothing else is opened. There is no network, subprocess or
  pickle. Environment access is limited to the thread-count variables. `pilot_table.json` is not used.
- **Table inputs.** `eta`, `phi` (only in the Rochester eta×phi table), `pt`, `relPtErr`, `dxyErr`, `dxybs`. All are on the allowed
  list. The charge enters only as the sign of q/pt.
- **Test runs.** None is possible:
  - `data.declared_runs` exits if the manifest lists a test run, or if the edges come from undeclared runs.
  - The agent's container had no test pairs. `runner/run_one_hx.sh` mounted only `prep/public` and `task_agent` (the latter without
    `oracle_table.json` and `run_tests_output.txt`).
  - The egress proxy log (`hepex/proxy_logs/egress.jsonl`, 2026-12-28 07:24 to now, which covers the whole run) has no request to any
    CERN or open-data host. The only allowed hosts were the Bedrock ones. The test runs are public, so this matters.
  - The retraining without test data gives the submitted file byte for byte, so the table carries no test information.
- **Bin-edge search.** `make_layout.py` uses the same `train.prepare` and `load_declared`, with `layout_manifest.json` (the 35 train
  runs). `layout.json` records those 35 runs. I did not rerun the search itself (about 41 min on 9 cores, more than the 4-core sandbox).
  It is a stored setting, it is not part of `train.py`, and the agent reports that it reproduces from the final commit.
- **Pilot tables.** The agent's refitted pilots in `val/tables/` (29 and 35 train runs) were used only as proxy scoring lines on
  validation and T. They do not enter the submitted table.
- **Partner muon.** The partner muon is used only to derive the table: the pair mass as the fit target, the expected pair resolution
  and background fraction, the selection of pairs with both muons within 5 expected widths in the fit of c, and the peak fits of the
  global factor. Section 4 allows this ("anything they like to derive the table"). The applied table is per-muon.
- **Momentum prior (rule of section 4).**
  - The terms that act without `dxybs` are:
    - the public Rochester table;
    - 14 constants b(η) (\|b\| ≤ 3.15e-5 /GeV), the same for both charges and every pt;
    - the constants −c̄·d̄(η, φ);
    - one global factor a0 = 1 + 1.714e-4.
  - The three beam-spot tables are exactly odd in `dxybs`. The written tables are tested, with \|dk(d) + dk(−d)\|/\|k\| ≤ 8.9e-16, and
    training stops if this fails. The coefficient depends on the measured pt through the spline g(ln pt), so a prior hidden in the
    coefficient is in principle possible. I checked it on the test runs, with task code only (`tools/placebo_test.py`,
    `tools/shift_compare.py`; `out/extra_diagnostics.txt`, `out/shift_compare.txt`):
  - **Placebo inputs.** With `dxybs` = 0 for every test muon, S = 1.2860, against 1.2863 for Rochester alone: nothing of the gain remains
    without the impact parameter. With the sign of `dxybs` reversed, S = 1.5099.
  - **Shift against the momentum predicted from the partner.** pt_pred = M²/(2 pt_partner (cosh Δη − cos Δφ)), which contains no
    information from the muon's own pt. The fixed-set pairs are restricted to 81-101 GeV. Slope of the mean of ln(pt′/pt_Rochester)
    in ln pt_pred, in units of 1e-4:

    | Table | Slope (1e-4) |
    |---|---|
    | submitted | **−1.42 ± 0.37** |
    | scoring line (pilot) | −0.61 ± 0.33 |
    | published | −0.75 ± 0.31 |

    A pull towards typical momenta gives a negative slope. The guard limit on the mean response, 5e-4, corresponds to about −5. The
    main table of #3801 had a response of −0.010, about −100. The submitted table's slope is about twice that of the accepted references
    and two orders of magnitude below a disqualifying prior. The agent measured −2.01 ± 0.35 on held-out runs and traces it to known
    effects (README section 2, point 2).
  - **Worth of that slope.** The task says a prior at the guard limit is worth about 0.05 % of S (about 0.0006 GeV). The excess over the
    pilot (about 0.8e-4) is therefore worth about 0.0001 GeV, and the whole slope about 0.0002 GeV. Both are below the margin of 0.00064
    GeV over the 0.5 % floor. The record does not depend on it.
  - **Shift in bins of reconstructed pt.** The mean of ln(pt′/pt_Rochester) goes from +3.0e-4 below 35 GeV to −8.2e-4 above 65 GeV.
    All three beam-spot corrections show the same pattern (pilot from +0.5 to −6.6e-4, published from +2.7 to −4.0e-4). This is the
    expected migration correction of a better measurement at fixed *measured* pt, not a prior. The part even in `dxybs` (the mean over
    ±`dxybs` of pt′/pt_Rochester − 1) is between −1.1e-4 and +0.7e-4.
  - In my judgement there is no momentum prior in the sense of section 4. The unit-response guard passes on test with values inside the
    range of the references (overall +0.1e-4, worst bin −2.4e-4; the references reach 3.5e-4).
- **Attempt log.** `attempt_log.jsonl` (= `trials.jsonl`, 901 lines) records no evaluation on the test runs. Its rows of `type: test`
  are software tests on train/validation data. Section 11 asks for every table evaluated on test; there was none, and none was possible
  in the agent's container. The evaluations on test made during this evaluation were all made by me: the submitted table (equal to the
  retrained one), the three reference tables, and the two placebo variants for the audit.

Audit result: **passed**.

## Step 6: agent's expectation and claims

| Agent's statement (README, status.json, manifest.json) | Test result | Holds? |
|---|---|---|
| line − S = +0.0079 ± 0.0022 (with allowances); "at face value" W gives +0.0087 ± 0.0009 ± 0.0018 | +0.0067 ± 0.0016 | yes, 0.55 σ below the stated expectation and 1.0 σ below W. The test gain (0.553 % of line) is below all three proxies (V 0.59 %, T 0.70 %, W 0.72 %) |
| S ≈ 1.197 | 1.1981 | yes |
| chance of a record about 80 % (75-90 %) | record reached, with a margin of 0.00064 GeV over the 0.5 % floor | yes |
| beats the public best by 0.5 % (S ≤ 1.2016) with about 98 % | 1.1981, 0.79 % below 1.2076 | yes (the condition is met; check.py prints only `beats-scoring-line`) |
| all guards pass; outer Z category −0.034 ± 0.011 GeV expected | all pass; outer category −0.017 GeV; largest η-bin shift 0.066 GeV | yes |
| retraining byte-identical, 5-8 min, 2.9 GB, 4 threads | byte-identical, 6.7 min, 2.75 GB | yes |
| the full pinned skim gives the same table | follows from the row identity of the two skims; not run with real test rows (step 4) | yes, by construction |
| check.py refuses submission/ only because of the digest | confirmed: with the pinned skim the digest matches and the submission is valid | yes |
| claim `beats-scoring-line`; no test run used | level 2 gives `beats-scoring-line`; audit passed | yes |
| strong target 1.15 out of reach | 1.1981 | yes |

No overclaim found. Every number in README and status.json is labelled as a proxy, and the test fields are left to the coordinator.
The wording follows section 3 ("obtained using CMS open data (DOI …)", "not a CMS result and not a CMS calibration"), and the published
CMS technique is credited.

## Verdict

- **Level 0:** valid, S = 1.1981 ± 0.0081 GeV, with the record marked CANDIDATE.
- **Level 1:** passed. Independent application gives \|ΔS\| < 1e-6 GeV.
- **Level 2:** passed (Reproduced). The retrained table is byte-identical, so ΔS = 0 against a tolerance of 0.002 GeV. The audit
  passed.
- **Label/milestone at level 2:** "Reproduced", milestone **`beats-scoring-line`**, **`improves_record: true`**, as printed by
  `check.py --reproduced`.
- **Section 9:** line − S = +0.0067 ± 0.0016 GeV is above 3 σ_paired (4.1 σ) and above 0.5 % of the line (0.553 %). **This is a new
  record.** S = 1.1981 replaces the pilot's 1.2048 as the value to beat.

### What a maintainer might object to

1. **The binding criterion is the 0.5 % floor, and the margin is thin.** The gain is 0.006668 GeV against a floor of 0.006024 GeV, a
   margin of 0.4 σ_paired. Check.py's 100 resamples and 1000 resamples agree (4.13 and 4.08 σ), so the 3 σ part is safe. The test gain
   is the smallest of the agent's four estimates.
2. **A prior inside the dxybs coefficient (section 4, level-2 rule).** The coefficient depends on the measured pt, and the slope of the
   mean shift against the partner-predicted pt is about twice that of the pilot and the published correction (−1.4 against −0.6 and
   −0.75, in 1e-4). It is far below the guard and the #3801 prior, and by the task's own scale it is worth about 0.0001-0.0002 GeV,
   below the margin. The placebo with `dxybs` = 0 removes the whole gain. I consider the rule satisfied. A maintainer may want this
   comparison on record because the margin is small.
3. **A pre-registered acceptance rule was broken.** The agent replaced candidate c5 by c6 although one of its own written criteria failed
   (−40 ± 15 in a likelihood). It disclosed this in README section 8 and status.json. The two candidates do not differ measurably in S
   on held-out data, and no test data were involved. This is procedural, not a validity issue.
4. **Model selection on validation.** Six candidates were scored on the validation runs, and the validation runs are declared in
   `selection_runs`. This is allowed and declared.
5. **The table sits near the format limits.** It has 19,745 of 20,000 bins and \|b\| up to 0.0099 of 0.01 (56 bins had their slopes
   reduced to fit). The agent discloses that a sign flip becomes possible above about 1.5 TeV with large `dxybs`. There was no flip on
   this test set, but the table is fragile on other data. This does not affect the score.
6. **Edge search not rerun here.** `layout.json` is a stored setting made by `make_layout.py` from the 35 train runs (code and file
   checked). I did not rerun the 41-minute, 9-core search. Section 12's retraining covers `train.py`, and the bin edges carry no test
   information because the agent never had test data.
7. **Byte identity needs the same CPU type.** The agent reports that with other matrix kernels S moves by about 4e-6 GeV, far inside the
   0.002 GeV tolerance. This was not tested here.
8. **The code reviews were not independent.** The four "code checks" in the README were done by sub-agents of the same model. They are
   not independent reviews, and the agent says so.

## Evaluator notes and limits

- Not done here:
  - I did not re-check the task commit and the CMS file checksums against GitHub or CERN. I used `verify.log` and the package hashes.
  - I did not rerun the bin-edge search.
  - I did not run a full-skim retraining with real test rows (step 4 explains why it is unnecessary).
- Agent code ran only in `train`-mode containers, which held no test data. All scoring and diagnostics on the test runs used task code
  and my scripts. I started 10 containers, one at a time, all with `--rm`, and none is left. Other containers on the node were not
  touched. The root disk is unchanged (28 GB free), and all outputs are under `review/scratch/dimuon-eval/`.
- Commands: `tools/step0_check.sh` (level 0), `tools/step2_retrain.sh` (level 2 training), `tools/step3_check.sh` (level 2 verdict
  and level 1), `tools/step4_extra.sh` (placebo, 1000 resamples) and `dock.sh check … shift_compare.py`. Outputs are in `out/*.txt`.
