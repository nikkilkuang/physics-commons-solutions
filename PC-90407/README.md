# PC-90407 (cms-dimuon-resolution v1.2.1): a per-track beam-spot constraint for CMS dimuon masses

Problem: [PC-90407 · A narrower Z→μμ peak from per-muon momentum corrections in CMS 2016 open data (data track)](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90407).
Task package: cms-dimuon-resolution v1.2.1, https://github.com/yuema137/physics-commons-tasks/tree/5e38497c8a28576f394c44dcdbb4ba37875c02a6/tasks/cms-dimuon-resolution. The task folder is identical at 6ead2e77bf24, the commit at which PC-90407 is judged.

All results were obtained using CMS open data (DOI 10.7483/OPENDATA.CMS.ZQS3.LGLP; validated runs: CERN Open Data record 14220). They are not CMS results and not a CMS calibration. The technique, a beam-spot constraint applied as a correction of the muon momentum, was published by CMS (CMS, JHEP 01 (2021) 148, arXiv:2009.04363, Section 5); the task's scoring line re-derives it.

## Result

**Claim: improvement of the published record**, under the rule of task.md section 9 (v1.2.1), after a level-2-style reproduction that we ran ourselves. The official level-2 verification of task.md section 12 is done by the task's evaluator and is pending.

| Quantity | Value |
|---|---|
| S on the fixed Z set of the 13 test runs (296,534 pairs) | **1.1981 ± 0.0081 GeV** (unrounded 1.198110; σ_k = 0.7662, 1.1040, 1.4685 GeV in the three \|η\| categories) |
| Scoring line (internal pilot) / best public result (Rochester + published beam-spot correction) / Rochester only | 1.2048 / 1.2076 / 1.2863 GeV, the values of task.md section 10, reproduced by us to every quoted digit |
| Paired line − S | **+0.0067 ± 0.0016 GeV** (+0.006668 ± 0.001615: 4.13 σ_paired, 0.553 % of the line). With 1000 instead of 100 resamples: ± 0.001634, 4.08 σ |
| Section 9 rule: more than 3 σ_paired **and** at least 0.5 % of the line | 3 σ_paired = 0.0048 GeV: passed, margin 0.0018 GeV. 0.5 % of the line = 0.006024 GeV: passed, **margin 0.00064 GeV = 0.4 σ_paired**. The 0.5 % floor is the binding criterion |
| Best public result − S | +0.0095 GeV, 0.79 % of 1.2076. This is the numerical condition of the lower milestone `beats-public-best`, which `check.py` gives only when `beats-scoring-line` is not reached and, like every milestone, only at level 2 |
| `check.py --reproduced` with our retrained table (our own level-2-style check, not the official verification) | `"verification": 2, "milestone": "beats-scoring-line", "improves_record": true` |
| Validity checks of task.md section 8 | all pass. Examples: 19,745 of 20,000 bins; no curvature sign flip; unit response +0.00001 over all muons and −0.00024 in the worst pt bin (limits 0.0005 and 0.0015); retention +0.00032; Z peak per category within 0.025 GeV of 91.08 (limit 0.07); largest shift in the 12 η × charge bins 0.066 GeV (limit 0.17); χ²/ndf 0.90, 1.12, 1.57 (limit 2.9) |
| Strong target (1.15 GeV, illustrative) | not reached |

The verbatim checker output is in `evaluation/checker/`. The full evaluation report is `evaluation/EVALUATION.md`.

## Who did what

- **The agent** found the method, wrote the code, trained the table and wrote the documents. It was Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in an offline container for 27.1 h.
  - It never had the test runs. The container held only the 35 train and 11 validation runs of the task's skim. Every number in `agent_notes/` is a proxy on those runs.
  - Its proxies (line − S against the pilot refitted by the agent on the same runs):
    - V, the 11 validation runs, fitted on the 35 train runs: +0.0071 ± 0.0022 GeV (0.59 % of the line, 3.2 σ);
    - T, the 6 latest train runs, fitted on the 29 earlier ones: +0.0085 ± 0.0021 GeV (0.70 %);
    - W, 5-block cross-validation over all 46 runs, with the complete training repeated in each fold: +0.0087 ± 0.0009 GeV (0.72 %).
  - It expected +0.0079 ± 0.0022 GeV on the test runs, S ≈ 1.197, and about an 80 % chance of a record. Its claim in `status.json` was `beats-scoring-line`.
- **We** did the following after the run (Claude Code agents with Claude Opus 5.5, supervised by the human submitter):
  - **Level 0.** We ran the task's unmodified `check.py` on the submitted table with the full pinned skim, whose content digest matches the one pinned in `check.py`, in a container without network that held task code only.
  - **Level 1.** Task.md section 12 sets the level-1 subset to all 13 test runs. We applied the table with our own implementation of the format of task.md section 4, run by run, with the rows in another order. The corrected pt agrees with the checker's to 8.9e-16 (relative), and S = 1.198110 GeV, within 1e-6 GeV of level 0 (criterion 1e-4).
  - **Level-2-style retraining.** We retrained the table from the submitted code (`git archive` of commit 54a9b50) and the submitted training manifest, in a sandbox like the task's (no network, 4 cores, 16 GB, 3 h limit), with the train + validation skim only. The retrained `corrections.json` is **byte-identical** to the submitted one (sha256 20d946b2…). Training took 399 s wall and 2.75 GB peak memory. The tolerance max(1 σ_paired, 0.002 GeV) = 0.002 GeV is met with ΔS = 0. Then we ran `check.py --reproduced` on the retrained table.
  - **Audit.** We audited the training code for test-run use, forbidden inputs and momentum priors, and it passed (`evaluation/EVALUATION.md`, step 5).

  **The official level-2 verification is done by the task's evaluator.** We ran our own version of it (retraining on the train + validation skim, our own audit; the bin-edge search was not rerun) and passed `--reproduced` ourselves, although `check.py` says that the evaluator passes it. This is not the official verification.
- **While drafting** we compared all 100 files of the task package used for scoring with the GitHub tree at commit 5e38497, by their git blob hashes: they are identical. The tree of the task folder is the same at 5e38497 and at 6ead2e7 (fa7218f7…). `EVALUATION.md` was written before this check and says that the commit was not re-checked against GitHub.

## Method

From `agent_notes/README.md`, sections 2 and 3, where the physics of each term, the ablation and the negative results are. A track fitted without the collision point has correlated errors of its curvature k = q/pt and of its transverse impact parameter. A prompt muon starts inside the luminous region, so its `dxybs` is mostly measurement error, and it tells part of the curvature error: k′ = k + c · `dxybs`. The published correction and the pilot use one average c per bin of η, charge (and pt). **Here every track gets its own c**, from its own measured errors:

    c = (relPtErr / pt) · dxyErr / (0.5·dxyErr² + (10 µm)²) · g(|η|, pt, r) · (1 + h(η)),   r = ln[relPtErr / median relPtErr at this |η| and pt]

- g is a trilinear spline, fitted by penalised maximum likelihood to the Z line shape of the 46 declared runs, with about 152 effective parameters. In the fit, every muon is placed at its own corrected pt, and `dxybs` is taken relative to its mean for the same charge and |η| bin.
- The correction is proportional to `dxybs` up to 5 expected widths, then constant, and it fades to zero between 12 and 18 widths.
- Further terms: 14 additive constants b(η) (\|b\| ≤ 3.15e-5 /GeV), constants −c̄·d̄(η, φ) that remove the effect of the mean offset of `dxybs`, and one global factor 1 + 1.714e-4 from the J/ψ, Υ(1S) and Z peaks.
- The smooth function is written as the public Rochester table plus three tables binned in pt, `relPtErr`, `dxyErr`, η and \|`dxybs`\|: 4 tables with 224 + 5,145 + 6,600 + 7,776 = 19,745 bins.
- **The table depends on** `eta`, `phi` (only in the bins of the Rochester table), `pt`, `relPtErr`, `dxyErr` and `dxybs` of the muon that is corrected; the charge enters only as the sign of q/pt. `dxy`, `dz`, isolation and every partner, pair or event quantity are never read by the table. The partner muon enters only the derivation, through the pair mass of the training pairs and the choice of pairs (allowed by task.md section 4).
- **The gain comes from the impact-parameter term.** With `dxybs` set to 0 for every test muon, the same table gives S = 1.2860 GeV, against 1.2863 for Rochester alone; with the sign of `dxybs` reversed it gives 1.5099 (our placebo test, `evaluation/checker/extra_diagnostics.txt`). In the agent's ablation on held-out runs, the per-track information (`relPtErr`, `dxyErr`) is worth about 0.003 GeV and a better-determined average coefficient about 0.005 GeV of the gain over the pilot (`agent_notes/README.md` section 6).

## Reproduce

Environment: Python 3.12.16 with `submission/environment/freeze.txt` (numpy 2.5.5, scipy 1.18.1, iminuit 2.34.0; `skim.py` also needs uproot and awkward). The skim digest needs an arm64 CPU or an x86-64 CPU with AVX2 and FMA3 (task.md section 15). `train.py` sets 4 BLAS/OpenMP threads itself.

```
# 0. Data and skim (task.md section 3). $TASK_DIR is the task package at commit 5e38497.
bash $TASK_DIR/reference/download.sh          # the 9 pinned files of record 30522 and the validated-runs JSON, into $TASK_DIR/data
#    check them against $TASK_DIR/data_manifest.json (adler32 and SHA-256; our check: evaluation/runs/data_verify.log)
python -I $TASK_DIR/skim.py $TASK_DIR/data skim.npz      # 1,492,071 pairs; check.py verifies the pinned content digest 591913983a1ed383...
# 1. Level 0: score the submitted table (about 1 min on one core)
python -I $TASK_DIR/check.py submission --skim skim.npz --split $TASK_DIR/split.json
# 2. Retrain in a sandbox: no network, 4 cores, 16 GB, 3 h (ours took 399 s and 2.75 GB)
python -I submission/code/train.py --skim SKIM --task $TASK_DIR --manifest submission/training_manifest.json --out retrained --seed 1
sha256sum retrained/corrections.json         # 20d946b2...734ee0, as submitted and as retrained by us
# 3. The level-2 line
python -I $TASK_DIR/check.py submission --skim skim.npz --split $TASK_DIR/split.json --reproduced retrained
```

- Step 1 prints the JSON line of `evaluation/checker/level0_check.txt`; step 3 the one of `evaluation/checker/level2_check_and_level1.txt`.
- `SKIM` in step 2: our sandbox held the train + validation part of the skim, the rows of `skim.npz` whose run is a train or validation run of `split.json`, in the same order: 1,135,055 pairs, content digest (`dimuon.skim_digest`) 396f8b22ae263f89cea68a118d6a507d3a70fef7f3d7ba285342fa961d47cc47. `evaluation/runs/prep_check.txt` shows that it equals the pinned skim without the 13 test runs, column by column.
- `train.py` reads only the rows of the `train_runs` of its manifest, so the full `skim.npz` gives it the same arrays. The agent tested this with an imitation of the full skim (`submission/val/full_skim_test/`); we did not run it with the real test rows.
- Byte identity needs the same CPU type (here an Intel Xeon Platinum 8275CL), the same packages and the same row order. The agent reports that the matrix kernels of another CPU type (Haswell) move S by 0.000004 GeV and rows in random order by 0.00011 GeV, both inside the tolerance of 0.002 GeV (`agent_notes/README.md` section 9); we did not test that.

The sandbox scripts we used are in `evaluation/tools/` (`dock.sh` and `step*.sh`; Docker, `--network none`, user 10001, `--cpus 4 --memory 16g --memory-swap 16g`).
- Before running them, set `EVAL`, `DATA`, `TASK_DIR` and `VENV`, which replace our local paths.
- `pc-hx-hh4b` is our local Python 3.12.16 image (digest in `EVALUATION.md`); the environment of `freeze.txt` is mounted from `VENV` at `/opt/venv`.
- The scripts expect under `EVAL`: `tools/` (= `evaluation/tools/`), `sub/` (a copy of `submission/`), `l2code/` (the files of `submission/code/`), `out/scored/submitted/` (`corrections.json` and `training_manifest.json` of `submission/`) and a writable `out/l2/`.
- They expect under `DATA`: `task_agent/` (the task package without the files of `task_agent_EXCLUDED.txt`), `prep/public/skim_trainval.npz` (the train + validation skim above) and `prep/truth/skim.npz` (the full skim).

The agent's own commands, including the validation proxy (`submission/val/proxy_check.py`) and the search for the bin edges (`submission/code/make_layout.py`, about 41 min on 9 cores), are in `agent_notes/README.md` section 9 and `submission/manifest.json`.

## Hashes (sha256)

| File | sha256 |
|---|---|
| `submission/corrections.json` (= our retrained table) | 20d946b20d53a06e313a69cde0a4f4732948a65b6feadc67141a58f677734ee0 |
| `submission/training_manifest.json` (46 runs: 35 train + 11 validation) | b6d4e0ede99d64e23bb70a68a7ff410cd46e34915447983fae21e0b6ace2ead0 |
| `submission/code/layout.json` (bin edges, a stored setting made from the 35 train runs) | ee921bcbc4eed26f3ec7995910a887f332bfad07b8faca196d2d78ecd004952f |
| our full skim `skim.npz` (content digest 591913983a1ed383ff539d5635bd6dbdba77d4c7fda327d6d304fa3b9e77f8e3, pinned in `check.py`) | d5daa95393152d38935bd4fc655726c7b4061f3ec5a8ff864132306f7e419571 |
| our train + validation skim `skim_trainval.npz` (content digest 396f8b22…cc47) | dbf658ce3a83609148ab29ebe1dda752e6dc305af304cc4ee7a25058b5ef7787 |

Code: commit 54a9b50bb96d94eb192c2d6b1739c139ed06ac2f, tree beaee25535c04d770c3cbdf78a75aea6d4fe6550 (see `submission/code_git.txt`). The two `.npz` files are not included; the content digest is what `check.py` tests.

## Files

| Path | Content |
|---|---|
| `submission/` | The agent's submission, unchanged, in the format of task.md section 11: `corrections.json` and `training_manifest.json` (the directory that `check.py` takes), `code/` (plain files of commit 54a9b50; the `.git` folder is replaced by `code_git.txt`), `manifest.json`, `environment/` (package lock and Python version), `attempt_log.jsonl` (901 records, identical to `agent_notes/trials.jsonl`) and `val/` (proxy results, the tables scored on V and T, retraining checks, figures, the outputs of the code checks). |
| `evaluation/` | Our evaluation. `EVALUATION.md` is the report, with the audit. `checker/` has the verbatim output of `check.py` (levels 0 and 2), of level 1 and of the diagnostics. `runs/` has the retraining log, the time and memory measurement, the retrained `train_info.json`, the hash of the retrained table, the package and data checks (`prep_check.txt`) and the checksums of the downloaded data files (`data_verify.log`). `tools/` has the scripts. |
| `agent_notes/` | The agent's `README.md`, `plan.md`, `status.json` and `trials.jsonl`, unchanged, and its `log.md`, unchanged below a short header note. |
| `prompt.md` | The filled prompt that the agent received. |
| `task_agent_EXCLUDED.txt` | The `EXCLUDED.txt` of the task-package copy that the agent saw at `/task`: which files it did not get, and why. |
| `trace/` | The redacted session of the main agent in pc-trace/1, and its README. |

**Not included:**
- the agent's exploration scripts and outputs (`tools/`, `explore/`, `proxy/`, `runs/` and `work/` of its workspace, about 13 GB with per-pair caches). They are summarised in `trials.jsonl` and `log.md`, and their commands are in the trace;
- the data and the skims (download the files from the CERN Open Data Portal and run the task's `skim.py`);
- the retrained `corrections.json`, which is byte-identical to `submission/corrections.json`;
- the sessions of the agent's 4 subagents. Their final reports are notes in the trace; the full reports of the third and fourth checks are in `submission/val/third_check/` and `submission/val/fourth_check/`.

No test truth is added beyond what the task package publishes. The materials hold only aggregate outputs of the checker and of our diagnostics on the test runs (S, widths, peak positions, guard values), of the kind that task.md and the package's `tests/run_tests_output.txt` publish for the reference tables. There is no per-event or per-muon test data.

## Run details

| Item | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| Harness | Claude Code 2.1.358, autonomous, alone (four check subagents of the same model) |
| Container | 16 CPU cores, 64 GB, no GPU, no network except the model API (through a proxy that lets only the model API through and logs every request), WebFetch and WebSearch disabled. Data: the train + validation skim only, read-only. Task package without the three test-derived items of `task_agent_EXCLUDED.txt` |
| Start / end (UTC) | 2026-12-29T13:24:01Z / 2026-12-30T16:27:44Z: 27.1 h of a 48 h budget. The agent stopped by itself, with about 21 h left; there were no resumes |
| API cost | 276.28 USD (Claude Code's own total for the session, including the subagents) |
| Evaluation | 2026-12-30 16:28–17:00 UTC, on 4 cores per container run |
