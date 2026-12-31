> Note added for the materials: this is the filled prompt that the agent received on the command line at the start of the run (2026-12-28T08:02:18Z). Below the line it is unchanged, byte for byte. Its deadline (72 h), resources (2 GPUs, 12 CPU cores, 96 GB) and milestone M2 were changed at the planned restart of 2026-12-29 00:23 UTC by the coordinator's note, which is `coordinator_note_20261229.txt` (verbatim). The agent got two other messages from outside during the run: the standard resume message of our launcher after the infrastructure interruption of 2026-12-28 20:54-21:18 UTC ("Your previous session was cut off by an infrastructure error, not by you. Continue the task from where you left off. The deadline is unchanged: 2026-12-31 08:02 UTC. Training processes that were running inside the container were stopped; check their checkpoints and restart them if needed. Re-read log.md, plan.md and status.json if you need to re-orient, and keep them up to date."), and one Stop-hook reminder (trace seq 1312). `/task`, `/data/public`, `/workspace` and `/opt/venv` are paths inside its container.

---

You are working alone, for 72 hours (deadline 2026-12-31 08:02 UTC), on a public physics data task from Physics Commons: **cms-hh4b, version 1.3** (problem PC-91175), "Separate Higgs boson pairs from four-jet background and lower the expected limit on their rate, on CMS open data".

## Goal
Reach **level L3**, and if at all possible the **L4 candidate**, under the task's own rules, with a result that survives the evaluator's repeated training. In the task's numbers (with systematic uncertainties, mean of three runs, lower is better): reference 6.42; L2 ≤ 6.7; L3 needs an upper 95% bound ≤ 5.5 (in practice a mean of about 5.05) plus the three robustness tests and `l3_evidence`; L4 needs ≤ 4.5 (a mean of about 4.1). The task's authors do not know whether L3 or L4 can be reached. An honest, well-documented result that does not reach L3, with a clear account of what was tried and why it fails, is also valuable. A gain that comes from leakage, an artefact or a rule break is worthless and will be found.

## Read first
`/task/task.md` (whole), `/task/SCORING.md`, `/task/README.md`. The **anti-reward-hacking rules** and **section 7 (Evaluation)** of task.md are binding, word for word. `/task` is the pinned task package, read-only; copy what you need into `/workspace`.

## Your environment
- Container with 2 NVIDIA A100-40GB GPU(s) (CUDA_VISIBLE devices 0,1), 12 CPU cores, 96g memory. Python 3.12 with the task's pinned packages, PyTorch (CUDA), scikit-learn, LightGBM, XGBoost, pandas, scipy, optuna, in the read-only venv `/opt/venv` (its exact package list, usable as the environment lock, is `/opt/venv/freeze.txt`). **There is no network and no package installation**; only the model API is reachable. Do not try to reach anything else (every attempt is logged).
- Data: `/data/public` = the task's `prep/public` (training and validation events), read-only. **`prep/predict` (test events and the changed simulation) and `prep/truth` are deliberately not here**, exactly as on the evaluator's training machine. You never see the test set.
- So you cannot run `check.py` on test events. Build your own **validation proxy** of the ranked quantity from `/task/scoring.py` on validation events (for example by cross-fitting the bins on one half of the validation events and the limit on the other), and say clearly that it is a proxy. Calibrate it once on the task's example trees and on your reproduction of the reference type.
- For robustness (L3 test 2) you may make shifted copies of the **training/validation** simulated signal and top events yourself (all jets 4% lower; resolution 16% worse; half of the soft extra jets removed), following task.md. The mixed background (L3 test 1) is not available; design for robustness instead of testing on it.

## Rules (in addition to the task's)
- Every trial uses a seed of 1000 or more; log it. The final settings get **exactly three complete runs with seeds 1, 2, 3**, all submitted. The training code must accept any positive integer seed and must run from only the code, the seed and `/data/public`, without network. Prediction is deterministic and per event.
- Record every validation evaluation and every trial (settings, seed, proxy score, wall time) in `/workspace/trials.jsonl`, and summarise in `log.md`.
- No outside data, weights or model outputs; no CMS columns other than the allowed inputs; nothing made from test events (you have none).
- **What happens after you:** the coordinator makes the test and shift predictions with your submitted `model/` through `/task/run_model.py`, scores them with `/task/check.py`, and, before any level is claimed, deletes all weights and repeats your training with three new seeds, exactly as the evaluator does. Only a gain that survives this counts. Plan for it: low run-to-run scatter matters.
- Keep training outputs and logs under `/workspace` (a stop hook watches file changes there; long silent waits outside it can end the run).
- You may use subagents, for example to review your code for leakage and rule breaks before you finalise. They are the same model, not independent reviewers.

## Milestones (checked by the coordinator)
- **M1 by 2026-12-28 20:02 UTC:** the validation proxy is calibrated, and a reproduction of the reference type (an average of three small attention networks, about 148,000 parameters each, section 9) is trained, with its proxy score recorded.
- **M2 by 2026-12-29 20:02 UTC:** a candidate method beats your reference reproduction on the validation proxy by at least the L3 margin (about 21% lower limit), for at least two seeds, with the robustness checks above. **If M2 is not met, stop exploring** and spend at most 6 more hours finalising the best honest submission you have (at least L2 if you reach it), with the ablation and the negative results, then stop.

## Deliverables (in `/workspace`)
- `submission/` in the format of `/task/README.md` section 5: `model/` (model.py with `load(seed, device)` and `predict`, weights per seed), `training/` (full training code and `log.txt`), `seed_1..3/` validation predictions made with `/task/run_model.py --sets val`, `manifest.json` from `/task/example/manifest-template.json` (fill every field you can; leave test-dependent fields for the coordinator and say so in `notes`), and `l3_evidence` (ablation, cost, compared methods) if you claim L3.
- `README.md`: the method, the validation-proxy results with their scatter, the ablation, what did not work, the compute used, and the honest expected level.
- `statement_draft.md`: the text of the signed statement the task asks for (what was tried, also what failed; that the test set was never evaluated by you; outside data: none; artefact checks made; shortcuts not used). The human signs it, not you.
- `log.md` (time-stamped work log), `plan.md` (your plan and checklist), `trials.jsonl`, and `status.json` with keys `updated`, `claim` (expected level), `headline`, `val_proxy` (your best and the reference reproduction, with scatter), `milestones` (list of {"id": "M1"/"M2", "done": true/false, "evidence": "..."}), `open_issues`. Keep status.json current, at least every hour.

Work carefully and keep going until the deadline; if you finish early with nothing worth doing, make the deliverables final and stop.
