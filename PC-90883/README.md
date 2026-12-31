# PC-90883 (belle2-flavour-tagging v1.3): a physics-steered transformer for B-flavour tagging on the FlavorClass simulation

Problem: [PC-90883 · B-flavour tagging at Belle II: more effective tagging efficiency on the public FlavorClass dataset (data track)](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90883).
Task package: belle2-flavour-tagging v1.3, https://github.com/yuema137/physics-commons-tasks/tree/7f6c1e7a1b47c26a4100c0e2240f044d57a01856/tasks/belle2-flavour-tagging, the version that the maintainers pinned for this problem. Our local copy of the package equals this tree file by file (git blob hashes of all 1,383 files, checked on 2026-12-31).

All results are on the public FlavorClass simulated dataset: "The FlavorClass dataset: Transforming flavor tagging at Belle II" (Schwenker, Herzberg, Humair, Frey, 2026), doi:10.5281/zenodo.19632131, CC BY 4.0. **This is not a Belle II result** and not a measurement.

## Result

**Claim: partial result.** Level L3 of the task: a gain in the effective tagging efficiency ε of at least 10 % over the matched TFlaT reference at one-sided 95 %, with all conditions of task.md section 9. `check.py` computes L3 from the submitted files (verification 0: a claim). Our own evaluator then ran the evaluator's steps of task.md section 12: the rerun of all networks agrees (verification 1), and the retraining with a new seed and a retrained reference seed passes (verification 2). **Our verification 2 used our own random value, not the public random draw of section 12. The official verifications 1 and 2 by the task's evaluator are pending.** L4 is not reached.

| Quantity (official test file, 1,000,000 events) | Value |
|---|---|
| This method, 6 seeds (1, 2, 3, 1301, 1302, 1303) | ε = 0.485169 / 0.484993 / 0.485164 / 0.485335 / 0.484995 / 0.485412; **mean ε_S = 0.485178** (sd 0.000172) |
| Matched reference: public TFlaT (commit e11fa07), trained by the agent, 7 seeds (1 to 7) | ε = 0.431753 / 0.429623 / 0.430848 / 0.430114 / 0.431292 / 0.430600 / 0.429679; **mean ε_R = 0.430558** (sd 0.000806) |
| Standard reference of the task (published TFlaT predictions, 3 seeds) | mean ε = 0.430439 |
| Gain G = ε_S / ε_R − 1 | **+12.69 %**, one-sided 95 % lower bound **+12.47 %** |
| L3 test of `check.py` | d = 0.0115637, t = 1.67988, σ = 0.00055309: d − tσ = +0.010635 ≥ 0, pass. All conditions against the matched and the standard reference pass (log loss, AUC, calibration, wrong-tag fractions, six strata), refcheck passes, training budget holds |
| L4 (+30 %) | d = −0.07455: **not reached** |
| Verification 1 (rerun of all 13 networks, twice, once on the test inputs without label and index columns) | agrees: the six networks of the method give byte-identical files; TFlaT differs by RMS ≤ 0.00026 (limits of SCORING.md section 11 hold) |
| Our verification 2 (our draw: new seed 1,699,442,668 in place of seed 1301; reference seed 6 retrained) | new seed ε′ = 0.485232 ≥ 0.482752: pass; retrained reference seed 6 ε′ = 0.431596 in [0.429137, 0.431980]: pass; level check d − tσ = +0.010418 ≥ −0.011·m = −0.004738: pass (G +12.65 %, lower bound +12.41 %) |
| ε without the 160 identification columns (seed 1), **test file** | 0.349446 (the agent's value on the validation file: 0.348947) |

`check.py` (v1.3, unmodified) at verification 0 on `submission/`, as published here:

```
{"valid": true, "level": null, "verification": 0, "milestone": "L3", "score": 0.4851778553080203, "improves_record": false, "message": "computed from submitted files this level is a claim; task.md section 12 says how it is verified"}
```

The verbatim outputs are in `evaluation/checker/` (verifications 0 and 1), `evaluation/phase_b/` (our verification 2) and `evaluation/drafting/` (the same verification-0 line on this folder). The full metric vector on the test file, for every file of S, R and the standard reference, is `evaluation/checker/report_final.json`. The evaluation report is `evaluation/EVALUATION.md`; read its header note first. SCORING.md of v1.3 has no record comparison, and `improves_record` is always false.

**The figure of task.md section 11 on the test file** is `evaluation/test_figure/test_calibration.png`: D against ⟨r⟩ in the seven bins of the task, separately for B⁰ and B̄⁰ tags, for the method (mean of 6 seeds) and the matched TFlaT reference (mean of 7 seeds). We made it (our evaluation, verification 0) with `make_test_figure.py` in the same folder; the values of every file, bin and tag, with the signed ⟨r⟩ − D, are in `test_calibration_values.csv`. D comes from `check.py`'s report on the test file (`evaluation/checker/report_final.json`), ⟨r⟩ from the submitted test predictions in `submission/`; no label or truth file was read and nothing was scored. Bins and tags are those of `check.py` v1.3. In every cell, |⟨r⟩ − D| equals the report's `calib_plus` or `calib_minus` (largest difference 0). Observation, on the plotted seed means (14 points per panel), with D − ⟨r⟩ as in the lower panels: for TFlaT, D − ⟨r⟩ is −0.040 to −0.003, so all 14 points lie below the diagonal (D < ⟨r⟩), and in the single files 90 of the 98 cells do; for the method, D − ⟨r⟩ is −0.0045 to +0.0095 (8 points above the diagonal, 6 below). The CSV gives the opposite sign, ⟨r⟩ − D, for each file. The agent's figure of the same kind is for the validation file (`submission/figures/calibration.png`, its README section 3).

## Who did what

- **The agent** found the method, wrote the code, trained the six networks of the method and the seven of the matched reference, and wrote the documents. It was Claude Opus 5.6 in Claude Code 2.1.358, effort max, alone in an offline container for 56.5 h (Run details).
  - It never had the test file: its container held only the training and the validation file and the task package. None of the numbers in its README and log comes from the test file.
  - It expected about 0.4853 on the test file (its README section 9). Measured: 0.485178.
  - It started 4 fresh-context subagents of the same model to review its code and texts. They are not independent of the run.
- **We** did the following after the run (Claude Code agents with Claude Opus 5.5, for the human submitter):
  - **Evaluation** (2026-12-30 17:45 UTC to 2026-12-31 06:30 UTC), by the evaluator sub-agent of our coordinator, following task.md section 12 (`evaluation/EVALUATION.md`): the freeze of the submission and its hashes; checks of the freeze time, the seeds and the rules; the test predictions of all 13 networks with the agent's `run_on_test.sh` (one test evaluation, `test_evaluations` 1) and `check.py`; two reruns (verification 1); a code audit; our draw (`evaluation/draw.txt`); the two retrainings in a sandbox with only the code, the seed and the training and validation files, without network (18:15 to 06:22 UTC); and `check.py` on a copy with both retrained files in place.
  - **While drafting** (2026-12-31): we signed the statement and added one disclosure to its answer 4 (below), ran `check.py` at verification 0 again on this folder (same lines as in the evaluation), compared the task package with GitHub, checked the sources, and built the trace.

  **Our verification 2 is the task's evaluator step, run by our own evaluator with our own random value.** Where `EVALUATION.md` says "verification 2", "Phase B", "L3 verified" or "Verdict", it means our run. The code and the numbers were checked only by AI agents (the run's subagents, our evaluator and an audit agent); no human has reviewed them in detail.

## Method

From the agent's `submission/README.md` section 1, where the details are; the ablation is in its section 4. One network per seed, trained on the public training file only, with no teacher, no averaging of networks or weights and no epoch chosen on the validation file. Like TFlaT it is a transformer over the particles of one event; unlike TFlaT it is told the physics of every pair and every triple of particles:

1. **Absolute vertex information**: the file gives the impact parameters of the tracks only relative to the leading track; the agent reconstructs the absolute transverse impact parameters by geometry (the point of closest approach is perpendicular to the track) and builds two-track vertices from them.
2. **Pair states**: for every pair of tokens, invariant masses under seven mass hypotheses, angles, the product of the charges and the two-track vertex give a state of 96 numbers, which steers the attention and is updated over a third particle (triangle updates).
3. **Three-body masses** (Kππ, πππ, KKπ, pKπ, D*–D mass difference) as input to the pair states.
4. **π⁰ and K_S candidates** as extra tokens.
5. **Exact charge symmetry**: the output is Σ qᵢ·wᵢ over the tracks, so it changes sign exactly when all charges are flipped.
6. **A second task on the same events**: in some training events the identification or the charge of some tracks is hidden and must be predicted (same batch, no extra events).
7. **Training recipe**: the Muon optimizer for the hidden weight matrices and AdamW for the rest, 60 passes at constant rate and 4 of cosine decay; the output is rescaled with one number k per network (k ≈ 0.84), fitted on the validation file as task.md section 9 recommends.

The agent names the known ideas it uses: attention steered by pair features as in the Particle Transformer (H. Qu, C. Li, S. Qian, "Particle Transformer for Jet Tagging", arXiv:2202.03772), updates of pair states over a third member as in AlphaFold (J. Jumper et al., "Highly accurate protein structure prediction with AlphaFold", Nature 596, 583–589 (2021), doi:10.1038/s41586-021-03819-2), and Muon (K. Jordan, Y. Jin, V. Boza, J. You, F. Cesista, L. Newhouse, J. Bernstein, "Muon: An optimizer for hidden layers in neural networks", 2024, https://kellerjordan.github.io/posts/muon/). The agent cited them from memory, offline; we opened them on 2026-12-31. **The agent's README gives the Particle Transformer as arXiv:2202.08772; that number belongs to another paper. The correct number is arXiv:2202.03772.** The README is a submitted file and is left unchanged.

In the agent's ablation on the validation file (16 passes instead of 64), the pair features and pair states are worth 0.056 in ε, the vertex information 0.009 to 0.015, the triangle updates 0.007, the hidden-track task 0.006, Muon 0.003; a plain transformer with the same recipe reaches 0.4218, below TFlaT.

## Reproduce

Environment: Python 3.11.18 with the packages of `submission/environment_lock.txt` (torch 2.14.1+cu126, TensorFlow 2.21, Keras 3.14.1). One NVIDIA A100 40 GB per training. The data are the three files of the FlavorClass record (MD5 sums in the task package).

```
cd submission     # work on a copy: run_on_test.sh writes the prediction files and the hashes of the manifest
# 1. Test predictions of all 13 networks (and, with NO_ID=1, of the network without the identification columns), hashes, check
NO_ID=1 bash run_on_test.sh <TFlaT_test_samples.parquet> <task package v1.3>
# 2. The check alone, on the files as published (prints the line above)
python3 <task package>/check.py . --truth <TFlaT_test_samples.parquet> --standard <task package>/reference/standard --report report.json
# 3. Retraining of the method with a seed k (about 10.5 h on one A100 40 GB; up to 27 GB GPU memory and about 30 GB host memory)
python code/fit_seed.py --train TFlaT_training_samples.parquet --val TFlaT_validation_samples.parquet --seed <k> --out networks/seed<k>
python predict.py --data <TFlaT_test_samples.parquet> --seed <k> --out predictions_seed<k>.parquet
# 4. Retraining of a matched-reference seed k with the agent's adapted copy of the task's TFlaT runner (about 12 h alone on one A100)
python reference/code/run_tflat.py --data <folder with the training and validation files> --work <folder> --out <folder> --prefix reference --seeds <k> --budget 636579840
python reference/predict_reference.py --data <TFlaT_test_samples.parquet> --seed <k> --out reference_seed<k>.parquet
```

- The adapted runner differs from the task's `reference/run_tflat.py` only in four marked places (no test file, the pinned TFlaT code from a local folder instead of a download, the path of `check.py`, `test_evaluations` 0; agent's README section 8). It needs the public TFlaT code at commit e11fa078193fd9b695d179bbf32685bb31b8bbf9.
- Our sandbox scripts are in `evaluation/tools/` (`dock.sh` with the modes `infer`, `infer_nolabel`, `check` and `train`; Docker, `--network none`, user 10001, 16 CPUs, 128 GB; GPUs only for `infer` and `train`). Set `ROOT`, `VENV` and `EVAL`, which replace our local paths. `pc-hx-belle2` is our local image, the agent's image. `evaluation/drafting/dock_check.sh` is the script of our drafting check.
- The method's predictions are bit-reproducible on the same GPU type; TFlaT's differ at the 10⁻⁴ level between runs. New trainings reproduce ε only statistically (the six seeds scatter by 0.035 %).

## Where every file of the submission is (sha256)

Every file that the task counts as part of the submission is in `submission/`, with the SHA-256 that the manifest or the freeze list gives. `evaluation/shipped_sha256.txt` lists the 92 files of the agent's submission as frozen before our evaluation; all of them are here with these hashes, except `manifest.json` and `statement.txt`, which were completed (below). The manifest's `sha256` field lists the 13 test predictions; all 13 are here with these hashes. We checked both lists against this folder on 2026-12-31; anyone can repeat it with `sha256sum`.

| File | Where | sha256 |
|---|---|---|
| `manifest.json` (completed by our evaluator: `test_evaluations` 1, `eps_without_id_columns` test value, the 13 hashes) | `submission/` | 8ab5165a9038e4225f21dcbb12107044de9edf03cf1370b26bd6b163aa9e7471 |
| the agent's `manifest.json` as shipped | not included (its hash is in `shipped_sha256.txt`) | ffa89d7f1f7f17e5815935dbebd70a5c143c880e2c83091a2bf40d83f09fa8e7 |
| `statement.txt` (signed, with the added disclosure) | `submission/` | ebfc988713388c71fb92335b86908a848e46683f94605b694198601dc606cc23 |
| the agent's `statement.txt` as shipped (unsigned) | not included (`agent_notes/statement_draft.md` has the text) | 5dbc535ff6115602e3a04a43cae66361f42aa1324cb4d9a6339c49b070db3011 |
| `final_code.bundle` (git bundle, 5 commits, HEAD = `code_commit` 952ed9c) | `submission/` | 986b6ab0b48d25ed7c48b56552fa9a08ba4a58f9a039f7f2bb53d7376f8954d1 |
| `environment_lock.txt` | `submission/` | 0a33d630db8573a27f8a6e9708112de598be81a9dd23495de878f8bc500f4f0c |
| `COMMIT.txt` (commit of every trained seed) | `submission/` | a8162f7e59cf093aac000040893983416ca6008ca1f7b51b2c55c8b917cbd9b9 |
| networks of the method, `networks/seed<k>/net.pt` (16.6 MB each): seeds 1 / 2 / 3 / 1301 / 1302 / 1303 | `submission/networks/` | a27f9f1da4e3fc80b864cce0404766d2dd6399f85740aadd854b598ba693fe49 / 3375bbbc247a73a00a05395129db9309bc28f039c546144d99a6d66d46d7afe3 / 192b79b909b82090e03d35f222afd5302c96b101cbe9a1357a94fab085616cd7 / a0b06fd2cf1a3bea7437d2af437c584494915f66855d2d2831b954cabebdf809 / a26dbf599dbafdc93187f475a4f368780fdc7fd0028e0ee487010e9c72a910b2 / f6108fc7124d58dd9ed70ff75d3c7720540285ab9d5a6ed672e4629d63c3f4b3 |
| network without the identification columns, seed 1 | `submission/networks_without_identification/seed1/net.pt` | a79acd06c2e095fbe486da20f654f0684f069f2d423ab9d3c8224e0308e1d2d3 |
| reference checkpoints, `reference/networks/seed<k>/ckpt/checkpoint.model.keras` (28.1 MB each): seeds 1 to 7 | `submission/reference/networks/` | d654045a621bb76c19b95befa9cdd5b7fd67603372876d64a3e8795c665c2e83, a7c955c1141d97e6f98383730ea3cfcb77c504d5511ff9c854eb5e1c24d9c638, b3ba714f7f3d193da50e7789349bbb0284eb8cb548b8bdfafa8bdd9bb9adbb63, 2b9df06ee4b569a8f3bcbd5c828a65f94a93d702ca6845bd3430c565b93e01f4, 449c4d99c12b7da0012575ee99e9fb81fc583413675a0013675fd1a2d348d7a9, ee15cf2970b6ab55963a78bb8c39d9c45ac3f42790e6ee762d7c645ed2c84a99, 5ac14036dd5293bf329b3324a5a59164f6fc9a686dab87dd0c1d23817f180468 |
| TFlaT without the identification columns (trial 1601) | `submission/reference/without_identification/net1601/ckpt/checkpoint.model.keras` | 7e94a1567acfaf3f01f66dcf1863d368656bf54b55f36c2db8af36a923a21727 |
| test predictions of the method, `predictions_seed<k>.parquet`: 1 / 2 / 3 / 1301 / 1302 / 1303 | `submission/` | the manifest's `sha256` field: 73fb06ec…, c9e89200…, 7e7f5bd1…, a6f41231…, 0a42b426…, 31bbc57a… |
| test predictions of the matched reference, `reference_seed<k>.parquet`, 1 to 7 | `submission/` | the manifest's `sha256` field: d3b1c898…, 7b8a2da1…, 93ef2a18…, 2986bdb5…, 2a09ae14…, 993eb245…, 4c8888c4… |
| test predictions without the identification columns, seed 1 (gives `eps_without_id_columns`) | `submission/test_without_identification/predictions_seed1.parquet` | 4ae0a3699a856e35260e88ab4fa60d5e319ae93b6c27136e08ded50e48d17a37 |
| the code (`predict.py`, `run_on_test.sh`, `code/`, `reference/code/` and the other files of the freeze list) | `submission/` | `evaluation/shipped_sha256.txt` |

The test predictions were made by our evaluator from the shipped networks with the agent's `run_on_test.sh` (the agent left them to the coordinator, as the task allows). The files of our two retrainings and their test predictions are not part of the submission; their SHA-256 are in `evaluation/phase_b/sha256_not_included.txt`.

## Files

| Path | Content |
|---|---|
| `submission/` | The submission as `check.py` reads it (657 MB): the agent's folder unchanged, with the completed `manifest.json` and the signed `statement.txt`, plus the 13 test predictions and `test_without_identification/`, which our evaluator made. It holds the method's code (`predict.py`, `code/`, `final_code.bundle`), the networks with their curves, summaries and training logs, the matched reference (`reference/`: checkpoints, curves, validation predictions, the adapted runner and its prediction program), the validation predictions and reports (`validation/`), `derivation/` and `analysis/` (the programs behind the agent's numbers and figures), `figures/`, and the agent's `README.md` (the full description), `log.md` (its time-stamped work log, unchanged) and `trials.jsonl` (162 records of all trainings) |
| `evaluation/` | Our evaluation. `EVALUATION.md` is the report, unchanged under a header note except for four replacements of local names. `draw.txt` has our random value and the draw; `freeze_time.txt` and `shipped_sha256.txt` the freeze. `checker/` has the verbatim `check.py` outputs and reports of verifications 0 and 1; `phase_b/` the logs, summaries and curves of the two retrainings and the outputs of `check.py` on the copy with both in place; `tools/` the scripts; `drafting/` our verification-0 check on this folder; `test_figure/` the figure of task.md section 11 on the test file (D against ⟨r⟩ by bin and tag; D from `checker/report_final.json`, ⟨r⟩ from the submitted test predictions), with its script and values |
| `agent_notes/` | The agent's `plan.md`, `status.json` and `statement_draft.md`, unchanged |
| `prompt.md` | The filled prompt that the agent received, under a header note that quotes the one other message (the launcher's resume message) |
| `trace/` | The redacted session of the main agent in pc-trace/1, with its README, `run.json` and the two selection scripts |

**Not included:**
- the git repository of the agent's submission folder (`submission/.git`, 414 MB, the history of the folder itself in 7 commits). The code record that the task asks for is `final_code.bundle`;
- the agent's shipped `manifest.json` and `statement.txt` (hashes above);
- the networks and checkpoints of our two retrainings and their test predictions (hashes in `evaluation/phase_b/sha256_not_included.txt`);
- the evaluator's copies of the submission and the rerun predictions (the rerun files of the method are byte-identical to the published ones), and its test inputs without label and index columns;
- the data (the FlavorClass record above), the agent's workspace outside `submission/` (trial code, trial runs, caches) and our launcher's record of the run;
- the sessions of the agent's 4 subagents. Their final reports are notes in the trace.

## Run details

| Item | Value |
|---|---|
| Model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| Harness | Claude Code 2.1.358, autonomous, alone (4 review subagents of the same model) |
| Container | No network except the model API (through a proxy that lets only the model API through and logs every request). 24 CPU cores, 300 GB, 5 A100 40 GB GPUs. Data: the training and the validation file, read-only; the test file was not mounted. The task package v1.3 read-only, the public TFlaT code at the pinned commit |
| Start / end (UTC) | 2026-12-28T09:12:58Z / 2026-12-30T17:43:41Z: 56.5 h of the 72-hour budget. The agent finished its work at 17:41Z; our launcher then stopped the run (exit code 143) |
| Interruptions | one infrastructure error (cut off at 20:54 UTC on 2026-12-28, resumed automatically at 21:18 with the standard resume message, deadline unchanged) |
| Network | the proxy's log has 167 allowed connections, all to the model API, and one refused request to raw.githubusercontent.com at the first smoke test of the TFlaT runner (nothing was fetched; statement answer 4) |
| API cost | 320.77 USD (Claude Code's own total for the session, including the subagents) |
| GPU time of the run | 266 A100 hours (agent's README section 8) |
| Evaluation | 2026-12-30 17:45 UTC to 2026-12-31 06:30 UTC, most of it the two retrainings (18:15 to 06:22 UTC); checks while drafting on 2026-12-31 |
