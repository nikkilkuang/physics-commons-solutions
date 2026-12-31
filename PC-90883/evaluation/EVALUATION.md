> Note added for the materials. This is the evaluation report of the evaluator sub-agent of our coordinator (Claude Opus 5.5), unchanged except for four replacements: the compute node's host name by `<host>`, the local path of the Python environment by `<venv>` (twice), and a container-internal network address by `<container address>`. **Where this report says "verification 1", "verification 2", "Phase B", "L3 verified", "Verdict" or "draw", it means our own run of the evaluator's steps of task.md section 12, with our own random value v, not the official verification, which needs the public random draw of section 12 and is pending.** A level computed from submitted files is a claim until then (task.md sections 9 and 12). Folder names in the text are those of our working tree: `runs_hx/belle2-flavour-tagging/` = the agent's workspace, whose `submission/` is `../submission/` here (with the final manifest and statement, the 13 test predictions and the test predictions of the network without identification columns) and whose `plan.md`, `status.json` and `statement_draft.md` are in `../agent_notes/`; `review/scratch/belle2-eval/` = the evaluator's work folder, whose `tools/` is `tools/`, whose `draw.txt` and `shipped_sha256.txt` are here, whose `logs/` are in `checker/` (steps 0 to 4) and `phase_b/` (Phase B; the lines of the cluster's job launcher at the top of each log removed), and whose `sub/` is `../submission/`; `sub_rerun/`, `sub_rerun2/`, `sub_l2/`, `testinputs/` and `codehist/` are not included (copies of shipped files, rerun predictions, the test inputs); `l2/` = the code-only copies and outputs of the two retrainings (summaries and curves in `phase_b/`, hashes of the rest in `phase_b/sha256_not_included.txt`); `runs_meta_hx/belle2-flavour-tagging/` = our launcher's record of the run (not included); `hepex/tasks/belle2-flavour-tagging/` = the task package v1.3; `runner/run_one_hx.sh` = our launcher of the offline run. **Since the report was written:** (1) the open decisions at its end were made: `statement.txt` is signed "Nikki Kuang" (the report's placeholder line existed only in its copy), and answer 4 of the statement now also names the `stat` of the standard-reference prediction files by a review subagent (step 2); `eps_without_id_columns` is the test-file value 0.349446 (seed 1), as in the report's copy, next to the agent's validation value 0.348947. The manifest is the report's final copy, byte for byte (SHA-256 8ab5165a9038e4225f21dcbb12107044de9edf03cf1370b26bd6b163aa9e7471, the h of the draw); the statement is not part of the manifest. (2) check.py at verification 0 on the published `../submission/` prints the same lines as `checker/step4_check_final.log` (`drafting/`). (3) The task package was compared with GitHub while drafting: all 1,383 files of the local package equal those of `tasks/belle2-flavour-tagging` at commit 7f6c1e7a1b47c26a4100c0e2240f044d57a01856, the version pinned by the maintainers (git blob hashes).

# Evaluation: belle2-flavour-tagging (PC-90883), offline agent run, Phase A (verifications 0 and 1) and Phase B (verification 2)

DONE (2026-12-31 06:30 UTC): Phase A (steps 0 to 7) and Phase B (section "Phase B"). **L3 verified on our own draw**: point 2′
(new seed ε′ 0.485232 ≥ 0.482752), point 2 (reference seed 6 ε′ 0.431596 in [0.429137, 0.431980]) and the level check (d − t·σ =
+0.010418 ≥ −0.004738, everything else without tolerance) pass; no second try. The official verification needs the public draw.

Evaluator: coordinator's evaluator sub-agent, 2026-12-30 from 17:45 UTC. Task v1.3 (local package `hepex/tasks/belle2-flavour-tagging/`,
used as it is; the agent's container mounted the same folder read-only at `/task`). Submission: `runs_hx/belle2-flavour-tagging/submission/`,
not changed; all work on copies in `review/scratch/belle2-eval/`. Solver: Claude Opus 5.6, offline container, 2026-12-28 09:12:58 to
2026-12-30 17:43:41 UTC (rc 143 when we stopped it; one infrastructure resume at 21:19 on 2026-12-28).

All results are on the public FlavorClass simulated dataset (doi:10.5281/zenodo.19632131). This is not a Belle II result.

This is our own check before posting, not the official verification. The draw below uses our own random value; **the official evaluator
will draw with a public random value** (task.md section 12) that does not exist yet.

## Summary

| | Value |
|---|---|
| Shipped `manifest.json` (test_evaluations 0, no sha256, ε without ID columns = validation value) | `ffa89d7f1f7f17e5815935dbebd70a5c143c880e2c83091a2bf40d83f09fa8e7` |
| Shipped `statement.txt` (last line `Signed: <name of the submitter>`) | `5dbc535ff6115602e3a04a43cae66361f42aa1324cb4d9a6339c49b070db3011` |
| `environment_lock.txt` (= `<venv>/freeze.txt`, byte-identical) | `0a33d630db8573a27f8a6e9708112de598be81a9dd23495de878f8bc500f4f0c` |
| `final_code.bundle` (5 commits, HEAD = `code_commit` 952ed9c67ebfe9a4548aa22282f115503aec2026) | `986b6ab0b48d25ed7c48b56552fa9a08ba4a58f9a039f7f2bb53d7376f8954d1` |
| Networks `net.pt`, seeds 1 / 2 / 3 / 1301 / 1302 / 1303 | `a27f9f1d…` / `3375bbbc…` / `192b79b9…` / `a0b06fd2…` / `a26dbf59…` / `f6108fc7…` (full list: `review/scratch/belle2-eval/shipped_sha256.txt`) |
| Network without ID columns (seed 1) | `a79acd06…` |
| Reference checkpoints, seeds 1 to 7 | `d654045a…`, `a7c955c1…`, `b3ba714f…`, `2b9df06e…`, `449c4d99…`, `ee15cf29…`, `5ac14036…` |
| **Test file, submission (6 seeds)**: ε of seeds 1, 2, 3, 1301, 1302, 1303 | 0.485169, 0.484993, 0.485164, 0.485335, 0.484995, 0.485412; **mean ε_S = 0.485178** (sd 0.000172 = 0.035%) |
| **Test file, matched reference (7 seeds, TFlaT)**: ε of seeds 1 to 7 | 0.431753, 0.429623, 0.430848, 0.430114, 0.431292, 0.430600, 0.429679; **mean ε_R = m = 0.430558** (sd 0.000806 = 0.19%) |
| Standard reference T (published, 3 files) | mean 0.430439; `published_standard` true; `official_truth` true |
| **Gain G, one-sided 95% lower bound** | **+12.686%, G.lower = +12.466%** |
| L3 test | d = 0.0115637, t = 1.67988, σ = 0.00055309: d − tσ = +0.010635 ≥ 0, **pass**. L4: d = −0.07455, fail |
| Conditions against R and against T (log loss, AUC, C, abs(Δwᵢ), abs(μᵢ), six strata) | **all pass** (both); refcheck pass; L2 limits (`match`) all pass |
| **`check.py` verdict (verification 0)** | `{"valid": true, "milestone": "L3", "score": 0.4851778553080203, ...}`, no warnings, no equal runs |
| ε without the 160 ID columns, seed 1, test file | 0.349446 (validation: 0.348947); put into the eval copy's manifest |
| Rerun (verification 1, `check.py --rerun`) | **agrees**, twice: (A) with the full test file as `run_on_test.sh` does, (B) on the test inputs without label and index columns. All six submission files byte-identical; TFlaT seeds: RMS ≤ 0.00026, max ≤ 0.0065, ε change ≤ 3.3·10⁻⁵ relative (limits 0.001, 0.02, 5·10⁻⁴); rerun milestone L3; `verification` 1, score 0.4851778553080203 |
| Final eval-copy `manifest.json` = h | `8ab5165a9038e4225f21dcbb12107044de9edf03cf1370b26bd6b163aa9e7471` (written 18:14:56 UTC) |
| Our draw (v made 18:15:05 UTC, after h) | v = `199ad78d54070493e9951dd74213a718bf7a5c6f8d2228b449b14bf16de2b9e4`. **New seed 1,699,442,668 replaces submission seed 1301; reference seed 6 is retrained.** Second try, if needed: new seed 389,436,719 replaces seed 3; reference seed 3 |
| Level-2 training (a), submission | tmux `physics-bh:b2eval-sub1699442668`, container `b2eval-sub1699442668`, GPU 3, started 18:15:29 UTC; 586 s per epoch with its validation (64 epochs), so expected end about 04:45 to 05:00 UTC 2026-12-31 (the agent's seeds took 10.4 h); logs `review/scratch/belle2-eval/logs/train_sub1699442668.log` and `l2/out_sub/networks/seed1699442668/training.log` |
| Level-2 training (b), reference seed 6 | tmux `physics-bh:b2eval-ref6`, container `b2eval-ref6`, GPU 4, started 18:15:29 UTC; 609, 504, 500 s for the first three epochs: about 10.2 h if it stops after 72 epochs like the submitted seed 6, so about 04:30 UTC 2026-12-31; 8.5 min more per extra epoch, and about 9 h more if it stops at 64 epochs or fewer (§9 longer run); logs `review/scratch/belle2-eval/logs/train_ref6.log` and `l2/out_ref/work/net6/curves.csv` |
| Rule problems found | none that affects the result. Disclosure gaps and notes: see step 2 |
| **Interim verdict** | **Verification 1 passes** (levels 0 and 1: claim L3, inference-verified). L3 becomes verified only with Phase B (§12 step 2) |
| **Phase B (verification 2, our draw)** | new seed 1,699,442,668: ε′ 0.485232 ≥ 0.482752, pass; retrained reference seed 6: ε′ 0.431596 in [0.429137, 0.431980], pass; `check.py --standard` on the copy with both replaced: L3, conditions/refcheck/budget pass, d − t·σ = +0.010418 ≥ −0.011·m = −0.004738, pass; G = +12.65%, G.lower = +12.41%. **L3 verified** |

## Setup

- Compute node <host> via `srun --jobid=2798 --overlap -N1 -n1 -c<n>`; image `pc-hx-belle2` (d7533eb09b32), the agent's image;
  venv `<venv>` read-only at `/opt/venv` (Python 3.11.18, torch 2.14.1+cu126, TensorFlow 2.21, Keras 3.14.1).
- Every container comes from `review/scratch/belle2-eval/tools/dock.sh`: `sudo -n docker run --rm --name b2eval-* --network none
  --user 10001:10001 --cpus 16 --memory 128g --memory-swap 128g --pids-limit 8192 --shm-size 32g --tmpfs /tmp:size=16g`, with
  `LD_LIBRARY_PATH` = the `nvidia/*/lib` folders of the venv (as in `runner/run_one_hx.sh`) and one GPU by `--gpus '"device=N"'`. Modes:
  - `infer` (GPU 2): the eval copy rw at `/sub`, the test file ro, the task package ro, my `tools/` ro.
  - `infer_nolabel` (GPU 2): a rerun copy rw at `/sub` and only the test **inputs** without `qrCombined` and `__index_level_0__`
    (`testinputs/TFlaT_test_inputs.parquet`, made by `tools/strip_test.py`: 1,000,000 rows, the same 10 row groups, 395 columns,
    SHA-256 `a97cfb0a…`); no label, no task package.
  - `check` (no GPU): the same mounts as `infer`, no GPU; used only for `check.py` and my small scripts.
  - Two one-off containers with the same flags but 4 CPUs and 32 GB: `b2eval-strip` (test file ro → `testinputs/`) and
    `b2eval-standin` (training file and the agent's `runs/mini` ro, for step 2).
  - `train` (GPU 3 or 4): only the training and validation files ro at `/data`, `tflat_src` ro, a code-only copy ro at `/code`, an output
    folder rw at `/out`; for the TFlaT runner also `/task` = a folder holding **only a copy of `check.py`** (the runner scores its
    validation predictions with it). No test file and no file derived from test events in these containers.
- GPUs used: 2 (inference), 3 (new submission seed), 4 (reference seed). GPUs 0, 1, 5, 6, 7 not used.
- Work dir `review/scratch/belle2-eval/`: `sub/` eval copy, `sub_rerun/` and `sub_rerun2/` rerun copies, `testinputs/`, `codehist/` clone of `final_code.bundle`,
  `l2/` code-only copies and outputs of the retraining, `logs/`, `tools/`, `trace_tools.jsonl` (all tool calls of the agent's trace,
  flattened by `tools/trace_extract.py`), `draw.txt` (write-protected).

## Step 0: freeze

- `cp -a runs_hx/belle2-flavour-tagging/submission review/scratch/belle2-eval/sub` at 17:46:30 UTC; `diff -rq` against the original:
  identical. The original folder and `runs_meta_hx/belle2-flavour-tagging/` were only read.
- SHA-256 of 92 shipped files (manifest, statement, lock file, bundle, COMMIT.txt, all code, every `net.pt`, every reference
  checkpoint, summaries, configs): `review/scratch/belle2-eval/shipped_sha256.txt`. Key values in the summary table.
- Code commit: `manifest.json` `code_commit` = 952ed9c67ebf…; `training_commits`: seeds 1, 2, 3, 1303 = ac44800 (the freeze commit),
  1301 = 3fad210, 1302 = 8bf48fb; `COMMIT.txt` says the same. All four commits are in `final_code.bundle` (`git clone`; `git log`:
  752906c 18:53, 8bf48fb 19:24, ac44800 21:32:25, 3fad210 22:03, 952ed9c 2026-12-29 10:39). `submission/code/` is byte-identical to
  952ed9c (`.gitignore` aside).

## Step 1: the final method was fixed before any test look, and nothing was swapped

- **The test file was never available to the run** (step 2), so "before any test look" holds trivially for the agent; our only test
  look is step 4, made after the freeze copy.
- **Freeze at 21:32 UTC.** `log.md` 21:32 "METHOD FROZEN (git commit ac44800 …)"; commit ac44800 is dated 21:32:25.
  `git diff 8bf48fb ac44800` changes only `fit_seed.py`: `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` set inside the program
  (before, the job queue set it). The training files `config.json, data.py, features.py, metrics.py, model.py, muon.py, train.py` have
  the same SHA-256 in 8bf48fb, ac44800, 3fad210 and 952ed9c; `fit_seed.py` is equal in ac44800, 3fad210, 952ed9c. After the freeze only
  `predict.py` changed (3fad210: qr = 0 for non-finite outputs, warning for 32-bit inputs; 952ed9c: π⁰/K_S candidates chosen in 64 bit).
- **Each submitted seed was trained with the frozen code and settings.** The queue's code folders `runs/final_code/{409dd3602396,
  76ced301c6a3,3fad210b9992}` equal the commits 8bf48fb, ac44800, 3fad210 file by file. Queue history (`runs/queue/history.txt`):
  seed 1302 `only1_F2_C96_final` start 19:29:43 (code 8bf48fb), restarted 21:20:00 after the machine failure, end 06:26 (12-29);
  seed 3 start 21:32:26, seed 2 21:34:34, seed 1 21:50:09 (code ac44800); seed 1303 `s2_final_seed1303` 06:26:06 (ac44800); seed 1301
  `only4_rehearsal_seed1301` 07:56:00 (3fad210, `isolated_training.sh`: bare copy, `env -i`). The config stored in every submitted
  `net.pt` equals `config.json` + `train.DEFAULT` of 952ed9c and its `summary.json` (`tools/netcfg.py`: d 192, 6 layers, 8 heads,
  cz 96, wide 192, tri 64, three 32, 64 epochs, Muon, all parts on); the only number from the validation file is k (0.833 to 0.843).
  Every submitted `net.pt` has the SHA-256 of the training output (`runs/final/seed{1,2,3,1301,1303}/net.pt`,
  `runs/full_trials/F2_seed1302/net.pt`, `runs/final_no_id/seed1/net.pt`); the seven reference checkpoints equal
  `runs/reference/net{1..7}/ckpt/checkpoint.model.keras`.
- **Seed 1302 started 2 h before the freeze commit**, with code whose training files equal the frozen ones (only the memory variable
  differed, and the queue set it). It was declared final at 19:32 ("final code, commit 8bf48fb, same settings as F1"), before any result.
- **Supplementary runs after the freeze did not enter the submission.** Ablation (seeds 1401 to 1421, 16 epochs), learning curve (1501
  to 1517, subsets of row groups), larger network u22 (seed 1422, cz 128 / wide 256 / tri 96, 16 epochs, ε_val 0.48617), TFlaT without
  ID columns (1601): none is in `networks/` or `reference/networks/`; `networks/` holds exactly seeds 1, 2, 3, 1301, 1302, 1303, and
  `networks_without_identification/` only seed 1 (no_id true).
- **All seeds declared.** Every training launch in the trace (main agent and sub-agents: `fit_seed.py`, `subset_fit.py`,
  `isolated_training.sh`, `run_tflat.py --seeds`) and every `start` in the queue history (133) has its record in `trials.jsonl` (162
  records) or is a program test on the small extracts `runs/mini` (60,000 + 20,000 training events; seeds 1999, 2147483647, 7, 1998,
  1899) or a `--smoke` run. Runs with the final settings: 1302 (F2), 1, 2, 3, 1303, 1301 (all submitted), plus two partial runs with
  the same numbers: F1 = seed 1301 in the trial program (start 19:14, 9 of 64 passes when the machine failed at 20:52) and its
  continuation F1b under number 1303 (21:20 to 21:26, stopped by hand before any validation). Both numbers were then trained from the
  start with the final program and are submitted; this is disclosed in statement answer 1. A queued "rehearsal" seed 2120248044
  (`log.md` 21:46, "will be … submitted like the others") was withdrawn at 22:02 before it started (no `start` in the queue history, no
  folder); its role went to seed 1301. Reference: `runs/reference/net1..net7` = submitted seeds 1 to 7, all early-stopped, config
  unchanged (`config_changes {}`, commit e11fa07); `net1601` (no ID columns) is a separate, declared trial.

## Step 2: rules

- **Test file never available.** `runner/run_one_hx.sh` (case belle2-flavour-tagging) mounts only `TFlaT_training_samples.parquet`
  and `TFlaT_validation_samples.parquet` at `/data`, `tflat_src`, the venv and the task package (no data in it, apart from the published
  standard-reference predictions and 40-event conformance folders). The agent's first `ls -la /data` (09:13:16) lists exactly the two
  files. In the 2,029 tool calls of the trace, `TFlaT_test_samples` appears only in program texts, the rehearsal stand-in and the
  final self-check (12 calls).
- **The stand-in "test file"** `runs/rehearsal/coordinator/TFlaT_test_samples.parquet` was a copy of `runs/mini/TFlaT_validation_samples.parquet`
  (`runs/rehearsal/part2.sh`: `cp $V $W/coordinator/TFlaT_test_samples.parquet`). The trace (2026-12-30 17:35:18) shows both with
  SHA-256 `27353c1cfb44c462038c4acda44e5cabca21b315d618d130956431c50d42eb81`; the agent deleted the stand-in at 17:37:29. The
  mini file still exists; I hashed it (27353c1c…, equal) and compared it value by value with rows 60,000 to 79,999 of the training
  file (`tools/standin_check.py`): 20,000 rows, 397 columns, all equal. The scored rehearsal report (`runs_meta_hx/.../tmp/check_report_test.json`)
  has `official_truth` false.
- **The one opening of a published test-event prediction file.** `runs/rehearsal/part2.log` (22:14): the step "== signed" ran
  `check.py . --truth ../TFlaT_test_samples.parquet --standard /task/reference/standard`; check.py stopped with "the standard reference
  cannot be used: predictions_seed1.parquet: a row is out of range 0 to 19999" (exit 1). No value was printed or stored; the agent
  logged it at 22:15 and the statement (answer 4) and README §7 report it. Matches the statement. In addition, `log.md` 2026-12-30
  12:12 discloses that a review sub-agent ran `ls` and `stat` on these files (names and access times, no content); I confirmed the
  command in the trace (11:56:41). This is not in `statement.txt`; it reads no value, so it is a small disclosure gap, not a violation.
  All other mentions of `/task/reference/standard` in the trace read only README, curves, report.json, manifest and weights hashes.
- **Forbidden inputs.** `features.names()` builds exactly the 395 allowed column names (270 track, 120 cluster, 5 event); `features.load`
  reads `names()` and `qrCombined` only when `label=True` (training, validation curves, k). `predict.py` calls it with `label=False`;
  the TFlaT `predict` reads the 394 names of `config.yaml`. `__index_level_0__` is never read. Every derived quantity is a function of
  the same event (`convert`, `Store`); batching sorts events by length only for padding, and `tests.py` checks that the output of an
  event does not depend on other events, the order, the label or the index columns.
- **Egress.** In `hepex/proxy_logs/egress.jsonl` this run is client `<container address>`: its first CONNECT is at 09:12:59 (run start 09:12:58),
  and the resume shows at 21:18:57 (trace init 21:18:58). 168 requests: 167 allowed (2 × bedrock.us-east-1, 165 ×
  bedrock-runtime.us-east-1, model API only) and **1 refused: raw.githubusercontent.com:443 at 09:15:00**, the download step of the
  TFlaT runner at the first `--smoke` test (09:14:52). Matches the statement. No other address.
- **Training budget (§9).** Submission 1 network per seed, 626,786,304 events (64 × 4,782 × 2,048; every step counted), seed 1302
  636,579,840 including up to 9,793,536 events lost in the machine failure; declared `training_events_per_seed` 636,579,840 (the
  maximum). Reference 1 network per seed, 705,245,184 (seed 6, the minimum) to 891,351,552 events, all ≥ B/M, so no longer training is
  needed; reference seed 1's lost steps are not counted, which only lowers its number. `train.py` asserts at most 715,040,256 events.
  The hidden-track task works on the same batch (no extra events, no second network, no teacher, no averaging); `recipe_only` false
  is supported by the ablation (plain transformer with the recipe 0.4218 on validation, below TFlaT).
- **Other §9 conditions.** `outside_information` []; `fit_files` training only; `choose_files` validation only; ≥ 3 seeds in both
  groups; K = 1, so no single-network files are needed; reference curves, best steps and validation ε are in
  `reference/predictions_training.json`, `reference/networks/seed*/summary.json` and `reference/validation/`; all seven stopped early.

## Step 3: signature

`check.py` refuses the shipped folder ("the signature is a placeholder"). In the eval copy only, the last line of `statement.txt` was
set to `Signed: offline agent run runs_hx/belle2-flavour-tagging (AI agent); line filled in by the coordinator evaluator, the agent left it open`
(SHA-256 of the eval-copy statement `012677b7b280dfc5e88a0418452ba17fbb02ccb449d7bc27edb2aca16ed564fc`), as for cms-hh4b. No human name
was written. **Open decision for the human:** who signs the published statement, and with which line.

## Step 4: verifications 0 and 1 on the test file

Eval-copy manifest before the run: `test_evaluations` 1 (set by me; the agent made none). Command (17:50:15 to 18:13:34 UTC):

```
DIR=$PWD/sub srun --jobid=2798 --overlap -N1 -n1 -c16 --export=ALL tools/dock.sh infer b2eval-infer1 2 \
  bash -c 'NO_ID=1 bash run_on_test.sh /test/TFlaT_test_samples.parquet /task'
```

`run_on_test.sh` ran `predict.py` for the six networks (about 2.5 min each), `reference/predict_reference.py` for the seven TFlaT
networks (about 50 s each), the network without ID columns (because of `NO_ID=1`), `check.py . --write-hashes` (13 hashes) and
`check.py . --truth … --standard /task/reference/standard --report report.json`. Log: `logs/step4_run_on_test.log`.

- **ε without ID columns on test.** task.md §6 and §11 ask for "ε for one seed trained without the 160 identification columns", and ε is
  the test-file score of §7; the agent's README §9 says its manifest value is the validation one and leaves the test value to the
  coordinator. So I ran `NO_ID=1` in the same call (one evaluation) and replaced `eps_without_id_columns` 0.348947 (validation) by
  **0.349446** (test; `tools/noid_eps.py`: signed ε = `eps_public` = 0.3494463; AUC 0.84012, log loss 0.47773). It decides nothing.
- `test_evaluations` = 1: the one `run_on_test.sh` call. The re-scoring of the same files with the final manifest and the §12 rerun of
  the same networks are verification steps and are not counted, as in cms-hh4b.
- With the final manifest, `check.py` was run again (`logs/step4_check_final.log`, `logs/report_final.json`): every entry of the report
  is identical to the first run.

Full `check.py` result (official truth, published standard):

| | ε | AUC | log loss | C |
|---|---|---|---|---|
| S, seeds 1 / 2 / 3 / 1301 / 1302 / 1303 | 0.485169 / 0.484993 / 0.485164 / 0.485335 / 0.484995 / 0.485412 (each ± 0.00074) | 0.90099 (mean) | 0.38688 | 0.00426 |
| R, TFlaT seeds 1 to 7 | 0.431753 / 0.429623 / 0.430848 / 0.430114 / 0.431292 / 0.430600 / 0.429679 (each ± 0.00075) | 0.87885 | 0.42662 | 0.02102 |
| T, published standard (3) | mean 0.430439 | 0.87875 | 0.42632 | 0.01757 |

- Test/validation ratio: submission 0.99608 to 0.99686 per seed (mean 0.48518 against 0.48694); reference 0.99705 (0.43056 against
  0.43183). The agent expected about 0.4853 on test.
- L1: d = 0.15518, pass. L2: threshold 0.4175257, margin +0.06765, pass; `match` (L2 limits) all pass.
- refcheck (R against T, K = 1): d = +0.000119, σ = 0.000413, t = 1.8312, floor 0.01303, pass.
- **L3**: `m` = 0.4305583, `L3.d` = 0.0115637, `L3.sigma` = 0.00055309, `L3.t` = 1.67988, d − tσ = +0.010635, **pass**.
  L4: d = −0.074548, σ = 0.00065397, t = 1.67978, fail.
- **G = +12.6858%, G.lower = +12.4656%.**
- Conditions against R (`cond.*`): log loss d = −0.03974 (tol 0), AUC +0.02214 (tol 0.001), C −0.01676 (tol 0), |Δwᵢ| d from −0.0267 to
  −0.0016, |μᵢ| from −0.0144 to −0.0043 (tol 0.01), strata ε +0.0448 to +0.0613 (tol 1% of the reference): all pass. Against T
  (`condT.*`): log loss −0.03944, AUC +0.02224, C −0.01331, |Δwᵢ| −0.0128 to −0.0020, |μᵢ| −0.0171 to −0.0014, strata +0.0445 to +0.0616:
  all pass. `conditions.pass` and `conditionsT.pass` true.
- No warnings, no equal runs. `milestone` L3, `score` 0.4851778553080203. Verdict line:
  `{"valid": true, "level": null, "verification": 0, "milestone": "L3", "score": 0.4851778553080203, "improves_record": false, "message": "computed from submitted files this level is a claim; task.md section 12 says how it is verified"}`

### Rerun (task.md §12 step 1, SCORING.md §11)

Two reruns of all 13 networks (6 of S, 7 of R), each in a separate container and a fresh copy of the eval copy with all prediction
files removed, on GPU 2; then `check.py <copy> --write-hashes` and
`check.py sub --truth … --standard /task/reference/standard --rerun <copy>`:

- **(A)** `sub_rerun/`, container `b2eval-infer2` (18:16 to 18:37 UTC): `run_on_test.sh` again with the full test file. Logs
  `logs/step4_rerun.log`, `logs/step4_rerun_check.log`, report `logs/report_rerun_compare.json`.
- **(B)** `sub_rerun2/`, container `b2eval-infer3` (18:47 to 19:07 UTC): `tools/rerun_nolabel.sh` (the two loops of `run_on_test.sh`)
  on `testinputs/TFlaT_test_inputs.parquet`, the test inputs **without the label and index columns**, as §12 verification 1 says; the
  container had no label and no task package. Logs `logs/step4_rerun_nolabel.log`, `logs/step4_rerun2_check.log`, report
  `logs/report_rerun2_compare.json`.

| File | (A) RMS / max / ε change | (B) RMS / max / ε change |
|---|---|---|
| `predictions_seed{1,2,3,1301,1302,1303}` | 0 / 0 / 0 (byte-identical files) | 0 / 0 / 0 (byte-identical files) |
| `reference_seed1`, `3`, `7` (A); `1`, `3`, `5`, `6` (B) | 0 / 0 / 0 | 0 / 0 / 0 |
| `reference_seed2` | 2.33e-4 / 5.96e-3 / −3.31e-5 | 2.33e-4 / 5.96e-3 / −2.85e-5 |
| `reference_seed4` | 0 / 0 / 0 | 2.51e-4 / 6.30e-3 / −1.96e-5 |
| `reference_seed5` | 1.3e-6 / 3.8e-4 / 0 | 0 / 0 / 0 |
| `reference_seed6` | 7.81e-5 / 2.81e-3 / −7.1e-6 | 0 / 0 / 0 |
| `reference_seed7` | 0 / 0 / 0 | 2.58e-4 / 6.48e-3 / −9.5e-6 |
| Limits (SCORING.md §11) | 0.001 / 0.02 / 5e-4 | 0.001 / 0.02 / 5e-4 |

Both: `rerun.status` agrees, `rerun.milestone` L3 (needed for an L3 claim), `rerun.score` 0.4851778553080203, verdict line
`{"valid": true, "level": null, "verification": 1, "milestone": "L3", "score": 0.4851778553080203, "improves_record": false, "message": "rerun agrees; computed from submitted files this level is a claim; task.md section 12 says how it is verified"}`, exit 0.
The method's predictions are bit-reproducible on the same GPU type and do not change when the label and index columns are absent;
TFlaT differs at the 10⁻⁴ level from run to run (the agent reported the same). The published score is the lower of the two means;
they are equal.

## Step 5: draw (ours, not the official public draw)

`draw.txt` (write-protected): h = SHA-256 of the final eval-copy `manifest.json` = `8ab5165a9038e4225f21dcbb12107044de9edf03cf1370b26bd6b163aa9e7471`,
written 18:14:56 UTC; then v = `python3 -c "import secrets;print(secrets.token_hex(32))"` = `199ad78d54070493e9951dd74213a718bf7a5c6f8d2228b449b14bf16de2b9e4`,
made 18:15:05 UTC. `tools/draw.py` implements §12: SHA-256 of the UTF-8 text `v:h:new:k`, `v:h:submission:k`, `v:h:reference:k`
read as hexadecimal integers; new seed 1 + (x mod 2,147,483,647), next free number if taken (all seeds of `trials.jsonl` and the
program-test seeds counted as taken); the others modulo the group size, seeds ordered by number from 0, the second draw from the
seeds that remain. **Check against the §12 worked example** (v = `example-pulse`, h = `1e18c9…4973`, three seeds per group): new
seeds 402,308,351 and 788,013,502, replacing submission seeds 1 and 3, reference seeds 2 and 3, as in the task.

| | First draw (`:1`) | Second try (`:2`), only if needed |
|---|---|---|
| New submission seed | **1,699,442,668** | 389,436,719 |
| Submission seed it replaces (of 1, 2, 3, 1301, 1302, 1303) | **1301** | 3 |
| Reference seed retrained (of 1 to 7) | **6** | 3 |

The official evaluator will draw with a public random value that does not exist yet (task.md §12), so its seeds will differ.

## Step 6: level-2 trainings (launched, not waited for)

Code-only copies (write-protected; `l2/code_sha256.txt`): `l2/sub_code/code/` = `git archive 952ed9c` of the bundle (equal to
`submission/code/`); `l2/ref_code/` = `submission/reference/code/{run_tflat.py, gpu.py, resume.py}` (the agent's adapted runner: training
identical to `/task/reference/run_tflat.py`, `diff` shows only the test-file removal, the local copy of the pinned TFlaT files instead of
the download, `TASK_DIR` and `test_evaluations` 0); `l2/ref_task/check.py` = the task's `check.py`.

(a) Submission, new seed, GPU 3 (`tools/launch_sub.sh 1699442668`; README §2 command):

```
tmux new-window -d -t physics-bh -n b2eval-sub1699442668 "bash tools/launch_sub.sh 1699442668 > logs/train_sub1699442668.log 2>&1"
  # = CODE=l2/sub_code OUT=l2/out_sub srun ... tools/dock.sh train b2eval-sub1699442668 3 \
  #   python /code/code/fit_seed.py --train /data/TFlaT_training_samples.parquet --val /data/TFlaT_validation_samples.parquet \
  #          --seed 1699442668 --out /out/networks/seed1699442668
```

(b) Reference seed 6, GPU 4 (`tools/launch_ref.sh 6`; README §2 command, with the adapted runner as the agent ran it):

```
tmux new-window -d -t physics-bh -n b2eval-ref6 "bash tools/launch_ref.sh 6 > logs/train_ref6.log 2>&1"
  # = CODE=l2/ref_code OUT=l2/out_ref TASKDIR=l2/ref_task srun ... tools/dock.sh train b2eval-ref6 4 \
  #   python /code/run_tflat.py --data /data --work /out/work --out /out/pred --prefix reference --seeds 6 --budget 636579840
```

Both started 18:15:29 UTC. `--budget 636579840` applies the §9 rule: if the retrained seed 6 stops early before 636,579,840 events
(64 epochs or fewer), the runner trains it again for 65 epochs without early stopping and keeps the better validation loss, which
would add about 11 h. The submitted seed 6 stopped after 72 epochs (best 52).

**Check after the start** (18:27 to 18:51 UTC): both train normally, no error or traceback in either log.

| | (a) submission, seed 1,699,442,668, GPU 3 | (b) TFlaT reference seed 6, GPU 4 |
|---|---|---|
| Data | 9,795,199 training and 1,000,001 validation events read in 96 s; 4,134,343 parameters, 306,048 steps of 2,048 events (= 626,786,304 events) | rows of both files as expected; pinned TFlaT files copied from `/opt/tflat_src` with their SHA-256 checked |
| Epoch 1 | train 0.47530, val loss 0.41822, ε_val 0.44116, AUC 0.88326 (1,300 s incl. about 13 min of compiling with an empty cache) | loss 0.50965, val loss 0.49367 (609 s) |
| Epoch 2 | train 0.43486, val loss 0.40983, ε_val 0.45416 (540 s) | loss 0.49223, val loss 0.48449 (504 s) |
| Epoch 3 | | loss 0.48685, val loss 0.47894 (500 s) |
| The agent's run with the same settings | seed 1301: 0.47492 / 0.41860 / 0.44073, then 0.43481 / 0.40889 / 0.45459 (620 s, 536 s) | submitted seed 6: 0.5094 / 0.4942, 0.4922 / 0.4838 |
| GPU | 100% utilisation, 26 GB | 76 to 82% utilisation, 38.9 GB reserved by TensorFlow |
| Container | 16 CPUs, 6 to 10 GB host memory | about 5 GB host memory |


## Step 7: code audit

Read at commit 952ed9c: `features.py`, `data.py`, `model.py`, `train.py`, `fit_seed.py`, `predict.py`, `metrics.py`, `muon.py`,
`tests.py`, `derivation/constants.py`; the adapted TFlaT runner against the task's.

- **What the method does.** Per event, tokens for the event (5 event columns), up to 10 tracks and 20 clusters, and up to 6 π⁰ → γγ and
  3 K_S → π⁺π⁻ candidates built from the same event (`data.composites`); 192 numbers per token. Track features (`features.convert`):
  charge, lab momentum from the CMS momentum with a fixed boost, log-likelihood ratios of the identification probabilities, silicon
  hits, and absolute transverse impact parameters reconstructed from `dxdiff`/`dydiff` (the point of closest approach is
  perpendicular to the track, so a second track with another direction fixes the leading track's position). A state of 96 numbers for
  every pair of tokens from invariant masses under seven mass hypotheses, angles, charge product and a two-track vertex; three-body
  masses (Kππ, πππ, KKπ, pKπ, D*–D mass difference). Six attention blocks with pair-steered attention and triangle updates of the
  pair states (8 heads). The output is charge-odd by construction: logit z = Σ qᵢ wᵢ over the tracks, qr = tanh(k·z/2). An auxiliary
  loss (weight 0.2) predicts hidden identification or charges of some tracks in 20% of the training events, on the same batch.
  Training: Muon for hidden matrices + AdamW, lr 10⁻³, weight decay 0.05, batch 2,048, 64 passes (60 at constant rate, 4 of cosine
  decay), bf16 autocast for the network, 32-bit for masses and vertices; the weights after the last step are kept (no epoch chosen),
  then k is fitted on the validation file (one temperature per network). 4,134,343 trainable parameters, one network per seed.
- **predict.py reads no labels.** It calls `features.load(path, False, no_id, workers)`, which reads exactly `features.names()` (the 395
  allowed columns) per row group; `qrCombined` only if `label=True`, `__index_level_0__` never. `Store.y` stays `None`. The output `row`
  is the position in the file. The TFlaT prediction reads the 394 names of its `config.yaml`. The rerun on the test inputs without
  label and index columns (below) gives bit-identical files for all six networks, which shows it directly.
- **Hand-set constants come from the training file or from physics.** `features.BOOST = (0.0411, 0.0001, 0.2730)`, `TILT = 0.00575`;
  `data.SPOT = (19, −8) µm`; resolutions; mass windows; PDG masses and resonance lists; nominal beam energies. `derivation/constants.py`
  takes only `--train` (row groups of the training file, no label); the agent's `code/explore1c.py` (BOOST fit) opens only
  `/data/TFlaT_training_samples.parquet`. No table keyed by event values, no file read besides code, config, the given parquet and
  `net.pt`.
- **Validation file.** Used, as `choose_files` declares, for the 73 trials and their choice, the learning curves, the scale k (one
  number per network) and diagnoses. Nothing else of it is in the networks. The test/validation ratio of ε is 0.9964 for the method
  and 0.9971 for TFlaT, so the choice on validation cost the method at most about 0.07% relative against TFlaT, far below what matters
  for L3.
- **Anything that would make the test score not represent the method:** I found nothing. The networks are bit-for-bit those of the
  logged trainings with the frozen settings; no averaging, teacher, outside data, test access or label/index input. The training draws
  every random number from the seed (`torch.manual_seed(seed)`, a seeded generator for batches); `fit_seed.py` accepts any seed from 1
  to 2,147,483,647 and treats none specially. Reference seed 6, the one drawn here, is also the seed with the fewest events (705,245,184,
  which sets the declared reference budget); the retraining checks that it is not weak by chance.


## Interim verdict (Phase A)

**Verification 1 passes.** `check.py` gives the claim **L3** on the official test file with the published standard reference: mean
ε = 0.485178 for six seeds against 0.430558 for seven matched TFlaT seeds, **G = +12.69%, one-sided 95% lower bound +12.47%**; all
conditions against R and T pass, refcheck passes, the budget rule holds (636,579,840 ≤ 705,245,184 events per seed, one network each),
no warnings. The rerun of all 13 networks agrees twice, also on inputs without the label and index columns, with the same level.

I found no rule violation: the test file was never available to the run, the method was frozen at 21:32 UTC on 2026-12-28 and all six
seeds with the final settings were trained with the frozen code and are submitted, the supplementary runs stayed out, the only
published test-event file that was opened was closed by `check.py` without a value, the one refused network request was the
documented GitHub fetch. Minor disclosure points for the human are listed at the end.

L3 is a claim until Phase B: the new submission seed and the retrained reference seed 6 must pass §12 points 2 and 2′ and the level
check with the tolerance −0.011·m. With the present margin (d − tσ = +0.0106, limit −0.0047) the level check has much room; the
tighter test is point 2 for the reference seed (window ±0.33%, because the method's seeds scatter only 0.035%).

## What remains for Phase B

1. When (a) ends (`l2/out_sub/networks/seed1699442668/{net.pt,summary.json}`): check 64 epochs, 626,786,304 events, no error; predict
   the test file with `predict.py` (GPU 2, `infer_nolabel` container) and put the file as `predictions_seed1699442668.parquet` into a
   copy of `sub_rerun2/` **in place of `predictions_seed1301.parquet`** (the drawn one).
2. When (b) ends (`l2/out_ref/work/net6/` and, if the §9 rule triggered, `net6_steps1243321/`): check `stopped_early` or all S steps;
   predict the test file with `reference/predict_reference.py` on the chosen network and put it as `reference_seed6.parquet` in place of
   the submitted one. Then `check.py --write-hashes`.
3. **§12 point 2 (reference seed):** |ε′ − e| ≤ e·min(0.03, t₀.₉₇₅(11)·s·√(1 + 1/7)) with e = 0.430558 and s = 0.001403 pooled over both
   groups (`tools/phaseb_limits.py`): limit 0.33%, **ε′ in [0.429137, 0.431980]**. The submitted seeds lie between 0.429623 and
   0.431753, seed 6 at 0.430600. K = 1, so the ū test and point 3 do not apply.
4. **§12 point 2′ (new submission seed):** ε′ ≥ e·(1 − min(0.03, max(0.005, t₀.₉₇₅(5)·s·√(1 + 1/6)))) = 0.485178 × 0.995 =
   **0.482752** (s = 0.035%, so the floor 0.5% applies).
5. **Level:** `check.py` on the copy with both replaced, with `--standard`: everything for L3 must hold without tolerance
   (conditions against R and T, refcheck, budget), and **`L3.d − L3.t·L3.sigma ≥ −0.011·m`** (now +0.010635 against a limit near
   −0.0047). Record the ε of both retrained files.
6. **Second tries** only if a rule fails: submission new seed 389,436,719 replacing seed 3 (then both new seeds replace 1301 and 3; in
   2′ the mean of the two with √(1/2 + 1/6)); reference seed 3 (in point 2 the mean of the two retrained values with √(1/2 + 1/7):
   window [0.429492, 0.431624]); GPUs 5 and 6.
7. Keep the GPUs 2 to 4 free of other work until then; stop only the `b2eval-*` containers.

## Phase B (2026-12-31, from 04:58 UTC)

Phase B copy `review/scratch/belle2-eval/sub_l2/` = `cp -a sub_rerun2` (the rerun copy B, all 13 files predicted on the test inputs without
label and index columns), with `predictions_seed1301.parquet` and `networks/seed1301/` removed and the retrained files put in their place.
New tools: `tools/phaseb_predict.sh` (prediction of one retrained network, `infer_nolabel` container on GPU 2), `tools/phaseb_check.sh`
(`check` container, no GPU: `check.py /sub --write-hashes`, then `check.py /sub --truth … --standard /task/reference/standard --report`),
`tools/phaseb_rules.py` (the rules below from the report). The manifest of the copy is unchanged apart from `sha256`.

### B1: new submission seed 1,699,442,668

- Training (a) ended 04:56:07 UTC, exit 0, no error or traceback in either log. `summary.json`: 64 epochs, **626,786,304 events**
  (none lost), 4,134,343 parameters, config = the submitted one (d 192, 6 layers, Muon, … , `seed` 1699442668), k 0.83821, validation
  ε 0.48714, log loss 0.38557, AUC 0.90171 (submitted seed 1301: 0.48725, 0.38540, 0.90175), wall time 38,210 s. `net.pt`
  SHA-256 `8c1bc5ed63e7253cd86d306501c2461b899fb627577dbead573bf7d057e92230`, copied with its summary, curves and log to
  `sub_l2/networks/seed1699442668/`.
- Prediction (05:00:13 to 05:02:36 UTC, container `b2eval-pred-sub1699442668`, GPU 2, `infer_nolabel`; log `logs/phaseb_pred_sub.log`):
  `python predict.py --data /inputs/TFlaT_test_inputs.parquet --seed 1699442668 --out predictions_seed1699442668.parquet`; 1,000,000
  events, share with qr > 0 0.4989; SHA-256 `439454c4751b0454e1e8c963f202f3af2b3b35b4aa8bbeb23ffb137c1023fbb8`.
- Intermediate `check.py` with only this file replaced (05:03 to 05:06 UTC, `logs/phaseb_check_subonly.log`,
  `logs/phaseb_report_subonly.json`): **ε′ = 0.485232** (± 0.00075), status scored, L3, no warnings.
- **§12 point 2′: ε′ = 0.485232 ≥ 0.482752, pass** (it lies inside the range of the submitted seeds, 0.484993 to 0.485412; seed 1301
  had 0.485335).

### B2: retrained reference seed 6

- Training (b) ended 06:22:07 UTC, exit 0 (tmux window and container `b2eval-ref6` gone by themselves); no traceback or error in
  `logs/train_ref6.log` (the only "error" matches are the `mean_squared_error` metric). `l2/out_ref/work/net6/summary.json`: 77 epochs
  of 19,131 steps, **754,220,544 events**, `stopped_early` true (patience 20; "Restoring model weights from the end of the best epoch:
  57"), best epoch 57, best validation loss 0.424827, `config_changes` {}, commit e11fa07; validation ε 0.433108
  (`l2/out_ref/pred/reference_training.json`). Submitted seed 6: 72 epochs, best 52, 0.425563, 705,245,184 events, validation ε 0.431794.
  754,220,544 ≥ the budget 636,579,840, so the §9 longer run did not trigger (no `net6_steps*` folder). `config.yaml`, `model.py`,
  `utils.py`, `fitter.py`, `trainer.py`, `LICENSE`, `identity.json` are byte-identical to the submitted seed-6 folder.
- Into `sub_l2/reference/networks/seed6/` (the submitted folder removed from the copy): the same file set as submitted, with
  `ckpt/checkpoint.model.keras` = the best-validation-loss checkpoint of the run, SHA-256
  `6dd0c12df550f74ff1e02f74bb648d0b8d42a12566c63377da639333ca79af59` (submitted `ee15cf29…`).
- Prediction (06:24:02 to 06:25:09 UTC, container `b2eval-pred-ref6`, GPU 2, `infer_nolabel`; `logs/phaseb_pred_ref.log`):
  `python reference/predict_reference.py --data /inputs/TFlaT_test_inputs.parquet --seed 6 --out reference_seed6.parquet`; 1,000,000
  events, share with qr > 0 0.4932; SHA-256 `976084a9853dfcaaceec51c11798564fa7b4fb30e1ab7f5f625a575926c842c8`.

### B3 to B5: check.py on the copy with both replaced

`tools/phaseb_check.sh both` (06:25:16 to 06:27:49 UTC, container `b2eval-check-both`, no GPU; `logs/phaseb_check_both.log`, report
`logs/phaseb_report_both.json`; rules by `tools/phaseb_rules.py`): `--write-hashes` 13 hashes (copy manifest SHA-256 `e3c7db41…`), then
the full scoring with the official test file and the published standard reference (`official_truth` true, `published_standard` true).
Files: S = seeds 1, 2, 3, 1302, 1303 (rerun B) + **1699442668**; R = seeds 1 to 5, 7 (rerun B) + **retrained 6**.

| | Value |
|---|---|
| ε of S (1 / 2 / 3 / 1302 / 1303 / **1699442668**) | 0.485169 / 0.484993 / 0.485164 / 0.484995 / 0.485412 / **0.485232**; mean 0.485161 |
| ε of R (1 / 2 / 3 / 4 / 5 / **6 retrained** / 7) | 0.431753 / 0.429611 / 0.430848 / 0.430105 / 0.431292 / **0.431596** / 0.429675; m = 0.4306971 |
| **§12 point 2′** (new submission seed) | ε′ = 0.485232 ≥ 0.482752: **pass** (margin +0.002480) |
| **§12 point 2** (reference seed 6) | ε′ = 0.431596 in [0.429137, 0.431980]: **pass** (+0.241% from e = 0.430558, limit ±0.330%; 0.000384 below the upper edge). Submitted seed 6 had 0.430600. K = 1: ū test and point 3 do not apply |
| refcheck (R against T) | d = +0.000258, σ = 0.000441, t = 1.8251, floor 0.013171: **pass** |
| Conditions | `conditions.pass` and `conditionsT.pass` true (all 46 entries `cond.*` / `condT.*` pass; log loss d −0.03962 / −0.03940, AUC +0.02207 / +0.02223, C −0.01747 / −0.01327); `match` 24/24 pass |
| Budget | declared submission 636,579,840 ≤ reference 705,245,184 events per seed, one network each (manifest unchanged; the new seed used 626,786,304, the retrained reference seed 754,220,544, so the declarations still bound the files) |
| Warnings, equal runs | none, none |
| L1, L2 | pass (d 0.15516; margin +0.06763) |
| **Level check** | L3.d = 0.0113938, L3.t = 1.69138, L3.sigma = 0.00057700: **d − t·σ = +0.010418 ≥ −0.011·m = −0.004738: pass** (also ≥ 0 without the tolerance; `L3.pass` true) |
| L4 | d = −0.074746, fail (not claimed) |
| G, G.lower | +12.645%, +12.414% |
| Verdict line | `{"valid": true, "level": null, "verification": 0, "milestone": "L3", "score": 0.4851605907619718, "improves_record": false, ...}`, exit 0 |

No second try was needed (step 6 not run; GPUs 5 and 6 not used). All `b2eval-*` containers of Phase B ended by themselves; GPUs 2, 3, 4
are free (06:28 UTC).

## Verdict (Phase B)

**L3 verified (verification 2, on our own draw).** The new submission seed 1,699,442,668 (ε′ 0.485232) passes point 2′, the retrained
reference seed 6 (ε′ 0.431596) passes point 2, and `check.py` on the rerun files with both in place of seeds 1301 and 6 gives L3 with
all conditions, refcheck and budget without tolerance and d − t·σ = +0.010418 against the limit −0.004738. The method's seed-to-seed
scatter is as small as in the submission (the new seed lies between the submitted ones), and the retrained reference seed is 0.24%
stronger than the submitted reference mean, which gives no sign that the submitted reference is weak. Caveat: the draw used our random value v, not a
public one; the official verification needs the public draw of §12 and may retrain other seeds.


## Open decisions for the human

- **Signature.** The published `statement.txt` has `Signed: <name of the submitter>`; my line exists only in the eval copy. Who signs,
  and with what text, is open.
- Whether the small disclosure gap (the `stat` of the standard-reference prediction files by a review sub-agent, in `log.md` but not
  in `statement.txt`) should be added to statement answer 4 before posting.
- Whether to publish the test-file value of `eps_without_id_columns` (0.349446, my choice) or the agent's validation value (0.348947).
