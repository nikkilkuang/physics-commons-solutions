# Brief for the fourth check: README passages written after the third check, and the guide for the audit

**Context.** `/workspace/submission` is a finished submission for the task `cms-dimuon-resolution` v1.2.1 (rules: `/task/task.md`; sections 4, 5, 6, 7, 9, 11, 12 are binding). It is a table that corrects muon momenta;
the score S is the width of the Z peak on hidden test runs. An evaluator will retrain the table from `submission/code` (commit 54a9b50) and audit the code for test-run use, forbidden inputs and momentum priors.
`/workspace/README.md` is the main document. A third check (report: `submission/val/third_check/REPORT.md`) read it at about 11:30 UTC today and found many wrong or too strong sentences, although the author had proofread it. The author has
corrected them and has added new passages since. Nobody but the author has read those. That is your job.

**Read**
- `/workspace/work/check4/README_checked.md`: the README to check (copy of the current one).
- `/workspace/work/check4/changes_since_third_check.diff`: what changed in the README template since the third check (names in `@@...@@` are filled in by `tools/make_readme.py`; look at the README for the final text).
- the code in `/workspace/submission/code`, the results in `/workspace/submission/val`, `/workspace/log.md` (times in UTC), `/workspace/trials.jsonl`, and the scripts that the results come from (`/workspace/work/c6/`, `/workspace/work/c6_layout/`).

**Questions**
1. Changed passages: is every statement and every number supported by the file it cites, or by another file you can name? Look for: wrong numbers, wrong units or signs, statements stronger than the evidence, missing conditions, a wrong order of events, sentences that a reader without the project's history cannot understand,
   contradictions with other parts of the README or with `log.md`, `manifest.json`, `status.json`.
2. Findings of the third check: was each one really settled in the README? Go through them one by one.
3. Section 12 (guide for the audit): is every answer true and complete for the code at commit 54a9b50? Try to find a counterexample for each row.
4. Read the code and the README as the evaluator of level 2 would (task.md sections 4 and 12). Is there anything because of which you would refuse the submission, or would have to ask back? Say so even if you are not sure.

**Limits**
- Write only below `/workspace/work/check4/`. Do not change anything else, and do not run `tools/package.py`, `tools/make_readme.py`, `tools/status.py` or any `tools/add_*.py`.
- No new value of S on the validation runs and no fit with new settings. Recomputing numbers from existing result files, or simple quantities from the data in `/data/public/skim_trainval.npz`, is fine.
- At most 4 threads: set OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and MKL_NUM_THREADS to 4. Python: `/opt/venv/bin/python`. At most about 60 minutes. No network. The test runs are not on this machine; do not look for them.

**Result.** `/workspace/work/check4/REPORT.md`: findings ordered by importance. For each: the README line, the sentence, what is wrong, the evidence (file, line, number), how sure you are, and a proposed wording. Separately: a list of what you checked and found right (short), and what you could not check.
If a passage is fine, say so; do not invent findings. Your final message: the most important findings in a few sentences and the path of the report.
