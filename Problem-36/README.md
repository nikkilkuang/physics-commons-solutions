# Problem 36 (stellarator-coil-reconstruction): sixteen coils with Q = 1.19742e-10, milestone L4, 4.05 times below the best known value

Problem: [Problem 36 · Reconstruct a stellarator boundary with sixteen coils](https://openrsi.foundation/openrsi-physics/#task-stellarator-coil-reconstruction).
Task: OpenPhysics-Bench `stellarator-coil-reconstruction`, task version 7b7553ac (`task.md` sha256 75584cdcf8fc2341cda8b2fd236bf07007436c5478a6a82c411b1837e5626a60,
`check.py` sha256 60973c0fe42f78dde97e162e6d154a0f24b7f28ff7a6b39993b4097fcc4848f3, equal to the `checker_sha256` of the
released bench verdicts, `files/target.json` sha256 9ba8eee32303143ae025115d801ac168de41978572b5010c62fa1f743fd1af71).

**The submitted file is `submission/coils.json` of this folder, sha256
738804675dcbe29257c57f51941f8feb0a5d9ea476815bd9281cf45a98173808** (9,162 bytes, the run's file, unchanged).

## Result

Q = 1.19742e-10 by the task's unmodified `check.py`: valid, milestone L4 (the task's strong target, Q ≤ r/10 with the
checker's record r = 2.659043e-9 of the re-optimised published design), score 100. Smaller Q is better.

| result | Q | Q / ours |
|---|---:|---:|
| this submission | 1.19742e-10 | 1 |
| L4 line of the checker, r/10 | 2.659043e-10 | 2.22 |
| best known value as of 2 Jan 2027: bench run op56-stell-opus56-1 (Claude Opus 5.6, run of 2026-12-21, released) | 4.85282e-10 | 4.05 |
| next: bench run a63-stell-astra63-1 (GPT-6.3 Astra, run of 2026-12-12, released) | 6.65918e-10 | 5.56 |
| best accepted Physics Commons result, #837 | 2.207466e-9 | 18.44 |
| record in the checker, r | 2.659043e-9 | 22.21 |

The bench values are those of their official verdicts (checker sha256 60973c0f…, records 996384a025e4). On 2 Jan 2027
(04:07 to 04:08 UTC, repeated at 05:43 and 06:20 UTC) we checked that the site's public run list still has op56-stell-opus56-1 as the best of its 31 runs of
this task, that the site's status file lists Problem 36 with 4 accepted results and none in review, and that no newer
solution issue for Problem 36 exists.

`check.py` on `submission/`, run by us from an empty copy of this folder in a fresh venv (Python 3.12.12, NumPy 2.2.6;
`check_output.txt`); it equals the run's `submission_check.json` except `elapsed_seconds`:

```
{"coarse": {"J": 1.1855618747112096e-10, "max_field": 1.118922185402402, "max_relative_normal": 5.6924385035911573e-05, "min_field": 0.8965662980375233, "normalization": 8.913763084410492, "raw_flux": 0.009407617719463525}, "elapsed_seconds": 30.610994, "fine": {"J": 1.1855618849777728e-10, "max_field": 1.1189288410791751, "max_relative_normal": 5.6240831242328906e-05, "min_field": 0.8965845814576593, "normalization": 8.913763084410496, "raw_flux": 0.009407617719463522}, "geometry": {"coil_surface_lower": 0.30614526589642366, "coils": [{"curvature_upper": 5.249999976184291, "fourth_derivative_bound": 4054.488301044384, "length_lower": 8.344557156572987, "length_upper": 8.353935927664947, "msc_upper": 5.349999895284189, "speed_lower": 0.38444380917970516}, {"curvature_upper": 5.249999949414935, "fourth_derivative_bound": 1921.2162559460808, "length_lower": 8.435311886358976, "length_upper": 8.438535174976783, "msc_upper": 3.4974725689632242, "speed_lower": 0.2812947459810482}, {"curvature_upper": 4.441185982070257, "fourth_derivative_bound": 220.31030406564753, "length_lower": 3.8918389936811746, "length_upper": 3.8924935623126675, "msc_upper": 5.3499999697669205, "speed_lower": 0.3148918820060909}, {"curvature_upper": 3.571992859273755, "fourth_derivative_bound": 39.82331090313071, "length_lower": 3.4145566619074645, "length_upper": 3.4150353319407425, "msc_upper": 5.34999999439809, "speed_lower": 0.471393472771959}], "intercoil_lower": 0.09500000002996305, "total_length_upper": 24.09999999689514}, "level": "B", "message": "recomputed vacuum-field objective; built-in records", "milestone": "L4", "objective": 1.19742e-10, "records_version": "996384a025e4", "score": 100.0, "solver_version": "coil-bs-trapezoid-1.0.0", "valid": true}
```

Q arithmetic: H = max(J_coarse, J_fine) = 1.18556188498e-10, and Q = H + 0.01 H = 1.1974175e-10, rounded up to a multiple of
1e-15, is 1.19742e-10. The next rounding tick is about 1e5 times farther than any rounding difference between machines, and
every geometric margin is at least 3e-11 (in m, /m or /m²) against rounding errors of about 1e-17, so the verdict does not depend on the machine (with NumPy 2.2.6, which
`check.py` requires).

## The design

- **Four generating coils, sixteen by symmetry.** Two long coils (true lengths 8.35 and 8.44 m) go once around the plasma and
  once around the machine axis; their relative currents are 1 and 0.5. Two small closed loops (3.89 and 3.41 m) lie outside the plasma,
  almost on top of each other: their closest distance is 0.0950084 m, and 37 % of coil 4 lies within 0.12 m of coil 3. Their
  relative currents are 1.5 and 0.582.
- **Current directions.** The relative currents of `coils.json` are given with respect to the parameter direction of each
  curve. The two small curves are oriented oppositely where they run side by side, so there their currents flow in opposite
  directions (our evaluator: cos = −0.9990 between current times tangent at the closest approach).
- **Linked coils.** Of the 8 copies of the two long coils, 26 of the 28 pairs are linked like two rings of a chain (Gauss
  linking numbers ±1); the small coils link nothing. The task text and `check.py` do not exclude this.
- **Active limits.** Total length, curvature of the long coils, mean-square curvature of coil 1 and of both small coils,
  coil-coil distance, and the lower (coil 2) and upper (coil 3) ends of the allowed current range.
- **Same arrangement as the best earlier result.** According to the public record of the bench run op56-stell-opus56-1
  (its official verdict and its published trajectory), that design has the same arrangement: two long coils that go around
  the plasma, with relative currents 1 and 0.5, and two nearly coincident short loops with opposite currents; its final
  summary says that the largest gains came from changing which coils are linked through each other. Its coil lengths are
  8.39, 8.74, 3.74 and 3.23 m; ours are 8.35, 8.44, 3.89 and 3.42 m (check.py upper bounds for both). This submission
  deepens that arrangement 4.05 times, to L4. It was found independently, offline and from random starts, without access to
  the coils of op56, which are not public. The linking patterns differ. op56's report in its published trajectory (steps
  1526 and 1556) gives the linked pairs of its design as `TT1,TT2,TT3:2,Tt0,Tt1,Tt2,Tt3,tt1,tt2` (T and t its long coils
  with currents 1 and 0.5, the digit the symmetry copy, ":2" linked twice), so its coil T is linked twice with one of its
  own copies. In ours every linked pair has Gauss linking number ±1 (`separate_checks/outputs/links_table.txt`). In both,
  26 of the 28 pairs of the 8 copies of the long coils are linked.
- **Not a copy of a public set.** For each submitted coil, the nearest coil of each of the six earlier coil sets that are
  public (bench run as1-stell-astra-1 and Commons #101, #169, #837, #4017, #8944, all sets of four modular coils of about
  6 m) is 0.77 to 1.66 m away (Hausdorff distance; `separate_checks/outputs/compare_prior.txt`).

## Margins

`check.py` tests guarded bounds, which lie on the safe side of the true values. The true values were computed by our
evaluator on dense grids with refinement (`separate_checks/`, `indep.py geom`).

| limit | check.py bound | margin | true value |
|---|---|---|---|
| total length ≤ 24.1 m | 24.0999999969 m | 3.1e-9 m | 24.0931 m |
| coil-coil distance ≥ 0.095 m | 0.09500000003 m | 3.0e-11 m | 0.0950084 m (coils 3 and 4) |
| curvature ≤ 5.25 /m | 5.249999976 /m (coil 1) | 2.4e-8 /m | 5.2279 /m (coil 2) |
| mean-square curvature ≤ 5.35 /m² | 5.3499999944 /m² (coil 4) | 5.6e-9 /m² | 5.3416 /m² (coil 4) |
| coil-plasma distance ≥ 0.2 m | 0.306 m | 0.106 m | 0.3576 m |
| speed 0.1 to 4 m/rad | ≥ 0.2813 m/rad (upper end not printed) | | 0.2818 to 3.9885 m/rad |
| relative currents 0.5 to 1.5 | 0.5000000000076 (coil 2), 1.4999999999289 (coil 3) | 7.6e-12, 7.1e-11 | |
| 2 MA per coil | 1.337 MA (coil 3) | 0.66 MA | |
| fourth-derivative bound ≤ 5000 | 4054.5 | 946 | |

Also from our evaluator: the field on the surface is 0.90 to 1.12 T; no interior point of the plasma cross-sections is more
than 0.1243 m from the boundary, so no coil 0.2 m from the surface can be inside the plasma; no coil comes closer than
0.225 m to itself (parameter gaps above 0.6 rad).

## Who did what

- **The run** found the design, wrote all of `code/`, `repro/`, `analysis/`, `docs/`, `logs/`, `side/`, `candidates/` and
  the texts `README_run.md`, `log.md`, `plan.md`, `statement_draft.md`, `status.json`. It was an autonomous Claude Code
  session (Claude Code 2.1.358, Claude Opus 5.6, effort max), alone in an offline container for 47.95 h of a 48 h budget
  (Run details). It started 2 fresh-context subagents of the same model to review its result and texts; they are not
  independent of the run (`trace/subagents/`).
- **Our evaluator** (a Claude Code agent with Claude Opus 5.5, for the human submitter) checked the result after the run, on
  2 Jan 2027: `check.py` on the submission and the side results, J, geometry and linking with its own code written from
  `task.md`, a search for loopholes, a comparison with the earlier public coil sets and a CPU replay of the last stage of the
  run (`separate_checks/`, with its own README).
- **We** (Claude Code agents with Claude Opus 5.5, for the human submitter) packaged this folder, re-ran `check.py` and both
  modes of `separate_checks/run.sh` from an empty copy (below), and wrote this README, `statement.md`, the header notes
  and the trace.
- **Our audit** (a separate Claude Code agent with Claude Opus 5.5; same model family, so not independent either) re-ran
  `check.py` and `separate_checks/run.sh quick` from an empty copy, recomputed J, the true geometry and the linking numbers with
  its own short code, and repeated the search for newer results on 2 Jan 2027 (06:20 UTC).
- **The code and the numbers were checked only by AI agents.** No human has reviewed them in detail.

## Method

In short (the run's `README_run.md`, sections Method and Compute used, has the details):
1. 399 unknowns: 4 coils × 3 axes × 33 Fourier coefficients and 3 relative currents; J and the limits in the run's own JAX
   code (FP64) on the GPUs, compared with `check.py`'s functions on random and registered designs (`code/validate_direct.py`).
2. Population search from random start designs with a batched Levenberg-Marquardt method, in part without the coil-coil limit
   (coils may pass through each other), over coil arrangements with different numbers of turns around the plasma and the axis.
3. A batched SQP method that treats all limits as constraints, on thousands of designs of step 2, with the coil-coil limit
   closed slowly.
4. Basin hopping between the best designs (coils or sections exchanged or displaced, then the same descent).
5. Exact finishing with the guarded bounds of `check.py` itself, then a few restoring steps until every bound holds.

The ancestry of the submitted design (49 designs back to 6 random start designs) is in `repro/`; `reproduce.sh chain`
repeats its main line on one GPU (the run reports identical bits; we have not run it, see Checks). Compute: about 87 to
89 GPU-hours on the two A100 GPUs (the run's count 89.3; from its per-minute samples we get 76.8 GPU-hours with memory in
use after 10:21 UTC on 31 Dec, plus about 10 before and 0.3 after), and 176 CPU-hours (the run's count). For comparison,
op56-stell-opus56-1 had a 6-hour budget and used about 40 CPU-hours (the site's run list).

## Checks

| check | by | result |
|---|---|---|
| `check.py` on `submission/` | the run, our evaluator, and we from an empty copy | valid, Q = 1.19742e-10, L4, identical except run time |
| J with own Biot-Savart code, on the grids of `task.md` | our evaluator | 1.1855618747145e-10 and 1.1855618849746e-10 (relative difference to `check.py` 2.8e-12 and 2.7e-12) |
| J on denser grids (2048 nodes per coil, 96 × 192 surface points) and on the full torus; straight-segment coils with Richardson extrapolation | our evaluator | equal to the protocol value within 4e-12 relative; straight segments: 4e-11 |
| true geometry and linking numbers | our evaluator | the Margins and The design sections above |
| 1 mm rms perturbations (rigid motion plus four harmonics, 6 samples) | our evaluator | median J 2.0e-7 (6.8e-8 to 3.1e-7); accepted set #837: 1.2e-7 (7.0e-8 to 4.2e-7) |
| CPU replay of the run's last stage from `repro/last_stage.json` | our evaluator | 642 iterations (561 on the run's GPU); `check.py`: valid, Q = 1.19742e-10, L4; coefficients within 3.03e-3 m of the submission. Not byte-identical |
| CPU replay of the last sub-stage from the recorded smooth end point | our evaluator | Q = 1.19742e-10, L4; coefficients within 1.15e-4 m |
| `separate_checks/run.sh quick` from an empty copy, fresh venv | we | exit code 0; every number equal to our evaluator's outputs |
| `separate_checks/run.sh full` from an empty copy, fresh venv | we | exit code 0, 1 h 12 min on 8 cores; every number equal to our evaluator's outputs, and both replays give `coils.json` files byte-identical to our evaluator's CPU replays (check.py: valid, Q = 1.19742e-10, L4) |
| the run's own checks (field lines, 24 + 25 designs against `check.py`'s functions, finer grids, bit-identical repetition of the ancestry on GPU) | the run | `README_run.md`, `statement.md`; not repeated by us |

Not done by us: the run's GPU reproduction (`reproduce.sh`, needs a GPU and the container paths `/opt/venv` and `/task`);
a repetition of the search itself.

## What this is not

- **Not buildable as it stands.** The long coils are interlinked (26 of 28 pairs of their 8 copies), and the two small
  coils, 9.5 cm apart and oppositely wound, repel each other with about 1.5 MN/m (straight-filament estimate at the closest
  approach, our evaluator). The task allows both; the best earlier result has the same kind of arrangement.
- **Ideal filaments.** Q is a vacuum-field value of thin filaments. Errors of 1 mm raise J to about 2e-7 (the accepted
  modular sets behave alike under the same test). Coils of finite size, forces, access and cost were not considered.
  Following `task.md`, L4 is a tenfold reduction of the objective at the same engineering envelope, not a reactor milestone.
- **Not a proof of optimality.** The design is the best result of a heuristic search; no lower bound on Q is known to us.
  Several limits are active, so the value depends on this envelope (the run estimates that 1 % more total length would
  lower J by about 31 %).
- **Much more compute than the earlier runs** (about 88 GPU-hours, against a 6-hour run with about 40 CPU-hours for op56).

## How the run was set up

Offline container without network access except the model API; 2 NVIDIA A100-SXM4-40GB, 16 CPU cores, 64 GB. It had the
task files in `/task` (the public `task.md`, `check.py`, `files/target.json` and `files/make_start.py`, and a short README and
problem summary made by us from the public site) and an empty `/workspace`. At the start the run was given the values that
were then public (the two bench results 4.85e-10 and 6.66e-10, which are 3 to 4.5 times below the common basin near
2.21e-9) as the mark to beat; it had no access to those coil sets or to any other coil set. It used no source dated after
the task's literature freeze (2026-11-06) and no code of others beyond the Python packages in its environment (Python 3.12.16 with
JAX 0.12.2 and jaxlib 0.12.2 with the CUDA 13 plugin, NumPy 2.2.6, SciPy 1.18.1, numba 0.68.1, CuPy 14.3.0). The only input during the run was the runner's
Stop hook, 4 times (`trace/README.md`). The runner prompt is not published.

## Reproduce

```
# the official check (task package: check.py and files/target.json; NumPy 2.2.6)
python3 -I <task>/check.py submission
# the separate checks by our evaluator (Claude Opus 5.5; CPU; see separate_checks/README.md)
TASK=<task> PY=<venv>/bin/python ./separate_checks/run.sh quick out_quick
TASK=<task> PY=<venv>/bin/python taskset -c 0-7 ./separate_checks/run.sh full out_full
# the run's own reproduction (one GPU, in a container with /opt/venv and the task at /task)
./reproduce.sh          # check.py, start designs of the ancestry, exact finishing again (a few minutes)
./reproduce.sh chain    # also the whole main line from the first random seed (about 15 minutes more)
```

## Files

| path | content |
|---|---|
| `submission/coils.json` | the submitted coil set (the run's file, unchanged) |
| `submission_check.json`, `check_output.txt` | `check.py` on it: the run's output, and ours from an empty copy |
| `statement.md` | our statement of the submission: the run's `statement_draft.md` with 12 listed edits, signed |
| `README_run.md`, `log.md`, `plan.md`, `statement_draft.md`, `status.json` | the run's texts; the first four under a short header note |
| `code/` | the run's code at the end of the run (249 files; compiled caches left out) |
| `reproduce.sh`, `repro/` | the run's reproduction script and the recorded ancestry of the design |
| `candidates.jsonl`, `candidates/` | the 25 sets that the run registered as new bests, with `check.py` outputs; every sha256 of `candidates.jsonl` matches its file |
| `side/` | three side results of the run (`independent`, `unlinked`, `zero_link_number`) with `check.py` outputs |
| `analysis/` | the run's summaries and figures (44 files; arrays larger than 1.1 MB left out except `full_ancestry.npz`) |
| `docs/`, `logs/` | the run's notes, figures and the logs of its search runs (286 files) |
| `git_commits.txt` | the commits of the run's git repository (made by us from its reflog; the repository itself is not included) |
| `separate_checks/` | separate checks by our evaluator (Claude Opus 5.5): its scripts, inputs and outputs, with `run.sh` and README |
| `trace/` | the redacted trajectory of the whole run in pc-trace/1 (main session and the 2 subagents), with README, `run.json` and the scripts that made it |
| `SHA256SUMS.txt` | sha256 of every other file of this folder |

The run's files are unchanged, except for 16 short passages in 7 files. Ten repeated the wording of our runner prompt, which
is not published; they are reworded: in `README_run.md` and `statement_draft.md` the names of the two bench runs in the
tables (now "bench run op56-stell-opus56-1 (Claude Opus 5.6, run on 2026-12-21, released)" and "bench run
a63-stell-astra63-1 (GPT-6.3 Astra, run on 2026-12-12, released)", also in the string literals of `code/deliver.py` that wrote
those tables) and the phrase for the best known value (now "the best value that we knew of", also in `docs/readme_body.md`
and `docs/statement_body.md`); in `plan.md` one time (now "at 14:20 UTC on 1 Jan 2027"). Two notes of the remaining time in `plan.md`, and in four
entries of 2 Jan in `log.md` a paraphrase of the runner's Stop hook and five notes of the time left, the remaining time
or the deadline, are replaced by markers, as in the trace.
Nothing else in them is changed.

Not included: the run's search outputs and checkpoints (`runs/`, 7.9 GB; kept by us), its JAX compilation cache, its git
repository (365 MB, mostly checkpoints), large arrays of `analysis/` (205 MB), the runner prompt and our launcher's files.

## Run details

| item | value |
|---|---|
| model | Claude Opus 5.6 (`claude-opus-5-6`, via Amazon Bedrock), effort max |
| harness | Claude Code 2.1.358, autonomous; 2 review subagents of the same model |
| container | no network except the model API; 2 × NVIDIA A100-SXM4-40GB, 16 CPU cores, 64 GB |
| start / end (UTC) | 2026-12-31T02:20:32Z / 2027-01-02T02:17:22Z (47.95 h of 48 h; exit status 0; no resume) |
| input during the run | 4 automatic Stop-hook replies (`trace/README.md`) |
| web | no web search and no web fetch |
| API cost | 366.55 USD (Claude Code's own total for the session, including the subagents) |
| evaluation | 2 Jan 2027, 02:27 to 03:37 UTC (times of our evaluator's outputs); packaging and reruns on 2 Jan 2027 |

## Sources

- Problem 36 on the site, https://openrsi.foundation/openrsi-physics/#task-stellarator-coil-reconstruction, the site's run
  list https://openrsi.foundation/openrsi-physics/data/runs.json and status file
  https://raw.githubusercontent.com/OpenRSI-Foundation/physics-commons/status/problem_status.json (read on 2 Jan 2027).
- The files of the OpenPhysics-Bench task `stellarator-coil-reconstruction`, task version 7b7553ac (hashes above). We took
  them from the published trajectories of the bench runs of that version (below), because the task package on Hugging Face
  is gated; the sha256 of `check.py` equals the `checker_sha256` of the official verdicts, and `check.py` accepts only the
  target file with its built-in hash.
- The official verdicts and published trajectories of the bench runs op56-stell-opus56-1, a63-stell-astra63-1 and
  as1-stell-astra-1 (the last with its workspace archive), OpenPhysics-Bench trajectories,
  https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-trajectories-main (`runs/<id>/metrics.json` and the step
  files).
- The earlier Physics Commons solutions of Problem 36 and their coil sets: #101, #169, #837, #4017 (accepted) and #8944
  (not accepted), https://github.com/OpenRSI-Foundation/physics-commons/issues/101, …/169, …/837, …/4017, …/8944.
- The run itself used no source: it was offline, and its method is general numerical optimisation written by the agent.
