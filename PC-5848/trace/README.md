# Trajectory excerpt (PC-5848)

`steps_excerpt.jsonl` is one contiguous window of the main agent's session record: steps 29–231 of 15297
(2026-12-23, 09:08–10:00 UTC, about the first hour of the 24-hour run). In it the agent finds and first verifies
Theorem A of `proof.md` ($\mathsf S_2=\mathsf V_2=0$ for every datum). `run.json` has the run metadata.

## Why this window
It runs from the reasoning that produces the headline result to its first successful verification:
- steps 29–41: the agent reads §13 of [H] (Theorems 13.1 and 13.5, Remark 13.6) in the LaTeX source;
- steps 43–57: the idea. The index sets of [H] at null infinity allow no $r^{-1}\log r$ term in the trace-free
  angular part of $h$, which suggests that the $\ell=2$ coefficient vanishes for all data. Logged at step 57;
- steps 60–135: a literature search and the definitions of [H] that the argument needs;
- steps 137–148: the flat spin-2 computation (`flat_spin2.py`, which is in `verify/`): the homogeneous
  solution that is regular at $r=0$ has a nonzero light-cone coefficient. "Proof strategy fixed" is logged at
  step 148;
- steps 154–163: an automatic compaction of the agent's context (step 163 is the summary that continues the session);
- steps 165–225: checks A1, A2 and A3 are written and run. A2 first runs too slowly and is rewritten; the new
  version fails until it carries more digits near the light cone. A3 first fails because of a bug in the script
  (`nsimplify`), which is fixed. A1 passes at step 198, A2 at step 209 and A3 at step 225;
- steps 227–231: the agent notes that the algebra of Theorem A is machine-checked and logs "checks A1, A2, A3 pass".

The general check of Lemma 3.2 (check A4) follows at about step 279, just after this window. The first headings of
`log.md` were not read from the clock (the log says so at its line 31): the entries headed "09:30 UTC" (step 57),
"09:50 UTC" (step 98) and "10:40 UTC" (step 148) were written at 09:16, 09:19 and 09:34 UTC. The log corrects only
the last. The `t` fields give the real times.

## Format
One JSON object per step, as in the OpenPhysics-Bench trajectory dataset
(<https://huggingface.co/datasets/OpenPhysics-Bench/openphysics-trajectories-main>): `run_id, step, role, kind,
tool, content, t` (Unix time in seconds, UTC), plus `call_id` (links a tool call to its result), `usage` (token
counts) and `thread` (always `main` here). A content longer than 2000 characters is cut, and `truncated_chars` gives
the number of characters removed (40 of the 203 steps). Steps are numbered along the main agent's thread from the
session start. Subagent steps are not included (the whole record has 23172 steps, main agent and subagents).

## Redactions
The excerpt was made, without editing by hand, from the redacted session record, with the preparation tool
`publish_tools.py` of the OpenRSI pilot (not part of this package):
```
python3 -I runner/publish_tools.py steps trajectory.redacted.jsonl.gz steps_excerpt.jsonl --run-id PC-5848 --main-only --max-chars 2000 --first 29 --last 231
```
The same command without `--first`/`--last` gives the whole main thread (15297 steps). The redaction did this:
- e-mail addresses replaced by `<email>`, private IP addresses by `<ip>`, the cluster file-system name by `<fs>`;
- environment metadata of the session start event dropped;
- keys, tokens, private paths, user names and host names: none found;
- base64 images and files replaced by a length note, encrypted `signature` fields of thinking blocks dropped,
  structured duplicates of tool outputs and token-count streaming events dropped. The readable reasoning text is kept.

Inside the run the working directory was `/workspace` and the home directory `/home/agent` of a container.

## Full record
The full redacted session record of the autonomous run (Claude Code export in its `stream-json` format, main agent
and subagents) is kept and is available on request.
